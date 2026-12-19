# Hazard Pay — current state

> Rendered from `state.json` by `tools/state.py render`. **Do not hand-edit this file.**
> If a number here disagrees with `state.json`, `state.json` wins and this gets re-rendered.

- Checkpoint: **007** walked past the cistern slurk on floor 2
- Rendered at: 2026-12-19T04:00:46Z
- Session: 1 (in progress)
- Party level 1, 60 XP
- Transparency mode: `standard` — difficulty preset: **Standard**

## Scene

- **Where:** The Long Quiet — Floor 2, the Old Market street
- **When:** 21 Pharast 4725 AR, 10:21

_(no situation paragraph recorded yet)_

## Party

| Character | HP | AC | Fort | Ref | Will | Perc | Hero | Focus | Conditions |
|---|---|---|---|---|---|---|---|---|---|
| Dolf Emberhand | 19/23 | 18 | +8 | +6 | +5 | +7 | 2 | 0/0 | — |
| Ithiliel Crowe | 25/25 | 13 | +5 | +5 | +7 | +5 | 1 | 1/1 | — |
| Tobin Ashgrove | 25/25 | 16 | +6 | +8 | +4 | +7 | 1 | 0/0 | — |
| Vince Laios | 21/21 | 18 | +7 | +9 | +4 | +6 | 1 | 0/1 | — |

### Spell slots

- **Ithiliel Crowe** — rank 1: 2/3

## Money and carried items

- **Purse:** 0 cp
- **Dolf Emberhand** Bulk 8.1 (encumbered after 9, max 14)
- **Ithiliel Crowe** Bulk 2.5 (encumbered after 7, max 12)
- **Tobin Ashgrove** Bulk 0.0 (encumbered after 9, max 14)
- **Vince Laios** Bulk 4.4 (encumbered after 7, max 12)
  - Dolf Emberhand: Chain mail, Steel shield, Flail, Clan dagger, Adventurer's pack, Cookware, Healer's toolkit
  - Ithiliel Crowe: Dagger, Dart ×4, Cauldron
  - Tobin Ashgrove: Handwraps
  - Vince Laios: Bow staff, Arrows ×13, Leather armor, Buckler, Adventurer's pack

## Clocks

- **Goodwill: Camp One (Waystation)** `▱▱▱▱` 0/4 · Each rescue +1; full = the Waystation stops rescuing. Drain by fee, supplies or a camp job.
- **Rescue contracts change hands** `▱▱▱▱▱▱` 0/6 · The Brass Lantern buys up the checkpoint camps' rescue contracts. Advances in play only.

## Quests

- **Stall 14: the Pell scale** — active · next lead: Corwin Pell pays 24 gp on delivery; floor 2, Old Market street, stall 14
- **Owe Thrain 1 gp** — active · next lead: Balance on the healer's toolkit, due when the crew comes back up

## Live encounter

```
Stall 14 rat nest — round 1, objective: Grab the brass scale (Interact in or next to stall 14, F1) and get it back west of column C, where the rats won't follow, or drive the rats off
map: maps/stall-14.md

   combatant              init           HP act   MAP rxn  pos   conditions
   Ithiliel Crowe           25        25/25 ◇◇◇     0 yes  A2    
   Giant Rat B              23          8/8 ◇◇◇     0 yes  D2    
→  Rat Swarm                15        12/14 ◆◆◆     0 yes  G1-H2 enfeebled 1
   Tobin Ashgrove           15        25/25 ◆◆◆     0 yes  B3    
   Vince Laios              14        21/21 ◆◆◆     0 yes  C3    
   Giant Rat A              13          8/8 ◆◆◆     0 yes  F1    
   Dolf Emberhand            3        19/23 ◆◆◆     0 yes  C2    
```

This encounter is mid-fight. Restoring this checkpoint restores the tracker exactly:
initiative order, current turn, actions spent, MAP step, reactions, HP, conditions and positions.

---

Deep history lives in `sessions/` and `CANON.md`, not here — this file stays cheap to reload.
