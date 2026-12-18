# Checkpoint 005 — session 1: I Want In (closed; campaign inactive)

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign third-beginnings restore 005`.

- Taken: 2026-12-18T20:15:32Z
- In-world: 1 Abadius 4725 AR, 08:35
- Location: Roderic's Cove — the lee of an upturned dory, up the shingle away from the windlass queue
- Session: 1
- Mid-combat: no

## Where we are

Session 1 closed at scene 2 end (campaign set inactive 2026-12-18). Karsa has committed out loud: 'I want in.' Vessa has described the collapse and named the blocking problem: her own 40 seconds of air. The two want different outcomes and both know it.

## Immediate situation

- Who is present: Karsa, Vessa Tarn. The queue and Dorrow are 60-odd feet downslope and out of earshot.
- What is about to happen: Solve Vessa's air before any descent. Options on the table: she waits at the frame; find a way to extend her breath; or Karsa goes alone, which costs the ally and every Heal.

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The waterline falls** `▰▱▱▱▱▱▱` 1/7 — ticks 1 per week

## Unresolved threads

- **Get through the collapse** (active) — The way in is the collapse beside the Sump Door, not the door. Blocker: Vessa has 7 rounds of air and no way to extend it.
- **Who was Roderic, actually** (active) — Dorrow's 200 years is secondhand from a dead man, Old Brannic, about 11 years ago. Karsa can recall nothing from Roderic's supposed century.

## Next likely beats

Karsa may: share the aura finding, Sense Motive the waterline claim, ask about the collapse, or ask why she reported it at all. The clock is now visible to the player.

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "third-beginnings",
  "title": "Third Beginnings",
  "created_at": "2026-09-30T12:41:19Z",
  "updated_at": "2026-12-18T20:15:32Z",
  "transparency": "standard",
  "difficulty_preset": "Standard",
  "session_in_progress": false,
  "session_number": 1,
  "scene_count": 0,
  "checkpoint_counter": 5,
  "last_checkpoint": {
    "id": "005",
    "name": "session 1: I Want In (closed; campaign inactive)",
    "at": "2026-12-18T20:15:32Z",
    "slug": "session-1-i-want-in-closed-campaign-inactive"
  },
  "time": {
    "calendar": "golarion",
    "year": 4725,
    "month": 1,
    "day": 1,
    "minute_of_day": 515,
    "elapsed_minutes": 35
  },
  "location": "Roderic's Cove — the lee of an upturned dory, up the shingle away from the windlass queue",
  "party": {
    "level": 1,
    "xp": 0,
    "gold": {
      "pp": 0,
      "gp": 5,
      "sp": 0,
      "cp": 0
    },
    "stash": []
  },
  "pcs": {
    "karsa": {
      "name": "Karsa",
      "kind": "pc",
      "level": 1,
      "hp": {
        "current": 22,
        "max": 22,
        "temp": 0
      },
      "ac": 18,
      "saves": {
        "fortitude": 8,
        "reflex": 6,
        "will": 8
      },
      "perception": 6,
      "speed": 25,
      "str_mod": 4,
      "hero_points": 0,
      "hero_points_max": 0,
      "focus": {
        "current": 1,
        "max": 1,
        "refocus_available": true
      },
      "spell_slots": {
        "1": {
          "max": 2,
          "used": 0
        }
      },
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
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Steel shield",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Healer's toolkit",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Rope (50 ft)",
          "qty": 3,
          "bulk": "L",
          "kind": "gear",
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
          "name": "Lantern (hooded)",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Oil (pint)",
          "qty": 6,
          "bulk": "-",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Torch",
          "qty": 5,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Flint and steel",
          "qty": 1,
          "bulk": "-",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Chalk (10 pieces)",
          "qty": 1,
          "bulk": "-",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Piton",
          "qty": 10,
          "bulk": "-",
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
          "name": "Rations (1 week)",
          "qty": 2,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Waterskin",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Bedroll",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Sack",
          "qty": 2,
          "bulk": "L",
          "kind": "container",
          "charges": null,
          "level": null
        },
        {
          "name": "Backpack",
          "qty": 1,
          "bulk": "-",
          "kind": "container",
          "charges": null,
          "level": null
        },
        {
          "name": "Diving line and lead weights",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Repair kit",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        }
      ],
      "sheet": "characters/karsa.md",
      "notes": "",
      "divine_font": {
        "spell": "Heal",
        "max": 4,
        "used": 0
      },
      "mythic_points": {
        "current": 3,
        "max": 3,
        "note": "replaces Hero Points entirely — War of Immortals p.76"
      },
      "bulk_bonus": 2,
      "bulk_free": 2
    },
    "vessa-tarn": {
      "name": "Vessa Tarn",
      "kind": "ally",
      "level": 1,
      "hp": {
        "current": 20,
        "max": 20,
        "temp": 0
      },
      "ac": 18,
      "saves": {
        "fortitude": 7,
        "reflex": 9,
        "will": 5
      },
      "perception": 7,
      "speed": 25,
      "str_mod": 1,
      "hero_points": 1,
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
      "items": [
        {
          "name": "Leather armour (worn)",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Shortbow",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Shortsword",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Lantern (hooded)",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Salvage tools",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Arrows (bundle of 10)",
          "qty": 4,
          "bulk": "L",
          "kind": "ammunition",
          "charges": null,
          "level": 0
        },
        {
          "name": "Backpack",
          "qty": 1,
          "bulk": "-",
          "kind": "container",
          "charges": null,
          "level": 0
        }
      ],
      "sheet": "characters/vessa-tarn.md",
      "notes": "",
      "bulk_free": 2,
      "bulk_bonus": 0
    }
  },
  "clocks": {
    "The waterline falls": {
      "filled": 1,
      "segments": 7,
      "ticking": true,
      "rate": "1 per week",
      "note": "The flat waterline across the stairwell behind the Sump Door is dropping. Vessa Tarn has seen it twice and cannot prove it. At full, the last of the lower levels is dry stone. Player-visible: she told Karsa on 1 Abadius 4725 AR. Telegraphed, per the encounter-objective duty.",
      "complete": false
    }
  },
  "quests": {
    "Get through the collapse": {
      "status": "active",
      "lead": "The way in is the collapse beside the Sump Door, not the door. Blocker: Vessa has 7 rounds of air and no way to extend it."
    },
    "Who was Roderic, actually": {
      "status": "active",
      "lead": "Dorrow's 200 years is secondhand from a dead man, Old Brannic, about 11 years ago. Karsa can recall nothing from Roderic's supposed century."
    }
  },
  "encounter": null,
  "notes": {
    "situation": "Session 1 closed at scene 2 end (campaign set inactive 2026-12-18). Karsa has committed out loud: 'I want in.' Vessa has described the collapse and named the blocking problem: her own 40 seconds of air. The two want different outcomes and both know it.",
    "next_beats": "Karsa may: share the aura finding, Sense Motive the waterline claim, ask about the collapse, or ask why she reported it at all. The clock is now visible to the player.",
    "present": "Karsa, Vessa Tarn. The queue and Dorrow are 60-odd feet downslope and out of earshot.",
    "pending": "Solve Vessa's air before any descent. Options on the table: she waits at the frame; find a way to extend her breath; or Karsa goes alone, which costs the ally and every Heal."
  }
}
```
<!-- STATE-SNAPSHOT-END -->

