# Rules deltas — Hazard Pay

Every variant rule, house rule and difficulty lever in force, with its effect. Nothing here
is assumed; each line was chosen explicitly. Changing a line changes play from that point
forward and is never applied retroactively.

- **Difficulty preset in force:** Standard
- **Last changed:** 2026-12-18

## Official PF2e variant rules

Each of these is a published GM Core variant. `off` unless the player said yes.

| Lever | Setting | Effect | Difficulty |
|---|---|---|---|
| Free Archetype | **on** — [GM Core p. 84](https://2e.aonprd.com/Rules.aspx?ID=2751) | A free archetype feat at every even level | easier / more versatile |
| Ancestry Paragon | **on** — [Gamemastery Guide p. 194](https://2e.aonprd.com/Rules.aspx?ID=1337) (legacy; not reprinted in GM Core). Two ancestry feats at 1st level, then one at every odd level. Used with Remaster ancestry feats | A free ancestry feat at every odd level | easier |
| Dual Class | off | Build as two classes at once | much easier — strong for one-PC play |
| Automatic Bonus Progression | **on** — [GM Core](https://2e.aonprd.com/Rules.aspx?ID=2741) | Item bonuses come from level instead of gear | smooths gear dependence |
| Proficiency Without Level | off | Removes level from proficiency; flattens the math | wider level range stays relevant |
| Gradual Attribute Boosts | off | Boosts spread across levels instead of in lumps | neutral |
| Stamina | off | A stamina pool with easy between-encounter recovery | much easier attrition |
| Mythic / Mythic Callings | off | Mythic destinies and mythic points | large power spike |
| Elite / Weak adjustments | off | ±2 to most numbers, ±HP by level | direct difficulty dial |

## Solo and small-table levers

See `system/03-difficulty-and-solo-levers.md` for what each one is for.

### Party shape

| Lever | Setting |
|---|---|
| Party shape | troupe-style: the player runs the hero and Dolf (Fighter) in combat, the GM voices Dolf in scenes; 2 GM-run sidekicks (Ithiliel, Tobin); party size 4 for budgets |
| GM-run ally built as a full PC | off |
| Rotating guest ally per arc | off |

### Math

| Lever | Setting |
|---|---|
| Encounter XP budget scaled for party size | on (`tools/pf2e.py encounter --party-size N`) |
| Weak adjustment as the default for mooks | on for groups of three or more |
| Prefer fewer, higher-level enemies over swarms | on |
| Cap on enemies acting per round | none |
| Bonus reaction or once-per-encounter extra action for a solo PC | off |

### Safety nets

| Lever | Setting |
|---|---|
| Starting Hero Points | 2 |
| Hero Point refresh | per session (PF2e as written) |
| Hero Point spend converts a critical failure to a failure | off |
| No character death without the player's consent | on, in the form of the run-reset house rule below |
| Auto-stabilise at dying 3, first time per session | off |
| Free Treat Wounds between encounters | off — but Treat Wounds is always offered |
| Retreat is always available | on — fleeing costs the haul (house rules) |

### Information

| Lever | Setting |
|---|---|
| Recall Knowledge generosity | as written, one action, generous on a success |
| Enemy HP shown as | vague descriptors, plus **bloodied** at half HP or less |
| GM lists the player's legal actions on their turn | replaced by short damage / goal / defense options (PLAYER_PREFS.md) |
| GM flags a plan likely to get the character killed | on |
| Big attacks telegraphed a round ahead | on |

## House rules (not official)

Anything here is this table's invention and is marked as such.

| Rule | What it does | Why | Difficulty effect |
|---|---|---|---|
| **Run reset on death** | A dead character is recovered and revived at the nearest willing checkpoint camp (or the surface), with basic starting gear. Levels, XP and unlocked checkpoints are kept | Roguelite loop | softer than as written; the cost is the run |
| **The haul stays where you fall** | Loot carried at death drops on that floor; recovered if reached next run, gone if the character dies again first | Reason to dive back | neutral |
| **Fleeing loses the haul** | Leaving a delve early by retreat or rescue forfeits unbanked loot | Roguelite stakes | harder |
| **Rescue goodwill** | Each checkpoint camp has a visible goodwill clock; each rescue fills it; when full that camp stops rescuing and runs restart from the camp above. Debts paid, supplies or camp jobs drain it | Makes repeated death cost something | harder over time |
| **Checkpoint shortcuts** | A checkpoint camp, once reached, can be the start of a later run | Roguelite progression | easier |
| **Persistent map, filing errors** | Drawn floors keep their layout; undrawn space reshuffles each delve from real table rolls. End-of-floor mapping check: success locks as seen; failure adds a rolled error (half helpful, half annoying); critical failure makes the error a real problem. Skill and DC set at world build | Map as permanent progress | neutral |
| **Per-delve boosts** | Temporary boosts above base (mostly from cooked monster meals) and some magic items last until the party surfaces. Meal effects use existing bonus types (status, resistance, temp HP, senses) so they never stack outside the rules. Exact table set at world build | Common but temporary power | easier within a run |
| **Skill Paragon** | Variant supplied by the player from their character builder (screenshot, 2026-12-18); not found on Archives of Nethys, so its publisher is unverified. After choosing class, pick one skill: become trained in it (if already trained, train another skill instead). At 3rd, 7th and 15th level gain an extra skill increase usable only on that skill. Automatically gain every common general skill feat whose prerequisite is proficiency in that skill as soon as you qualify; if you already have one (from background or heritage), gain Assurance in the skill instead, or a related Lore if you have Assurance. A character with two or more fewer bonus Skill Paragon feats than anyone else in the party picks Additional Lore (related category), or Assurance, Automatic Knowledge or Experienced Professional in the chosen skill or a related Lore. Player characters only (hero and Fighter), not sidekicks | Player's request; replaces the GM's first homebrew draft | easier / more versatile |
| **Depth = time; camps age with depth** | Each checkpoint camp is an outpost from an earlier era; shop item level tracks depth | Better gear deeper | neutral |

### True minion mode

`off`. **Homebrew.** Creatures three or more levels below the party drop to any solid hit
instead of tracking hit points. Effect: fights against crowds resolve far faster and far
more in the party's favour; area damage and focus fire stop mattering. Batched squads
(`system/06-encounter-runner.md`) are the default instead, because batching is a speed
change and not a math change.

## Change log

| Date (real) | In-world date | What changed | Why |
|---|---|---|---|
| 2026-12-18 | not yet set | Campaign created with the Standard preset; intake levers and house rules set | intake |
| 2026-12-18 | not yet set | Free Archetype, Ancestry Paragon (legacy) and Skill Paragon turned on | player's request after intake |
| 2026-12-18 | not yet set | Skill Paragon replaced with the player's supplied text; world-build mechanics written (floor level, mapping, cooking, goodwill, rescue, delve-bound items, sidekicks) | world build |

---

## Dungeon mechanics (detail)

All of this is **homebrew** built on published PF2e pieces, which are cited where used.

### Floor level
Floor *n* has a floor level of ⌈n / 3⌉: floors 1–3 are level 1, 4–6 level 2, … 28–30 level 10.
Encounters on a floor are built for that level with `pf2e.py encounter`; the floor DC is the
level-based DC for the floor level (`pf2e.py tables level-dcs`, GM Core). Checkpoint camps sit on
floors 5, 10, 15, 20, 25 and 30 (may thin out deeper).

### Mapping and filing errors
- At the end of each floor, one character spends 10 minutes on the map: **Survival, Crafting,
  or a relevant Lore** (Cartography, Underground, the dungeon's own Lore) against the floor DC.
- **Critical success:** the floor locks as seen, and the mapper notes one extra feature that will
  be true next run (a shortcut, a cache spot or a safe room, rolled or chosen to fit).
- **Success:** the floor locks as seen.
- **Failure:** locks, plus one roll on *Filing Errors* (`tables.md`).
- **Critical failure:** locks, plus one roll on *Serious Filing Errors*.
- An unmapped floor reshuffles next run from the room tables in `tables.md`.

### Monster cooking
- **Harvest:** after a fight, 10 minutes, Survival or Crafting against the level-based DC of the
  creature's level. Critical failure spoils it.
- **Cook:** during a rest, Crafting or a cooking Lore against the same DC. One cook feeds the crew.
  - **Critical success:** two boons from *Monster Meals*. **Success:** one. **Failure:** a meal, no
    boon. **Critical failure:** sickened 1 until the next daily preparations.
- The boon is chosen to fit the creature (or rolled on *Monster Meals* when nothing fits). It lasts
  until the character **surfaces or dies**; a new meal replaces the old boon.
- Status bonuses from meals are +1 for creatures of level 1–6 and +2 for level 7 and up. They do not
  stack with other status bonuses (Player Core bonus-type rules).

### Delve-bound items
Some items found below are **delve-bound**: out of their time, they fade when carried to the surface.
A delve-bound item is marked as such when found. Coin, gems and items that are not delve-bound
come out normally.

### Rescue and goodwill
- A party that is wiped out, or a dead character left behind at the end of a run, is recovered by
  the nearest checkpoint camp **above the point of death** that still rescues the party (else the
  surface). They are revived there with their **basic kit** (recorded at character creation):
  levels, XP, unlocked checkpoints and Hero Points stay; the run's haul stays where it fell.
- Each rescue advances that camp's **Goodwill** clock by 1 (4 segments). When full, the camp no longer
  rescues the party until it is drained.
- **Draining goodwill (1 segment each):** pay the rescue fee (party level × 5 gp, homebrew), deliver a
  supply order, or do a camp job.
- Rescue is the dungeon's job, not a free respawn: it takes the rest of the day and the camp knows
  exactly who it hauled out.

### Guild rates (surface economy)
Guild-aligned merchants in Bellrot charge **independents a 25% markup** (homebrew). Independent
merchants sell at list price but stock fewer of the top-level items (`pf2e.py settlement`).

### Sidekicks
GM-run sidekicks use published **NPC Core** stat blocks, cited by name and level, reskinned where a
block names a Golarion deity, place or ancestry (numbers unchanged). A sidekick sits at **party level**
and counts as a full party member for encounter budgets (the crew is a party of 4:
`pf2e.py encounter --party-size 4`). To shift a block by one level use the Elite or Weak adjustment
(Monster Core p. 7); beyond that, move to a higher NPC Core block for the same role, or rebuild from the
GM Core creature-building benchmarks with the tables cited.

**Exception (player-approved 2026-12-19):** Tobin Ashgrove is a Weak Martial Student at level 2, one
above the crew at party level 1. He returns to the rule when the party reaches level 2.
| 2026-12-19 | not yet set | Tansy (Forager) swapped out for Tobin (Weak Martial Student, level 2) | the hero covers foraging |
