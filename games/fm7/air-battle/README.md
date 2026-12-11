# AIR BATTLE

A dive-attack arcade game for the Fujitsu FM-7: pilot your Harrier (`ﾛ`)
against homing missiles (`╳`). Move above a missile and press left, down, or
right over open air to auto-dive onto it (`+100 × stage` points); clear all
missiles in a stage for a `+200 × stage` bonus. Every `00:01:30` an extra
missile spawns.

![AIR BATTLE gameplay](screenshots/gameplay.png)

- **Author:** 飯尾真也 (Shinya Iio)
- **Platform:** Fujitsu FM-7, F-BASIC V3.0
- **Controls:**
  - **Original:** **1** (left), **2** (down), **3** (right), **5** (up). On
    Game Over (flashing colors), uppercase **S** resets colors and replays;
    uppercase **D** starts a scrambled-color replay.
  - **MiSTer Edition:** **1/2/3/5**, numpad **2/4/6/8**, **WASD**, or FM-7
    cursor arrows (`CHR$(28)`–`CHR$(31)`). On Game Over, **SPACE** or **S**/**s**
    replays with normal colors and **D**/**d** starts a scrambled-color replay.
    With **Joypad keys: On** in the `FM-7_MiSTer` core OSD, D-pad moves and
    **B** acts as `SPACE` to advance the intro and replay.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Air Battle.t77` | Faithful reconstruction of the printed F-BASIC V3.0 listing. |
| MiSTer Edition | `mister/Air Battle.t77` | Two-page English intro/instructions, `STAGE` HUD label, WASD/arrows/2468 controls, and visible SPACE/S/D replay prompt. |

### What the MiSTer Edition changes

- Two-page English title/credits and instructions screen (`200`–`380`, called
  once from line `3`; replay jumps to `GOTO 4`).
- HUD label `ﾒﾝｽｳ`/`ﾒﾝﾒ` translated to `STAGE` (`8`).
- Key normalizer subroutine (`100`–`102`, called from line `10` before line `16`
  dive detection) mapping **WASD**, FM-7 cursor arrows (`CHR$(28)`–`CHR$(31)`),
  and numpad/D-pad **2/4/6/8** onto `1/2/3/5`.
- Row-24 Game Over prompt (`32`–`33`) with buffered-input drain and
  case-insensitive **SPACE** / **S** / **D** replay.
- Arena graphics, dive mechanics, missile AI, `PLAY` jingles, and `SOUND`
  explosion remain untouched.

## Running it on MiSTer

Load `Air Battle.t77` via **Load Tape** in the `FM-7_MiSTer` core OSD. At the
F-BASIC `Ready` prompt, type `RUN""` and press Enter (quotes are **Shift+2** on
the FM-7 JIS keyboard) — or type `LOAD`, wait for `Ready`, and then type `RUN`.
Tape loading runs at **3x** by default with a bottom-left **Tape overlay**
(**Tape Rewind** is in the OSD if you want to reload).

For controller play, set **Joypad keys: On** in the `FM-7_MiSTer` core OSD
(pad 1 maps D-pad to keypad `1`–`9` and **B** to `SPACE`). On the **MiSTer
Edition**, press **SPACE** (or **B**) to pass both intro pages and to replay
after Game Over.

## Verification

- **Original:** no archive tape exists; verified via blind two-pass
  transcription, 4x crop inspection + pixel-pitch spacing check, Studio v2
  review (`17` lines, checksum OK, max `192` payload bytes, `~3.3 KB` estimated
  RAM), and operator play-test in XM7.
- **MiSTer Edition:** rebuilt with the deterministic native FM-7 `.t77`
  encoder from `source/mister.txt` and verified via round-trip `.t77` parsing
  (checksum OK, `43` lines, max `192` payload bytes, `~4.4 KB` estimated RAM),
  static `flow`/`basic_checks` (0 warnings), and token-by-token diff against
  Original (all `14` unmodified lines are token-identical).

## Credits

Program by 飯尾真也 (Shinya Iio). Transcribed, reviewed, and verified by Hubz
for preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette*, printed page 38 (excludes the editorial Check Point
modification box on the right side of page 38).
