# Shavi Beifong

A full PF2e Remaster character sheet. The **built character** is canonical here. The **volatile
numbers** (current HP, conditions, Hero Points, focus, coins) are canonical in `state.json` and
appear in `CHECKPOINT.md`.

- **Player:** player
- **Kind:** pc
- **Pronouns / presentation:** she/her. Androgynous and intersex (hermaphroditic); generally taken for a woman. Set by the player 2026-12-03.
- **Level:** 2
- **Ancestry / heritage:** Human — [Versatile Human](https://2e.aonprd.com/Heritages.aspx?ID=262) (Player Core p.63)
- **Background:** [Waste Walker](https://2e.aonprd.com/Backgrounds.aspx?ID=279) (Guns & Gears (Remastered) p.123)
- **Class:** **Dual Class** — [Ranger](https://2e.aonprd.com/Classes.aspx?ID=36) (Player Core; Hunter's Edge: Precision) /
  [Kineticist](https://2e.aonprd.com/Classes.aspx?ID=23) (Rage of Elements; Single Gate, Earth)
- **Key ability:** Str (Ranger) / Con (Kineticist)
- **Deity / philosophy:** —
- **Languages:** Common, Dwarven, Petran, Goblin (Goblin from Stonebound Dedication: its Terran is the Remaster's Petran, already known)
- **Source of build rules:** Pathbuilder export, re-derived 2026-10-12; level 2 export re-derived 2026-12-03. Variants: Dual Class, Free Archetype,
  Ancestry Paragon, Automatic Bonus Progression, Gradual Attribute Boosts; house rules in `RULES_DELTAS.md`.

## Attributes

| Str | Dex | Con | Int | Wis | Cha |
|---|---|---|---|---|---|
| 18 (+4) | 12 (+1) | 18 (+4) | 10 (+0) | **14 (+2)** | 12 (+1) |

Gradual Attribute Boosts: level 1 Str, Dex, Con, Wis (the four free boosts); **level 2 Wis** (12 → 14).

## Defences

Proficiency at level 2: trained = 4, expert = 6 (level + 2 / + 4).

| | Value | Proficiency | Breakdown |
|---|---|---|---|
| AC | **19** (21 with shield raised) | trained (medium) | 10 + 1 Dex (cap +1) + 4 + 4 breastplate |
| Fortitude | **+10** | expert | 4 Con + 6 |
| Reflex | **+7** | expert | 1 Dex + 6 |
| Will | **+6** | trained | 2 Wis + 4 |
| Perception | **+8** | expert (Ranger) | 2 Wis + 6 |
| HP max | **56** | — | 8 ancestry + (10 Ranger + 8 Kineticist + 4 Con) × 2 + 2 Toughness + 2 Stonebound — **dual-class HP stacking, homebrew** |
| Class DC | **18** | trained | 10 + 4 (Str or Con) + 4 — same for both classes |

Breastplate: Str +3 requirement met by Str 18, so neither its −2 check penalty nor its −5 ft Speed
penalty applies.

## Speed and senses

- **Speed:** 25 feet
- **Senses:** **low-light vision** (Gloomseer). Dim light is no penalty; **darkness still is** — no darkvision, so the lantern stays essential.

## Attacks

| Attack | Bonus | Damage | Traits | MAP (2nd / 3rd) |
|---|---|---|---|---|
| Elemental Blast, melee (earth) | **+9** impulse | 1d8+4 bludgeoning or piercing; +4 status if 2-action | attack, impulse, primal; Weapon Infusion may add agile, backswing, forceful, reach or sweep | −5 / −10 (agile −4 / −8) |
| Elemental Blast, ranged (earth) | **+9** impulse | 1d8 bludgeoning or piercing; +4 status if 2-action | range 30 ft; Weapon Infusion may change range (see below) | −5 / −10 |
| Fist | **+9** | 1d4+4 bludgeoning | agile, finesse, nonlethal, unarmed | −4 / −8 |

- Impulse attack = 4 Con + 4 trained + **1 ABP attack potency** (homebrew: ABP potency applies to impulse attacks, `RULES_DELTAS.md`). Melee blast adds Str; a 2-action blast adds Con as a status bonus.
- Fist = 4 Str + 4 trained + 1 ABP attack potency.
- **Precision** (Hunter's Edge): the first hit on your hunted prey each round deals +1d8 precision. Works on blasts.
- **Gravity Weapon:** +2 status to damage on the first **Weapon Infusion**-shaped blast each round (infused blasts count as weapons for features, homebrew).
- **Infused blasts count as weapons** for class, archetype and spell features (homebrew): reload 0 when ranged; reload-1 features need a 2-action blast. No runes or striking dice.
- **Weapon Infusion, ranged options:** 100 ft increment + volley 30 ft; 50 ft + propulsive; or 20 ft + thrown.
- The Pathbuilder export's "+1 composite longbow" and "+1 warhammer" are stand-ins for the infused ranged and melee blast. Shavi owns no weapons.

## Impulses

| Impulse | Actions | Effect |
|---|---|---|
| [Armor in Earth](https://2e.aonprd.com/Feats.aspx?ID=4221) | ◆ | +4 AC armour of stone, Dex cap +1, suppresses worn armour |
| [Stepping Stones](https://2e.aonprd.com/Feats.aspx?ID=4223) | ◆◆, Sustain | stone platforms to climb or cross on |
| **[Tremor](https://2e.aonprd.com/Feats.aspx?ID=4224)** (Rage of Elements p.26) | ◆◆, **overflow** | 10-ft burst within 30 ft; **1d8 bludgeoning, basic Fortitude vs class DC 18**; crit fail = prone; earth and stone in the area is difficult terrain until the start of your next turn. Heightens +1d8 every 2 levels (2d8 at level 3). Overflow: your kinetic aura ends; Channel Elements again before the next blast |

## Skills

| Skill | Prof | Mod | Notes |
|---|---|---|---|
| Acrobatics | T | +5 | |
| Arcana | U | +0 | |
| Athletics | T | **+8** | |
| Crafting | T | +4 | |
| Deception | U | +1 | |
| Diplomacy | U | +1 | |
| Intimidation | T | +5 | |
| Medicine | T | **+6** | Treat Wounds and Battle Medicine need a healer's toolkit — carrying Kelda's, on loan |
| Nature | T | +6 | |
| Occultism | U | +0 | |
| Performance | U | +1 | |
| Religion | U | +2 | |
| Society | U | +0 | |
| Stealth | T | +5 | |
| Survival | T | **+6** | |
| Thievery | U | +1 | |
| Wastes Lore | T | +4 | Waste Walker |
| Underground Lore | T | +4 | **bonus Lore, homebrew** — on-theme grant, `RULES_DELTAS.md` |
| Plane of Earth Lore | T | +4 | Stonebound Dedication |

## Feats and features

- **Ancestry feats:** [Natural Ambition](https://2e.aonprd.com/Feats.aspx?ID=4478) → Initiate Warden.
  [Gloomseer](https://2e.aonprd.com/Feats.aspx?ID=942) (Character Guide p.12, **legacy — no Remaster version
  on AoN**): low-light vision. Nidalese prerequisite **waived** — Shavi's eyes adapted over long years among dwarves and underground (`RULES_DELTAS.md`).
- **Heritage general feat:** [Toughness](https://2e.aonprd.com/Feats.aspx?ID=5227) (Versatile Human)
- **Class features — Ranger:** Hunt Prey (◆), Hunter's Edge: Precision
- **Class features — Kineticist:** Kinetic Gate (single, earth), Kinetic Aura (10-ft emanation), Channel Elements (◆),
  Elemental Blast (◆ or ◆◆), Base Kinesis
- **Impulse feats (single gate):** Armor in Earth, Stepping Stones (level 1); **Tremor** (level 2)
- **Class feats:** [Weapon Infusion](https://2e.aonprd.com/Feats.aspx?ID=4186) (Kineticist 1, free action);
  [Initiate Warden](https://2e.aonprd.com/Feats.aspx?ID=4862) (Ranger, via Natural Ambition);
  [Monster Hunter](https://2e.aonprd.com/Feats.aspx?ID=4863) (Ranger 1, Player Core p.157): Recall Knowledge
  about your prey as part of Hunt Prey; on a critical success, +1 circumstance to your next attack roll
  against it, shared with any ally you tell. Once per day per creature. **Still applies when Hunt Prey is paid
  with the Versatile Action** (ruled 2026-10-12).
  **[Favored Terrain](https://2e.aonprd.com/Feats.aspx?ID=4866)** (Ranger 2, Player Core p.158): **underground** —
  ignore the effects of non-magical difficult terrain while underground. **Homebrew:** difficult terrain from Shavi's
  own earth impulses counts as non-magical for this (`RULES_DELTAS.md`). **Tremor** is the Kineticist 2 feat.
- **Skill feats:** Forager (Waste Walker); **[Battle Medicine](https://2e.aonprd.com/Feats.aspx?ID=5125)** (level 2,
  Player Core p.253: ◆, Medicine vs the Treat Wounds DC, restores the Treat Wounds amount; target immune to your
  Battle Medicine for a day; needs a healer's toolkit held or worn).
  **Skill Paragon — Survival** (homebrew, `RULES_DELTAS.md`): [Assurance](https://2e.aonprd.com/Feats.aspx?ID=5121) (Survival; Survival is a Ranger class skill),
  [Survey Wildlife](https://2e.aonprd.com/Feats.aspx?ID=5221), [Terrain Expertise](https://2e.aonprd.com/Feats.aspx?ID=5223) (underground),
  [Experienced Tracker](https://2e.aonprd.com/Feats.aspx?ID=5146) — all Player Core level-1 Survival feats. Free Survival expert at 3, master at 7, legendary at 15.
- **General feats:** Toughness
- **Archetype feats:** **[Stonebound Dedication](https://2e.aonprd.com/Feats.aspx?ID=4377)** (Free Archetype 2;
  Pathfinder #195 p.83, **uncommon — access granted**): trained in Plane of Earth Lore; a language (Goblin, since
  Petran is already known); +1 max HP per level. **Lock:** no other dedication until two more Stonebound feats are taken.
- **Mythic:** none — **held** until a fitting narrative moment (player, 2026-12-03). The export's Hunter's Calling,
  Rewrite Fate and *Ears that Hear the Truth* are not in play.

## Spells / focus spells

- **Tradition:** primal (Ranger warden)
- **Spell attack / DC:** trained, Wis — +6 / 16 (Gravity Weapon uses neither)
- **Slots by rank:** none
- **Focus spells:** [Gravity Weapon](https://2e.aonprd.com/Spells.aspx?ID=1863) (◆, 1 minute). Focus pool 1.

## Reactions

| Reaction | Trigger | Effect |
|---|---|---|
| Shield Block | stone shield raised; you would take physical damage from an attack | the shield takes the damage first, reducing it by its Hardness (4); you and the shield take the rest. **Only with the stone shield** (homebrew) |

### Stone shield (homebrew, part of Armor in Earth)

Hardness = armour proficiency bonus (**4** at level 2); HP = 8 × Hardness (**32**); broken threshold half (**16**).
Forms with Armor in Earth and lasts as long as it does. Current HP is tracked in `state.json` notes. **Recovery:** 10 minutes re-channelling out of combat restores all HP;
destroyed means it cannot re-form until the next daily preparations. The wooden shield is now a spare.

## Opening round

Channel Elements (◆) + Hunt Prey (◆) + Gravity Weapon (◆), with the Versatile Action paying for one of
the single-action non-damaging ones, plus Raise a Shield if the Versatile Action is spare. The
breastplate makes Armor in Earth unnecessary at level 1.

## Gear

| Item | Why |
|---|---|
| Breastplate (worn) | Same AC as Armor in Earth at level 1, without spending the action |
| Wooden shield | +2 AC for the Versatile Action |
| Adventurer's Pack | the basics, rope and torches |
| Hooded lantern + 5 pints oil | no darkvision |
| Climbing kit, grappling hook | shafts and vertical galleries |
| Crowbar | collapsed doors, stuck grates |
| Signal whistle | for when you and Kelda are separated |
| Caltrops | slow pursuers in a narrow gallery |

## Backstory

A waste-walker from somewhere desolate, who has spent long years among dwarves and underground —
long enough that Shavi's eyes have learned the gloom. Now a hired guard and guide. Kelda Vornshield has engaged
Shavi to take her into the depths of Maza-Khad, where the Labyrinth is rumoured to be.

## Bonds and ties

- **serves:** Kelda Vornshield (hired guard and guide)

## Level-up history

| Level | Date taken | What changed |
|---|---|---|
| 1 | 2026-10-12 | Character created — Pathbuilder export re-derived; Calling stripped; HP 31 (stacking); Perception +6 (expert) |
| 1 | 2026-10-12 | Feats confirmed: Gloomseer, Monster Hunter. Warfare Lore dropped; Underground Lore kept as a bonus Lore |
| 2 | 2026-12-03 | Milestone level 2 (end of session 2). Wis 12 → 14. Feats: Favored Terrain (underground), Tremor, Battle Medicine, Stonebound Dedication (+Goblin). HP 31 → 56; AC 19; Fort +10, Ref +7, Will +6, Perception +8; class DC 18; blast +9 (incl. ABP-on-impulses homebrew). Every level-1 number re-derived: **no prior errors found.** Mythic held; Skill Paragon (Survival) adopted: Assurance, Survey Wildlife, Terrain Expertise, Experienced Tracker; stone shield and Shield Block (homebrew); export's longbow, warhammer and gear ignored (stand-ins / not owned) |
