# Eat Eat

An arcade ore-collecting action game for the NEC PC-8001: guide the robot
EAT8001 (`╪`) across Planet Beta to collect 10 ores (`｡`, 10 pts each) per
stage before the timer runs out, snagging bonus moles (`o`, 50 pts) while
avoiding poison ferns (`■`) and the outer wall.

![Eat Eat gameplay](screenshots/gameplay.png)

- **Author:** 倉方俊輔 (Shunsuke Kurakata / K・K・P), 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:**
  - **Original 2-key controls:** **UP** arrow moves vertically while held
    (otherwise horizontally); **SPACE** reverses the movement sign (`L = -L`).
  - **Numpad steering (MiSTer Edition):** **Numpad 4/6/2/8** steer
    left/right/down/up directly alongside the original **UP** + **SPACE**
    controls.
  - **Replay:** **S** (Original Bugfixed) or **SPACE / S** (MiSTer Edition) on
    the Game Over screen.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Eat Eat.t88` | Faithful 16-line reconstruction of the printed N-BASIC listing (preserves printed `:B` and `:S` typos). |
| Original (Bugfixed) | `original/Eat Eat (Bugfixed).t88` | Scan-faithful listing fixing the two printed colon typos (`:B` → `;B` on line `14`, `:S` → `;S` on line `15`). |
| MiSTer Edition | `mister/Eat Eat.t88` | English 2-page intro/controls, `:B`/`:S` bugfixes, Numpad `2/4/6/8` steering alongside `UP` + `SPACE`, centered `GAME OVER` prompt, and intro-free replay. |

### What the MiSTer Edition changes

- **Two-page English intro** (`200`–`340`, called once from line `1` via
  `IFQ=0THENQ=1:GOSUB200` with SPACE key-release drain; skipped on replay).
- **Fixes printed magazine typos:** `PRINT"BONUS ":B` → `PRINT"BONUS ";B` (`14`)
  and `"SCORE=":S` → `"SCORE=";S` (`15`), preventing `Syntax error in 14/15` on
  stage clear and Game Over.
- **Accessible MiSTer controls:** adds **Numpad 2/4/6/8** steering (`150`–`155`,
  called from line `9`) using `INP(0)`/`INP(1)` alongside the original **UP** +
  **SPACE** two-key scheme.
- **Clean Game Over & intro-free replay:** updates line `15` to a centered
  `━━ GAME OVER ━━` / `SCORE=` / `PRESS SPACE OR S TO REPLAY` prompt and loops
  via `170`–`180` (`GOTO 2`, resetting `S=0` and `M=1` while preserving `Q=1` so
  the intro is skipped).

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. Type `CLOAD"EATEAT"` (or
`CLOAD` when the tape overlay shows `EATEAT`) and press Return, then type `RUN`
once loaded. On the MiSTer Edition, press SPACE to pass each intro page.

## Verification

- **Original:** `16/16` printed lines verified via blind two-pass
  transcription, 2x zoom crops, pixel-width measurement, article screenshot,
  and PC-8001 `FONT.ROM`, and compared against Hubz's Gaming Alexandria `.t88`
  (`13/16` token-identical; lines `1`–`12` and `16` match byte-for-byte; line
  `13` retains scan space `GOTO 7`; line `15` retains `0x95` box bars `━━`;
  lines `14` and `15` retain printed `:B` and `:S` which trigger `Syntax error`
  in headless CSCP).
- **Original (Bugfixed):** `16` lines, verified via `t88` round-trip parse (`0`
  warnings), `flow.analyze` (`0` findings), `basic_checks.check_listing` (`0`
  warnings), and headless CSCP PC-8001 tests (`LOAD` → `RUN` → `GAMEOVER` with
  `SCORE= 0` → `S` replay).
- **MiSTer Edition:** `42` lines, verified via `t88` round-trip parse (`0`
  warnings), `flow.analyze` (`0` findings), `basic_checks.check_listing` (`0`
  warnings), and headless CSCP PC-8001 tests across both intro pages, SPACE
  release drain, ore collection (`SCORE= 10`), mole spawn, stage-clear `BONUS`
  display (`BONUS 100` / `SCORE= 200`), `UP` and Numpad `2/4/6/8` steering,
  `GAME OVER` screen, and intro-free replay (`TIME 493`).

## Credits

Program by 倉方俊輔 (Shunsuke Kurakata). Transcribed, reviewed, and verified
by Hubz for preservation. The magazine listing remains the work of its original
author.

## Source

*Program Pochette '84 Vol. 4*, printed page 12.
