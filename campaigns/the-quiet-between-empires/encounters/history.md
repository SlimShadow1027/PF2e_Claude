# Encounter history — The Quiet Between Empires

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

## 001 — Upper workings watch post (18 Arodus -1000 AR)

- **Objective:** silence the watch post before the alarm cord is pulled or a goblin escapes down the side passage. **Failed on both counts:** the commando pulled the cord in round 1, and the last reinforcement fled in round 3.
- **Telegraphed:** yes. The sentry's hand was visibly on the cord before round 1, and call-and-answer clicks were heard on the approach.
- **Party level / size:** 1 / 2 (Shavi + Kelda)
- **Budget:** severe (60), spent 60 at the start; 100 with the reinforcements (`pf2e.py encounter --party-level 1 --party-size 2`)
- **Opposition:** Goblin Commando ×1 (lvl 1), Goblin Warrior ×1 (lvl −1); reinforcements Goblin Warrior ×2 (lvl −1). All Monster Core p.174, no adjustments.
- **Rounds:** 3
- **Outcome:** Shavi killed the sentry (R1), the commando (R2, Hero Point reroll) and one reinforcement (R3, natural 20 crit). One reinforcement fled to the band. Kelda stayed hidden throughout. No goblin attacked.
- **Lowest HP reached:** Shavi 31/31, Kelda 13/13 · **Dying reached:** no
- **Resources spent:** 1 Focus Point (Gravity Weapon), 1 Hero Point, caltrops
- **XP awarded:** 160 (three defeated creatures = 80 XP at party size 2, which is the extreme threat tier, awarded at the four-character figure per GM Core p.76)
- **Treasure:** goblin kit only (horsechopper, 2 dogslicers, 3 shortbows and arrows, leather armour, a necklace of dwarven teeth). Not yet searched.
- **Conditions that persisted afterward:** none. Gravity Weapon has about 7 rounds left.
- **Difficulty landed as:** trivial in damage taken, appropriate in consequence. No goblin got a single attack off: initiative 23, hidden, and the Versatile Action let Shavi act before them every round. The cost landed on the objective instead of on Shavi's HP. Worth noting for the 3-session check-in: on this evidence, severe threat isn't threatening HP.
