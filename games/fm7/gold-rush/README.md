# GOLD RUSH

An arcade maze game for the Fujitsu FM-7: collect all 15 gold nuggets (or
reach the round target of `R × 2500` points) across changing mazes while dodging
the wandering scorpion and the chasing bat. Grab the light when it appears and
press SPACE to stun the bat with your flashlight.

| Title | Gameplay |
|---|---|
| ![GOLD RUSH title screen](screenshots/title.png) | ![GOLD RUSH gameplay](screenshots/gameplay.png) |

- **Author:** 浅川 徹 (Toru Asakawa)
- **Platform:** Fujitsu FM-7, F-BASIC V3.0
- **Controls:** numpad **8/2/4/6** (MiSTer Edition also accepts **WASD** and
  cursor arrow keys) move up/down/left/right; **SPACE** fires the flashlight
  when charged. With **Joypad keys: On** in the FM-7 core OSD, pad 1 maps
  D-pad → keypad **8/2/4/6**, **B** → `SPACE` (flashlight / intro / start /
  MiSTer Edition replay), **R** → `Y`, and **L** → `N`.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Gold Rush.t77` | Faithful reconstruction of the printed F-BASIC V3.0 listing. |
| MiSTer Edition | `mister/Gold Rush.t77` | English intro/instructions, translated enemy/HUD labels, WASD and arrow keys alongside numpad 8/2/4/6, and SPACE-to-replay on Game Over. |

### What the MiSTer Edition changes

- Two English intro pages (title/credits, then instructions/controls) before
  the original FM-7 graphics title screen.
- Title-screen romaji labels `･･･UROURO` → `･･･SCORPION` and `･･･OIKAKE` →
  `･･･BAT`.
- Sidebar HUD label `M A N` → `LIVES`.
- Movement accepts **WASD** and FM-7 cursor arrow keys (`CHR$(28)`–`CHR$(31)`)
  in addition to numpad **8/2/4/6**.
- Game Over accepts **SPACE** as well as **Y**/**y** to replay (without
  re-running the intro), while keeping **N**/**n** to quit.
- Maze layouts, enemy AI, sprite data, `PLAY` music, and scoring are untouched.

## Running it on MiSTer

Load `Gold Rush.t77` via **Load Tape** in the FM-7 core OSD. At the F-BASIC
`Ready` prompt, type `RUN""` and press Enter (quotes are **Shift+2** on the
FM-7 JIS keyboard) — or type `LOAD`, wait for `Ready`, and then type `RUN`.
Tape loading runs at **3x** by default with a bottom-left **Tape overlay**
(**Tape Rewind** is in the OSD if you want to reload).

For controller play, set **Joypad keys: On** in the FM-7 core OSD (pad 1 maps
D-pad to keypad `1`–`9`, **B** to `SPACE`, **A** to `RETURN`, **R** to `Y`, and
**L** to `N`). On the **MiSTer Edition**, press **SPACE** (or **B**) to advance
through the two English intro pages, then **SPACE** (or **B**) on the graphics
title screen (`HIT SPACE KEY !!`) to begin Round 1.

## Verification

- **Original:** no archive tape exists; verified via blind two-pass
  transcription, 4x crop inspection of lookalike glyphs, `typein` syntax/flow/DATA
  checks (109/109 lines), and operator play-test in XM7 V2.
- **MiSTer Edition:** rebuilt with the deterministic native FM-7 `.t77`
  encoder from `source/mister.txt` and verified via round-trip `.t77` parsing
  (checksum OK, 132 lines) and token-by-token diff against Original (all 103
  unmodified lines are token-identical).

## Credits

Program by 浅川 徹 (Toru Asakawa). Transcribed, reviewed, and verified by
Hubz for preservation. The magazine listing remains the work of its original
author.

## Source

*Program Pochette*, printed pages 29–31 (code on pages 30–31; exact issue year
not printed on those pages).
