# Vixiv

An arcade fixed-shooter for the NEC PC-8001: pilot the fighter Piramis along
the bottom of the screen and blast alien invaders along the top row using a
diagonally scrolling wave cannon before 13 enemies fill the danger gauge.

![Vixiv gameplay](screenshots/gameplay.png)

- **Author:** 山本 浩 (Hiroshi Yamamoto), 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:**
  - **Numpad 4 / 6** (or printed **Numpad 1 / 3**) move left / right
    (`4 / 6` added in MiSTer Edition).
  - **Z** or **SPACE** fires the wave cannon (`SPACE` and uppercase `Z` added
    in MiSTer Edition).
  - **SPACE** restarts after Game Over in MiSTer Edition (**HOME/CLR** on
    Original / Bugfixed).

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Vixiv.t88` | Faithful 23-line reconstruction of the printed N-BASIC listing (with the 4 printed typos intact). |
| Original (Bugfixed) | `original/Vixiv (Bugfixed).t88` | Original listing fixing the 4 printed magazine typos (`;H`, `;T` on line `70`; `;S`, `:RETURN` on line `200`). |
| MiSTer Edition | `mister/Vixiv.t88` | English intro/controls, printed typos fixed, Numpad `4/6` + `Z`/`SPACE` fire, clean loop exit, and SPACE replay loop. |

### What the MiSTer Edition changes

- **Two-page English intro** (`300`–`440`, called once from line `10` with
  SPACE key-release drain; skipped on replay via `GOTO 20` on line `260`,
  preserving `HI-SCORE`).
- **Fixes the 4 printed magazine typos** (`;H` and `;T` on line `70`, `;S` and
  `:RETURN` on line `200`).
- **Accessible controls:** adds **Numpad 4 / 6** (`INP(0)` `239` / `191`)
  alongside printed **1 / 3** (`253` / `247`) on line `100`, and **uppercase
  `Z` / `SPACE`** alongside lowercase `z` on line `110`.
- **Clean Game Over & SPACE replay (`120`, `150`, `180`, `230`–`260`):** exits
  the `FOR A` / `FOR B` loops cleanly when `D=13` instead of jumping out of
  `GOSUB 160`, and replaces `WAIT 8,1,255` (`HOME/CLR`) with
  `PRESS SPACE TO PLAY AGAIN`.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay
shows the load hint, type `CLOAD"VIXIV"` (or `CLOAD`) and press Return, then
type `RUN` once loaded. On the MiSTer Edition, press SPACE to pass each intro
page.

## Verification

- **Original:** `23/23` printed lines verified via blind two-pass scan
  transcription and zoomed crops against PC-8001 `FONT.ROM`; compares against
  Hubz's Gaming Alexandria archive `.t88` (differs only on Hubz's `0x97` vs
  printed `0x96` `┃` on lines `50`/`200`, missing space on line `60`, Hubz's
  silent bugfixes on lines `70`/`200`, `0x8E` vs `0x87` on `M` legs, and a
  missing `￣` in `A` on line `230`). CSCP confirms `Syntax error in 70` due to
  printed `:H`.
- **Original (Bugfixed):** `23` lines, `t88` round-trip parse OK, `0` flow
  findings, `0` `basic_checks` warnings; headless CSCP PC-8001 run confirms
  gameplay, `GAME OVER` banner, and `HOME/CLR` replay.
- **MiSTer Edition:** `44` lines, `t88` round-trip parse OK, `0` flow findings,
  `0` `basic_checks` warnings; headless CSCP PC-8001 run confirms both intro
  screens, Numpad `4/6` movement, `Z`/`SPACE` firing, enemy hit & scoring,
  `GAME OVER` banner, and intro-free `SPACE` replay preserving `HI-SCORE`.

## Credits

Program by 山本 浩 (Hiroshi Yamamoto). Transcribed, reviewed, and verified by
Hubz for preservation. The magazine listing remains the work of its original
author.

## Source

*Program Pochette '84 Vol. 4*, printed page 15.
