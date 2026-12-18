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
| Party shape | troupe-style: the player runs the hero and a Fighter in combat (GM voices the Fighter in scenes), plus 1–2 GM-run sidekicks |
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
| **Skill Paragon** | **Homebrew**, modelled on Ancestry Paragon: one extra skill feat at 1st level and at every odd level. Player characters only (hero and Fighter), not sidekicks | Player asked for it; no official rule exists | easier / more versatile |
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
| 2026-12-18 | not yet set | Free Archetype, Ancestry Paragon (legacy) and homebrew Skill Paragon turned on | player's request after intake |
