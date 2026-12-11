# Rocket Journey

A one-screen arcade orbit game for the NEC PC-6001 (`ポケットに入るようなロケット旅行`). Your spacecraft travels in a continuous circular orbit while leaving a solid trail; steer the orbit's center toward the square base without crashing into the arena walls or your own path.

![Rocket Journey gameplay](screenshots/gameplay.png)

- **Author:** KAJA
- **Platform:** PC-6001 / PC-6001mkII / PC-6601, N60-BASIC, 16 KB (`PAGE 2`)
- **Controls:**
  - **Original:** Cursor keys (`↑`/`↓`/`←`/`→`, 4-way via `STICK(0)`); lowercase `s` to restart after Game Over.
  - **MiSTer Edition:** Cursor keys (`STICK(0)`), `WASD` (`INKEY$`), or Joystick (`STICK(1)`), with 8-way steering; `SPACE`, `s`/`S`, or joystick button (`STRIG`) to advance menus and replay.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Rocket Journey.p6t` | Faithful reconstruction of the printed 10-line listing (keeps printed `I=3` and the EOL-unterminated trailing quote on line 7 verbatim), with P6T `PAGE 2` auto-start footer. |
| MiSTer Edition | `mister/Rocket Journey.p6t` | Adds a two-page English title/credits and How to Play intro (`32×16`), adds `WASD`, joystick (`STICK(1)`/`STRIG(1)`), and 8-way diagonal steering, replaces the `"MEN"` / `"PUSH [s] KEY"` and ROM `EXEC` calls with an English Game Over screen (`GAME OVER`, `STAGE REACHED`, `STAGES CLEARED`), silences PSG after the crash rumble, drops unused `I=3`, and loops cleanly on `SPACE`/`s`/button without re-typing `RUN`. |

## Running it on MiSTer

Mount `Rocket Journey.p6t` as a tape in the PC-6001 core. Both `.p6t` images carry `PAGE 2` + auto-start metadata in their footer, so with **Tape auto-start** left On (the default), the core answers `How many pages?` with `2` and runs `CLOAD` + `RUN` automatically. If **Tape auto-start** is Off, answer `2` at `How many pages?`, then type `CLOAD` and `RUN`. On the MiSTer Edition, press `SPACE` (or joystick button) to pass the two intro pages.

## Verification

No archive tape exists. All 10 lines agreed between two independent blind passes, were visually verified on 4× line crops, passed `typein` syntax/flow/`parse_p6t` checks, and were play-tested by the operator.

## Credits

Program by KAJA. Transcribed and verified by Hubz for preservation. The magazine listing remains the work of its original author.

## Source scan

*Pochette* (`ポシェット`), printed page 28 (issue number and publication date are not printed on the page).
