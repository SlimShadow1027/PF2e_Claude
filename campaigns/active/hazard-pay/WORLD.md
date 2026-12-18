# World — Hazard Pay

The gazetteer for *this campaign*. If `CAMPAIGN.md` names a world under `worlds/`, the
long-lived setting material lives there and this file holds only what this campaign has
touched, plus anything that diverges locally.

## Where we are

- **Region:** the **Kingdom of Greywater**, a fairly successful small kingdom that makes its
  fortune on adventurers. Its people are the remnant of the folk who once lived in what are now the
  dungeon's shallowest floors, and the Crown still treats the top floors as a family cellar.
  Capital: **Greywater Crossing**, a river ford two days from the dungeon.
- **Home base:** **Bellrot**, the delving town built around the dungeon mouth: licence offices,
  guild halls, outfitters, bathhouses, taverns and the bell that rings when a rescue goes down.
- **The dungeon:** **The Long Quiet.** About thirty known floors. Depth is time: each floor down
  reaches further into the past, and the deeper you go the older, richer, stranger and deadlier it
  gets. Unmapped space reshuffles between delves; mapped floors stay put.

## Settlements

| Settlement | Type | Item level | Travel from base | One line |
|---|---|---|---|---|
| Bellrot | delving town | 4 | — | Everything for sale, at guild rates if you're independent |
| Greywater Crossing | capital, river ford | 5 | 2 days by road | Where the Crown, the big guild boards and the money live |
| Camp One (the Waystation), floor 5 | checkpoint camp | 4 | 5 floors down | An outpost from before the Crown; old coin, older manners |

Camp item levels track depth: a camp on floor *F* is settlement level ⌈F/3⌉ + 2 (homebrew). Bellrot's
guild-aligned merchants charge independents +25% (`RULES_DELTAS.md`).

Item level is what play actually needs: it caps what can be bought there. The
campaign-agnostic defaults in `tools/pf2e.py` (`ITEM_LEVEL_BY_SETTLEMENT`) are marked
UNVERIFIED — set these explicitly.

## Places

| Place | Region | What it is | Been there? |
|---|---|---|---|
| The Office of Delving Licences | Bellrot | Crown office: licences, permits, floor bounties, forms in triplicate | no |
| The Rescue Bell | Bellrot | The bell tower at the dungeon mouth; rings when a rescue crew goes down | no |
| Floor 1: the Cellars | The Long Quiet | Greywater's own buried cellars, a few generations back. Guild signs, waymarks, tourists | no |
| Floor 2: the Old Market | The Long Quiet | An older market street, stalls still standing, things still living in them | no |
| Floor 3: the Drowned Ward | The Long Quiet | A flooded quarter; drains, cisterns, things that like the wet | no |
| Floor 4: the Kilns | The Long Quiet | Workshops and kilns, warm, smoky, and older than the Crown | no |
| Floor 5: the Waystation | The Long Quiet | Camp One: the first checkpoint, kept by people from an earlier age | no |

## Travel times

Overland pace comes from `python3 tools/pf2e.py tables travel` (an 8-hour travel day, verified;
the miles-per-day column is marked unverified).

| From | To | Distance | Days at normal pace | Hazards en route |
|---|---|---|---|---|
| Bellrot | Greywater Crossing | one river road | 2 | toll bridges, guild recruiters |
| Bellrot | dungeon mouth | in town | — | queues |

## Factions

| Faction | Standing | Wants | Disposition to the party | Player knows? |
|---|---|---|---|---|
| The Crown (Office of Delving Licences) | owns the dungeon on paper | fees, bounties, order, a quiet reputation | neutral; you are a form | yes |
| The Brass Lantern Delvers' Guild | the biggest guild; owns half of Bellrot's merchants | every crew under its lantern, and the rescue trade | wants independents to fail quietly | yes |
| The Hollowmark Survey Society | a smaller, proud guild of mappers | to be the authority on the map | curious about anyone who maps well | yes |
| The Porters' Sixfold Union | the hired hands: porters, torchbearers, cooks | fair pay, hazard pay, and fewer of its members left behind | friendly to anyone who pays on time | yes |
| The Waystation keepers | run Camp One on floor 5 | supplies, news, and that delvers clean up after themselves | wary but fair; they keep the goodwill ledger | yes |

## Weather and season

- **Climate:** temperate river country
- **Current season:** early spring (the delving season opens)
- Roll weather on the table in `system/16-random-tables.md`.

## Local rules of the world

Anything true here that would surprise a visitor: magic that does not work, a law with
teeth, a custom that gets outsiders killed.

- **Nobody delves without a licence.** Independents buy one from the Crown; guild crews delve under
  the guild's.
- **Rescue is a service.** Camps haul out the dead and revive them for a fee and a line in the goodwill
  ledger; a camp that has had enough of you stops coming.
- **The gods are distant and run like an office.** They grant power through forms, rites and
  patronage, and mostly do not answer mail.
- **Simple magic is everyday; strong magic is a deep-floor thing.** Firearms and odd inventions are
  magitech hauled up from below, and expensive.
- **Some things found below are delve-bound** and fade on the surface.
