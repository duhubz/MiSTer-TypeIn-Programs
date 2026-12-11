# Popping Crusher

A single-screen reflex shooter for the Fujitsu FM-7: defend your pyramid base
(`◢◣`) from a wildly bouncing white ball (`●`) using left/right diagonal beam
cannons and vertical missiles (`♠`). You get **4 shots** per base (`7` bases
total); if you run out of ammo, you must wait for the ball to strike your base
to reload for the next life.

![Popping Crusher gameplay](screenshots/gameplay.png)

- **Author:** 中越 靖行 (Yasuyuki Nakagoshi)
- **Platform:** Fujitsu FM-7, F-BASIC V3.0
- **Controls:**
  - **Original:** **1** (left beam), **3** (right beam), **any other key**
    (missile), lowercase **y** + Enter to replay on Game Over.
  - **MiSTer Edition:** **1**, **4**, **A**, or **Left arrow** (left beam);
    **3**, **6**, **D**, or **Right arrow** (right beam); **SPACE** or any
    other key (missile). On Game Over, **SPACE** or **Y**/**y** replays and
    **N**/**n** quits. With **Joypad keys: On** in the `FM-7_MiSTer` core OSD,
    D-pad Left/Right fires beams and **B** (`SPACE`) fires missiles, advances
    the intro, and replays.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Popping Crusher.t77` | Faithful reconstruction of the printed F-BASIC V3.0 listing. |
| MiSTer Edition | `mister/Popping Crusher.t77` | Two-page English intro/instructions, 4/6 + A/D + Left/Right beam controls, and SPACE/Y/N replay. |

### What the MiSTer Edition changes

- Two-page English title/credits and instructions screen (`800`–`1000`, called
  once from line `105`; replay clears the screen and jumps to `GOTO 110`).
- Added key mapping (`295`) for **4** / **A** / **a** / Left arrow (`CHR$(29)`)
  to left beam (`1`) and **6** / **D** / **d** / Right arrow (`CHR$(28)`) to
  right beam (`3`), while leaving **SPACE** and all other keys mapped to
  missile fire.
- Replaced `INPUT" REPLAY (y/n) "` (`650`–`665`) with an `INKEY$` prompt
  (`SPACE/Y:PLAY  N:QUIT`), buffered-key drain, and clean `670 END` exit.
- All in-game HUD labels (`BASE(`, `SCORE [`, `GAME OVER`) are already English
  and remain untouched.

## Running it on MiSTer

Load `Popping Crusher.t77` via **Load Tape** in the `FM-7_MiSTer` core OSD. At
the F-BASIC `Ready` prompt, type `RUN""` and press Enter (quotes are **Shift+2**
on the FM-7 JIS keyboard) — or type `LOAD`, wait for `Ready`, and then type
`RUN`. Tape loading runs at **3x** by default with a bottom-left **Tape overlay**
(**Tape Rewind** is in the OSD if you want to reload).

For controller play, set **Joypad keys: On** in the `FM-7_MiSTer` core OSD
(pad 1 maps D-pad to keypad `1`–`9`, **B** to `SPACE`, **R** to `Y`, and **L**
to `N`). On the **MiSTer Edition**, press **SPACE** (or **B**) to pass both
intro pages, fire missiles, and replay after Game Over; press D-pad Left/Right
for the diagonal beam cannons.

## Verification

- **Original:** `67/67` lines verified via blind two-pass scan transcription,
  crop/zoom inspection, and three-way token comparison against Hubz's Gaming
  Alexandria `.t77` (`59/67` token-identical; differences are only cosmetic
  indent spaces on `530`–`590` and a comment typo `ｻﾌﾞﾊｰﾁﾝ` vs `ｻﾌﾞﾙｰﾁﾝ` on
  `680`) and `typeinarchive` (`63/67` token-identical; differences are a comment
  typo on `320`, dropped indent on `350`, and graphic `○`/`╳` vs printed ASCII
  `"o"`/`"X"` on `550`–`560`), plus headless CSCP smoke check (`LOAD` → `RUN`).
- **MiSTer Edition:** rebuilt with the deterministic native FM-7 `.t77`
  encoder from `source/mister.txt` and verified via round-trip `.t77` parsing
  (checksum OK, `91` lines, max `100` payload bytes, `2436` total program bytes),
  static `flow`/`basic_checks` (0 warnings), token-by-token diff against
  Original (all `65` unmodified lines are token-identical), and headless CSCP
  smoke checks across both intro pages and gameplay.

## Credits

Program by 中越 靖行 (Yasuyuki Nakagoshi). Transcribed, reviewed, and verified
by Hubz for preservation. The magazine listing remains the work of its original
author.

## Source

*Program Pochette '84 Volume 1*, printed pages 52–54 (title/intro on p. 52;
listing on pp. 53–54, excluding the editorial Check Point line `735` color tip).
