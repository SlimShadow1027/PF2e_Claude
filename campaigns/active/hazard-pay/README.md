# Hazard Pay

- **Status:** Active
- **Level range:** 1–10
- **Party:** unknown — not built yet (hero and a second player-run character, with 1–2 GM-run companions)
- **Setting / region:** an original world: a kingdom that lives off adventurers, beside a roguelite megadungeon
- **Last session:** none yet

## Premise

unknown — intake in progress. Repeated delves into a dungeon where depth is time; death resets the run, not the levels.

## Where things live

`CAMPAIGN.md` is the full campaign definition. `state.json` is canonical for every volatile
number; `CHECKPOINT.md` is rendered from it. Boot with
`python3 tools/brief.py --campaign hazard-pay`.

> Keep the fields above current: **Party** after character creation, **Last session** at every
> `end session`, then run `python3 tools/campaigns.py index`. Change status only with
> `python3 tools/campaigns.py move <slug> <active|inactive|archived>`.
