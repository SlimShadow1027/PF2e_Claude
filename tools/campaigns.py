#!/usr/bin/env python3
"""campaigns.py — the campaign collection: status folders, per-campaign READMEs, the index.

Every campaign lives in exactly one status folder:

    campaigns/active/<slug>/      being run or prepared
    campaigns/inactive/<slug>/    paused, may resume
    campaigns/archived/<slug>/    finished or abandoned, kept for reference

Each campaign folder has a README.md with the fields below, and `campaigns/INDEX.md` lists every
campaign by status. INDEX.md is generated from the READMEs, so it never drifts from them.

    python3 tools/campaigns.py list                                  # slug, status, title
    python3 tools/campaigns.py index                                 # rewrite campaigns/INDEX.md
    python3 tools/campaigns.py index --check                         # exit 1 if INDEX.md is stale
    python3 tools/campaigns.py move third-beginnings active          # git mv + README + INDEX
    python3 tools/campaigns.py move third-beginnings active --commit

Standard library only.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

from roll import (STATUSES, atomic_write, campaign_dir, campaign_locations,  # noqa: E402
                  campaigns_root, list_campaigns, repo_root)
import pf2e  # noqa: E402

README_FIELDS = ("Status", "Level range", "Party", "Setting / region", "Last session")
STATUS_HEADINGS = {
    "active": "Active — being run or prepared",
    "inactive": "Inactive — paused, may resume",
    "archived": "Archived — finished or abandoned, kept for reference",
}


def index_path() -> Path:
    return campaigns_root() / "INDEX.md"


def readme_info(slug: str) -> dict[str, str]:
    """Title and README fields for one campaign. Missing values read as `unknown`."""
    cdir = campaign_dir(slug)
    p = cdir / "README.md"
    text = p.read_text(encoding="utf-8") if p.exists() else ""
    title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), slug)
    info = {"title": title, "slug": slug, "folder": cdir.parent.name}
    for f in README_FIELDS:
        info[f] = pf2e.read_field(text, f) or "unknown"
    return info


def cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def render_index() -> str:
    out = [
        "# Campaign index",
        "",
        "Every campaign in this repository, by status. **Generated** by",
        "`python3 tools/campaigns.py index` from each campaign's `README.md` — edit the README,",
        "then regenerate; do not hand-edit this file. To change a campaign's status, run",
        "`python3 tools/campaigns.py move <slug> <active|inactive|archived>`.",
        "",
    ]
    for status in STATUSES:
        slugs = list_campaigns(status)
        out += [f"## {STATUS_HEADINGS[status]}", ""]
        if not slugs:
            out += ["_None._", ""]
            continue
        out += ["| Campaign | Level range | Party | Setting / region | Last session |",
                "|---|---|---|---|---|"]
        for slug in slugs:
            i = readme_info(slug)
            out.append(f"| [{cell(i['title'])}]({status}/{slug}/README.md) | {cell(i['Level range'])} | "
                       f"{cell(i['Party'])} | {cell(i['Setting / region'])} | {cell(i['Last session'])} |")
        out.append("")
    out += [
        "## Not campaigns",
        "",
        "- [`_parked/`](_parked/README.md) — pitches kept for later. Nothing there is a campaign or",
        "  canon; the leading `_` keeps the tools from treating it as one.",
        "",
    ]
    return "\n".join(out)


def index_problems() -> list[str]:
    """Why INDEX.md disagrees with the folders and READMEs, if it does."""
    p = index_path()
    if not p.exists():
        return ["campaigns/INDEX.md is missing"]
    if p.read_text(encoding="utf-8") != render_index():
        return ["campaigns/INDEX.md is out of date with the campaign folders or their READMEs"]
    return []


def readme_problems(slug: str) -> list[str]:
    """Missing README fields, and a Status field that disagrees with the folder."""
    cdir = campaign_dir(slug)
    p = cdir / "README.md"
    if not p.exists():
        return ["README.md is missing (title, status, level range, party, setting, premise, last session)"]
    text = p.read_text(encoding="utf-8")
    probs = [f"README.md has no **{f}:** field" for f in README_FIELDS if pf2e.read_field(text, f) is None]
    if "## Premise" not in text:
        probs.append("README.md has no `## Premise` section")
    status = pf2e.read_field(text, "Status")
    if status is not None and status.strip().lower() != cdir.parent.name:
        probs.append(f"README.md says Status {status!r} but the folder is in campaigns/{cdir.parent.name}/")
    return probs


def git_tracked(path: Path) -> bool:
    if shutil.which("git") is None:
        return False
    proc = subprocess.run(["git", "ls-files", "--error-unmatch", str(path)], cwd=str(repo_root()),
                          capture_output=True, text=True)
    return proc.returncode == 0


def cmd_list(_: argparse.Namespace) -> int:
    for status in STATUSES:
        for slug in list_campaigns(status):
            print(f"{status:<9} {slug:<36} {readme_info(slug)['title']}")
    return 0


def cmd_index(args: argparse.Namespace) -> int:
    if args.check:
        probs = index_problems()
        for p in probs:
            print(p)
        if not probs:
            print("campaigns/INDEX.md is current")
        return 1 if probs else 0
    atomic_write(index_path(), render_index())
    print(f"wrote {index_path().relative_to(repo_root())}")
    return 0


def cmd_move(args: argparse.Namespace) -> int:
    slug, target = args.slug, args.status
    found = campaign_locations(slug)
    if not found:
        raise SystemExit(f"campaigns.py: no campaign {slug!r} in any status folder")
    if len(found) > 1:
        raise SystemExit(f"campaigns.py: {slug!r} exists in more than one status folder: "
                         + ", ".join(str(p.relative_to(repo_root())) for p in found))
    src = found[0]
    dst = campaigns_root() / target / slug
    if src == dst:
        print(f"{slug} is already {target}")
        return 0
    dst.parent.mkdir(parents=True, exist_ok=True)
    if git_tracked(src):
        proc = subprocess.run(["git", "mv", str(src), str(dst)], cwd=str(repo_root()),
                              capture_output=True, text=True)
        if proc.returncode != 0:
            raise SystemExit(f"campaigns.py: git mv failed: {(proc.stderr or proc.stdout).strip()}")
    else:
        shutil.move(str(src), str(dst))
    readme = dst / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        atomic_write(readme, pf2e.set_field(text, "Status", target.capitalize()))
    atomic_write(index_path(), render_index())
    print(f"moved {src.relative_to(repo_root())} -> {dst.relative_to(repo_root())}")
    print("README.md Status and campaigns/INDEX.md updated")
    if args.commit:
        root = str(repo_root())
        paths = [str(p.relative_to(repo_root())) for p in (src, dst, index_path())]
        # `git mv` already staged the old path's removal; add the README edit and the index.
        subprocess.run(["git", "add", "-A", "--", *paths[1:]], cwd=root, check=False)
        proc = subprocess.run(["git", "commit", "-q", "-m", f"campaign {slug}: now {target}", "--", *paths],
                              cwd=root, capture_output=True, text=True)
        print("committed" if proc.returncode == 0
              else f"⚠ commit failed: {(proc.stderr or proc.stdout).strip()}")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="campaigns.py", description="The campaign collection.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="every campaign with its status").set_defaults(fn=cmd_list)
    p = sub.add_parser("index", help="regenerate campaigns/INDEX.md from the READMEs")
    p.add_argument("--check", action="store_true", help="report staleness instead of writing")
    p.set_defaults(fn=cmd_index)
    p = sub.add_parser("move", help="change a campaign's status by moving its folder")
    p.add_argument("slug")
    p.add_argument("status", choices=STATUSES)
    p.add_argument("--commit", action="store_true")
    p.set_defaults(fn=cmd_move)
    args = ap.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
