# artifacts/

Standalone browser versions of the mechanics tools in `tools/`. Each tool is one HTML file with
its CSS, JS and rules data inline. There is no build step and no network access. To use one,
open it in any modern browser, including on a phone, or publish it as a single-file page.

| File | Ports | What it does |
|---|---|---|
| `dice.html` | `tools/roll.py` | Checks, saves, damage (crits double everything), flat checks, recovery checks, fortune and misfortune, initiative with tie-breaks, rolls on the `system/16-random-tables.md` tables, and JSON batches. Each roll gets a log record in the same format as `rolls.jsonl`. |

## What these are, and what they are not

They are **table aids** for the human at the table. The GM contract in `CLAUDE.md` still holds.
The GM's rolls come from `tools/roll.py --campaign <slug>` and land in
`campaigns/<slug>/logs/rolls.jsonl`. A roll made in a browser is not in that log until someone
exports it and brings it in.

Nothing campaign-specific is embedded here (rule 6). Campaign data stays in `campaigns/<slug>/`.
The artifacts carry only the generic rules data from `tools/` and `system/`. A campaign name,
session or checkpoint is something you type into Settings.

The artifacts implement published rules only. A campaign's house rules in `RULES_DELTAS.md`,
such as auto-stabilising at dying 3, are **not** applied.

## Saving, export and import

- **Autosave.** State lives in the browser's `localStorage` under `pf2e-artifacts.<tool>.v1`.
  If storage is unavailable, such as in private mode or with full storage, the page says so.
  Export before closing it.
- **Export state (JSON).** Saves the whole state (settings, roll log, form contents) as a file
  that *Import* restores.
- **Export log (.jsonl).** Saves the roll log, one record per line, in the `rolls.jsonl` format.
  `python3 tools/analyze.py --log <file> --no-write` audits it directly. Records show
  `"rng": "crypto.getRandomValues"` and `"tool_version": "artifact-dice/<roll.py version>"`,
  so they are never mistaken for `roll.py` rolls.
- **Import JSON / JSONL.** Takes either an exported state file or a `.jsonl` log. It asks before
  replacing anything, and a file it cannot read changes nothing.
- **Archive & clear log.** Downloads the log as `.jsonl` first, then clears it. Records are never
  edited or removed one at a time, the same append-only rule as `rolls.jsonl`.

## Regenerating the embedded data

The data blocks in each file are generated from the repo's own sources. Each block's marker
comment names its source file(s) and their hash:

```
<!-- DATA:random-tables BEGIN source=system/16-random-tables.md,tools/roll.py sha256=… -->
```

After changing a source, run:

```
python3 artifacts/scripts/embed_data.py          # rewrite the blocks
python3 artifacts/scripts/embed_data.py --check  # exit 1 if any block is stale
```

`embed_data.py` imports the Python tools directly. For example, the tables are parsed by
`roll.parse_tables`, so the browser sees exactly what `roll.py table` sees.

## Tests

```
node --test artifacts/tests/*.test.mjs
```

Node 22 or later, standard library only. Python 3 is also needed for the parity tests.

- **Parity (`dice.test.mjs`).** Every case is scripted with fixed dice and run twice: once
  through `tools/roll.py` itself (`roll_reference.py` drives `roll.main()` with its CLI
  arguments) and once through the engine in `dice.html`. Every log record, field order,
  public line, initiative order and error message must match. There are 55 hand-written cases
  covering each subcommand and rule edge, plus 400 seeded fuzz cases.
- **Randomness.** A chi-square test on 120,000 rolls each of d20, d6 and d7, at p = 0.001.
- **Freshness and offline.** The embedded data must be current, and the file must have no
  external scripts, links or network APIs.
- **Browser (`dice.ui.test.mjs`).** Drives the page in Chromium on a phone-sized viewport in dark
  mode. It checks rolling on each tab, reloading, export, `analyze.py` reading the export, import,
  refusal of a corrupt file, tap targets of at least 44 px, no console errors and no network
  requests. It skips itself if Playwright is not installed.
