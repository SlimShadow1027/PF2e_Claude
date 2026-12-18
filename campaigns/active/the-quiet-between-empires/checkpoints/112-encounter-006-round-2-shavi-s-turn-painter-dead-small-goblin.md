# Checkpoint 112 — encounter 006 round 2, Shavi's turn: painter dead, small goblin in the flood, Rurik loose; Shavi 41/56

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 112`.

- Taken: 2026-12-17T01:35:44Z
- In-world: 20 Arodus -1000 AR, 21:50
- Location: a rock perch 20 ft above and 20 ft back from the goblins' lean-to, foot of the drag mark, south bank 200 yd upstream of the bend
- Session: 6
- Mid-combat: yes — The painted man, round 2

## Where we are

20 Arodus -1000 AR, 09:40, in a hidden fold on the south slope above the bend, rested and prepared (Focus 1/1). Armor in Earth and aura down (AC 15). Little Karg fed on grubs, asleep. No goblin trail found on the south slope; a fresh drag mark runs down to the water 200 yd upstream. Brunhild on the north side with Rurik's box and Shavi's toolkit. The Hunt for the Heir 4/6.

## Immediate situation

- Who is present: Shavi Beifong, Little Karg, Vesta Copperlode, 4 train crew, the lift-head hoistman
- What is about to happen: Hero Points 0 until next session. Grubs ~1 day; three pika; soured curd. Bows in the cleft below the long cut. Lantern pint about half used.

## Encounter tracker at this moment

```
The painted man — round 2, objective: Get Rurik out alive. The snatch team wants him as a mouth that talks: if a goblin gets him 60 ft off into the dark along the water, he's gone. Kill or rout the three, or make them let him go.

   combatant              init           HP act   MAP rxn  pos   conditions
