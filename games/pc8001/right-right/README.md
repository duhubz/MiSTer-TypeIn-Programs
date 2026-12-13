# Right Right

A single-button maze chase game for the NEC PC-8001: your junker car (`ﾎ`) can only turn right after crashing into a telephone pole! Collect every gold bar (`●`) across three town mazes and reach the goal (`円`) while dodging the patrolling police car (`分`) and avoiding five wall crashes.

![Right Right gameplay](screenshots/gameplay.png)

- **Author:** 根津光伸 (Mitsunobu Nezu), 1984
- **Platform:** PC-8001, N-BASIC
- **Controls:** numpad **6** turns right relative to your direction of travel at intersections; **SPACE** advances after reaching the goal and replays after Game Over.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Right Right.t88` | Reviewed reconstruction of the printed listing. |
| MiSTer Edition | `mister/Right Right.t88` | Two-page English intro/controls, corrected `CAUGHT !!!` message, and a Game Over screen with score and intro-free replay. |

### What the MiSTer Edition changes

- Two centered 40-column English intro pages (title/credits, then controls) shown on initial launch and skipped on stage advance or replay.
- Fixes the printed typo `COUGHT !!!` → `CAUGHT !!!` on lines 350 and 420 (with a brief pause so the message is visible before transitioning).
- Replaces the overlay `GAME OVER` / `RUN` restart with a dedicated centered **GAME OVER** screen showing the final score and `PRESS SPACE TO PLAY AGAIN`, resetting state cleanly (`S=0:M=0:D=0:RESTORE:GOTO 100`) without re-running the intro.
- Preserves the printed `INP(0)=191` (numpad **6**) right-turn control, maze data, police AI, and scoring untouched.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay shows the load hint, type `CLOAD"RIGHTR"` (or `CLOAD`) and press Return, then type `RUN` once the program has loaded. On the MiSTer Edition, press SPACE to pass each intro page.

## Verification

- **Original:** compared against Hubz's archived `Right Right (Mitsunobu Nezu).t88`: 22 lines total, 21/22 identical up to N-BASIC unquoted token spacing; line 420 preserves the scan-verified `COUGHT !!!` where the archive typed `CAUGHT !!!`.
- **MiSTer Edition:** rebuilt with the deterministic native encoder from `source/mister.txt`. Both images pass `parse_t88` round-trip, `flow.analyze`, `basic_checks.check_listing`, and headless CSCP PC-8001 checks (boot, 2-page intro, Numpad 6 turning, wall-crash Game Over, and intro-free replay).

## Credits

Program by 根津光伸 (Mitsunobu Nezu). Transcribed, reviewed, and verified from the *Program Pochette* scan; archive reference by Hubz. The magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 4*, printed page 14.
