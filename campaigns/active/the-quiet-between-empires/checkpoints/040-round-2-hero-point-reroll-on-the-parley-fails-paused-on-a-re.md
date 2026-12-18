# Checkpoint 040 — round 2: Hero Point reroll on the parley fails; paused on a readied-blast ruling

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 040`.

- Taken: 2026-12-02T04:27:57Z
- In-world: 18 Arodus -1000 AR, 12:52
- Location: bottom of Kelda's survey shaft: the survey gallery beside the seal of the deep cut (about 500 ft below the shaft head)
- Session: 2
- Mid-combat: yes — The searchers at the seal, round 2

## Where we are

Session 2 open. Bottom of the survey shaft, 12:52 on 18 Arodus. Orik Hammerfast has just walked out of the dark from the east, bound with chewed goblin cord, counting paces (his count matches Thrain's), asking if it's still the same shift. Kelda's hand is raised to make the sign at the seal.

## Immediate situation

- Who is present: Shavi Beifong, Kelda Vornshield, Orik Hammerfast
- What is about to happen: Paused before the commando's round-2 turn: GM error. The readied blast cannot be infused off-turn (30 ft range; goblins at 70 and 80 ft). Player offered: keep the Ready, or redo those 2 actions. Diplomacy (failed twice), Raise a Shield and the Hero Point spend all stand.

## Encounter tracker at this moment

```
The searchers at the seal — round 2, objective: Keep Orik: the goblins win if they drag him 60 ft east of the seal into the dark. If a goblin climbs the ladder out of sight, the band hears (The Band Roused +1).
map: maps/survey-gallery.md

   combatant              init           HP act   MAP rxn  pos   conditions
   Goblin Warrior           25          6/6 ◇◇◇     0 yes  T1    
   Kelda Vornshield         20        13/13 ◆◆◇     0 yes  C2    
→  Shavi Beifong            19        10/31 ◇◇◇     0 yes  D2    
   Goblin Commando          12        18/18 ◇◇◇     0 yes  R1    
   Orik Hammerfast           -          0/0 ◆◆◆     0 yes  C1    
```

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▰▱` 3/4

## Unresolved threads

- **Kelda's descent** (active) — Open the seal of the deep cut (Kelda knows the sign). The goblin path east leads toward the impossible gallery.
- **Orik Hammerfast** (active) — Found alive by the seal, 18 Arodus 12:52, counting. Get him to safety and back to Sigrun or Thrain, and find out why the goblins were taking him up the shaft.

## Next likely beats

