# Checkpoint 023 — at the survey shaft head: the shaft is in goblin use

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 023`.

- Taken: 2026-11-29T07:42:36Z
- In-world: 18 Arodus -1000 AR, 11:43
- Location: head of Kelda's survey shaft, upper workings of The Long Quiet (about 120 ft below the upper lift-head)
- Session: 1
- Mid-combat: no

## Where we are

Session 1, scene 3. Watch-post fight over (3 rounds). Sentry, commando and one reinforcement dead; one reinforcement fled to the band. Alarm sounded; The Band Roused clock is at 1/4. Shavi is at the junction's gallery mouth with caltrops down; Kelda is 55 ft back in the dark. 160 XP awarded.

## Immediate situation

- Who is present: Shavi Beifong, Kelda Vornshield
- What is about to happen: none

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▱▱` 2/4

## Unresolved threads

- **Kelda's descent** (active) — Talk to Thrain Deepdelve (sister's house, lower terraces) or Dagmar Stonewell (main lift barricade), or go straight up into the abandoned upper workings to Kelda's survey shaft

## Next likely beats

Search the bodies (quickly), regroup with Kelda, then move on toward the survey shaft before the band comes. The clock ticks for each 10 minutes in the upper workings.

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "the-quiet-between-empires",
  "title": "The Quiet Between Empires",
  "created_at": "2026-10-06T20:28:33Z",
  "updated_at": "2026-11-29T07:42:36Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 1,
  "scene_count": 4,
  "checkpoint_counter": 23,
  "last_checkpoint": {
    "id": "023",
    "name": "at the survey shaft head: the shaft is in goblin use",
    "at": "2026-11-29T07:42:36Z",
    "slug": "at-the-survey-shaft-head-the-shaft-is-in-goblin-use"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 18,
    "minute_of_day": 703,
    "elapsed_minutes": 223
  },
  "location": "head of Kelda's survey shaft, upper workings of The Long Quiet (about 120 ft below the upper lift-head)",
  "party": {
    "level": 1,
    "xp": 160,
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
        "current": 31,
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
        "current": 0,
        "max": 1,
        "refocus_available": true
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
      "notes": "Kinetic aura active. Gravity Weapon expired. Focus 0/1, Hero Points 0."
    }
  },
  "clocks": {
    "The Band Roused": {
      "filled": 2,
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
      "lead": "Talk to Thrain Deepdelve (sister's house, lower terraces) or Dagmar Stonewell (main lift barricade), or go straight up into the abandoned upper workings to Kelda's survey shaft"
    }
  },
  "encounter": null,
  "notes": {
    "situation": "Session 1, scene 3. Watch-post fight over (3 rounds). Sentry, commando and one reinforcement dead; one reinforcement fled to the band. Alarm sounded; The Band Roused clock is at 1/4. Shavi is at the junction's gallery mouth with caltrops down; Kelda is 55 ft back in the dark. 160 XP awarded.",
    "next_beats": "Search the bodies (quickly), regroup with Kelda, then move on toward the survey shaft before the band comes. The clock ticks for each 10 minutes in the upper workings.",
    "present": "Shavi Beifong, Kelda Vornshield",
    "pending": "none"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

