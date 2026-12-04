# Rules deltas — The Quiet Between Empires

Every variant rule, house rule and difficulty lever in force, with its effect. Nothing here
is assumed; each line was chosen explicitly. Changing a line changes play from that point
forward and is never applied retroactively.

- **Difficulty preset in force:** Standard
- **Encounter threat target:** **severe as standard, extreme at story beats** — raised from the
  `Standard` preset's moderate/severe because the variant stack makes moderate meaningless.
  `extreme` is the top tier `pf2e.py` computes; above it there is no published budget.
- **Lethality agreed at intake:** death is on the table if the player pushes a bad situation
- **Last changed:** 2026-10-13

## Official PF2e variant rules

Each of these is a published GM Core variant. `off` unless the player said yes.

| Lever | Setting | Effect | Difficulty |
|---|---|---|---|
| Free Archetype | **on** | A free archetype feat at every even level | easier / more versatile |
| Ancestry Paragon | **on** | A free ancestry feat at every odd level | easier |
| Dual Class | **on** | Build as two classes at once | much easier — strong for one-PC play |
| Automatic Bonus Progression | **on** | Item bonuses come from level instead of gear | smooths gear dependence |
| Proficiency Without Level | off | Removes level from proficiency; flattens the math | wider level range stays relevant |
| Gradual Attribute Boosts | **on** | Boosts spread across levels instead of in lumps | neutral |
| Stamina | off | A stamina pool with easy between-encounter recovery | much easier attrition |
| Mythic / Mythic Callings | **on, start held** — Calling + Rewrite Fate, 3 points/session; mythic monster templates from the same point. Was "from level 2 or 3"; the player has chosen to wait for a fitting narrative moment | Mythic destinies and mythic points | large power spike |
| Advancement | **milestone** — levels at story milestones (next: the end of session 2); XP is still tallied as a record but does not trigger levels | GM Core variant: milestone advancement | neutral — pacing, not power |
| Elite / Weak adjustments | **on** — Elite on significant enemies | ±2 to most numbers, ±HP by level | direct difficulty dial |

## Solo and small-table levers

See `system/03-difficulty-and-solo-levers.md` for what each one is for.

### Party shape

| Lever | Setting |
|---|---|
| Party shape | 1 PC + 1 GM-run sidekick (simplified companion, in the initiative order) |
| GM-run ally built as a full PC | off |
| Rotating guest ally per arc | off |

### Math

| Lever | Setting |
|---|---|
| Encounter XP budget scaled for party size | on (`tools/pf2e.py encounter --party-size N`) |
| Weak adjustment as the default for mooks | on for groups of three or more |
| Prefer fewer, higher-level enemies over swarms | **biased ~65/35 toward fewer** — not absolute |
| Cap on enemies acting per round | **soft cap: 2.5 × allies initiative entries** (see House rules) |
| Bonus reaction or once-per-encounter extra action for a solo PC | off — replaced by the **Versatile Action** house rule below |

### Safety nets

