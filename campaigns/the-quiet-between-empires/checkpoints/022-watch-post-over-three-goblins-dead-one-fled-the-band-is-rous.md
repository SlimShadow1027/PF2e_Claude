# Checkpoint 022 — watch post over: three goblins dead, one fled; the band is roused

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 022`.

- Taken: 2026-11-29T05:05:11Z
- In-world: 18 Arodus -1000 AR, 11:26
- Location: the upper workings of The Long Quiet, just inside the adit by the abandoned upper lift-head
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

- **The Band Roused** `▰▱▱▱` 1/4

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
  "updated_at": "2026-11-29T05:05:11Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 1,
  "scene_count": 3,
  "checkpoint_counter": 22,
  "last_checkpoint": {
    "id": "022",
    "name": "watch post over: three goblins dead, one fled; the band is roused",
    "at": "2026-11-29T05:05:11Z",
    "slug": "watch-post-over-three-goblins-dead-one-fled-the-band-is-rous"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 18,
    "minute_of_day": 686,
    "elapsed_minutes": 206
  },
  "location": "the upper workings of The Long Quiet, just inside the adit by the abandoned upper lift-head",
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
        }
      ],
      "sheet": "characters/shavi-beifong.md",
      "notes": "Gravity Weapon active (~7 rounds / under a minute left). Kinetic aura active. Focus 0, Hero Points 0."
    }
  },
  "clocks": {
    "The Band Roused": {
      "filled": 1,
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

