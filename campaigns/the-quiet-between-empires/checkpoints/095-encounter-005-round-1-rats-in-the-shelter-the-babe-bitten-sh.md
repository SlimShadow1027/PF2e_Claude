# Checkpoint 095 — encounter 005 round 1: rats in the shelter, the babe bitten, Shavi woken prone and unarmoured, her turn

**Immutable.** Never edit a past checkpoint. Restore it with `python3 tools/state.py --campaign the-quiet-between-empires restore 095`.

- Taken: 2026-12-16T13:05:01Z
- In-world: 20 Arodus -1000 AR, 01:30
- Location: the stream bank below the long cut, at Little Karg's cache, by hooded lantern
- Session: 5
- Mid-combat: yes — Rats in the shelter, round 1

## Where we are

19 Arodus -1000 AR, 22:51, the stream bank below the long cut, at Little Karg's cache, by hooded lantern. Back from the bend with Rurik's manifest-box (locked), a salt crock and ~6 lb of ox forequarter meat. Two ravens on the cache slab; Little Karg inside, sick on the sour milk since ~21:46. Plan: long rest nearby. Stream rises over the low path ~01:30.

## Immediate situation

- Who is present: Shavi Beifong, Little Karg, Vesta Copperlode, 4 train crew, the lift-head hoistman
- What is about to happen: Lantern out ~23:05 (first pint about half burned). Long rest from 23:10 interrupted at 01:30 by encounter 005. Little Karg bitten: putrid plague exposure, resolve by oracle (CANON 272). Rurik's mark: 3 goblins, south over the stream. Ox meat: raw until ~noon 20 Arodus, salt in daylight.

## Encounter tracker at this moment

```
Rats in the shelter — round 1, objective: Keep the rat swarm off Little Karg and save the ox meat: kill it or drive it off. Animal swarm: it breaks and flees when badly hurt, or if it gets the meat away from you.

   combatant              init           HP act   MAP rxn  pos   conditions
   Rat Swarm                23        14/14 ◇◇◇     0 yes  shelter (Large; over Shavi, the infant and the pack) 
→  Shavi                    17        56/56 ◆◆◆     0 yes  shelter, prone, under the swarm prone
```

## Active conditions and effects

- **Shavi Beifong**: prone (until removed)

## Clocks (what the world is doing off-screen)

- **The Band Roused** `▰▰▰▱` 3/4
- **The Hunt for the Heir** `▰▰▰▱▱▱` 3/6

## Unresolved threads

