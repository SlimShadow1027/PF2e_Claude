# Checkpoint 049 — Dagmar's guardroom: Make an Impression crit-fails; ordered into the powder store

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 049`.

- Taken: 2026-12-02T20:17:59Z
- In-world: 18 Arodus -1000 AR, 15:22
- Location: Dagmar Stonewell's post at the main-lift barricade, lowest worked level of The Long Quiet
- Session: 2
- Mid-combat: no

## Where we are

Session 2, scene 3. Dagmar's guardroom, 15:22 on 18 Arodus. Shavi's Make an Impression critically failed; Dagmar (hostile) ordered Shavi and Kelda shut in the powder store and Kelda's satchel taken until the clan elders hear of it. Guards are laying hands on them. Thrain heard Orik is alive: 'The count's still going.'

## Immediate situation

- Who is present: Shavi Beifong, Kelda Vornshield, Dagmar Stonewell, Sigrun Truehammer, Thrain Deepdelve, Astrid Orebound, Dagmar's guards
- What is about to happen: none

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▰▱` 3/4

## Unresolved threads

- **Kelda's descent** (active) — The deep cut is reached and Kelda's notes are corrected. She now wants up at once, out through the fourth-landing vent and Sigrun's level to Dagmar, to have the lower workings cleared. Pay: 15 gp on return to the surface alive.
- **Orik Hammerfast** (active) — Given up to the goblin escort at the seal, ~12:54, alive; taken east along the survey gallery. Shavi means to come back for him once Kelda's business is done and he is stronger.

## Next likely beats

Kelda wants to climb to the fourth landing and go out through the vent to Sigrun and Dagmar. Dagmar's guards reach the vent at about 18:00 (GM-side, CANON 81). The Band Roused is 3/4 if they use the upper workings instead. Orik was taken east; Shavi means to come back for him. Milestone: level 2 at the end of session 2.

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "the-quiet-between-empires",
  "title": "The Quiet Between Empires",
  "created_at": "2026-10-06T20:28:33Z",
  "updated_at": "2026-12-02T20:17:59Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 2,
  "scene_count": 3,
  "checkpoint_counter": 49,
  "last_checkpoint": {
    "id": "049",
    "name": "Dagmar's guardroom: Make an Impression crit-fails; ordered into the powder store",
    "at": "2026-12-02T20:17:59Z",
    "slug": "dagmar-s-guardroom-make-an-impression-crit-fails-ordered-int"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 18,
    "minute_of_day": 922,
    "elapsed_minutes": 442
  },
  "location": "Dagmar Stonewell's post at the main-lift barricade, lowest worked level of The Long Quiet",
  "party": {
    "level": 1,
    "xp": 190,
    "gold": {
      "pp": 0,
      "gp": 2,
      "sp": 2,
      "cp": 7
    },
    "stash": []
  },
  "pcs": {
    "kelda-vornshield": {
      "name": "Kelda Vornshield",
      "kind": "sidekick",
      "level": -1,
      "hp": {
        "current": 13,
        "max": 13,
        "temp": 0
      },
      "ac": 13,
      "saves": {
        "fortitude": 3,
        "reflex": 5,
        "will": 9
      },
      "perception": 7,
      "speed": 20,
      "str_mod": 0,
      "hero_points": 0,
      "hero_points_max": 3,
      "focus": {
        "current": 0,
        "max": 0,
        "refocus_available": true
      },
      "spell_slots": {},
      "conditions": [],
      "dying": 0,
      "wounded": 0,
      "doomed": 0,
      "dying_max": 4,
      "persistent": [],
      "items": [],
      "sheet": "npcs/kelda-vornshield.md",
      "notes": ""
    },
    "shavi-beifong": {
      "name": "Shavi Beifong",
      "kind": "pc",
      "level": 1,
      "hp": {
        "current": 24,
        "max": 31,
        "temp": 0
      },
      "ac": 18,
      "saves": {
        "fortitude": 9,
        "reflex": 6,
        "will": 4
      },
      "perception": 6,
      "speed": 25,
      "str_mod": 4,
      "hero_points": 0,
      "hero_points_max": 3,
      "focus": {
        "current": 1,
        "max": 1,
        "refocus_available": false
      },
      "spell_slots": {},
      "conditions": [],
      "dying": 0,
      "wounded": 0,
      "doomed": 0,
      "dying_max": 4,
      "persistent": [],
      "items": [
        {
          "name": "Breastplate (worn)",
          "qty": 1,
          "bulk": "2",
          "kind": "permanent",
          "charges": null,
          "level": null
        },
        {
          "name": "Wooden shield",
          "qty": 1,
          "bulk": "1",
          "kind": "permanent",
          "charges": null,
          "level": null
        },
        {
          "name": "Adventurer's Pack",
          "qty": 1,
          "bulk": "1",
          "kind": "container",
          "charges": null,
          "level": null
        },
        {
          "name": "Hooded lantern",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Oil (pint)",
          "qty": 5,
          "bulk": "-",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Climbing kit",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Grappling hook",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Crowbar",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Signal whistle",
          "qty": 1,
          "bulk": "-",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Healer's toolkit (bought by Kelda, lent to Shavi)",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": 0
        },
        {
          "name": "Caltrops",
          "qty": 1,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Necklace of dwarven teeth (from the goblin commando)",
          "qty": 1,
          "bulk": "-",
          "kind": "gear",
          "charges": null,
          "level": null
        }
      ],
      "sheet": "characters/shavi-beifong.md",
      "notes": "Kinetic aura active. Gravity Weapon expired (12:54). Treat Wounds for a full hour 12:54-13:54 (2d8 = 11, doubled to 22). Treat Wounds immunity ends 13:54."
    }
  },
  "clocks": {
    "The Band Roused": {
      "filled": 3,
      "segments": 4,
      "ticking": false,
      "rate": null,
      "note": "goblin band alerted; fills = war party hunts the intruders",
      "complete": false
    }
  },
  "quests": {
    "Kelda's descent": {
      "status": "active",
      "lead": "The deep cut is reached and Kelda's notes are corrected. She now wants up at once, out through the fourth-landing vent and Sigrun's level to Dagmar, to have the lower workings cleared. Pay: 15 gp on return to the surface alive."
    },
    "Orik Hammerfast": {
      "status": "active",
      "lead": "Given up to the goblin escort at the seal, ~12:54, alive; taken east along the survey gallery. Shavi means to come back for him once Kelda's business is done and he is stronger."
    }
  },
  "encounter": null,
  "notes": {
    "situation": "Session 2, scene 3. Dagmar's guardroom, 15:22 on 18 Arodus. Shavi's Make an Impression critically failed; Dagmar (hostile) ordered Shavi and Kelda shut in the powder store and Kelda's satchel taken until the clan elders hear of it. Guards are laying hands on them. Thrain heard Orik is alive: 'The count's still going.'",
    "next_beats": "Kelda wants to climb to the fourth landing and go out through the vent to Sigrun and Dagmar. Dagmar's guards reach the vent at about 18:00 (GM-side, CANON 81). The Band Roused is 3/4 if they use the upper workings instead. Orik was taken east; Shavi means to come back for him. Milestone: level 2 at the end of session 2.",
    "present": "Shavi Beifong, Kelda Vornshield, Dagmar Stonewell, Sigrun Truehammer, Thrain Deepdelve, Astrid Orebound, Dagmar's guards",
    "pending": "none"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

