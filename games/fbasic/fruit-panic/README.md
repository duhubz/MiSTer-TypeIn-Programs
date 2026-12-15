# Fruit Panic

Patrol the brick walkway beneath two tall trees and blast swooping birds above you before they reach any of the 8 hanging fruits. Each bird defeated awards 10 points.

![Fruit Panic title](screenshots/title.png) ![Fruit Panic gameplay](screenshots/gameplay.png)

- **Author:** Kimura-kun
- **Publication:** Micom BASIC, September 1984 (titled *フルーツパニック*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (23-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Move left / right
  - **A / B:** Shoot wide blast above you
  - **Start:** Replay after Game Over (MiSTer Edition)

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Fruit Panic.nes` | Faithful NROM-256 rebuild of Kimura-kun's Micom BASIC listing and 1 KB BG screen. |
| MiSTer Edition | `mister/Fruit Panic.nes` | Adds a 2-page English intro screen, translates the shot shout prompt to English, and adds a clean Start-to-replay Game Over loop. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 23/23 lines — Dual-pass scan transcription verified against Micom BASIC September 1984 page scan (23/23 lines exact match to Ozidual's preserved .nes archive), rebuilt with extracted 1 KB BG screen, and smoke-tested in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Kimura-kun. Archive preservation by **Ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2022/09/fruit-panic-kimura-kun/)).
