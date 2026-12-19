# Hazard Pay

- **Slug:** hazard-pay
- **Created:** 2026-12-18
- **World:** none
- **Era:** not yet decided (original world; set at world build)
- **Start date:** 21 Pharast 4725 AR (Absalom Reckoning calendar used as a label only; opening day of the delving season, early spring)
- **Shape:** a roguelite megadungeon — repeated delves into one dungeon, reset on death, with permanent progress (levels, map, checkpoints) carried between runs
- **Expected level range:** 1–10, over roughly 30 floors (may extend later)
- **Advancement:** XP as written (1000 XP per level, awarded per encounter). Review the pace at the first checkpoint (floor 5) against the floor count: 30 floors over levels 1–10 is roughly one level per three floors
- **Genre:** dungeon crawl, with a light exploration/hexcrawl supply layer on the surface
- **Tone:** a gradient by depth. Surface and shallow floors: semi-serious, lighthearted stakes, regular comic relief, no world-changing events — adventuring as a working day ("an office job" vibe). It darkens with depth: by floor 20, morally questionable people who take advantage of vulnerable adventurers or betray them, and monsters that eat people or drive them insane. By floor 30, truly grimdark — "the quick or the dead", with a few beacons of light scattered about, some more real than others
- **Lethality:** dying works as written, but death resets the run rather than ending the character (see `RULES_DELTAS.md` house rules)
- **Setting:** fully original. A fairly successful kingdom near the dungeon that makes its fortune on adventurers; it is the remnant of the original sources of some of the shallowest floors

> `World:` names a folder under `worlds/`, or `none` for a standalone campaign. A campaign
> with `World: none` behaves exactly as it does today — nothing about the shared layer
> becomes mandatory. See `system/21-shared-worlds.md`.

## The pitch

**Chosen 2026-12-18: The Squeeze** (pitch A of three), with pitch B, *Survey Fraud*, kept on the
back burner to fold in later.

### The Squeeze
- **Hook:** freshly licensed as an independent, and every guild in town wants you to fail quietly.
- **Opening situation:** the first solo contract, a floor 2 retrieval, priced so the guild-aligned
  merchants' rates eat the profit before the crew goes down.
- **The opposition's plan:** a big delving guild is buying up the rescue contracts at the checkpoint
  camps so independents' goodwill fills faster. Deeper, its outposts trade in rescued adventurers' debts.
- **First session:** paperwork comedy at the licensing office, recruiting a crew on the cheap, then a
  scrappy run to floor 2.
- **What sets it apart:** the enemy is a company, and winning means becoming famous enough that they
  would rather hire you.
- **Flags aimed at:** 1 (fame, fortune, hedonism), 3 (new depths).

### Back burner: Survey Fraud (pitch B)
The kingdom pays bounties for verified new floors, and someone's maps are lying. The official survey is
wrong past floor 7; a celebrity delver built a career on fraudulent surveys, and their filing errors
became real, rerouting the dungeon. Aims at flags 2 and 3. Not canon until introduced in play.

### Not chosen: Last Call at Camp Five (pitch C)
A won stake in a failing tavern at the first checkpoint camp; cooking as the main climb; a
guild-backed caterer after the concession.

## Premise and stakes

- **What is wrong with the world:** not yet decided
- **Who is causing it:** not yet decided
- **What happens if nobody stops it:** not yet decided

## Protagonist framing

Why is this character the one who acts?

**Self-employment against the guilds.** The hero is trying to delve independently rather than
join a guild. That is hard to sustain: specific merchants aligned with the guilds (or friendly
to them) charge independents steep rates. Framing: obligation-lite money pressure, plus
stubbornness.

## Party structure

- **Characters the player controls:** 2 — the hero (fully the player's), and a second character
  the player runs in combat while the GM largely voices them in scenes
- **Characters the GM runs:** 1–2 companions built as **sidekicks**, plus occasional NPC allies
- **The second character:** a simple but effective **Fighter**
- **Ally status:** none yet

See `system/03-difficulty-and-solo-levers.md` for what each party shape does to the math.

## Setting assumptions kept

| Assumption | Decision |
|---|---|
| Gods and religion | Gods are distant and mostly bureaucratic; they matter chiefly as the source of powers granted to mortals (divine, arcane or otherwise) |
| Planes and afterlife | not yet decided |
| Ancestries present | Player Core ancestries on the surface (dwarf, elf, gnome, goblin, halfling, human, leshy, orc, plus its versatile heritages); more exotic ancestries appear deeper down. Player asked for "PHB core"; converted to the Remaster Player Core list |
| Magic prevalence | Simple magic is common on the surface; truly powerful magic and its users live deeper and are rare on the surface or the low floors |
| Technology level | Standard fantasy on the surface; firearms and other inventions are magitech dragged up from below |

## Themes to keep returning to

_Not yet decided._

## Intake answers not captured above

Recorded 2026-12-18. Seeded from the parked pitch *The Cartographer's Error*
(`campaigns/_parked/`), with its theme and place stripped: only its dungeon/hexcrawl idea carried over.

### The dungeon loop
- **Depth is time** (pitch model "A3, with a touch of 4"): each floor down reaches further back
  into the dungeon's past. Deeper floors are deadlier, richer and stranger; magic increases with depth.
- **Floors:** about 30 for levels 1–10. A semi-safe **checkpoint camp every 5 floors**; may grow
  less frequent further down.
- **The map is permanent progress.** Floors the party has drawn keep their layout between runs;
  undrawn space reshuffles each delve, generated from real rolls on room tables.
- **Filing errors (mapping option 2).** Mapping is a check at the end of each floor. Success locks
  the floor as seen. Failure adds one rolled error from a table that is half helpful, half
  annoying; a critical failure makes the error a real problem. Played mostly for comedy.

### Between runs (what carries over)
- Loot only if it gets out. Dying or fleeing loses the haul.
- Map knowledge always; gear sometimes.
- Shortcuts: reaching a checkpoint lets a later run start there.
- **The haul stays where you fall:** loot carried at death drops on that floor; reach it next run
  to recover it, or it is gone if you die again first.

### Death and checkpoints
- Death resets the character to the top with basic starting gear and strength, but keeps levels
  and unlocked checkpoints.
- **Rescue goodwill:** each checkpoint camp has a goodwill track. Each rescue fills it; full means
  that camp stops rescuing, and the next run starts from the camp above. Paying debts, bringing
  supplies or doing camp jobs drains it. Visible on the dashboard.
- **Camps get older with depth:** each checkpoint is an outpost from an earlier era, with older
  coin, older gods, stronger magic for sale, and keepers out of touch with the surface. Shop item
  level tracks depth.

### Power within a run
- **Automatic Bonus Progression** (GM Core variant rule, https://2e.aonprd.com/Rules.aspx?ID=2741)
  so a gear reset never breaks the level math. Found gear supplies special abilities, not raw numbers.
- **Temporary boosts are common but last one delve**, as do some kinds of magic items.
- **Monster cooking** is the main source of per-delve boosts: harvest kills, cook at camp, and a meal
  grants a boost until the party surfaces (status bonus, resistance, temp HP, senses). Deeper
  monsters make stronger meals.

### The surface
- The overworld is consistent and does not shift. The hexcrawl is a lighter supply-and-travel layer
  between delves.

### Inspiration (player's words)
- "Something like *Delicious in Dungeon* but with rogue-like game elements" — the feel (dungeon
  ecology, cooking what you kill, a working crew), not its characters, places or plot.