Play Orik, mid-moment. The player's stated intent is to open the seal. Dagmar learns at about 18:00. The Band Roused is at 3/4. Milestone advancement: level 2 at the end of session 2. Off-screen prep: gm-private/prep/001-2026-11-30.md.

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "the-quiet-between-empires",
  "title": "The Quiet Between Empires",
  "created_at": "2026-10-06T20:28:33Z",
  "updated_at": "2026-12-02T04:27:57Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 2,
  "scene_count": 1,
  "checkpoint_counter": 40,
  "last_checkpoint": {
    "id": "040",
    "name": "round 2: Hero Point reroll on the parley fails; paused on a readied-blast ruling",
    "at": "2026-12-02T04:27:57Z",
    "slug": "round-2-hero-point-reroll-on-the-parley-fails-paused-on-a-re"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 18,
    "minute_of_day": 772,
    "elapsed_minutes": 292
  },
  "location": "bottom of Kelda's survey shaft: the survey gallery beside the seal of the deep cut (about 500 ft below the shaft head)",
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
        "current": 10,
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
      "notes": "Kinetic aura active. Gravity Weapon active from 12:53 (1 minute = 10 rounds; first Weapon Infusion blast each round +2 status damage, house rule). Shield lowered at the start of round-1 turn."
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
      "lead": "Open the seal of the deep cut (Kelda knows the sign). The goblin path east leads toward the impossible gallery."
    },
    "Orik Hammerfast": {
      "status": "active",
      "lead": "Found alive by the seal, 18 Arodus 12:52, counting. Get him to safety and back to Sigrun or Thrain, and find out why the goblins were taking him up the shaft."
    }
  },
  "encounter": {
    "name": "The searchers at the seal",
    "objective": "Keep Orik: the goblins win if they drag him 60 ft east of the seal into the dark. If a goblin climbs the ladder out of sight, the band hears (The Band Roused +1).",
    "map": "survey-gallery",
    "round": 2,
    "turn_index": 2,
    "started_at": "2026-12-01T15:51:02Z",
    "combatants": [
      {
        "id": "warrior",
        "name": "Goblin Warrior",
        "side": "adversary",
        "ref": null,
        "initiative": 25,
        "initiative_natural": null,
        "hp": {
          "current": 6,
          "max": 6,
          "temp": 0
        },
        "conditions": [],
        "dying": 0,
        "actions_remaining": 0,
        "actions_spent": 3,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "T1",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": -1,
        "notes": "Monster Core p.174. HIDDEN from Shavi at T1 (Sneak failed 15 vs DC 16, round 2); observed by Kelda",
        "defeated": false
      },
      {
        "id": "kelda",
        "name": "Kelda Vornshield",
        "side": "party",
        "ref": "kelda-vornshield",
        "initiative": 20,
        "initiative_natural": null,
        "hp": null,
        "conditions": null,
        "dying": null,
        "actions_remaining": 2,
        "actions_spent": 1,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "C2",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": null,
        "notes": "",
        "defeated": false
      },
      {
        "id": "shavi",
        "name": "Shavi Beifong",
        "side": "party",
        "ref": "shavi-beifong",
        "initiative": 19,
        "initiative_natural": null,
        "hp": null,
        "conditions": null,
        "dying": null,
        "actions_remaining": 0,
        "actions_spent": 3,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "D2",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": null,
        "notes": "Delayed in round 1 (21 -> 19). Hunting: goblin commando. Round 2: Diplomacy parley failed (6, Hero Point reroll 12, vs DC 13); Raise a Shield via the Versatile Action (AC 20 until start of next turn); READIED one-action Elemental Blast on a goblin attack. NOTE: Weapon Infusion has no trigger, so it cannot be used off-turn; the readied blast is uninfused, 30 ft range. GM missed this at declaration; player offered a redo of the 2 Ready actions.",
        "defeated": false
      },
      {
        "id": "commando",
        "name": "Goblin Commando",
        "side": "adversary",
        "ref": null,
        "initiative": 12,
        "initiative_natural": null,
        "hp": {
          "current": 18,
          "max": 18,
          "temp": 0
        },
        "conditions": [],
        "dying": 0,
        "actions_remaining": 0,
        "actions_spent": 3,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "R1",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": 1,
        "notes": "Monster Core p.174. HIDDEN from Shavi at R1 (Kelda's Point Out, round 2); observed by Kelda",
        "defeated": false
      },
      {
        "id": "orik",
        "name": "Orik Hammerfast",
        "side": "neutral",
        "ref": null,
        "initiative": null,
        "initiative_natural": null,
        "hp": {
          "current": 0,
          "max": 0,
          "temp": 0
        },
        "conditions": [],
        "dying": 0,
        "actions_remaining": 3,
        "actions_spent": 0,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "C1",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": null,
        "notes": "non-combatant; the objective",
        "defeated": false
      }
    ],
    "log": [],
    "telegraphed": true,
    "telegraph_text": "Orik: 'They'll want me back. They were taking me up to the old one.' The goblin ladder hangs at the shaft bottom, and the band is above it."
  },
  "notes": {
    "situation": "Session 2 open. Bottom of the survey shaft, 12:52 on 18 Arodus. Orik Hammerfast has just walked out of the dark from the east, bound with chewed goblin cord, counting paces (his count matches Thrain's), asking if it's still the same shift. Kelda's hand is raised to make the sign at the seal.",
    "next_beats": "Play Orik, mid-moment. The player's stated intent is to open the seal. Dagmar learns at about 18:00. The Band Roused is at 3/4. Milestone advancement: level 2 at the end of session 2. Off-screen prep: gm-private/prep/001-2026-11-30.md.",
    "present": "Shavi Beifong, Kelda Vornshield, Orik Hammerfast",
    "pending": "Paused before the commando's round-2 turn: GM error. The readied blast cannot be infused off-turn (30 ft range; goblins at 70 and 80 ft). Player offered: keep the Ready, or redo those 2 actions. Diplomacy (failed twice), Raise a Shield and the Hero Point spend all stand."
  }
}
```
<!-- STATE-SNAPSHOT-END -->

