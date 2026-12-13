# ファイター / Fighter

A two-player tactical arena duel for the NEC PC-8001: two fighter jets (`●` and
`○`) fly across a walled arena, rotating through eight directions and firing
missiles (`*`) at each other. In Mode 2, the arena starts filled with yellow
blocks and missiles can only travel through black paths carved by the fighters.

![Fighter gameplay](screenshots/gameplay.png)

- **Author:** 杉原光昭 (Mitsuaki Sugihara), 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:**
  - **Player 1 (`●`, yellow):** **X** turns clockwise; **Z** or **GRPH/ALT**
    fires (`Z` added in MiSTer Edition).
  - **Player 2 (`○`, white):** **Numpad 2** turns; **Numpad `.`** (or the
    printed **Numpad `,`**) fires (`Numpad .` added in MiSTer Edition).
  - **Setup prompt:** Enter `ROUNDS,MODE,SOUND` separated by commas (e.g.,
    `3,1,1` for 3 points, Mode 1 open arena, sound on; `2` selects Mode 2 fog
    arena, `0` disables sound).

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Fighter.t88` | Faithful 14-line reconstruction of the printed N-BASIC listing. |
| Original (Bugfixed) | `original/Fighter (Bugfixed).t88` | Japanese listing restoring missing printed line `70` so Player 1 moves and fires. |
| MiSTer Edition | `mister/Fighter.t88` | English intro/controls, English setup & win messages, `Z`/`Numpad .` fire bindings, restored line `70`, and SPACE replay loop. |

### What the MiSTer Edition changes

- **Two-page English intro** (`200`–`340`, called once from line `10` with
  SPACE key-release drain; skipped on replay via `RESTORE:GOTO15` on line `180`).
- **Setup & HUD translation:** `POINT,GAME,ｶﾝﾀﾝﾅSOUND` →
  `ROUNDS,MODE(1-2),SOUND(0-1)` (`15`), and `○ ﾉｶﾁ` / `● ﾉｶﾁ` → `○ WINS!` /
  `● WINS!` (`140`).
- **Restores missing printed line `70`:**
  `70 IFM=1THEN120ELSEX=X+X(I):Y=Y+Y(I):IFX<1THENX=1ELSEIFX>37THENX=37` so
  Player 1 moves along its facing vector and advances its missile (`120`).
- **Accessible fire keys:** accepts **Z** (`INP(5)=251`) alongside **GRPH**
  (`INP(8)=239`) on line `40`, and **Numpad `.`** (`INP(1)=191`) alongside
  **Numpad `,`** (`INP(1)=223`) on line `60`.
- **Replay loop:** replaces `END` on line `140` with `PRESS SPACE TO PLAY AGAIN`
  (`160`–`180`), `RESTORE:GOTO15`, and variable reset (`D=0:C=0:M=0:M1=0:J=0`)
  so `DIM` on line `10` and `DATA` on line `20` do not fail on replay.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. Type `CLOAD"FI"` (or `CLOAD`
when the tape overlay shows `FI`) and press Return, then type `RUN` once loaded.
On the MiSTer Edition, press SPACE to pass each intro page.

## Verification

- **Original:** `14/14` printed lines verified via blind two-pass transcription
  and 2x zoom crops, and compared against `typeinarchive` (`481_*` raw text
  matches `14/14`; `.t88` adds line `70` and remaps `INP(1)=191`) and Hubz's
  Gaming Alexandria `.t88` (`10/15` token-identical; lines `30`/`40`/`60`
  remapped for j80, line `70` added, line `90` extra space).
- **Original (Bugfixed):** `15` lines, verified via `t88` round-trip parse,
  `flow.analyze` (0 findings), and headless CSCP PC-8001 smoke test.
- **MiSTer Edition:** `37` lines, verified via `t88` round-trip parse,
  `flow.analyze` (0 findings), and headless CSCP PC-8001 tests covering both
  intro pages, setup prompt, Mode 1 & Mode 2 dual-player movement/firing, win
  screen, and intro-free replay (`RESTORE:GOTO15`).

## Credits

Program by 杉原光昭 (Mitsuaki Sugihara). Transcribed, reviewed, and verified by
Hubz for preservation. The magazine listing remains the work of its original
author.

## Source

*Program Pochette '84 Vol. 1*, printed pages 30–31 (listing on p. 31).
