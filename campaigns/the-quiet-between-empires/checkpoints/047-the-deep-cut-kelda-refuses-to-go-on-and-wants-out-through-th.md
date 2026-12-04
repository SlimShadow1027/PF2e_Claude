# Checkpoint 047 — the deep cut: Kelda refuses to go on and wants out through the warden's mine

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 047`.

- Taken: 2026-12-02T17:14:40Z
- In-world: 18 Arodus -1000 AR, 14:05
- Location: the deep cut, behind the opened seal, at the bottom of Kelda's survey shaft (about 500 ft below the shaft head)
- Session: 2
- Mid-combat: no

## Where we are

Session 2, scene 2. The deep cut, 14:05 on 18 Arodus. Kelda has told Shavi how Thorn Vigil died: 'mislaid'. The wall marks are a map she copied upside down. Shavi 24/31, Focus 1/1 (refocused). Shavi intends to come back for Orik later.

## Immediate situation

- Who is present: Shavi Beifong, Kelda Vornshield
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
  "updated_at": "2026-12-02T17:14:40Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 2,
  "scene_count": 2,
  "checkpoint_counter": 47,
  "last_checkpoint": {
    "id": "047",
    "name": "the deep cut: Kelda refuses to go on and wants out through the warden's mine",
    "at": "2026-12-02T17:14:40Z",
    "slug": "the-deep-cut-kelda-refuses-to-go-on-and-wants-out-through-th"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 18,
    "minute_of_day": 845,
    "elapsed_minutes": 365
  },
  "location": "the deep cut, behind the opened seal, at the bottom of Kelda's survey shaft (about 500 ft below the shaft head)",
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
    "situation": "Session 2, scene 2. The deep cut, 14:05 on 18 Arodus. Kelda has told Shavi how Thorn Vigil died: 'mislaid'. The wall marks are a map she copied upside down. Shavi 24/31, Focus 1/1 (refocused). Shavi intends to come back for Orik later.",
    "next_beats": "Kelda wants to climb to the fourth landing and go out through the vent to Sigrun and Dagmar. Dagmar's guards reach the vent at about 18:00 (GM-side, CANON 81). The Band Roused is 3/4 if they use the upper workings instead. Orik was taken east; Shavi means to come back for him. Milestone: level 2 at the end of session 2.",
    "present": "Shavi Beifong, Kelda Vornshield",
    "pending": "none"
  }
}
```
<!-- STATE-SNAPSHOT-END -->

