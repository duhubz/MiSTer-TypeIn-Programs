# Warp Door

An arcade room-warping chase game for the NEC PC-8001: move between the three
doors in each of the five colored rooms, warp to the numbered destination room
shown above each door, and collect `4 + 2 * stage` diamonds while avoiding the
alien and keeping the diamond count from falling to `-5`.

![Warp Door gameplay](screenshots/gameplay.png)

- **Author:** Kamidora Soft (1984-08-25)
- **Platform:** PC-8001, N-BASIC, 16 KB (`WIDTH 40,25`)
- **Controls:** Numpad **4/6** (MiSTer Edition) or printed **1/3** move
  left/right between doors; **SPACE** warps through the current door. Press
  **S** on the original title/game-over screens, or **SPACE** on the MiSTer
  Edition.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Warp Door.t88` | Faithful reconstruction of the 166-line printed listing (`CLOAD"WARPDO"`). |
| Original (Bugfixed) | `original/Warp Door (Bugfixed).t88` | Original listing with the unreachable `GREATEST PLAYER` check (lines 1240–1250) and unclosed `FOR YU` loop (line 1390) fixed. |
| MiSTer Edition | `mister/Warp Door.t88` | 2-page English intro/controls with SPACE release drain, English HUD/ending labels, bugfixes, Numpad 4/6 steering alongside 1/3, and SPACE replay loop. |

### What the MiSTer Edition changes

- Two-page centered English intro (title/credits, then rules/controls) before
  gameplay, skipped on replay.
- HUD labels `GET DIAMOND` → `DIAMONDS`, `REST MAN` → `LIVES`, Game Over
  `MESSAGE PUSH RETURN` → `MESSAGE PRESS SPACE` (accepting RETURN or SPACE),
  `HIT [S] KEY TO START` → `PRESS SPACE TO REPLAY` (accepting SPACE, `s`, or
  `S` with release drain).
- Stage 70 ending message translated from katakana to `"CONGRATS! YOU BOUGHT DIG DUG!"`.
- Movement (`INP(0)`) accepts Numpad **4/6** (`239`/`191`) in addition to the
  printed **1/3** (`253`/`247`).
- Fixes the two printed magazine bugs: reorders lines 1240–1250 (`S>300` before
  `S>100`) so `GREATEST PLAYER` is reachable, and adds the missing `NEXT` on
  line 1390 for `FOR YU=1 TO 3`.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core, type `CLOAD"WARPDO"` (the first
6 characters of `WARPDOOR`, matching the internal N-BASIC tape header), and
press Return, then type `RUN`. On the MiSTer Edition, press SPACE to advance past
each intro page.

## Verification

- **Original:** 166/166 lines transcribed via blind two-pass vision pipeline
  (140/166 initial agreement; all 26 disagreements resolved against 2x/3x zoomed
  crops, pixel-pitch measurement, magazine Photo 2/3, and `FONT.ROM`), then
  compared against Hubz's archived `.t88` (`137/166` token-identical; all
  executable diffs are Hubz typos confirmed against the scan, including line 80
  `MD+15` vs `MD*15`, line 210 `UA=2` vs `WA=3`, line 520 `LU` vs `LO`, line
  590 `T/1OO` division-by-zero vs `T/100`, line 1090 `LOCATE 0,1` overwriting
  row 1 vs `LOCATE 0,2`, and line 1390 `BEEPO` vs `BEEP0`). Verified in
  headless CSCP `pc8001`.
- **Original (Bugfixed):** 166 lines, 0 `flow.analyze` / `basic_checks`
  warnings, verified by round-trip `parse_t88` and headless CSCP `pc8001`.
- **MiSTer Edition:** 185 lines, 0 `flow.analyze` / `basic_checks` warnings,
  verified by round-trip `parse_t88` and headless CSCP `pc8001` probes across
  both intro screens, gameplay rendering, Numpad 4 movement, SPACE warp,
  Game Over screen, and intro-free SPACE replay.

## Credits

Program by Kamidora Soft (1984). Transcribed and preserved by Hubz; reviewed
and verified for MiSTer Type-In Programs.

## Source

*Micom BASIC Magazine* (マイコンBASICマガジン), December 1984, printed pages
118–119 (listing on page 119).
