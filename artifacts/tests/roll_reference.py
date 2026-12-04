#!/usr/bin/env python3
"""Reference side of the dice parity test: run tools/roll.py itself on scripted dice.

Reads a JSON array of cases on stdin. Each case is {"argv": [...], "u": [floats in [0,1)]}.
Every die roll.py asks for is answered with floor(u * faces) + 1, taking the u values in order,
so the browser engine fed the same u values must produce the same dice. The case runs through
roll.main() exactly as the command line would, with --log pointing at a scratch file, and the
written log records, stdout JSON and stderr come back as one JSON array on stdout.

Used by artifacts/tests/dice.test.mjs; not meant to be run by hand.
"""

from __future__ import annotations

import contextlib
import io
import json
import math
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import roll  # noqa: E402


def run_case(case: dict) -> dict:
    u = case["u"]
    pos = {"i": 0}
    faces_asked: list[int] = []

    def fake_die(faces: int) -> int:
        if faces < 1:
            raise roll.DiceError(f"a d{faces} has no faces")
        faces_asked.append(faces)
        v = u[pos["i"] % len(u)]
        pos["i"] += 1
        return math.floor(v * faces) + 1

    roll._roll_die = fake_die  # type: ignore[assignment]
    with tempfile.TemporaryDirectory() as td:
        log = Path(td) / "rolls.jsonl"
        out, err = io.StringIO(), io.StringIO()
        argv = list(case["argv"]) + ["--log", str(log), "--json", "--quiet"]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                rc = roll.main(argv)
            except SystemExit as exc:  # argparse rejected the argv
                rc = exc.code if isinstance(exc.code, int) else 2
        records = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []
    docs = []
    text, dec, i = out.getvalue(), json.JSONDecoder(), 0
    while i < len(text):
        if text[i].isspace():
            i += 1
            continue
        obj, i = dec.raw_decode(text, i)
        docs.append(obj)
    public = [d["line"] for d in docs[0]] if docs and isinstance(docs[0], list) else []
    table = docs[1]["order"] if len(docs) > 1 and isinstance(docs[1], dict) else None
    return {"rc": rc, "records": records, "public": public, "table": table,
            "stderr": err.getvalue().strip(), "faces": faces_asked}


def main() -> int:
    cases = json.load(sys.stdin)
    json.dump([run_case(c) for c in cases], sys.stdout, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
