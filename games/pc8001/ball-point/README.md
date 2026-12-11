# BALL POINT

A block-breaker variant for the NEC PC-8001: move the paddle, bounce the ball,
and clear the `P` targets before the 1:30 timer expires.

| Title | Gameplay |
|---|---|
| ![BALL POINT title screen](screenshots/title.png) | ![BALL POINT gameplay](screenshots/gameplay.png) |

- **Author:** 河野義宣 (Kouno Yoshinobu), HITODAMA SOFT (JA5YDB), 1983
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** numpad 2/4/6/8 move the paddle down/left/right/up.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Ball Point.t88` | Reviewed reconstruction of the printed listing. |
| MiSTer Edition | `mister/Ball Point.t88` | English intro/credits and an English title/legend screen, plus score-line spelling fixes. |

### What the MiSTer Edition changes

- Two English intro pages (title/credits, then controls) before the game.
- The title/legend screen's Japanese labels become `POINT`, `WALL`, and `BALL`.
- `YOUER SCORE` → `YOUR SCORE` and `YOU HI-SCORE` → `NEW HI-SCORE`.
- The title, star animation, paddle, ball, timer, scoring, and the existing
  RETURN-to-replay loop are unchanged.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay
shows the load hint, type `CLOAD` and press Return, then type `RUN` once the
program has loaded. On the MiSTer Edition, press SPACE to pass each intro page,
then RETURN on the original title screen to start.

## Verification

- **Original:** accepted against the archived `BALL-POINT.t88`: 74 lines, zero
  token-byte differences and zero link-address differences. Only the T88
  program-name block differs. DLE `Check!` reported no errors.
- **MiSTer Edition:** rebuilt with the deterministic native encoder from
  `source/mister.txt`; only the intended lines differ from the Original.
  Both images pass the headless CSCP PC-8001 behavior probe, including the game-over and intro-free replay path (11/11 assertions).

## Credits

Program by 河野義宣 / HITODAMA SOFT. Transcribed, reviewed, and verified by Hubz
for preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 1*, printed page 40.
