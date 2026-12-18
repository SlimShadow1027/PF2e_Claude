# Clocks — Hazard Pay

Progress clocks: faction plans, looming threats, deadlines. The segment counts are canonical
in `state.json` (`clocks`); this file says what each clock *means* and what happens when it
fills.

Advance a clock with:

```
python3 tools/state.py --campaign hazard-pay clock advance "Clock name" 1
```

A clock marked **ticking** with a stated rate advances during an off-screen turn
(`system/18-between-session-prep.md`). A clock with no rate only advances in play.

## Goodwill: Camp One (Waystation)

- **Segments:** 0 / 4
- **Ticking:** no
- **Rate:** —
- **Advances:** +1 per rescue by the Waystation. **Drains** 1 per fee paid (party level × 5 gp), supply
  order delivered, or camp job done.
- **When it fills:** the Waystation stops rescuing the party; runs that die below floor 5 are
  recovered from the surface instead, and runs restart from the top until it drains.

## Rescue contracts change hands

- **Segments:** 0 / 6
- **Ticking:** no (advances in play only; the player asked that off-screen turns stay minor)
- **Rate:** —
- **Advances:** when the Brass Lantern makes visible progress buying a camp's rescue contract.
- **When it fills:** the Brass Lantern holds the Waystation's rescue contract. Independents' rescue
  fees double and their goodwill fills 1 extra per rescue; guild crews are rescued free.
