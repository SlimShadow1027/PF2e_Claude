#!/usr/bin/env python3
"""Name (and optionally create) the git branch for a campaign's session.

Convention:   <code>-s<NN>-<DDMMMYY>-v<N>        e.g.  qbe-s04-04DEC26-v1
              repo-<topic>-<DDMMMYY>-v<N>       for work that is not one campaign's play

- <code>     the campaign's short code: the `Branch code:` field in CAMPAIGN.md if present,
             otherwise the initials of its title, articles skipped
             (The Quiet Between Empires -> qbe, Stranger in a Strange Land -> sisl).
- s<NN>      the session the work belongs to: the one in progress, or else the next one.
- DDMMMYY    today's date (UTC), e.g. 04DEC26.
- v<N>       1 for the first branch with that prefix; one more than the highest that exists
             locally or on origin, so a second branch the same day never collides.

    python3 tools/branch.py --campaign the-quiet-between-empires            # print the name
    python3 tools/branch.py --campaign the-quiet-between-empires --create   # create it from main and switch
    python3 tools/branch.py --topic token-brief                              # repo-token-brief-04DEC26-v1

Standard library only.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path
from typing import Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

from roll import campaign_dir, repo_root  # noqa: E402
import pf2e  # noqa: E402
import state as st  # noqa: E402

ARTICLES = {"the", "a", "an"}


def campaign_code(slug: str, title: str) -> str:
    camp = campaign_dir(slug) / "CAMPAIGN.md"
    if camp.exists():
        given = pf2e.read_field(camp.read_text(encoding="utf-8"), "Branch code")
        if given and given.strip().strip("`"):
            return re.sub(r"[^a-z0-9]+", "", given.strip().strip("`").lower())
    words = [w for w in re.findall(r"[A-Za-z0-9]+", title or slug.replace("-", " ")) if w.lower() not in ARTICLES]
    # Initials of every word but the articles ("Stranger in a Strange Land" -> sisl).
    code = "".join(w[0] for w in words).lower()
    return code or re.sub(r"[^a-z0-9]+", "", slug.lower())[:6]


def date_code(today: dt.date | None = None) -> str:
    d = today or dt.datetime.now(dt.timezone.utc).date()
    return d.strftime("%d%b%y").upper()


def existing_branches() -> list[str]:
    out = subprocess.run(["git", "branch", "-a", "--format=%(refname:short)"], cwd=repo_root(),
                         capture_output=True, text=True, check=False).stdout
    return [b.removeprefix("origin/") for b in out.split()]


def next_version(prefix: str, branches: Sequence[str]) -> int:
    pat = re.compile(re.escape(prefix) + r"-v(\d+)$")
    nums = [int(m.group(1)) for b in branches if (m := pat.match(b))]
    return max(nums, default=0) + 1


def name_for_campaign(slug: str, today: dt.date | None = None) -> str:
    data = st.load(slug)
    n = int(data.get("session_number") or 0)
    session = n if data.get("session_in_progress") else n + 1
    prefix = f"{campaign_code(slug, data.get('title', ''))}-s{session:02d}-{date_code(today)}"
    return f"{prefix}-v{next_version(prefix, existing_branches())}"


def name_for_topic(topic: str, today: dt.date | None = None) -> str:
    t = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")
    prefix = f"repo-{t}-{date_code(today)}"
    return f"{prefix}-v{next_version(prefix, existing_branches())}"


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Name or create a branch by the repo's convention.")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--campaign")
    g.add_argument("--topic", help="for work that is not one campaign's play")
    ap.add_argument("--create", action="store_true", help="create the branch from main and switch to it")
    args = ap.parse_args(argv)
    name = name_for_campaign(args.campaign) if args.campaign else name_for_topic(args.topic)
    if args.create:
        r = subprocess.run(["git", "switch", "-c", name, "main"], cwd=repo_root(), capture_output=True, text=True)
        if r.returncode != 0:
            print(f"branch.py: could not create {name}: {r.stderr.strip()}", file=sys.stderr)
            return 1
    print(name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
