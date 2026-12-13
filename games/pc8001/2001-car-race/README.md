# 2001 Car Race

A compact 22-line high-speed arcade dodger for the NEC PC-8001: steer your car
(`╪`) down a scrolling field of `+` markers while dodging houses/barriers and a
homing UFO (`O`). Driving closer to the bottom of the screen awards more points
per frame.

![2001 Car Race gameplay](screenshots/gameplay.png)

- **Author:** 大村一也 (Kazuya Oomura), 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** numpad **4/6/2/8** (or the printed **1/3/2/5**) move
  left/right/down/up. In MiSTer Edition, **SPACE** advances the intro and
  restarts after Game Over (in Original, **S** restarts).

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/2001 Car Race.t88` | Scan-verified reconstruction of the 22-line printed listing. |
| MiSTer Edition | `mister/2001 Car Race.t88` | Two-page centered English intro/controls, numpad 4/6/8 added alongside 1/3/5, and a GAME OVER screen with SPACE replay. |

### What the MiSTer Edition changes

- Two centered 40-column English intro pages (title/credits, then controls) before
  the race, with SPACE release drain, skipped on subsequent replays.
- Movement accepts numpad **4/6/8** (`INP(0)`/`INP(1)`) in addition to the
  printed **1/3/5**, matching MiSTer's default joystick-to-numpad mapping. Down
  (2) is unchanged.
- Replaces `S*10;"TEN."` + `S` key restart with a centered **GAME OVER** screen
  showing `SCORE: <N>` and **PRESS SPACE TO PLAY AGAIN**.
- Obstacle patterns, scrolling, UFO homing, collision check, and scoring rules
  are untouched.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core (`CAR200`). Type `CLOAD` (or
`CLOAD"CAR200"`) and press Return, then type `RUN` once loaded. On the MiSTer
Edition, press SPACE to advance through the two intro screens.

## Verification

- **Original:** 22 lines, round-trip `parse_t88` clean (`CAR200`), zero
  `flow.analyze` or `basic_checks` warnings. Compared against the archived
  `2001 Car Race (Kazuya Oomura).t88`: 17/22 lines are token-identical; lines 3,
  6, 7, 18, and 22 restore the printed spaces and glyphs (`" ╞日╡ "`, `" H "`,
  `"O"`, `PRINT  SPC`, `ELSE RUN`) confirmed by the scan and magazine screenshot.
- **MiSTer Edition:** rebuilt with the deterministic native encoder from
  `source/mister.txt` (47 lines, round-trip `parse_t88` clean). Both images pass
  headless CSCP PC-8001 runtime verification, including gameplay, numpad
  4/6/2/8 + 1/3/5 movement, Game Over, and intro-free multi-replay.

## Credits

Program by 大村一也 (Kazuya Oomura). Transcribed, reviewed, and verified by
Hubz for preservation. The magazine listing remains the work of its original
author.

## Source

*Program Pochette '84 Vol. 1*, printed pages 27–28 (listing on page 27; controls,
explanation, and screenshot on page 28).
