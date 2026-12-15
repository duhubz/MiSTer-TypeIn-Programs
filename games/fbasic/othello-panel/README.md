# Othello Panel

A fast 2-player 12x12 action Othello variant. Penguins glide across the board placing and flipping panels; touching each other triggers a button-mashing Battle Mode, and special corner/change items spawn at 100 tiles.

![Othello Panel title](screenshots/title.png) ![Othello Panel gameplay](screenshots/gameplay.png)

- **Author:** Mabby
- **Publication:** Micom Basic (titled *オセロパネル*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (56-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A (P1):** Advance intro pages
  - **Start (P1):** Start game
  - **P1 / P2 D-Pad:** Move penguin
  - **P1 / P2 A Button:** Place panel
  - **P1 / P2 B Button:** Convert opponent panel (when holding Change item)
  - **A & B Alternating (Battle Mode):** Fill meter first to freeze opponent
  - **P1 Start / A (Match End, MiSTer Edition):** Play again

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Othello Panel.nes` | Faithful reconstruction of the printed Micom Basic 2-player 12x12 action Othello listing with extracted BG. |
| MiSTer Edition | `mister/Othello Panel.nes` | Adds a 2-page English intro and Start/A rematch prompt without dropping to BASIC END/RUN. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 56/56 lines — Dual-pass scan transcription verified against Micom Basic listing (recovering L480 1TOJX+1 and L290 i0i2) and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Mabby. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/othello-panel-mabby/)).
