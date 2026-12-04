# Checkpoint 050 — session 2: The Seal and the Warden

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 050`.

- Taken: 2026-12-02T21:07:28Z
- In-world: 18 Arodus -1000 AR, 15:25
- Location: the powder store off Dagmar Stonewell's guardroom, at the main-lift barricade on the lowest worked level of The Long Quiet (about 600 ft down)
- Session: 2
- Mid-combat: no

## Where we are

Session 2 ended. The powder store off Dagmar's guardroom at the main lift, 15:25 on 18 Arodus. Shavi and Kelda are held there on Dagmar's order until the clan elders hear of it; Kelda's satchel is confiscated. Shavi 24/31, Focus 1/1, Hero Points 0. Orik is alive in goblin hands, taken east. Thrain and Astrid are at the barricade; Sigrun gave Shavi a look.

## Immediate situation

- Who is present: Shavi Beifong, Kelda Vornshield
- What is about to happen: none

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▰▱` 3/4

## Unresolved threads

- **Kelda's descent** (active) — Done in substance: the deep cut was reached and Kelda corrected her notes. She and Shavi are held in Dagmar's powder store; her satchel is confiscated. She means to tell the warden what the map shows. Pay due on return to the surface alive: 15 gp plus 5 sp a day.
- **Orik Hammerfast** (active) — Surrendered to the goblin escort at the seal ~12:54, alive; taken east along the survey gallery toward the impossible gallery. Thrain: 'The count's still going.' Shavi means to go back for him after resting. Dagmar wants the clan elders to give leave.

## Next likely beats

Level 2 is due (milestone, end of session 2): run /levelup at the top of session 3, before play. Then the long rest in the powder store, unless something interrupts it. Who sees reason first: Sigrun, Thrain, Astrid, or the elders? Kelda has not yet told the full map reading. The Band Roused is 3/4. Dagmar's vent guards (CANON 81) are moot now.

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "the-quiet-between-empires",
  "title": "The Quiet Between Empires",
  "created_at": "2026-10-06T20:28:33Z",
  "updated_at": "2026-12-02T21:07:28Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": false,
  "session_number": 2,
  "scene_count": 3,
  "checkpoint_counter": 50,
  "last_checkpoint": {
    "id": "050",
    "name": "session 2: The Seal and the Warden",
    "at": "2026-12-02T21:07:28Z",
    "slug": "session-2-the-seal-and-the-warden"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 18,
    "minute_of_day": 925,
    "elapsed_minutes": 445
  },
  "location": "the powder store off Dagmar Stonewell's guardroom, at the main-lift barricade on the lowest worked level of The Long Quiet (about 600 ft down)",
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
      "lead": "Done in substance: the deep cut was reached and Kelda corrected her notes. She and Shavi are held in Dagmar's powder store; her satchel is confiscated. She means to tell the warden what the map shows. Pay due on return to the surface alive: 15 gp plus 5 sp a day."
    },
    "Orik Hammerfast": {
      "status": "active",
      "lead": "Surrendered to the goblin escort at the seal ~12:54, alive; taken east along the survey gallery toward the impossible gallery. Thrain: 'The count's still going.' Shavi means to go back for him after resting. Dagmar wants the clan elders to give leave."
    }
  },
  "encounter": null,
  "notes": {
    "situation": "Session 2 ended. The powder store off Dagmar's guardroom at the main lift, 15:25 on 18 Arodus. Shavi and Kelda are held there on Dagmar's order until the clan elders hear of it; Kelda's satchel is confiscated. Shavi 24/31, Focus 1/1, Hero Points 0. Orik is alive in goblin hands, taken east. Thrain and Astrid are at the barricade; Sigrun gave Shavi a look.",
    "next_beats": "Level 2 is due (milestone, end of session 2): run /levelup at the top of session 3, before play. Then the long rest in the powder store, unless something interrupts it. Who sees reason first: Sigrun, Thrain, Astrid, or the elders? Kelda has not yet told the full map reading. The Band Roused is 3/4. Dagmar's vent guards (CANON 81) are moot now.",
    "present": "Shavi Beifong, Kelda Vornshield",
    "pending": "none"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

