# Mosquito

An arcade action game for the NEC PC-6001: lock your spray range on the
1–5 meter, then dodge two wandering mosquitoes and exterminate them before your
20 cans of spray run out.

![Mosquito gameplay](screenshots/gameplay.png)

- **Author:** Mr. Slump (Mr. スランプ)
- **Platform:** PC-6001 / PC-6001mkII / PC-6601, N60-BASIC (Mode 1, 2 pages, 16 KB)
- **Controls:**
  - **Range lock:** Press **`S`** when the blinking `+` stops over your desired
    spray distance (`1`–`5`).
  - **Move:** Cursor keys or joystick (`STICK(0)`).
  - **Spray:** **SPACE** (sprays leftward up to the locked distance; 20 shots
    total).
  - **MiSTer Edition intro / replay:** Press **SPACE** to advance past both
    intro screens and to start a new game from Game Over.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Mosquito.p6t` | Faithful reconstruction of the printed N60-BASIC listing. |
| Original (Bugfixed) | `original/Mosquito (Bugfixed).p6t` | Japanese original listing with fixes for 2 printed magazine bugs. |
| MiSTer Edition | `mister/Mosquito.p6t` | Two-page English intro, translated HUD, case-insensitive `S` check, stack-safe replay loop, and printed bug fixes. |

### What the MiSTer Edition changes

- **Two-page English intro** (`1100`–`1260`, called once from line `55` in
  `32×16` `SCREEN 1` text mode with SPACE key-release drain; skipped on replay
  from line `1060`).
- **Translated 16-column HUD** (`390`, `635`): `"スプレー"` → `"SPRAY"` (5
  characters, matching the 16-column `SCREEN 3` layout alongside `12345` and
  `SP`).
- **Case-insensitive meter lock** (`260`): accepts both `"s"` and `"S"`.
- **Clean Game Over & replay loop** (`480`–`490`, `600`–`620`, `1040`–`1060`):
  replaces direct mid-`GOSUB`/`FOR` jumps out to `990` with a clean `K` flag
  unwind, shows `"PRESS SPACE TO"` / `"PLAY AGAIN"` within 16 columns, drains
  SPACE release (`1055`), and restarts at line `60` without `RUN`.
- **Fixes for authentic printed magazine bugs** (kept untouched in `Original`;
  fixed in both `Original (Bugfixed)` and `MiSTer Edition`):
  - `980`: added the missing `:` before `REM` (`GOTO 290:REM ...`) so killing a
    mosquito mid-stage does not raise `SN Error in 980`.
  - `1060`: in `Bugfixed`, changed `GOTO 10` to `RUN` so `FOR`/`GOSUB` stack
    frames leaked by lines `600`/`610` are cleared on replay (handled cleanly by
    the `K` flag in `MiSTer Edition`).

## Running it on MiSTer

Mount the `.p6t` as a tape in the PC-6001 core (`BASIC Mode 1`, `How many pages?`
= **`2`**). With **Tape auto-start** left On (the default), the core loads and
runs the game. If auto-start is Off, answer `2` at `How many pages?`, type
`CLOAD`, wait for `Ok`, and then type `RUN`. On the MiSTer Edition, press
SPACE to pass the two intro screens.

## Verification

- **Original:** `97/97` lines verified via strictly blind two-pass scan
  transcription, 2x crop inspection, `CGROM60.60` glyph verification (`ロ`
  `0xDB` + `●` `0x85` wall overlay), and token-by-token comparison against
  Hubz's Gaming Alexandria `.p6t` (`79/97` byte-identical; all `18` differences
  are typos/dash choices in Hubz's tape vs the scan, including `E(1)` instead
  of `E(I)` on line `460`), plus headless CSCP smoke check (`LOAD` → `RUN` →
  gameplay).
- **Original (Bugfixed):** built from `source/bugfixed.txt` (`97` lines) and
  verified via round-trip `parse_p6t` (`0` warnings), static `flow` /
  `basic_checks` (`0` warnings), and headless CSCP smoke check (`LOAD` → `RUN`
  → gameplay).
- **MiSTer Edition:** built from `source/mister.txt` (`119` lines) and verified
  via round-trip `parse_p6t` (`0` warnings), static `flow` / `basic_checks`
  (`0` warnings), and headless CSCP smoke checks across both intro screens, the
  range meter, and gameplay.

## Credits

Program by Mr. Slump (Mr. スランプ). Transcribed, verified, and preserved by
Hubz. The magazine listing remains the work of its original author.

## Source

*Micom BASIC Magazine* (マイコンBASICマガジン), January 1985, pages 112–113.
