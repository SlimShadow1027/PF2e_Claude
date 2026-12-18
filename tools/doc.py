#!/usr/bin/env python3
"""Read one section of a markdown file instead of the whole file.

The big reference docs cost thousands of tokens to read whole, and a rules question usually
needs one heading of them. This prints a table of contents with sizes, or just the sections
whose heading matches.

    python3 tools/doc.py system/12-rules-quick-reference.md --toc
    python3 tools/doc.py system/12-rules-quick-reference.md "Frightened"
    python3 tools/doc.py system/12-rules-quick-reference.md "dying" "flat checks"
    python3 tools/doc.py campaigns/active/X/RULES_DELTAS.md "Versatile Action"

A match is a case-insensitive substring of the heading text, at any heading level. Every
matching section is printed, each with its line range, so the source stays checkable. With no
match it prints the table of contents instead of guessing.

Standard library only.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

from brief import est_tokens, sections  # noqa: E402


def toc(path: Path, text: str) -> str:
    lines = [f"{path}  (≈{est_tokens(text)} tokens, {len(text.splitlines())} lines)"]
    for title, a, b, body in sections(text):
        level = len(title) - len(title.lstrip("#"))
        if level == 1:
            continue
        lines.append(f"{'  ' * (level - 2)}{title.lstrip('#').strip()}  — lines {a}–{b}, ≈{est_tokens(body)} tok")
    return "\n".join(lines)


SOURCE_RE = re.compile(r"^\s*(?:\*\*Source:?\*\*|Source:)")


def source_lines(text: str) -> list[str]:
    """Each `Source:` paragraph in the text (a source line runs until the next blank line)."""
    out, cur = [], None
    for line in text.splitlines():
        if SOURCE_RE.match(line):
            cur = [line]
            out.append(cur)
        elif cur is not None and line.strip():
            cur.append(line)
        else:
            cur = None
    return ["\n".join(c) for c in out]


def inherited_source(secs, a: int, b: int) -> str | None:
    """Provenance for a subsection with no Source line: the nearest enclosing section's own intro.

    Only the parent's intro counts (the text before its first subheading). A Source line further
    down belongs to a sibling subsection, not to this one.
    """
    parents = sorted((sb - sa, title, body) for title, sa, sb, body in secs if sa < a and b <= sb)
    for _, title, body in parents:
        lines = body.splitlines()[1:]
        intro = []
        for line in lines:
            if line.lstrip().startswith("#"):
                break
            intro.append(line)
        intro_text = "\n".join(intro).strip()
        if not intro_text:
            continue
        found = source_lines(intro_text)
        if found:
            return "\n\n".join(found)
        if len(intro) <= 12:
            return f"{title.strip()} — {intro_text}"
    return None


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Print matching sections of a markdown file, or its table of contents.")
    ap.add_argument("file")
    ap.add_argument("heading", nargs="*", help="case-insensitive substring of a heading; several allowed")
    ap.add_argument("--toc", action="store_true", help="list headings with line ranges and sizes")
    args = ap.parse_args(argv)
    path = Path(args.file)
    if not path.exists():
        print(f"doc.py: no such file: {path}", file=sys.stderr)
        return 2
    text = path.read_text(encoding="utf-8")
    if args.toc or not args.heading:
        print(toc(path, text))
        return 0
    secs = sections(text)
    hits, seen = [], set()
    for want in args.heading:
        w = want.strip().lower()
        for title, a, b, body in secs:
            if w in title.lstrip("#").strip().lower() and (a, b) not in seen:
                # Skip a section already printed inside a larger matching one.
                if any(sa <= a and b <= sb for sa, sb in seen):
                    continue
                seen.add((a, b))
                chunk = f"<!-- {path} lines {a}–{b} -->\n{body.rstrip()}"
                if not source_lines(body):
                    src = inherited_source(secs, a, b)
                    if src:
                        chunk += f"\n\n(Provenance, from the enclosing section:)\n{src}"
                hits.append(chunk)
    if not hits:
        print(f"doc.py: no heading matches {', '.join(repr(h) for h in args.heading)}; table of contents follows.\n", file=sys.stderr)
        print(toc(path, text))
        return 1
    print("\n\n".join(hits))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
