# Clocks — The Quiet Between Empires

Progress clocks: faction plans, looming threats, deadlines. The segment counts are canonical
in `state.json` (`clocks`); this file says what each clock *means* and what happens when it
fills.

Advance a clock with:

```
python3 tools/state.py --campaign the-quiet-between-empires clock advance "Clock name" 1
```

A clock marked **ticking** with a stated rate advances during an off-screen turn
(`system/18-between-session-prep.md`). A clock with no rate only advances in play.

## _Clock name_

- **Segments:** 0 / 6
- **Ticking:** no
- **Rate:** —
- **What it is:** _(what the world is doing)_
- **What the player can see:** _(what a rumour would reveal, if anything)_
- **What happens when it fills:** _(concretely — a scene, not a mood)_
- **What would slow or stop it:**

> **GM-ONLY**
>
> _(anything about this clock the player should not know)_

## The Band Roused

- **Segments:** 3 / 4 (canonical value in `state.json`)
- **Ticking:** no. It advances in play only.
- **Rate:** +1 for each 10 minutes Shavi and Kelda stay in the upper workings above the survey shaft, and +1 for any loud event there (combat, a roof-fall, a shout).
- **What it is:** the goblin band in the upper workings, alerted by the watch-post alarm and the survivor who fled.
- **What the player can see:** clicking spreading through the rock, call after call.
- **What happens when it fills:** the band hunts the intruders through the upper workings in force. That is a full war party, not a watch post, and it sets an encounter on the route to the shaft.
- **What would slow or stop it:** getting into the survey shaft and out of the upper workings, going silent and hiding, or breaking contact back to the surface.

> **GM-ONLY**
>
> Started at 1 because the survivor reached the band (oracle "no, and"). The band is organised far past goblin capacity (CANON row 25). Something is keeping its schedule.

## The Hunt for the Heir

- **Segments:** 2 / 6 (canonical value in `state.json`)
- **Ticking:** no. It advances in play, and on off-screen turns while the band is out.
- **Rate:** +1 when the band gains a real lead on who took the heir (a witness, a trail, a name, the goblin's own noise); +1 for each place they burn or break looking for it.
- **What it is:** the goblin band is out of the dead upper workings by a way other than the adit it boarded shut on the morning of 19 Arodus, working down the valley for its boss's infant heir.
- **What the player can see:** smoke; emptied folds; herders and road people who have met something coming down off the mountain. Paired clicking in daylight, which is new.
- **What happens when it fills:** they know who has it and where, and they come for it in force rather than searching. That is the war party, on open ground, at a time of their choosing.
- **What would slow or stop it:** giving the infant back or leaving it somewhere they find it; putting real distance between it and the mountain; killing the searchers before they report; or making someone else look responsible.

> **GM-ONLY**
>
> Started at 2 on 19 Arodus: they had been out since before Shavi reached the high grazing, and had already fired the herder's shieling (CANON 187, rolled 1d4 → 1). The band is organised far past goblin capacity (CANON 25) and something keeps its schedule, so it searches in a pattern rather than at random.
