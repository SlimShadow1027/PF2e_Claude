# {{CAMPAIGN_TITLE}}

- **Status:** Active
- **Level range:** {{LEVEL_RANGE}}
- **Party:** not yet decided
- **Setting / region:** {{SETTING}}
- **Last session:** none yet

## Premise

{{PREMISE}}

## Where things live

`CAMPAIGN.md` is the full campaign definition. `state.json` is canonical for every volatile
number; `CHECKPOINT.md` is rendered from it. Boot with
`python3 tools/brief.py --campaign {{CAMPAIGN_SLUG}}`.

> Keep the fields above current: **Party** after character creation, **Last session** at every
> `end session`, then run `python3 tools/campaigns.py index`. Change status only with
> `python3 tools/campaigns.py move <slug> <active|inactive|archived>`.