| Lever | Setting |
|---|---|
| Starting Hero Points | **1** (PF2e as written — below the Standard preset's 2) |
| Hero Point refresh | per session (PF2e as written) |
| Hero Point spend converts a critical failure to a failure | off (as written) |
| No character death without the player's consent | off — consistent with lethality 3 |
| Auto-stabilise at dying 3, first time per session | **on** — **homebrew**; the one net kept, because solo play has nobody to Administer First Aid |
| Free Treat Wounds between encounters | off — Treat Wounds still offered at its published time cost |
| Retreat is always available | **on** — lethality 3 only means something if not pushing is a real option |

### Information

| Lever | Setting |
|---|---|
| Recall Knowledge generosity | as written — one action, generous on a success |
| Enemy HP shown as | wounded descriptors — matches `standard` transparency |
| GM lists the player's legal actions on their turn | **replaced by the tactical-posture offer** — see below |
| GM flags a plan likely to get the character killed | **on** — one out-of-character line before the action is spent |
| Big attacks telegraphed a round ahead | **on** — kept at any lethality; an unannounced save-or-die is a coin flip, not difficulty |

## House rules (not official)

Anything here is this table's invention and is marked as such.

| Rule | What it does | Why | Difficulty effect |
|---|---|---|---|
| **Versatile Action** | A fourth action each round, usable only as defined below | The player's own long-standing house rule, carried in from their other tables | easier — removes the opening-round setup tax and grants free repositioning |
| **Crowd soft cap** | At most 2.5 × (number of allies) enemy initiative entries | Protects the action economy, which the XP budget does not | easier against crowds |
| **Gravity Weapon on infused blasts** | An Elemental Blast shaped by Weapon Infusion counts as a weapon Strike for Gravity Weapon | Player's choice — the build has no weapon | slightly easier — +2 damage once a round at level 1 |
| **Kelda's HP and Speed** | The sidekick's Court Historian base (NPC Core p.12, −1) runs at **13 HP** (not 7) and **20 ft** (not 25) | Player's derivation from dwarf ancestry: 10 + 4 − 1 Con; dwarf Speed | slightly easier — she survives one early hit; slower to evacuate |
| **Bonus Lore: Underground** | Shavi is trained in Underground Lore outside the build's skill count | On-theme grant at the player's request; Warfare Lore dropped | negligible |
| **Gloomseer prerequisite waived** | Gloomseer (Character Guide p.12, legacy) lists *Nidalese ethnicity* as a prerequisite; ignored here | Player's choice. In the fiction, Shavi's eyes adapted from long years among dwarves and underground | minor — low-light vision |
| **Favored Terrain and own impulses** | Difficult terrain created by Shavi's own earth impulses (e.g. Tremor) counts as non-magical for her Favored Terrain | As written, Favored Terrain ignores only non-magical difficult terrain, and an impulse's terrain is magical; player wanted the Tremor + Favored Terrain synergy | slightly easier — only Shavi's own movement |
| **Stonebound Dedication access** | The uncommon Stonebound archetype (Pathfinder #195 p.83) is available | On-theme for an earth kineticist among dwarves | neutral — access, not numbers |
| **Skill Paragon** | Pathbuilder's option. Choose one skill (Shavi: **Survival**). Free proficiency increases in it at **3 (expert), 7 (master), 15 (legendary)**, spending no skill increases. Gain **every common general skill feat with that skill as a prerequisite** as soon as level and rank allow. If the skill was already granted by your class, also gain **Assurance** in it. Scope: skill feats only, not class feats (Swift Tracker, Terrain Master, Ephemeral Tracking), dedications, or uncommon/rare feats without access | Player's standing house rule from other tables; Survival chosen for story fit | easier, mostly in exploration. Flagged at higher levels: Monster Crafting (7), Wandering Oasis (12), Legendary Survivalist (15) |
| **Stone shield (Armor in Earth)** | While Armor in Earth is active, a stone shield forms on one arm. **Hardness = your armour proficiency bonus; HP = 8 × Hardness; broken threshold = half HP** (level 2: H4, HP 32, BT 16). Raise it as any shield. **While using it, and only it, you have Shield Block.** It lasts as long as Armor in Earth. Damage persists. **Recovery (option A, chosen):** out of combat, 10 minutes re-channelling restores all its HP; a **destroyed** shield cannot be re-formed until the next daily preparations | Player's design, scaled to track GM Core's sturdy shield line | easier: a free shield that keeps pace without treasure, plus a reaction |
| **Infused blasts count as weapons** | An Elemental Blast shaped by Weapon Infusion counts as a weapon Strike of its shape (melee or ranged, with the chosen traits) for **class, archetype, focus-spell and spell features that need a weapon or weapon Strike**, if every other requirement is met. It does **not** gain runes, striking dice or weapon-item effects, and it does not satisfy physical requirements: holding or wielding a weapon, two hands, or two weapons. A ranged infused blast counts as **reload 0** (so Hunted Shot works). A feature requiring **reload 1 or more** works only with a **2-action** blast. Supersedes the narrower Gravity Weapon rule, which it contains | Player's design; the build has no weapon | easier: opens Ranger weapon feats to the blast |
| **ABP attack potency on impulses** | Automatic Bonus Progression's attack potency (+1 at 2, +2 at 10, +3 at 16) also applies to **impulse attack rolls**, Elemental Blast included | As written it covers only "weapons and unarmed attacks" (GM Core p.83); a blast is neither, and the kineticist's usual source, a gate attenuator, has no place under ABP | neutral — keeps the blast on the published curve rather than above it |
| **Dual-class HP stacks** | A dual-class character gains **both** classes' HP per level, not the higher | Player's choice; published Dual Class grants only the higher | much easier — see the trajectory below |

### Gravity Weapon on an infused Elemental Blast

**Homebrew.** [Gravity Weapon](https://2e.aonprd.com/Spells.aspx?ID=1863) (Player Core p.383) applies
to *"your first weapon Strike each round"*. [Elemental Blast](https://2e.aonprd.com/Actions.aspx?ID=2125)
(Rage of Elements p.16) is an impulse attack, not a Strike, so as published they never meet.

Here: **an Elemental Blast shaped by [Weapon Infusion](https://2e.aonprd.com/Feats.aspx?ID=4186)**
(Rage of Elements p.21, free action, feat 1) **counts as a weapon Strike for Gravity Weapon.** The
status bonus is twice the blast's damage dice, so +2 at level 1. Un-infused blasts get nothing.
The rule needs Weapon Infusion on the sheet; without it the rule does nothing.

[Precision](https://2e.aonprd.com/HuntersEdge.aspx?ID=5) needs no house rule. It triggers on *"the
first time you hit your hunted prey"*, which any blast satisfies.

### Dual-class HP stacking

**Homebrew.** Published Dual Class grants the **higher** of the two classes' HP per level. Here the
character gains **both**.

Verified components: [Ranger](https://2e.aonprd.com/Classes.aspx?ID=12) 10 + Con/level,
[Kineticist](https://2e.aonprd.com/Classes.aspx?ID=23) 8 + Con/level,
[Toughness](https://2e.aonprd.com/Feats.aspx?ID=5227) adds max HP equal to level, and
[the HP rules](https://2e.aonprd.com/Rules.aspx?ID=2102) confirm those stack.

| | Published dual class | This homebrew |
|---|---|---|
| Per level | 10 + 4 Con = **14** | 10 + 8 + 4 Con = **22** |
| Level 1 total | 8 + 14 + 1 = **23** | 8 + 22 + 1 = **31** |
| Level 10 total | 8 + 140 + 10 = **158** | 8 + 220 + 10 = **238** |

**+80 HP by level 10, about 51% more.** For scale, 158 is already at the top of what a Con-heavy
level-10 martial carries; 238 is in the HP range of a level 10–12 *creature*.

**What it actually changes, and what it does not.** It makes the character very hard to *grind
down* — attrition, chip damage and long fights stop being threats, and the dying rules become
hard to reach. It does **not** protect against the two things that kill high-level PF2e characters:
a critical-hit damage spike, and a failed save against an incapacitation or condition effect. So
the result is a character who is nearly immune to erosion and exactly as vulnerable as before to
one bad save.

**Said once and then left alone:** this is the largest cushion in the configuration — larger than
any safety-net lever the player declined, and it pulls against lethality 3, Hero Points at 1, and
no death-consent. It is recorded, not argued with. `dial it up` moves the threat target if fights
start feeling flat.

### The Versatile Action

**Homebrew.** One extra action per round. It may be spent on:

- **Any basic action except Strike and Ready** — including **Stride**. Interact, Seek, Take Cover,
  Raise a Shield, Point Out, Sense Motive, Leap, Crawl, Step, Release and Grab an Edge all qualify.
- **Single-action feature actions that deal no damage** — Rage, entering a stance, Sustain a Spell,
  Hunt Prey, Command an Animal and the like.

It may **not** be spent on:

- **Strike** or **Ready**, by definition.
- **Skill actions** — Trip, Grapple, Shove, Disarm, Demoralize, Feint, Recall Knowledge. Settled
  explicitly at intake: the Versatile Action is for movement, setup and utility, not for debuffs.
  (Command an Animal is the one skill-adjacent exception the player named, and it stands.)
  - **Ruled 2026-10-12 — Hunt Prey with Monster Hunter:** Hunt Prey paid with the Versatile Action
    **keeps** Monster Hunter's Recall Knowledge. A feature grants that check as part of Hunt Prey, so
    taking Hunt Prey is still just taking Hunt Prey. The crit benefit is a +1 to one attack roll for
    Shavi and allies, not a debuff on the enemy.
  - **Ruled 2026-10-13 — standalone skill actions are excluded.** Recall Knowledge taken as its own
    action is a skill action and cannot be paid with the Versatile Action. Confirmed by the player at
    the start of session 1. The Monster Hunter check stays allowed because it comes inside Hunt Prey.
- Anything taking **more than one action**, or anything that **deals damage**.

**What it does to play, recorded so it is not a surprise later:** the free Stride is the large part.
It means disengaging and re-engaging every round at no action cost, so a melee-only enemy that has
to spend its whole turn closing will rarely get to act. Encounters are therefore built for a mobile
character rather than against one — and mine-country supplies rubble, shafts, narrow galleries and
vertical space honestly, as the setting rather than as a counter.

### Tactical postures offered each turn

**Homebrew**, replacing the preset's *list legal actions* lever. Each turn I offer a short set of
**postures** rather than an enumeration of legal actions:

- **Aggressive** — press the advantage.
- **Defensive** — protect yourself or hold ground.
- **Task-focused** — support the sidekick, advance a timed objective, or retreat.

Plus **reminders of features you have not been using** — which matters on a dual-class sheet with
free archetype and ancestry paragon, where unused abilities are the likeliest failure mode.

This is a posture menu, not a solve: it never names the optimal line and never makes the decision.

### Crowd handling

1. **Soft cap:** 2.5 × allies initiative entries. At 1 PC + 1 sidekick that is **5**.
2. **Every body counts as 1** toward the cap — mooks and troops included. The published XP table
   (GM Core Table 10-2: level−4 = 10 XP against level+0 = 40) already prices a mook at a quarter,
   so discounting it a second time in the cap would double-count.
3. **Above the cap**, the surplus arrive **Weak** (Monster Core p.6, cited) and **batched into one
   initiative entry** (`system/06-encounter-runner.md`) — a speed change, not a math change.
4. **A troop is one entry** but occupies 16 squares in four contiguous segments, is immune to
   non-damaging single-target effects, and takes area damage per segment. NPC Core p.231.
5. **Bias, not a rule:** roughly **65/35** in favour of fewer, higher-level enemies over crowds.

### Note on the stacked variants — not a house rule, a consequence

Free Archetype + Dual Class + Automatic Bonus Progression are all **on**. Together they put one
character well above the power level the published encounter budget assumes.

- **Encounters are built above the normal budget for the party level as standard.** Building to
  the budget would produce fights that cannot threaten this character, which would quietly cancel
  the lethality 3 the player asked for. `tools/pf2e.py encounter --party-size 2` is the floor, not
  the answer.
- **It does not fix the action economy.** Dual Class grants two classes, not a second turn — three
  actions a round still. So the sidekick, *prefer fewer higher-level enemies*, and the reaction
  discipline all still carry their weight. Durability went up; the action-economy problem did not
  move.
- **ABP decouples the character's math from treasure.** Found gear is now flavour, capability and
  ruin-tech rather than the thing keeping the numbers on curve — which suits a sandbox where
  treasure is not placed on a story schedule, and means a dry stretch cannot break the build.
- **Revisit point:** if fights start feeling flat, the dial to move is the encounter threat target
  or the preset, not these three. Say `dial it up`.

### True minion mode

**on.** **Homebrew.** Creatures three or more levels below the party drop to any solid hit
instead of tracking hit points. Effect: fights against crowds resolve far faster and far
more in the party's favour; area damage and focus fire stop mattering. Batched squads
(`system/06-encounter-runner.md`) are the default instead, because batching is a speed
change and not a math change.

## Change log

| Date (real) | In-world date | What changed | Why |
|---|---|---|---|
| 2026-10-06 | 18 Arodus -1000 AR | Campaign created with the Standard preset | intake |
| 2026-10-08 | 18 Arodus -1000 AR | Party shape set to 1 PC + 1 sidekick | intake, Block 7 |
| 2026-10-08 | 18 Arodus -1000 AR | Six levers corrected to match the `Standard` table in system/03 — Hero Points 1→2, weak-on-mooks off→on for 3+, retreat off→on, list-actions off→when stuck, flag-fatal-plans off→on, telegraph off→on | the scaffold's neutral defaults did not match the preset they were labelled with |
| 2026-10-10 | 18 Arodus -1000 AR | Era moved to -1000 AR, the Mushfens, late summer | player revision after pitch selection |
| 2026-10-10 | 18 Arodus -1000 AR | Official variants set: Free Archetype **on**, Dual Class **on**, Automatic Bonus Progression **on**, Proficiency Without Level off | lever-by-lever walkthrough at the player's request |
| 2026-10-10 | 18 Arodus -1000 AR | Ancestry Paragon **on**, Gradual Attribute Boosts **on**, Stamina off | lever walkthrough |
| 2026-10-10 | 18 Arodus -1000 AR | Mythic requested **on**; held pending — no mythic rules or source exist in this repo | charter rules 4 and 5 |
| 2026-10-10 | 18 Arodus -1000 AR | Mythic deferred to a later level — no mythic rules or `sources` entry in this repo, so every mythic number would be unverified | charter rules 4 and 5 |
| 2026-10-10 | 18 Arodus -1000 AR | Encounter threat target raised to severe standard / extreme at story beats | the variant stack cancels lethality 3 at moderate |
| 2026-10-10 | 18 Arodus -1000 AR | Elite / Weak adjustments **on**; flat ±2 and published HP bands per Monster Core p.6, not a discretionary multiplier | player asked; corrected to the published rule |
| 2026-10-10 | 18 Arodus -1000 AR | Versatile Action adopted (homebrew): one extra action/round, basic actions incl. Stride plus single-action non-damaging feature actions; no Strike, Ready or skill actions | player's house rule, scope settled at intake |
| 2026-10-10 | 18 Arodus -1000 AR | Crowd soft cap 2.5 × allies, every body counting as 1; true minion mode **on**; 65/35 bias toward fewer enemies | player design, with the mook weighting corrected from 0.25 to 1 |
| 2026-10-10 | 18 Arodus -1000 AR | Mythic reinstated for level 2-3 onward, monster templates included — rules verified on Archives of Nethys | the earlier deferral was based on my failure to look it up |
| 2026-10-10 | 18 Arodus -1000 AR | Safety nets: Hero Points **1**, refresh per session, no crit-fail conversion, no death-consent | player chose the published/harsher value on each |
| 2026-10-10 | 18 Arodus -1000 AR | Auto-stabilise at dying 3 **on** (homebrew); free Treat Wounds off; retreat on; telegraph on | player; the only safety net taken is the one solo play cannot cover itself |
| 2026-10-10 | 18 Arodus -1000 AR | Information levers: Recall Knowledge as written (generous on success), enemy HP as wounded descriptors, fatal-plan flagging on | player |
| 2026-10-10 | 18 Arodus -1000 AR | *List legal actions* replaced by a tactical-posture offer each turn (aggressive / defensive / task-focused) plus unused-feature reminders | player design; supersedes the one-option-per-turn preference carried from Third Beginnings |
| 2026-10-10 | 18 Arodus -1000 AR | All 26 levers settled. Preset label set to `Custom` — the configuration matches no single preset | lever-by-lever walkthrough complete |
| 2026-10-10 | 18 Arodus -1000 AR | Setting relocated from the Mushfens to mountains and dwarven mine-country; premise reworked to a Daedalus labyrinth with the entity as its deliberate author | player revision |
| 2026-10-10 | 18 Arodus -1000 AR | `worlds/varisia/GAZETTEER.md` rows tagged by era so the date gate has something to filter | the file was undated and read in full at every date |
| 2026-10-11 | 18 Arodus -1000 AR | Dual-class HP stacking adopted (homebrew): both classes' HP per level instead of the higher. Level 1 = 31, level 10 = 238 against 158 published | player's choice; components verified on AoN |
| 2026-10-11 | 18 Arodus -1000 AR | Mythic benefits confirmed deferred — no Calling, no Rewrite Fate, no Mythic Points until level 2-3 | player |
| 2026-10-11 | 18 Arodus -1000 AR | Gravity Weapon applies to an Elemental Blast shaped by Weapon Infusion (homebrew) | player's choice; the build carries no weapon |
| 2026-10-12 | 18 Arodus -1000 AR | Kelda Vornshield built on Court Historian (NPC Core p.12, −1) with HP 13 and Speed 20 (homebrew) | player's derivation |
| 2026-10-12 | 18 Arodus -1000 AR | Underground Lore granted as a bonus Lore (homebrew); Warfare Lore dropped. Gloomseer taken with its Nidalese prerequisite open | player |
| 2026-10-12 | 18 Arodus -1000 AR | Gloomseer's Nidalese prerequisite waived; Hunt Prey via the Versatile Action keeps Monster Hunter's Recall Knowledge; standalone skill actions on the Versatile Action left open | player |
| 2026-10-13 | 18 Arodus -1000 AR | Standalone skill actions (Recall Knowledge included) confirmed excluded from the Versatile Action; the Monster Hunter check inside Hunt Prey still allowed | player, session 1 open |
| 2026-11-30 | 18 Arodus -1000 AR | Advancement switched from XP to **milestone**; level 2 is expected at the end of session 2. XP is still tallied as a record | player, at the close of session 1 |
| 2026-12-03 | 18 Arodus -1000 AR | ABP attack potency extended to impulse attack rolls (homebrew) | player accepted the GM's recommendation at the level 2 level-up; as written a blast never gets the bonus |
| 2026-12-03 | 18 Arodus -1000 AR | Mythic start held past level 2, to arrive at a fitting narrative moment rather than a fixed level | player |
| 2026-12-03 | 19 Arodus -1000 AR | Favored Terrain treats Shavi's own impulse terrain as non-magical (homebrew); Stonebound access granted | level 2, player |
| 2026-12-03 | 19 Arodus -1000 AR | Skill Paragon adopted (Survival); stone shield with Shield Block on Armor in Earth adopted, recovery rule pending; infused blasts count as weapons for features (reload 0 ranged; reload 1+ needs a 2-action blast), superseding the Gravity Weapon rule | player, with GM feedback |
| 2026-12-03 | 19 Arodus -1000 AR | Stone shield recovery set: 10-minute re-channel out of combat restores all HP; destroyed means gone until daily preparations | player chose option A |

## Planned, not yet in play

- **Infusion techniques (rune substitutes).** Each technique mirrors a published property rune at that rune's level and Price, paid as training, materials and downtime. Shavi can hold one technique per point of ABP attack potency (1 now, 2 at 10, 3 at 16). Taught in play, not bought off a list. Working names: Quake-strike (Thundering), Shard-edge (Wounding), Bitter earth (Corrosive), Grave-salt (Ghost Touch), Fault-line (Grievous). Possible teachers: a dwarven rune-cutter, Stonebound practice with elementals, a stolen goblin trick. Player approved the idea 2026-12-03.
