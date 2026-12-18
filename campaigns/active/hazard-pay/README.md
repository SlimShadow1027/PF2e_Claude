# Hazard Pay

- **Status:** Active
- **Level range:** 1–10
- **Party:** the hero (player; likely a ranged Ranger, not built yet), Dolf Emberhand (player's second character; dwarf Fighter, cook and shield), with GM-run sidekicks Tansy Underbough (halfling forager) and Ithiliel Crowe (aiuvarin dark-magic caster)
- **Setting / region:** an original world: a kingdom that lives off adventurers, beside a roguelite megadungeon
- **Last session:** none yet

## Premise

A newly licensed independent delver tries to make a living in a dungeon where depth is time, while the guilds that run the town squeeze independents out (*The Squeeze*). Death resets the run, not the levels; the deeper floors grow steadily darker.

## Where things live

`CAMPAIGN.md` is the full campaign definition. `state.json` is canonical for every volatile
number; `CHECKPOINT.md` is rendered from it. Boot with
`python3 tools/brief.py --campaign hazard-pay`.

> Keep the fields above current: **Party** after character creation, **Last session** at every
> `end session`, then run `python3 tools/campaigns.py index`. Change status only with
> `python3 tools/campaigns.py move <slug> <active|inactive|archived>`.
