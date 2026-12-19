# Dolf Emberhand

A full PF2e Remaster character sheet. The **built character** is canonical here: ancestry,
heritage, background, class, feats, proficiencies, spells known. The **volatile numbers** —
current HP, conditions, Hero Points, focus, slots used, coins, item charges — are canonical
in `state.json` and appear in `CHECKPOINT.md`. Nothing volatile is duplicated here.

- **Player:** player in combat; the GM largely voices him in scenes
- **Kind:** pc (the party's second player character)
- **Level:** 1
- **Ancestry / heritage:** Dwarf ([Player Core p. 42](https://2e.aonprd.com/Ancestries.aspx?ID=59)) / Rock Dwarf ([Player Core p. 43](https://2e.aonprd.com/Heritages.aspx?ID=237))
- **Background:** Cook ([Player Core p. 85](https://2e.aonprd.com/Backgrounds.aspx?ID=416))
- **Class:** Fighter ([Player Core p. 136](https://2e.aonprd.com/Classes.aspx?ID=35))
- **Key ability:** Strength
- **Deity / philosophy:** none chosen (the gods are distant and bureaucratic)
- **Languages:** Common, Dwarven
- **Source of build rules:** Player Core; Ancestry Paragon (Gamemastery Guide, legacy); Skill Paragon (player-supplied variant, see `RULES_DELTAS.md`); Automatic Bonus Progression and Free Archetype (GM Core)
- **Concept:** the crew's cook and its wall. A defensive controller with a shield and a flail who
  holds a doorway, trips whatever comes through it, and then works out how to cook it.

## Attributes

| Str | Dex | Con | Int | Wis | Cha |
|---|---|---|---|---|---|
| +4 | +1 | +3 | +0 | +2 | −1 |

- **Ancestry (dwarf):** Constitution, Wisdom, free → Strength; flaw Charisma.
- **Background (cook):** Constitution (Con or Int), free → Strength.
- **Class (fighter):** Strength.
- **Four free boosts:** Strength, Dexterity, Constitution, Wisdom.

## Defences

| | Value | Proficiency | Breakdown |
|---|---|---|---|
| AC | 18 (20 with shield raised) | trained (+3) | 10 + Dex 1 (cap 1) + 3 + chain mail 4; steel shield +2 circumstance when raised |
| Fortitude | +8 | expert (+5) | Con 3 + 5 |
| Reflex | +6 | expert (+5) | Dex 1 + 5 |
| Will | +5 | trained (+3) | Wis 2 + 3 |
| Perception | +7 | expert (+5) | Wis 2 + 5 |
| HP max | 23 | — | dwarf 10 + (fighter 10 + Con 3) × 1 |
| Class DC | 17 | trained (+3) | 10 + Str 4 + 3 |

- **Rock Dwarf:** +2 circumstance bonus to Fortitude or Reflex DC against Reposition, Shove or Trip,
  and to saves against effects that force movement or knock prone; forced movement of 10 feet or
  more is halved.
- **Automatic Bonus Progression:** no potency bonuses yet at level 1 (`pf2e.py tables item-bonuses`).

## Speed and senses

- **Speed:** 20 feet. Chain mail's −5 ft penalty is removed because his Strength (+4) meets the armor's
  Strength value (+3) (Player Core armor rules); Unburdened Iron covers heavier armor later.
- **Senses:** darkvision

## Attacks

| Attack | Bonus | Damage | Traits | MAP (2nd / 3rd) |
|---|---|---|---|---|
| Flail | +9 | 1d6+4 B | disarm, sweep, trip | −5 / −10 |
| Clan dagger | +9 | 1d4+4 P | agile, dwarf, parry, versatile B | −4 / −8 |
| Shield bash (steel shield) | +9 | 1d4+4 B | — | −5 / −10 |

Attack: expert (+5) + Str 4. Trip, Disarm and Shove use Athletics (+7); the flail's trip and disarm
traits let him use them with the flail in hand.

## Skills

| Skill | Prof | Mod | Notes |
|---|---|---|---|
| Athletics | trained | +7 | fighter; **Skill Paragon skill** (extra increases at 3rd, 7th, 15th) |
| Crafting | trained | +3 | from Skill Paragon (Athletics was already trained); +1 circumstance to Craft food (Seasoned) |
| Cooking Lore | trained | +3 | background; +1 circumstance to Craft food (Seasoned) |
| Survival | trained | +5 | background |
| Medicine | trained | +5 | fighter free skill |
| Nature | trained | +5 | fighter free skill |
| Religion | trained | +5 | fighter free skill |
| Untrained | — | Acrobatics +1, Arcana +0, Deception −1, Diplomacy −1, Intimidation −1, Occultism +0, Performance −1, Society +0, Stealth +1, Thievery +1 | |

Chain mail's −2 check penalty does not apply: his Strength meets the armor's Strength value.

## Feats and features

- **Ancestry feats (Ancestry Paragon: two at 1st):**
  [Rock Runner](https://2e.aonprd.com/Feats.aspx?ID=4391) (ignore difficult terrain from stone rubble and uneven stone or earth; not off-guard while Balancing on it) and
  [Unburdened Iron](https://2e.aonprd.com/Feats.aspx?ID=4393) (ignore armor Speed penalties; reduce one other Speed penalty by 5 ft).
- **Class features:** Reactive Strike, Shield Block, initial fighter proficiencies.
- **Class feats:** [Reactive Shield](https://2e.aonprd.com/Feats.aspx?ID=4772) (reaction: Raise a Shield when hit by a melee Strike).
- **Skill feats:** [Seasoned](https://2e.aonprd.com/Feats.aspx?ID=5210) (background).
  **Skill Paragon (Athletics), automatic:** Combat Climber, Hefty Hauler, Quick Jump, Titan Wrestler,
  Underwater Marauder (Player Core); Armor Assist (Player Core 2; its prerequisite is Athletics *or*
  Warfare Lore, so it is included — say if you read the rule differently).
- **General feats:** none until 3rd.
- **Archetype feats (Free Archetype):** first one at 2nd level. Not chosen yet.

## Spells / focus spells

None.

## Reactions

One reaction per round, shared across all of these.

| Reaction | Trigger | Effect |
|---|---|---|
| Reactive Strike | A creature in reach uses a manipulate or move action, makes a ranged attack, or leaves a square during a move action | Melee Strike against it; a critical hit disrupts a manipulate action |
| Shield Block | Shield raised and he would take physical damage | Reduce damage by the shield's Hardness (5); he and the shield split the rest |
| Reactive Shield | An enemy hits him with a melee Strike while he wields a shield | Raise a Shield now; the +2 applies against the triggering attack |

The GM must offer these before resolving any trigger. See `system/06-encounter-runner.md`.

## Gear

The item list and Bulk total are canonical in `state.json`. This is also his **basic kit**: what he
is revived with after a run reset.

| Item | Why |
|---|---|
| Chain mail (6 gp, Bulk 2) | Best AC his Strength allows at 1st level |
| Steel shield (2 gp, Bulk 1) | Hardness 5, HP 20 (BT 10), for Shield Block |
| Flail (8 sp, Bulk 1) | Trip and disarm while holding a shield |
| Clan dagger (free, Bulk L) | Dwarf birthright; never sold |
| Adventurer's pack (1 gp 5 sp, Bulk 1) | The basics |
| Cookware (1 gp, Bulk 2) | The crew eats what he cooks |
| Coin left | 3 gp 7 sp |

Bulk carried: 7.1 (light items count as tenths). Encumbered above 11, maximum 16 (5 + Str and 10 + Str,
plus 2 each from Hefty Hauler).

## Backstory

Not written yet. The player's brief: a dwarf cook who is also the crew's shield.

## Bonds and ties

- **ally-of:** Vince Laios, Ithiliel Crowe, Tobin Ashgrove
- **rival-of:**
- **owes:**
- **owed-by:**
- **serves:**
- **related-to:**
- **fears:**

## Level-up history

| Level | Date taken | What changed |
|---|---|---|
| 1 | 2026-12-18 | Character created |