- **Orik Hammerfast** (dormant) — Taken east from the seal. Shavi is banished from the worked and lower levels; the dead upper workings (Kelda's shaft) are excepted. The band sealed the upper adit from inside. Wakes if Shavi returns or word comes from Sigrun, Thrain or Kelda.
- **Vesta Copperlode's road** (active) — Job done 19 Arodus: the long cut held, nothing cut, nobody taken. Paid 9 gp 6 sp at the upper lift-head. Vesta's unfinished offer — 'If you're on this road again —' — stands. Her ore is in the hold's keeping and she still has to get it DOWN a road where Rurik Grimvault was taken off his own wagon.
- **The herder of the high grazing** (active) — A herder is dead in a burnt shieling a mile above the high grazing (it stopped smoking ~12:26 on 19 Arodus) and 56 of The Long Quiet's goats are loose. Nobody in the hold knows. Leads: the shieling itself, or telling Vesta, the lift-head, Kelda, or the hold.

## Next likely beats

Session 5 opens on the ore-floor of the upper lift-head at dusk on 19 Arodus -1000 AR, 18:31, Shavi paid (26 gp 8 sp 7 cp) and unhurt with Little Karg asleep on her chest. Three ways out, all open and none chosen: DOWN the dark road where Rurik Grimvault was taken (she has no darkvision, so that means the lantern); UP forty minutes to the terraces, Emberhand's and Kelda, who still waits on her satchel; or OFF the road entirely with two days of grubs. Refocus not taken (Focus 0/1). Open: the dead herder nobody has reported and 56 loose goats; the escaped commando's report; The Hunt for the Heir 3/6; The Band Roused 3/4; Orik dormant; Rurik taken; Kelda's satchel; Hilde's sitting; Vesta's ore still has to go down. Difficulty check-in due after session 6.

## State snapshot

The canonical machine-readable state at this moment. `restore` reads this block.

<!-- STATE-SNAPSHOT-BEGIN -->
```json
{
  "schema_version": 2,
  "campaign": "the-quiet-between-empires",
  "title": "The Quiet Between Empires",
  "created_at": "2026-10-06T20:28:33Z",
  "updated_at": "2026-12-16T13:05:01Z",
  "transparency": "standard",
  "difficulty_preset": "Custom",
  "session_in_progress": true,
  "session_number": 5,
  "scene_count": 0,
  "checkpoint_counter": 95,
  "last_checkpoint": {
    "id": "095",
    "name": "encounter 005 round 1: rats in the shelter, the babe bitten, Shavi woken prone and unarmoured, her turn",
    "at": "2026-12-16T13:05:01Z",
    "slug": "encounter-005-round-1-rats-in-the-shelter-the-babe-bitten-sh"
  },
  "time": {
    "calendar": "golarion",
    "year": -1000,
    "month": 8,
    "day": 20,
    "minute_of_day": 90,
    "elapsed_minutes": 2490
  },
  "location": "the stream bank below the long cut, at Little Karg's cache, by hooded lantern",
  "party": {
    "level": 2,
    "xp": 250,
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
        "current": 56,
        "max": 56,
        "temp": 0
      },
      "ac": 15,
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
        "current": 1,
        "max": 1,
        "refocus_available": false
      },
      "spell_slots": {},
      "conditions": [
        {
          "name": "prone",
          "value": null,
          "duration": {
            "kind": "until-removed",
            "remaining": null
          },
          "source": "flood-driven rat swarm in the shelter"
        }
      ],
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
          "name": "Healer's toolkit (gift from Kelda)",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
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
          "name": "Pika, fresh-killed",
          "qty": 3,
          "bulk": "L",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Forage rations (self, several days)",
          "qty": 1,
          "bulk": "L",
          "kind": "consumable",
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
          "name": "Waterskin (empty; smells of sour goat's milk)",
          "qty": 1,
          "bulk": "0.1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Gut-bladder of goat's-milk curd (from the dead warrior; tied with a band tally-knot)",
          "qty": 1,
          "bulk": "0",
          "kind": "consumable",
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
          "name": "Grubs and ant brood (belt pouch, ~1½ days for the infant; a handful left in the cache)",
          "qty": 1,
          "bulk": "0",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Torag manifest-box (Rurik Grimvault's, locked, chinking; to return)",
          "qty": 1,
          "bulk": "1",
          "kind": "gear",
          "charges": null,
          "level": null
        },
        {
          "name": "Crock of coarse salt (from Rurik's wagon)",
          "qty": 1,
          "bulk": "0.1",
          "kind": "consumable",
          "charges": null,
          "level": null
        },
        {
          "name": "Ox forequarter meat, deep cut (~6 lb in wagon sacking; good raw until ~noon 20 Arodus)",
          "qty": 1,
          "bulk": "0.1",
          "kind": "consumable",
          "charges": null,
          "level": null
        }
      ],
      "sheet": "characters/shavi-beifong.md",
      "notes": "Level 2. Breastplate CARRIED, not worn (arms full of the infant). Armor in Earth UP: +4 AC stone, Dex cap +1, AC 19; stone shield formed (Hardness 4, HP 32/32, BT 16) — Shield Block only with it. Kinetic aura ACTIVE. Banished from the worked and lower levels of The Long Quiet. Languages include Goblin. CARRYING the goblin infant heir ('Little Karg') in Sszarn's rag sling: it eats soft meat, grubs, goat's milk; it bites. Mythic held."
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
      "filled": 3,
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
      "lead": "Job done 19 Arodus: the long cut held, nothing cut, nobody taken. Paid 9 gp 6 sp at the upper lift-head. Vesta's unfinished offer — 'If you're on this road again —' — stands. Her ore is in the hold's keeping and she still has to get it DOWN a road where Rurik Grimvault was taken off his own wagon."
    },
    "The herder of the high grazing": {
      "status": "active",
      "lead": "A herder is dead in a burnt shieling a mile above the high grazing (it stopped smoking ~12:26 on 19 Arodus) and 56 of The Long Quiet's goats are loose. Nobody in the hold knows. Leads: the shieling itself, or telling Vesta, the lift-head, Kelda, or the hold."
    }
  },
  "encounter": {
    "name": "Rats in the shelter",
    "objective": "Keep the rat swarm off Little Karg and save the ox meat: kill it or drive it off. Animal swarm: it breaks and flees when badly hurt, or if it gets the meat away from you.",
    "map": null,
    "round": 1,
    "turn_index": 1,
    "started_at": "2026-12-16T13:04:45Z",
    "combatants": [
      {
        "id": "rat-swarm",
        "name": "Rat Swarm",
        "side": "adversary",
        "ref": null,
        "initiative": 23,
        "initiative_natural": null,
        "hp": {
          "current": 14,
          "max": 14,
          "temp": 0
        },
        "conditions": [],
        "dying": 0,
        "actions_remaining": 0,
        "actions_spent": 3,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "shelter (Large; over Shavi, the infant and the pack)",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": 1,
        "notes": "Monster Core p.288; resist physical 6 except bludgeoning; weak area/splash 3",
        "defeated": false
      },
      {
        "id": "shavi",
        "name": "Shavi",
        "side": "party",
        "ref": "shavi-beifong",
        "initiative": 17,
        "initiative_natural": null,
        "hp": null,
        "conditions": null,
        "dying": null,
        "actions_remaining": 3,
        "actions_spent": 0,
        "map_step": 0,
        "reaction_available": true,
        "reaction_used_for": null,
        "position": "shelter, prone, under the swarm",
        "squad": null,
        "persistent": [],
        "sustained": [],
        "level": null,
        "notes": "",
        "defeated": false
      }
    ],
    "log": [],
    "telegraphed": true,
    "telegraph_text": "the stream has come up over the low bank and the rats came up ahead of it; the swarm is in the meat sacking and on the infant"
  },
  "notes": {
    "situation": "19 Arodus -1000 AR, 22:51, the stream bank below the long cut, at Little Karg's cache, by hooded lantern. Back from the bend with Rurik's manifest-box (locked), a salt crock and ~6 lb of ox forequarter meat. Two ravens on the cache slab; Little Karg inside, sick on the sour milk since ~21:46. Plan: long rest nearby. Stream rises over the low path ~01:30.",
    "next_beats": "Session 5 opens on the ore-floor of the upper lift-head at dusk on 19 Arodus -1000 AR, 18:31, Shavi paid (26 gp 8 sp 7 cp) and unhurt with Little Karg asleep on her chest. Three ways out, all open and none chosen: DOWN the dark road where Rurik Grimvault was taken (she has no darkvision, so that means the lantern); UP forty minutes to the terraces, Emberhand's and Kelda, who still waits on her satchel; or OFF the road entirely with two days of grubs. Refocus not taken (Focus 0/1). Open: the dead herder nobody has reported and 56 loose goats; the escaped commando's report; The Hunt for the Heir 3/6; The Band Roused 3/4; Orik dormant; Rurik taken; Kelda's satchel; Hilde's sitting; Vesta's ore still has to go down. Difficulty check-in due after session 6.",
    "present": "Shavi Beifong, Little Karg, Vesta Copperlode, 4 train crew, the lift-head hoistman",
    "pending": "Lantern out ~23:05 (first pint about half burned). Long rest from 23:10 interrupted at 01:30 by encounter 005. Little Karg bitten: putrid plague exposure, resolve by oracle (CANON 272). Rurik's mark: 3 goblins, south over the stream. Ox meat: raw until ~noon 20 Arodus, salt in daylight."
  }
}
```
<!-- STATE-SNAPSHOT-END -->