→  Shavi Beifong            20        41/56 ◆◆◆     0 yes  east end of the perch, 20 ft up; Stepping Stones steps on the face (15 ft to 5 ft up) and two disks across the scree toward the lean-to (until end of her next turn) 
   Goblin Commando          18        18/18 ◆◆◆     0 yes  edge of the firelight, 20 ft downstream of the lean-to at the water; ~40 ft from Shavi 
   Goblin Warrior A (painter; Shavi's prey once marked)    7          0/0 ◆◆◆     0 yes  DEAD under the lean-to (blast through the chest, round 1) 
   Goblin Warrior B (Weak, surplus over the crowd cap)    7          0/0 ◆◆◆     0 yes  GONE: shouldered into the flood by Rurik, swept away into the dark (round 1) 
   Rurik Grimvault (bound captive)    -          0/0 ◆◆◆     0 yes  on his feet at the water's edge by the lean-to, hands still bound behind; legs free 
```

## Active conditions and effects

- none

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▰▱` 3/4
- **The Hunt for the Heir** `▰▰▰▰▱▱` 4/6

## Unresolved threads

- **Orik Hammerfast** (dormant) — Taken east from the seal. Shavi is banished from the worked and lower levels; the dead upper workings (Kelda's shaft) are excepted. The band sealed the upper adit from inside. Wakes if Shavi returns or word comes from Sigrun, Thrain or Kelda.
- **Vesta Copperlode's road** (active) — Vesta's unfinished offer stands. Her ore is in the hold's keeping and still has to go down the road. Shavi left the lift-head without a word on 19 Arodus.
- **The herder of the high grazing** (active) — Still unreported. The herder is dead in the burnt shieling a mile above the high grazing; 56 goats loose. Shavi is now on the south side of the flooded stream.

## Next likely beats

Session 6 opens at 09:40 on 20 Arodus -1000 AR in a hidden bracken fold on the south slope above the bend, Shavi rested and prepared (Focus 1/1, Hero Points refresh to 1), Little Karg fed and dressed. The open decision is what to do with the infant: keep, leave for the band, trade (Brunhild wants it to ransom Rurik), Kelda, Karg and Sszarn, or out of the valley. Rurik's mark points south: three goblins, no trail. A drag mark runs into the stream 200 yd upstream. Brunhild holds the Vornshield toolkit on the north side. Stream in flood. Hunt for the Heir 4/6. Difficulty check-in due after session 6 (player named untrained social skills).

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "the-quiet-between-empires",
  "title": "The Quiet Between Empires",
  "created_at": "2026-10-06T20:28:33Z",
  "updated_at": "2026-12-17T01:35:44Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 6,
  "scene_count": 4,
  "checkpoint_counter": 112,
  "last_checkpoint": {
    "id": "112",
    "name": "encounter 006 round 2, Shavi's turn: painter dead, small goblin in the flood, Rurik loose; Shavi 41/56",
    "at": "2026-12-17T01:35:44Z",
    "slug": "encounter-006-round-2-shavi-s-turn-painter-dead-small-goblin"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 20,
    "minute_of_day": 1310,
    "elapsed_minutes": 3710
  },
  "location": "a rock perch 20 ft above and 20 ft back from the goblins' lean-to, foot of the drag mark, south bank 200 yd upstream of the bend",
  "party": {
    "level": 2,
    "xp": 280,
    "gold": {
      "pp": 0,
      "gp": 26,
      "sp": 8,
      "cp": 7
    },
    "stash": []
  },
  "pcs": {
    "kelda-vornshield": {
      "name": "Kelda Vornshield",
      "kind": "sidekick",
      "level": 2,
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
      "level": 2,
      "hp": {
        "current": 41,
        "max": 56,
        "temp": 0
      },
      "ac": 19,
      "saves": {
        "fortitude": 10,
        "reflex": 7,
        "will": 6
      },
      "perception": 8,
      "speed": 25,
      "str_mod": 4,
      "hero_points": 1,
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
          "qty": 9,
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
          "name": "Caltrops",
          "qty": 1,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Breastplate (carried, not worn)",
          "qty": 1,
          "bulk": "2",
          "kind": "permanent",
          "charges": null,
          "level": null
        },
        {
          "name": "Goblin hook-knife (cut four ox-traces at one height)",
          "qty": 1,
          "bulk": "L",
          "kind": "permanent",
          "charges": null,
          "level": null
        },
        {
          "name": "Arrows ×11 (goblin, crow-fletched; 10+ arrows = L)",
          "qty": 1,
          "bulk": "0.1",
          "kind": "ammunition",
          "charges": null,
          "level": null
        },
        {
          "name": "Hook-knife, second (goblin; for sale)",
          "qty": 1,
          "bulk": "0.1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Rations (Adventurer's Pack; ~12 days left, GM estimate: 2 weeks less days eaten from stores)",
          "qty": 1,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Torches (Adventurer's Pack)",
          "qty": 5,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Flint and steel (Adventurer's Pack)",
          "qty": 1,
          "bulk": "-",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Bedroll (Adventurer's Pack)",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Rope, 50 ft (Adventurer's Pack)",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Chalk (Adventurer's Pack)",
          "qty": 10,
          "bulk": "-",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Soap (Adventurer's Pack)",
          "qty": 1,
          "bulk": "-",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Forage rations (self, ~1 day; the rest fouled by the rotten pika)",
          "qty": 1,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Rurik's crock, holding ~2 pints of snowmelt (stoppered with a twist of rag)",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Waterskin (split seam tied off below; holds Rurik's coarse salt)",
          "qty": 1,
          "bulk": "L",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Dry bracken and heather stems (half an armful left, fuel)",
          "qty": 1,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Gut-bladder of goat's-milk curd (a mouthful or two left; band tally-knot)",
          "qty": 1,
          "bulk": "0",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Grubs and ant brood (belt pouch, ~half a day for the infant)",
          "qty": 1,
          "bulk": "0",
          "kind": "consumable",
          "charges": null,
          "level": null
        }
      ],
      "sheet": "characters/shavi-beifong.md",
      "notes": "Level 2. Breastplate CARRIED, not worn. Armor in Earth UP from 21:50 (lasts 10 minutes, Rage of Elements p.26): AC 19, Speed 20, stone shield H4 32/32 BT 16 (not raised); Shield Block only with the stone shield. Kinetic aura UP (Channel Elements 21:50). Gravity Weapon cast 21:50 (1 minute; +2 status damage to the first Weapon Infusion blast each round). Out of armour AC 15. No healer's toolkit (left with Brunhild Ironbraid). Banished from the worked and lower levels of The Long Quiet. Languages include Goblin. Little Karg CACHED under earth (Base Kinesis) near the rib vantage, with a grub, trail marked for Shavi alone. Mythic held."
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
    },
    "The Hunt for the Heir": {
      "filled": 4,
      "segments": 6,
      "ticking": false,
      "rate": null,
      "note": "the band is out of the dead workings by a second way, searching down the valley for the boss's infant heir; fills = they find who has it",
      "complete": false
    }
  },
  "quests": {
    "Kelda's descent": {
      "status": "completed",
      "lead": "Completed 19 Arodus: Kelda paid 16 gp and gave the healer's toolkit; she waits at Emberhand's for her satchel."
    },
    "Orik Hammerfast": {
      "status": "dormant",
      "lead": "Taken east from the seal. Shavi is banished from the worked and lower levels; the dead upper workings (Kelda's shaft) are excepted. The band sealed the upper adit from inside. Wakes if Shavi returns or word comes from Sigrun, Thrain or Kelda."
    },
    "Vesta Copperlode's road": {
      "status": "active",
      "lead": "Vesta's unfinished offer stands. Her ore is in the hold's keeping and still has to go down the road. Shavi left the lift-head without a word on 19 Arodus."
    },
    "The herder of the high grazing": {
      "status": "active",
      "lead": "Still unreported. The herder is dead in the burnt shieling a mile above the high grazing; 56 goats loose. Shavi is now on the south side of the flooded stream."
    }
  },
  "encounter": {
    "name": "The painted man",
    "objective": "Get Rurik out alive. The snatch team wants him as a mouth that talks: if a goblin gets him 60 ft off into the dark along the water, he's gone. Kill or rout the three, or make them let him go.",
    "map": null,
    "round": 2,
    "turn_index": 0,
    "started_at": "2026-12-16T21:39:24Z",
    "combatants": [
      {
        "id": "shavi-beifong",
        "name": "Shavi Beifong",
        "side": "party",
        "ref": "shavi-beifong",
        "initiative": 20,
        "initiative_natural": null,
        "hp": null,
        "conditions": null,
        "dying": null,
        "actions_remaining": 3,
        "actions_spent": 0,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "east end of the perch, 20 ft up; Stepping Stones steps on the face (15 ft to 5 ft up) and two disks across the scree toward the lean-to (until end of her next turn)",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": null,
        "notes": "",
        "defeated": false
      },
      {
        "id": "goblin-commando",
        "name": "Goblin Commando",
        "side": "adversary",
        "ref": null,
        "initiative": 18,
        "initiative_natural": null,
        "hp": {
          "current": 18,
          "max": 18,
          "temp": 0
        },
        "conditions": [],
        "dying": 0,
        "actions_remaining": 3,
        "actions_spent": 0,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "edge of the firelight, 20 ft downstream of the lean-to at the water; ~40 ft from Shavi",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": 1,
        "notes": "Monster Core p.174; horsechopper reach 10, shortbow +8",
        "defeated": false
      },
      {
        "id": "goblin-warrior-a-painter-shavi-s-prey-once-marked",
        "name": "Goblin Warrior A (painter; Shavi's prey once marked)",
        "side": "adversary",
        "ref": null,
        "initiative": 7,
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
        "position": "DEAD under the lean-to (blast through the chest, round 1)",
        "squad": "warriors",
        "persistent": [],
        "sustained": [],
        "level": -1,
        "notes": "true minion: drops to any solid hit",
        "defeated": false
      },
      {
        "id": "goblin-warrior-b-weak-surplus-over-the-crowd-cap",
        "name": "Goblin Warrior B (Weak, surplus over the crowd cap)",
        "side": "adversary",
        "ref": null,
        "initiative": 7,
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
        "position": "GONE: shouldered into the flood by Rurik, swept away into the dark (round 1)",
        "squad": "warriors",
        "persistent": [],
        "sustained": [],
        "level": -2,
        "notes": "Weak (Monster Core p.6): -2 attack/AC/saves/Perception, -2 damage; true minion",
        "defeated": false
      },
      {
        "id": "rurik-grimvault-bound-captive",
        "name": "Rurik Grimvault (bound captive)",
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
        "position": "on his feet at the water's edge by the lean-to, hands still bound behind; legs free",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": null,
        "notes": "hands bound behind; not acting",
        "defeated": false
      }
    ],
    "log": [],
    "telegraphed": true,
    "telegraph_text": "The painter is at Rurik's shoulder with a knife on its belt; the commando's horsechopper reaches 10 ft and the water's edge runs off into the dark downstream."
  },
  "notes": {
    "situation": "20 Arodus -1000 AR, 09:40, in a hidden fold on the south slope above the bend, rested and prepared (Focus 1/1). Armor in Earth and aura down (AC 15). Little Karg fed on grubs, asleep. No goblin trail found on the south slope; a fresh drag mark runs down to the water 200 yd upstream. Brunhild on the north side with Rurik's box and Shavi's toolkit. The Hunt for the Heir 4/6.",
    "next_beats": "Session 6 opens at 09:40 on 20 Arodus -1000 AR in a hidden bracken fold on the south slope above the bend, Shavi rested and prepared (Focus 1/1, Hero Points refresh to 1), Little Karg fed and dressed. The open decision is what to do with the infant: keep, leave for the band, trade (Brunhild wants it to ransom Rurik), Kelda, Karg and Sszarn, or out of the valley. Rurik's mark points south: three goblins, no trail. A drag mark runs into the stream 200 yd upstream. Brunhild holds the Vornshield toolkit on the north side. Stream in flood. Hunt for the Heir 4/6. Difficulty check-in due after session 6 (player named untrained social skills).",
    "present": "Shavi Beifong, Little Karg, Vesta Copperlode, 4 train crew, the lift-head hoistman",
    "pending": "Hero Points 0 until next session. Grubs ~1 day; three pika; soured curd. Bows in the cleft below the long cut. Lantern pint about half used."
  }
}
```
<!-- STATE-SNAPSHOT-END -->

