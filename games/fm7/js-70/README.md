# JS-70

A pseudo-3D UFO shooter for the Fujitsu FM-7: pilot your JS-70 fighter across
scrolling mountain-arc horizons and destroy 5 enemy UFOs per round. Faster round
clears earn a larger time bonus (`500 - TIME`), every beam shot costs 10 points,
and reaching over 2,000 points awards one extra ship.

| Title | Gameplay |
|---|---|
| ![JS-70 title screen](screenshots/title.png) | ![JS-70 gameplay](screenshots/gameplay.png) |

- **Author:** `..G`
- **Platform:** Fujitsu FM-7, F-BASIC V3.0
- **Controls:** numpad **8/2/4/6** (MiSTer Edition also accepts **WASD** and
  FM-7 cursor arrow keys) move up/down/left/right; **SPACE** fires the beam;
  **RETURN** (or **SPACE** in MiSTer Edition) replays from Game Over. With
  **Joypad keys: On** in the `FM-7_MiSTer` core OSD, pad 1 maps D-pad → keypad
  **8/2/4/6**, **B** → `SPACE` (beam / intro / replay), and **A** → `RETURN`.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/JS-70.t77` | Faithful reconstruction of the printed F-BASIC V3.0 listing. |
| MiSTer Edition | `mister/JS-70.t77` | Two-page English intro/instructions, WASD and cursor arrow keys alongside numpad 8/2/4/6, and SPACE-to-replay on Game Over. |

### What the MiSTer Edition changes

- Two-page English title/credits and instructions screen (`1100`–`1270`, called
  once from line `15` before the original graphics title sequence; replay skips
  the intro via `GOTO250`).
- Movement accepts **WASD** and FM-7 cursor arrow keys (`CHR$(28)`–`CHR$(31)`)
  in addition to numpad **8/2/4/6** (lines `612`–`618`), leaving original
  `PEEK(&HFD01)` keypad and MiSTer `Joypad keys: On` D-pad behavior untouched.
- Game Over accepts **SPACE** as well as **RETURN** to replay (`960`–`970`),
  with an input-drain guard (`965`) so holding fire at death does not skip the
  score screen.
- All in-game HUD/title/round-clear/game-over labels are already English in the
  original listing and are untouched. Graphics, `PLAY` music/SFX, UFO movement,
  and the intentional `GET`/`PUT` shattering explosions remain untouched.

## Running it on MiSTer

Load `JS-70.t77` via **Load Tape** in the `FM-7_MiSTer` core OSD. At the F-BASIC
`Ready` prompt, type `RUN""` and press Enter (quotes are **Shift+2** on the FM-7
JIS keyboard) — or type `LOAD`, wait for `Ready`, and then type `RUN`. Tape
loading runs at **3x** by default with a bottom-left **Tape overlay** (**Tape
Rewind** is in the OSD if you want to reload).

For controller play, set **Joypad keys: On** in the FM-7 core OSD (pad 1 maps
D-pad to keypad `1`–`9`, **B** to `SPACE`, and **A** to `RETURN`). On the
**MiSTer Edition**, press **SPACE** (or **B**) to advance through the two
English intro pages into the graphics title/music sequence.

## Verification

- **Original:** no archive tape exists; verified via blind two-pass
  transcription, 4x crop inspection of lookalike characters and banner spacing,
  `typein` syntax/flow/charset checks (99/99 lines, checksum OK), and operator
  play-test in XM7.
- **MiSTer Edition:** rebuilt with the deterministic native FM-7 `.t77`
  encoder from `source/mister.txt` and verified via round-trip `.t77` parsing
  (checksum OK, 125 lines, max 147 payload bytes) and token-by-token diff
  against Original (all 97 unmodified lines are token-identical).

## Credits

Program by `..G`. Transcribed, reviewed, and verified by Hubz for preservation.
The magazine listing remains the work of its original author.

## Source

*Program Pochette*, printed pages 32–33 (listing on page 33; excludes the
editorial "Check Point" modification box on the right side of page 33).
