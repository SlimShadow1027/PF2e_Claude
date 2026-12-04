#!/usr/bin/env python3
"""The boot brief: everything the boot sequence needs, in one compact read.

The boot sequence used to read a dozen campaign files whole. Most of their length is the same
on every campaign: the instructions copied in from `templates/`, empty placeholder sections,
and columns of provenance nobody needs to narrate. This tool prints the campaign-specific
content only, generated fresh from the files themselves, so it can never drift from them:

    python3 tools/brief.py --campaign <slug>            # print the brief
    python3 tools/brief.py --campaign <slug> --stats    # sizes only: brief vs. the full files

What it does to each file, and nothing else:

- **Template text is dropped.** A paragraph, list or table identical to one in the file's
  template is boilerplate, not campaign content. Only the campaign's title, slug and dates count
  as wildcards; a block holding any other placeholder (`{{LINES}}`, `{{VEILS}}`...) is the
  player's answer and is always kept.
  Empty table rows and `_(placeholder)_` sections go too.
- **CANON.md** is printed as one line per fact: `#n fact` plus `[GM-side]` where marked. The
  date and "how it was established" columns stay in the file. Every row is kept, and the brief
  states the count so a missing row is visible.
- **RULES_DELTAS.md** keeps every lever table and the house-rules table (minus its "Why"
  column). The long per-rule explanations become one-line pointers with line numbers: read the
  section when that rule comes into play.
- **CLOCKS.md** drops its segment counts, because `state.json` is canonical for them and the
  STATE section already shows them.
- **The last session log** keeps what happened, what is unresolved, what the player wants next
  and the teaser. Older logs are read on demand.
- **STATE** is rendered from `state.json` itself (the same renderer as `CHECKPOINT.md`).

If a file does not have the shape expected, it is printed whole and the brief says so. Nothing
is summarised by a model and nothing is paraphrased: every line in the brief is a line of the
file it came from, or a column subset of one.

Standard library only.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import re
import sys
from pathlib import Path
from typing import Callable, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

from roll import campaign_dir, repo_root  # noqa: E402
import pf2e  # noqa: E402
import state as st  # noqa: E402

TEMPLATES = repo_root() / "templates"
PLACEHOLDER_RE = re.compile(r"\{\{[A-Z0-9_]+\}\}")
# Placeholders that only name the campaign; text around them is the template's own wording.
IDENTITY_PLACEHOLDERS = {"{{CAMPAIGN_TITLE}}", "{{CAMPAIGN_SLUG}}", "{{CREATED_DATE}}", "{{START_DATE}}"}
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
EMPTY_CELL_RE = re.compile(r"^\s*(?:_?\(.*\)_?|_[^_]+_|—|-)?\s*$")
PLACEHOLDER_TEXT_RE = re.compile(r"_\([^)]*\)_|^_[^_]+_$")


def est_tokens(text: str) -> int:
    """Rough token estimate (≈4 characters per token for English prose and markdown)."""
    return (len(text) + 3) // 4


# --------------------------------------------------------------------------------------
# Markdown blocks
# --------------------------------------------------------------------------------------


def blocks(text: str) -> list[str]:
    """Split markdown into blocks: headings alone, fenced code whole, otherwise blank-line runs."""
    out: list[str] = []
    cur: list[str] = []
    fence = False

    def flush() -> None:
        if cur:
            out.append("\n".join(cur).rstrip())
            cur.clear()

    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            if not fence:
                flush()
            cur.append(line)
            fence = not fence
            if not fence:
                flush()
            continue
        if fence:
            cur.append(line)
            continue
        if HEADING_RE.match(line):
            flush()
            out.append(line.rstrip())
            continue
        if not line.strip():
            flush()
            continue
        cur.append(line)
    flush()
    return [b for b in out if b.strip()]


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def template_matchers(template: Path | None) -> list[re.Pattern[str]]:
    if template is None or not template.exists():
        return []
    pats = []
    for b in blocks(template.read_text(encoding="utf-8")):
        if HEADING_RE.match(b):
            continue
        # A placeholder other than the campaign's identity is an answer the player gave
        # (`{{LINES}}`, `{{VEILS}}`, `{{TRANSPARENCY}}`...). Its block is campaign content, so it
        # is never used to drop anything.
        if set(PLACEHOLDER_RE.findall(b)) - IDENTITY_PLACEHOLDERS:
            continue
        parts = PLACEHOLDER_RE.split(_norm(b))
        # A block that is mostly placeholder (`{{NAME}}`, `| {{A}} | {{B}} |`) would match
        # anything; only blocks with real template wording identify boilerplate.
        literal = re.sub(r"[\s|*_#>:`\-]", "", "".join(parts))
        if len(literal) < 16:
            continue
        pats.append(re.compile("^" + ".*?".join(re.escape(p) for p in parts) + "$"))
    return pats


def is_table(b: str) -> bool:
    lines = b.splitlines()
    return len(lines) >= 2 and all(l.lstrip().startswith("|") for l in lines) and set(lines[1].replace("|", "").strip()) <= set("-: ")


def cells(row: str) -> list[str]:
    return [c.strip() for c in row.strip().strip("|").split("|")]


def clean_table(b: str, drop_columns: Sequence[str] = ()) -> str | None:
    lines = b.splitlines()
    header, sep, rows = lines[0], lines[1], lines[2:]
    names = [c.lower() for c in cells(header)]
    keep = [i for i, n in enumerate(names) if n not in {d.lower() for d in drop_columns}]
    rows = [r for r in rows if not all(EMPTY_CELL_RE.match(c) for c in cells(r))]
    if not rows:
        return None
    pick = lambda r: "| " + " | ".join(cells(r)[i] if i < len(cells(r)) else "" for i in keep) + " |"  # noqa: E731
    seps = "|" + "|".join("---" for _ in keep) + "|"
    return "\n".join([pick(header), seps] + [pick(r) for r in rows])


def is_placeholder_block(b: str) -> bool:
    """A list or line whose every item is a `_(placeholder)_`."""
    items = [re.sub(r"^\s*(?:[-*>]|\d+\.)\s*", "", l).strip() for l in b.splitlines()]
    items = [re.sub(r"\*\*[^*]+:\*\*", "", i).strip() for i in items if i.strip()]
    return bool(items) and all(PLACEHOLDER_TEXT_RE.search(i) and len(PLACEHOLDER_TEXT_RE.sub("", i).strip(" .,:;")) == 0 for i in items)


def prune_empty_sections(bs: list[str]) -> list[str]:
    """Drop headings with nothing under them (before the next heading of the same or higher level)."""
    keep = [True] * len(bs)
    for i, b in enumerate(bs):
        m = HEADING_RE.match(b)
        if not m:
            continue
        level = len(m.group(1))
        has_body = False
        for nb in bs[i + 1:]:
            nm = HEADING_RE.match(nb)
            if nm and len(nm.group(1)) <= level:
                break
            if not nm:
                has_body = True
                break
        title = m.group(2)
        if not has_body or PLACEHOLDER_TEXT_RE.search(title):
            keep[i] = False
    out = [b for b, k in zip(bs, keep) if k]
    # A heading that only had now-dropped subsections under it also goes: repeat until stable.
    return out if out == bs else prune_empty_sections(out)


def compact(text: str, template: Path | None, *, drop_columns: Sequence[str] = (),
            keep_title: bool = False) -> str:
    pats = template_matchers(template)
    out: list[str] = []
    for b in blocks(re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)):
        h = HEADING_RE.match(b)
        if h:
            if len(h.group(1)) == 1 and not keep_title:
                continue
            out.append(b)
            continue
        if any(p.match(_norm(b)) for p in pats):
            continue
        if is_table(b):
            t = clean_table(b, drop_columns)
            if t:
                out.append(t)
            continue
        if is_placeholder_block(b):
            continue
        out.append(b)
    return "\n\n".join(prune_empty_sections(out)).strip()


def sections(text: str) -> list[tuple[str, int, int, str]]:
    """(heading line, start line, end line, body) for every heading, 1-based inclusive lines."""
    lines = text.splitlines()
    heads = [(i, HEADING_RE.match(l)) for i, l in enumerate(lines)]
    heads = [(i, m) for i, m in heads if m]
    out = []
    for n, (i, m) in enumerate(heads):
        level = len(m.group(1))
        end = len(lines)
        for j, mm in heads[n + 1:]:
            if len(mm.group(1)) <= level:
                end = j
                break
        out.append((lines[i], i + 1, end, "\n".join(lines[i:end])))
    return out


# --------------------------------------------------------------------------------------
# File-specific shapes
# --------------------------------------------------------------------------------------


class Shape(Exception):
    """The file is not the shape this tool expects; print it whole instead."""


def canon_lines(text: str) -> tuple[str, int]:
    """One line per fact from the table with a Fact column; everything else compacted as usual."""
    rows: list[str] = []
    rest: list[str] = []
    found = False
    for b in blocks(text):
        hdr = [c.lower() for c in cells(b.splitlines()[0])] if is_table(b) else []
        if "fact" in hdr and not found:
            found = True
            for r in b.splitlines()[2:]:
                c = cells(r)
                if all(EMPTY_CELL_RE.match(x) for x in c):
                    continue
                get = lambda name: c[hdr.index(name)] if name in hdr and hdr.index(name) < len(c) else ""  # noqa: E731
                vis = get("visibility").lower()
                tag = " [GM-side]" if "gm" in vis else (f" [{get('visibility')}]" if vis not in ("", "known") else "")
                rows.append(f"#{get('#')} {get('fact')}{tag}")
            continue
        rest.append(b)
    if not found:
        raise Shape("no table with a Fact column")
    body = "\n".join(rows)
    other = compact("\n\n".join(rest), TEMPLATES / "CANON.md")
    if other:
        body += "\n\n" + other
    return body, len(rows)


def rules_deltas(text: str, rel: str) -> str:
    secs = sections(text)
    house = next((s for s in secs if s[0].startswith("## House rules")), None)
    if house is None:
        raise Shape("no '## House rules' section")
    lines = text.splitlines()
    # Everything up to the end of the house-rules table, compacted.
    hr_start = house[1]
    first_sub = next((s for s in secs if s[1] > hr_start and s[0].startswith("### ")), None)
    head_end = first_sub[1] - 1 if first_sub else house[2]
    head = compact("\n".join(lines[:head_end]), TEMPLATES / "RULES_DELTAS.md", drop_columns=("Why",))
    pointers = []
    for title, a, b, _ in secs:
        if a > hr_start and title.startswith(("### ", "## ")) and not title.startswith("## Change log"):
            pointers.append(f"- {title.lstrip('#').strip()} — `{rel}` lines {a}–{b}")
    out = head
    if pointers:
        out += "\n\n**Detail on demand** (read the lines when the rule comes into play):\n" + "\n".join(pointers)
    return out


def session_log(text: str, path: Path, rel: str) -> str:
    want = ("what happened", "what is unresolved", "what the player said", "next time on")
    secs = sections(text)
    picked = [body for title, _, _, body in secs
              if title.startswith("## ") and title[3:].strip().lower().startswith(want)]
    if not picked:
        raise Shape("none of the expected session headings")
    title = text.splitlines()[0].lstrip("# ").strip()
    return f"**{title}** (`{rel}`)\n\n" + compact("\n\n".join(picked), TEMPLATES / "sessions" / "_SESSION_TEMPLATE.md")


def clocks(text: str) -> str:
    text = "\n".join(l for l in text.splitlines() if not re.match(r"^\s*-\s*\*\*Segments:\*\*", l))
    return compact(text, TEMPLATES / "CLOCKS.md")


# --------------------------------------------------------------------------------------
# Assembly
# --------------------------------------------------------------------------------------


def capture(fn: Callable[[], object]) -> str:
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        try:
            fn()
        except SystemExit:
            pass
    return out.getvalue().strip()


def build(slug: str) -> tuple[str, list[str], list[Path]]:
    cdir = campaign_dir(slug)
    if not (cdir / "state.json").exists():
        raise SystemExit(f"brief.py: no campaign at {cdir}")
    data = st.load(slug)
    notes: list[str] = []
    read: list[Path] = []
    parts: list[str] = []

    def rel(p: Path) -> str:
        return str(p.relative_to(cdir))

    def section(title: str, body: str) -> None:
        if body.strip():
            # File headings sit two levels under the brief's own `##` sections.
            body = re.sub(r"^(#{1,4}) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", body.strip(), flags=re.MULTILINE)
            parts.append(f"## {title}\n\n{body}")

    def from_file(title: str, name: str, fn: Callable[[str], str]) -> None:
        p = cdir / name
        if not p.exists():
            notes.append(f"{name} is missing")
            return
        read.append(p)
        text = p.read_text(encoding="utf-8")
        try:
            body = fn(text)
        except Shape as exc:
            notes.append(f"{name}: printed whole ({exc})")
            body = text
        section(f"{title} — `{name}`", body or "_(nothing beyond the template)_")

    # STATE, rendered from state.json exactly as CHECKPOINT.md is.
    read.append(cdir / "state.json")
    rendered = st.render_checkpoint(slug, data)
    rendered = "\n".join(l for l in rendered.splitlines()
                         if not l.startswith(">") and not l.startswith("- Rendered at:")
                         and "Deep history lives in" not in l and l.strip() != "---")
    rendered = re.sub(r"^# .*\n", "", rendered).strip()
    section("STATE — rendered from `state.json` (canonical)", rendered)
    if data.get("encounter"):
        section("LIVE ENCOUNTER — `state.py encounter status`", "```\n" + "\n".join(st.encounter_status(data)) + "\n```")

    from_file("BOUNDARIES AND PREFERENCES (lines and veils outrank everything)", "PLAYER_PREFS.md",
              lambda t: compact(t, TEMPLATES / "PLAYER_PREFS.md"))
    from_file("FLAGS", "FLAGS.md", lambda t: compact(t, TEMPLATES / "FLAGS.md"))
    from_file("RULES IN FORCE", "RULES_DELTAS.md", lambda t: rules_deltas(t, "RULES_DELTAS.md"))

    canon_count: list[int] = []

    def canon(t: str) -> str:
        body, n = canon_lines(t)
        canon_count.append(n)
        return f"{n} facts, every row of the file; `[GM-side]` = the characters do not know it.\n\n{body}"

    from_file("CANON — never contradict", "CANON.md", canon)
    from_file("QUESTS", "QUESTS.md", lambda t: compact(t, TEMPLATES / "QUESTS.md"))
    from_file("CLOCKS (segment counts: see STATE)", "CLOCKS.md", clocks)
    from_file("NPC ROSTER", "npcs/ROSTER.md", lambda t: compact(t, TEMPLATES / "npcs" / "ROSTER.md"))

    # World: the date-gated view, and nothing later.
    camp = cdir / "CAMPAIGN.md"
    world = None
    if camp.exists():
        world = (pf2e.read_field(camp.read_text(encoding="utf-8"), "World") or "").strip().strip("`")
        world = world.removeprefix("worlds/").strip("/") or None
        if world and world.lower() != "none":
            import world as wd  # noqa: E402
            date = pf2e.format_time(data.get("time")).split(",")[0]
            view = capture(lambda: wd.main(["as-of", world, date]))
            section(f"WORLD `{world}` as of {date} — `world.py as-of` (nothing later)", view)
        else:
            world = None

    # The most recent session log.
    logs = sorted((cdir / "sessions").glob("*.md")) if (cdir / "sessions").is_dir() else []
    logs = [p for p in logs if not p.name.startswith("_")]
    if logs:
        p = logs[-1]
        read.append(p)
        text = p.read_text(encoding="utf-8")
        try:
            body = session_log(text, p, rel(p))
        except Shape as exc:
            notes.append(f"{rel(p)}: printed whole ({exc})")
            body = text
        section("LAST SESSION", body)
        if len(logs) > 1:
            notes.append(f"older session logs on demand: {', '.join(rel(x) for x in logs[:-1][-3:])}")

    # Sheets of the characters in play.
    for key, pc in (data.get("pcs") or {}).items():
        sheet = pc.get("sheet")
        if not sheet:
            continue
        p = cdir / sheet
        if not p.exists():
            notes.append(f"sheet for {key} not found at {sheet}")
            continue
        read.append(p)
        tmpl = TEMPLATES / ("npcs/_NPC_TEMPLATE.md" if sheet.startswith("npcs/") else "characters/_CHARACTER_TEMPLATE.md")
        text = p.read_text(encoding="utf-8")
        # Gear is canonical in state.json (STATE above); level-up history matters at level-up only.
        skipped = []
        for title, a, b, _ in sections(text):
            if re.match(r"^## (Gear|Level-up history)\b", title):
                skipped.append((title[3:].strip(), a, b))
        lines = text.splitlines()
        drop = {i for _, a, b in skipped for i in range(a - 1, b)}
        body = compact("\n".join(l for i, l in enumerate(lines) if i not in drop), tmpl, keep_title=True)
        if skipped:
            body += "\n\nOn demand: " + "; ".join(f"{t} — `{sheet}` lines {a}–{b}" for t, a, b in skipped) + \
                (" (items and charges are in STATE)" if any(t.startswith("Gear") for t, _, _ in skipped) else "") + "."
        section(f"SHEET — `{sheet}`", body)

    import validate as va  # noqa: E402
    verdict = capture(lambda: va.main(["--campaign", slug])).splitlines()
    section("VALIDATOR", verdict[-1] if verdict else "(no output)")

    on_demand = ["CAMPAIGN.md (premise, themes)", "WORLD.md", "TIMELINE.md", "CHECKPOINT.md (same as STATE)",
                 "encounters/", "bestiary/ (anything on screen)", "maps/", "logs/loot.md"]
    footer = ["## NOT IN THIS BRIEF", "",
              "Read on demand, whole or by section (`python3 tools/doc.py <file> --toc`): " + ", ".join(on_demand) + ".",
              "`gm-private/` is never in the brief and never printed into chat."]
    if notes:
        footer += ["", "Notes: " + "; ".join(notes) + "."]
    parts.append("\n".join(footer))

    title = f"# Boot brief — {slug}\n\nGenerated by `tools/brief.py` from the campaign files; regenerate rather than edit."
    return title + "\n\n" + "\n\n".join(parts) + "\n", notes, read


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Print a compact boot brief for a campaign.")
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--stats", action="store_true", help="print sizes only: the brief vs. the full files")
    ap.add_argument("--json", action="store_true", help="with --stats, machine-readable")
    args = ap.parse_args(argv)
    text, notes, read = build(args.campaign)
    if args.stats:
        full = sum(est_tokens(p.read_text(encoding="utf-8")) for p in read)
        stats = {"campaign": args.campaign, "brief_tokens": est_tokens(text), "full_files_tokens": full,
                 "files": [str(p.relative_to(campaign_dir(args.campaign))) for p in read], "notes": notes}
        if args.json:
            print(json.dumps(stats, indent=2))
        else:
            pct = 100 - round(100 * stats["brief_tokens"] / full) if full else 0
            print(f"{args.campaign}: brief ≈{stats['brief_tokens']} tokens vs ≈{full} for the {len(read)} files it replaces ({pct}% smaller)")
            for n in notes:
                print(f"  note: {n}")
        return 0
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
