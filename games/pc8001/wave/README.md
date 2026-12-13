# WAVE

An action-dodger for the NEC PC-8001: guide the hermit (`♠`) horizontally across the sky, holding SPACE to climb and releasing to descend, while collecting radiosondes (`♦`) and dodging waves (`■`) and hearts (`♥`).

![WAVE gameplay](screenshots/gameplay.png)

- **Author:** 加藤 充 (Mitsuru Kato), 1985
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** Hold **SPACE** or numpad **8** to fly up; release to fall down.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Wave.t88` | Reviewed reconstruction of the printed listing. |
| MiSTer Edition | `mister/Wave.t88` | English intro/credits, English HUD (`LIVES`) and error text, numpad 8 support alongside SPACE, and a game-over screen with intro-free replay. |

### What the MiSTer Edition changes

- Two English intro pages (title/credits, then controls/rules) before the game, with SPACE release drains and skipped on replay.
- HUD label `MAN` → `LIVES` (fitting the original 30-column layout) and error message `ﾀﾞﾖ IN` → `IN`.
- Adds numpad **8** (`INP(1)=254`) alongside **SPACE** (`INP(9)=191`) so the MiSTer core's default joystick-to-numpad Up mapping works.
- Replaces the bare `GAME OVER` prompt (`RUN`) with a centered **GAME OVER** screen showing the score and `PRESS SPACE TO PLAY AGAIN`, jumping back to line 20 so the intro is skipped on replay.
- Physics, scoring, collision logic, and wave animation are untouched.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay shows the load hint, type `CLOAD"WAVE"` (or `CLOAD`) and press Return, then type `RUN` once the program has loaded. On the MiSTer Edition, press SPACE to pass each intro page.

## Verification

- **Original:** 22 lines, verified against the printed scan and compared against the archived `Wave (Mitsuru Kato).t88`: all 22 lines match semantically and all graphic bytes (`0x86` `▇`, `0x87` `■`, `0xE8` `♠`, `0xE9` `♥`, `0xEA` `♦`) and `PRINT USING` spacing match. Only line 10 restores the printed double semicolon `CHR$(12);;:WIDTH` (archive has single `;`) and unspaced keyword formatting (`40`, `50`, `150`, `180`, `190`, `200`).
- **MiSTer Edition:** rebuilt with the deterministic native encoder from `source/mister.txt` (51 lines); `parse_t88`, `flow.analyze`, and `basic_checks.check_listing` pass with zero warnings.
- Both images pass headless CSCP `pc8001` verification (boot, `CLOAD"WAVE"`, `RUN`, gameplay, game over, and for MiSTer Edition: 2-page intro, numpad 8 upward flight, and intro-free replay).

## Credits

Program by 加藤 充 (Mitsuru Kato). Transcribed, reviewed, and verified for preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette '85 Vol. 4*, printed page 8.
