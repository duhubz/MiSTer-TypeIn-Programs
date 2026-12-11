# ALIEN

A tense invisible-maze game for the NEC PC-8001: collect every oxygen tank
while an alien hunts you. Use the radar to keep your bearings and break a wall
when you are trapped.

![ALIEN gameplay](screenshots/gameplay.png)

- **Author:** 斉藤匡邦 (M. Saito), 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** numpad **4/6/2/8** (or the printed **1/3/2/5**) move
  left/right/down/up, `.` shows the radar, SPACE breaks a wall, RETURN checks
  the oxygen count.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Alien.t88` | Reviewed reconstruction of the printed listing. |
| MiSTer Edition | `mister/Alien.t88` | English intro/credits, English HUD labels, a game-over screen with replay, and numpad 4/6/8 added alongside the printed controls. |

### What the MiSTer Edition changes

- Two English intro pages (title/credits, then controls) before the game.
- HUD labels `ENEGY` → `ENERGY` and `MAN` → `LIVES`.
- The original `END` on energy/time loss becomes a **GAME OVER** screen that
  shows the score and waits for SPACE to replay.
- Movement accepts numpad **4/6/8** in addition to the printed **1/3/5**, so the
  MiSTer core's default joystick-to-numpad mapping works. Down (2) is unchanged.
- The maze, alien behaviour, scoring, and oxygen rules are untouched.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay
shows the load hint, type `CLOAD` (the hint shows the internal tape name) and
press Return, then type `RUN` once the program has loaded. Tape loading runs at
5x by default. On the MiSTer Edition, press SPACE to pass each intro page.

## Verification

- **Original:** accepted against the archived `ALIEN.t88`: 113 lines,
  108 token-identical. The five remaining lines are comment box art; no
  executable line differs. DLE `Check!` reported no errors.
- **MiSTer Edition:** rebuilt with the deterministic native encoder from
  `source/mister.txt`; only the intended lines differ from the Original.
  Both images pass the headless CSCP PC-8001 behavior probe, including the game-over and intro-free replay path (12/12 assertions).

## Credits

Program by 斉藤匡邦. Transcribed, reviewed, and verified by Hubz for
preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 1*, printed pages 28-30 (code on 29-30).
