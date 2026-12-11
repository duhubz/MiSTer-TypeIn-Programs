# Tire-Pulling Race (タイヤ引き競争)

A button-mashing seaside athletic race for the Fujitsu FM-7: pull your tire
against five escalating champions—Saitama, Kanto, Japan, Asian, and World
Champ—along a sandy coastal track with passing yachts and waves. Alternate two
keys rapidly after the starting pistol (`READY!` / `ﾖｰｲ`) to out-pull your
opponent to the finish line.

| Title | Gameplay |
|---|---|
| ![Tire-Pulling Race title screen](screenshots/title.png) | ![Tire-Pulling Race gameplay](screenshots/gameplay.png) |

- **Author:** 天下のPC1250 (Tenka no PC1250)
- **Platform:** Fujitsu FM-7, F-BASIC V3.0
- **Controls:**
  - **Original:** alternate **N** and **M** rapidly to pull; **SPACE** starts
    the match and restarts from Game Over.
  - **MiSTer Edition:** alternate between a left-group key (**N**, **A**,
    **W**, numpad **4**/**8**, or **Left**/**Up** arrow `CHR$(29)`/`CHR$(30)`)
    and a right-group key (**M**, **D**, **S**, numpad **6**/**2**, or
    **Right**/**Down** arrow `CHR$(28)`/`CHR$(31)`). Press **SPACE** to
    advance prompts or replay, and press **RETURN** at `YOUR NAME=` to default
    to `PLAYER`. With **Joypad keys: On** in the `FM-7_MiSTer` core OSD,
    alternate **D-pad Left/Right** (`4`/`6`), **D-pad Up/Down** (`8`/`2`), or
    **L/R** (`N`/`Y`), press **B** for `SPACE`, and press **A** for `RETURN`.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Tire-Pulling Race.t77` | Faithful reconstruction of the printed F-BASIC V3.0 listing. |
| MiSTer Edition | `mister/Tire-Pulling Race.t77` | Two-page English intro/instructions, English labels, WASD + FM-7 cursor arrows + numpad/joypad support, printed bug fixes, and SPACE-to-replay. |

### What the MiSTer Edition changes

- Two-page English title/credits and instructions screen (`900`–`1090`, called
  once from line `5` before `YOUR NAME=`; replay skips the intro via `GOTO580`).
- Default player name `PLAYER` if you press **RETURN**/**A** with an empty
  name (`12`).
- Expanded two-key alternating input (`12`, `360`, `380`, `400`) using
  `INSTR` across **N/M**, **WASD**, FM-7 cursor arrows
  (`CHR$(28)`–`CHR$(31)`), numpad **4/6/8/2**, and **Y** (for `FM-7_MiSTer`
  **Joypad keys: On** **L/R** triggers), while fixing the printed `INKET$` typo
  on line `400` so `N` → `M` alternation registers properly.
- Translated English graphics title/control banner (`740`–`750`, sized to clear
  within line `810`'s `TA%` erase zone), `"READY!"` (`340`), `"HIT SPACE KEY"`
  (`330`, `790`), `"PRESS SPACE TO REPLAY"` (`680`, `730`), `"YOU ARE WORLD
  CHAMP!"` (`720`), and opponent names (`530`: `SAITAMA CHAMP` through
  `WORLD CHAMP`).
- Fixed line `540`'s missing `NEXT` so `"WINNER IS <name>"` prints once and
  pauses cleanly before the next round without leaving an open `FOR G` frame.
- Added `INKEY$` input-drain guards (`325`, `690`, `710`, `795`) and direct
  **SPACE**-to-replay (`680`–`730`) resetting `X7`, `D7`, `KMC`, `PLM`, and
  `S9` without re-running the intro or re-entering your name.
- Added `815 ERASE A%:ERASE L%:ERASE ZX%:ERASE TA%` to reclaim ~8.7 KB of
  one-shot initialization arrays no longer used after line `810` before
  `820 DIMF%(3300)`, preventing an `Out Of Memory In 820` error caused by the
  larger MiSTer Edition program size.
- Seaside background, yacht, house, tire-puller sprites, `SOUND` pistol shot,
  and `PLAY` fanfares remain untouched.

## Running it on MiSTer

Load `Tire-Pulling Race.t77` via **Load Tape** in the `FM-7_MiSTer` core OSD. At
the F-BASIC `Ready` prompt, type `RUN""` and press Enter (quotes are
**Shift+2** on the FM-7 JIS keyboard) — or type `LOAD`, wait for `Ready`, and
then type `RUN`. Tape loading runs at **3x** by default with a bottom-left
**Tape overlay** (**Tape Rewind** is in the OSD if you want to reload).

For controller play, set **Joypad keys: On** in the `FM-7_MiSTer` core OSD
(pad 1 maps D-pad to keypad `1`–`9`, **B** to `SPACE`, **A** to `RETURN`,
**R** to `Y`, and **L** to `N`). On the **MiSTer Edition**, press **SPACE** (or
**B**) to advance through the two English intro pages, press **RETURN** (or
**A**) to accept `PLAYER` (or type a name), wait for the seaside scene to draw,
then press **SPACE** (or **B**) at the title banner and match-up card to race.

## Verification

- **Original:** no archive tape exists; verified via blind two-pass
  transcription, 4x crop inspection of lookalike characters and quoted spaces,
  Studio v2 review (82/82 lines, checksum OK, max 196 payload bytes), and
  operator play-test in XM7.
- **MiSTer Edition:** rebuilt with the deterministic native FM-7 `.t77`
  encoder from `source/mister.txt` and verified via round-trip `.t77` parsing
  (checksum OK, 109 lines, max 196 payload bytes), static `syntax`/`flow`/
  `basic_checks` (0 warnings/findings), and token-by-token diff against Original
  (all 66 unmodified lines are token-identical).

## Credits

Program by 天下のPC1250 (Tenka no PC1250). Transcribed, reviewed, and verified
by Hubz for preservation. The magazine listing remains the work of its original
author.

## Source

*Program Pochette*, printed pages 34–36 (code on pages 35–36; excludes the
editorial Check Point modification box on page 36).
