# Well of Alka

Bounce the magic ball off your racket across 10 well stages and strike the mysterious creature's face to defeat it. At Game Over, press D-Pad to continue on the current stage.

![Well of Alka title](screenshots/title.png) ![Well of Alka gameplay](screenshots/gameplay.png)

- **Author:** Takanori Ishii
- **Publication:** Micom Basic, 1987-01 (titled *アルカの井戸*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (89-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages / Start game
  - **D-Pad Left / Right:** Move racket
  - **D-Pad Up (Continue prompt):** Continue from current stage

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Well of Alka.nes` | Faithful reconstruction of the Micom Basic Jan 1987 10-stage Arkanoid-style boss block breaker with extracted BG. |
| MiSTer Edition | `mister/Well of Alka.nes` | Adds a 2-page English intro, translates Continue and 10-stage victory text, removes stray L120 SCORE token, and loops back cleanly after ending. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 89/89 lines — Dual-pass scan transcription verified against upright Micom Basic Jan 1987 listing and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Takanori Ishii. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/well-of-alka-takanori-ishii/)).
