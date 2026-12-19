# Encounter history — Hazard Pay

One entry per fight. **Every entry names its objective** — `tools/validate.py` fails an entry
without an `Objective:` field. The difficulty note at the end of each entry is what the
periodic difficulty check-in reads, so fill it in honestly rather than kindly.

## How to write an entry

Copy the block below. Do not delete this section; `validate.py` skips headings that begin
with "How to", "Template" or "Format".

```
## NNN — <what it was> (<in-world date>)

- **Objective:** <the win condition other than "everything hostile is dead", or state that it
  was a straight fight>
- **Telegraphed:** yes / no — <how the player learned the objective>
- **Party level / size:** N / M
- **Budget:** <threat> (<XP>), spent <XP> — `tools/pf2e.py encounter ...`
- **Opposition:** <creature xN at level L, with any Elite/Weak adjustment>
- **Rounds:** N
- **Outcome:** <what actually happened>
- **Lowest HP reached:** <name at N/M> · **Dying reached:** <no / dying N>
- **Resources spent:** <Hero Points, slots, consumables>
- **XP awarded:** N
- **Treasure:** <value, and what>
- **Conditions that persisted afterward:**
- **Difficulty landed as:** trivial / appropriate / brutal — <one sentence on why>
```

---

## 001 — Cistern slurk, floor 2 (21 Pharast 4725 AR)

- **Objective:** kill or drive off the slurk, or get all four through the east archway (it defends its lair and won't follow onto the street)
- **Telegraphed:** yes — Recall Knowledge (via Survey Wildlife) named it a lair-bound ambusher; Tobin called out the archway; stated on the record before round 1
- **Party level / size:** 1 / 4
- **Budget:** low (60 XP), spent 60 — `tools/pf2e.py encounter --party-level 1 --party-size 4 --add slurk:2`
- **Opposition:** Slurk ×1 at level 2 (Monster Core p. 315), no adjustment
- **Rounds:** 5
- **Outcome:** the slurk stayed on the ceiling and spat; the crew walked out through the archway one by one. Slurk left hurt (23/35) after Ithiliel's daze crit (6) and one arrow (6). Objective met by exit.
- **Lowest HP reached:** nobody took damage · **Dying reached:** no
- **Resources spent:** Ithiliel 1 rank-1 slot (fear); Vince 1 Focus Point (Gravity Weapon), 1 Hero Point (reroll, missed), 7 arrows
- **XP awarded:** 60
- **Treasure:** none
- **Conditions that persisted afterward:** Dolf clumsy 1 and −5 ft Speed from slime, scraped off after the fight
- **Difficulty landed as:** appropriate, leaning easy — no damage taken, but the ceiling position made it a stalemate; Vince's dice ran cold (attack d20s 3, 7, 13, 2, 3, 14, 14, 6)
