# The hero (name not chosen yet)

A full PF2e Remaster character sheet, **imported from the player's Pathbuilder export
(2026-12-19)** and re-derived from scratch. Disagreements with the export are listed under
"Import notes". Volatile numbers are canonical in `state.json`.

- **Player:** player
- **Kind:** pc (the hero)
- **Level:** 1
- **Ancestry / heritage:** Human ([Player Core](https://2e.aonprd.com/Ancestries.aspx?ID=64)) / Versatile Human ([Player Core p. 63](https://2e.aonprd.com/Heritages.aspx?ID=262))
- **Background:** Waste Walker ([Guns & Gears (Remastered) p. 123](https://2e.aonprd.com/Backgrounds.aspx?ID=279)); its Lore is Wastes Lore
- **Class:** [Ranger](https://2e.aonprd.com/Classes.aspx?ID=36), Hunter's Edge: [Precision](https://2e.aonprd.com/HuntersEdge.aspx?ID=5) (Player Core p. 154)
- **Key ability:** Dexterity
- **Deity / philosophy:** not set
- **Languages:** Common, Dwarven
- **Alignment:** dropped. The export lists "N"; the Remaster has no alignment.
- **Source of build rules:** Player Core; Guns & Gears (Remastered); Treasure Vault (Remastered); Ancestry Paragon (Gamemastery Guide, legacy); Skill Paragon (player-supplied variant)

## Attributes

| Str | Dex | Con | Int | Wis | Cha |
|---|---|---|---|---|---|
| +2 | +4 | +2 | +0 | +1 | +0 |

- **Ancestry (human):** two free → Constitution, Dexterity.
- **Background (Waste Walker):** Strength (Str or Wis), free → Dexterity.
- **Class (ranger):** Dexterity.
- **Four free boosts:** Strength, Dexterity, Wisdom, Constitution.

## Defences

| | Value | Proficiency | Breakdown |
|---|---|---|---|
| AC | 18 (19 with buckler raised) | trained (+3) | 10 + Dex 4 (leather cap 4) + 3 + leather armor 1; buckler +1 circumstance when raised |
| Fortitude | +7 | expert (+5) | Con 2 + 5 |
| Reflex | +9 | expert (+5) | Dex 4 + 5 |
| Will | +4 | trained (+3) | Wis 1 + 3 |
| Perception | +6 | expert (+5) | Wis 1 + 5 |
| HP max | 21 | — | human 8 + (ranger 10 + Con 2) × 1 + Toughness 1 |
| Class DC | 17 | trained (+3) | 10 + Dex 4 + 3 |

## Speed and senses

- **Speed:** 30 feet (human 25 + Fleet 5)
- **Senses:** normal vision

## Attacks

| Attack | Bonus | Damage | Traits | MAP (2nd / 3rd) |
|---|---|---|---|---|
| Bow staff (ranged) | +7 | 1d6 P | deadly d8, monk, range 80 ft, reload 0 | −5 / −10 |
| Bow staff (melee) | +7 | 1d6+2 B | finesse, monk, parry, sweep | −5 / −10 |

- [Bow staff](https://2e.aonprd.com/Weapons.aspx?ID=344): **uncommon** combination weapon (Treasure Vault (Remastered) p. 31), martial, Hands 1+, 8 gp. Access granted by the GM: Bellrot's outfitters stock it.
- **Hunt Prey** (one action): designate prey. **Precision:** the first hit on the prey each round deals +1d8 precision damage.
- **[Hunted Shot](https://2e.aonprd.com/Feats.aspx?ID=4861)** (one action, flourish): two Strikes against the prey with a reload 0 ranged weapon, MAP applies to each; damage combines if both hit.
- **[Gravity Weapon](https://2e.aonprd.com/Spells.aspx?ID=1863)** (warden focus spell, one action, 1 minute): first weapon Strike each round gains a status bonus to damage equal to twice the weapon damage dice (+2 at level 1).

## Skills

| Skill | Prof | Mod | Notes |
|---|---|---|---|
| Acrobatics | trained | +7 | |
| Athletics | trained | +5 | |
| Crafting | trained | +3 | |
| Medicine | trained | +4 | |
| Nature | trained | +4 | ranger |
| Stealth | trained | +7 | |
| Survival | trained | +4 | ranger; **Skill Paragon skill**; +1 circumstance underground (Terrain Expertise) |
| Thievery | trained | +7 | |
| Wastes Lore | trained | +3 | background |
| Untrained | — | Arcana +0, Deception +0, Diplomacy +0, Intimidation +0, Occultism +0, Performance +0, Religion +0, Society +0 | |

Leather armor's −1 check penalty does not apply (Strength requirement +0 is met).

## Feats and features

- **Heritage (Versatile Human):** [Toughness](https://2e.aonprd.com/Feats.aspx?ID=5227) (general).
- **Ancestry feats (Ancestry Paragon: two at 1st):** [Natural Ambition](https://2e.aonprd.com/Feats.aspx?ID=4478) → Hunted Shot; [General Training](https://2e.aonprd.com/Feats.aspx?ID=4476) → [Fleet](https://2e.aonprd.com/Feats.aspx?ID=5150).
- **Class features:** Hunt Prey, Hunter's Edge (Precision).
- **Class feats:** [Initiate Warden](https://2e.aonprd.com/Feats.aspx?ID=4862) (Gravity Weapon); Hunted Shot (via Natural Ambition).
- **Skill feats:** Forager (background). **Skill Paragon (Survival), automatic:** Survey Wildlife, Terrain Expertise (underground), Experienced Tracker; Forager was already granted by the background, so **Assurance (Survival)** in its place.
- **General feats:** Toughness, Fleet (above).
- **Archetype feats (Free Archetype):** first one at 2nd level. Not chosen yet.

## Spells / focus spells

- **Tradition:** primal (warden spells)
- **Spell attack / DC:** +4 / 14 (Wis 1 + trained 3)
- **Focus spells:** Gravity Weapon. Focus pool 1.

## Reactions

None at level 1.

## Gear

Canonical in `state.json` once registered. Loadout confirmed by the player 2026-12-19, within 15 gp; this
is also the **basic kit** for run resets.

| Item | Why |
|---|---|
| Bow staff (8 gp, Bulk 1) | Bow and staff in one; reload 0 for Hunted Shot |
| Arrows ×20 (2 sp, Bulk L) | Ammunition |
| Leather armor (2 gp, Bulk 1) | Same AC as the breastplate for this Dex, no speed or check penalty |
| [Buckler](https://2e.aonprd.com/Shields.aspx?ID=17) (1 gp, Bulk L) | +1 AC raised; Hardness 3, HP 6 (BT 3). Raise it only with that hand free (between shots, holding the bow staff in the other hand) |
| Adventurer's pack (1 gp 5 sp, Bulk 1) | The basics |
| Coin left | 2 gp 3 sp |

## Import notes

1. **Over budget.** The export's breastplate (8 gp) + salvo shield (6 gp) + bow staff (8 gp) is 22 gp
   against 15 gp starting money, before arrows.
2. **Breastplate.** Dex cap +1 wastes three points of Dex; AC is 18 either way. With Strength +2 under
   its +3 requirement, it also costs 5 ft of Speed and −2 to Acrobatics, Athletics, Stealth and Thievery.
   Swapped for leather armor (player approved).
3. **Salvo shield.** A bow needs both hands to fire (Hands 1+), so the shield can't be held while
   shooting. Dropped (player approved); a buckler added instead.
4. **Assurance.** The export applies the Skill Paragon replacement Assurance to Crafting; the rule text
   gives Assurance in the *chosen* skill, which is Survival here.
5. **Languages:** none selected in the export; the player chose Dwarven.
6. **Alignment:** removed (Remaster).

## Backstory

Not written yet. Intake: going independent rather than joining a guild, and finding the guild-aligned
merchants' rates brutal.

## Bonds and ties

- **ally-of:** Dolf Emberhand, Ithiliel Crowe, Tobin Ashgrove

## Level-up history

| Level | Date taken | What changed |
|---|---|---|
| 1 | 2026-12-19 | Imported from Pathbuilder and re-derived |
