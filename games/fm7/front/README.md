# Front

A single-screen tactical tank shooter for the Fujitsu FM-7: pilot your tank
against four chasing enemies (`♦`) that leave mines (`@`) in their wake. Fire
your cannon with `SPACE` (`-50` points per shot) to clear mines and destroy
enemies (`+100` points), turning defeated foes into indestructible blocks (`▓`).
Crashing or dropping below `0` points costs a ship (`5` lives total).

![Front gameplay](screenshots/gameplay.png)

- **Author:** 久保田直行 (Naoyuki Kubota)
- **Platform:** Fujitsu FM-7, F-BASIC V3.0
- **Controls:**
  - **Original:** **1** (left), **2** (down), **3** (right), **5** (up),
    **SPACE** fires cannon, uppercase **Y** replays on Game Over.
  - **MiSTer Edition:** **1/2/3/5**, numpad **2/4/6/8**, **WASD**, or FM-7
    cursor arrows (`CHR$(28)`–`CHR$(31)`); **SPACE** fires cannon. On Game
    Over, **SPACE** or **Y**/**y** replays and **N**/**n** quits. With
    **Joypad keys: On** in the `FM-7_MiSTer` core OSD, D-pad moves and **B**
    acts as `SPACE` (fire / intro / replay).

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Front.t77` | Faithful reconstruction of the printed F-BASIC V3.0 listing. |
| MiSTer Edition | `mister/Front.t77` | Two-page English intro/instructions, WASD/arrows/2468 controls, and SPACE/Y/N replay. |

### What the MiSTer Edition changes

- Two-page English title/credits and instructions screen (`300`–`480`, called
  once from line `15`; replay jumps to `GOTO 20`).
- Added key mapping (`175`–`176`) for **WASD**, FM-7 cursor arrows
  (`CHR$(28)`–`CHR$(31)`), and numpad/D-pad **2/4/6/8** alongside `1/2/3/5`.
- Updated Game Over replay (`145`–`155`) inside the playfield (`LOCATE 6,23`)
  with buffered-key drain and **SPACE** / **Y** / **N** support.
- All in-game sidebar HUD labels (`Front`, `HI-SC=`, `SCORE=`, `SHIP=`) and
  `GAME OVER` banner are already English and remain untouched.

## Running it on MiSTer

Load `Front.t77` via **Load Tape** in the `FM-7_MiSTer` core OSD. At the
F-BASIC `Ready` prompt, type `RUN""` and press Enter (quotes are **Shift+2** on
the FM-7 JIS keyboard) — or type `LOAD`, wait for `Ready`, and then type `RUN`.
Tape loading runs at **3x** by default with a bottom-left **Tape overlay**
(**Tape Rewind** is in the OSD if you want to reload).

For controller play, set **Joypad keys: On** in the `FM-7_MiSTer` core OSD
(pad 1 maps D-pad to keypad `1`–`9`, **B** to `SPACE`, **R** to `Y`, and **L**
to `N`). On the **MiSTer Edition**, press **SPACE** (or **B**) to pass both
intro pages and to fire or replay after Game Over.

## Verification

- **Original:** no archive tape exists; verified via blind two-pass
  transcription, 4x crop inspection, Studio v2 review (`22` lines, checksum OK,
  max `105` payload bytes, `~1.4 KB` estimated RAM), and operator play-test in
  XM7.
- **MiSTer Edition:** rebuilt with the deterministic native FM-7 `.t77`
  encoder from `source/mister.txt` and verified via round-trip `.t77` parsing
  (checksum OK, `48` lines, max `105` payload bytes, `~2.4 KB` estimated RAM),
  static `flow`/`basic_checks` (0 warnings), and token-by-token diff against
  Original (all `21` unmodified lines are token-identical).

## Credits

Program by 久保田直行 (Naoyuki Kubota). Transcribed, reviewed, and verified by
Hubz for preservation. The magazine listing remains the work of its original
author.

## Source

*Program Pochette*, printed page 37 (excludes the editorial Check Point
modification box on the right side of page 37).
