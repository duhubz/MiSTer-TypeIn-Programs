# Jumping Mario

Mario builds speed along a grassy cliff before launching over the water; distance over three jumps sets the best record in centimeters.

![Jumping Mario title](screenshots/title.png) ![Jumping Mario gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Nintendo Family Computer and Family Basic Perfect Book (titled *ジャンプング マリオ*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (51-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **A:** Begin each run after the whistle
  - **A & B (Alternate rapidly):** Accelerate before the cliff edge
  - **Start (After 3rd Try):** Start a new set of 3 jumps

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Jumping Mario.nes` | Faithful reconstruction of the Nintendo Family Computer and Family Basic Perfect Book long-jump listing with cliff BG. |
| MiSTer Edition | `mister/Jumping Mario.nes` | Adds a 2-page English intro and formats try labels as `1ST TRY`, `2ND TRY`, and `3RD TRY`. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 51/51 lines — Dual-pass scan reconstruction audited against Nintendo Family Basic Perfect Book listing (`FOR I=0 TO 2` loop); Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/09/jumping-mario/)).
