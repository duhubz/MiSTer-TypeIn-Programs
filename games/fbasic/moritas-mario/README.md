# Morita's Mario

Climb ladders from the 1st floor to reach the lady on the 7th floor while collecting apples for bonus points before the climbing fireball gets there first.

![Morita's Mario title](screenshots/title.png) ![Morita's Mario gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Nintendo Family Computer and Family Basic Perfect Book (titled *森田さんちのマリオ*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (33-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **D-Pad Left / Right:** Move Mario (screen edges warp to the opposite side)
  - **D-Pad Up:** Climb ladders
  - **Start (Game Over, MiSTer Edition):** Retry from Level 1

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Moritas Mario.nes` | Faithful reconstruction of the printed Perfect Book listing with ladder/apple BG (preserves line 320 `INPUT` retry prompt and `CHALENGE` spelling). |
| MiSTer Edition | `mister/Moritas Mario.nes` | Adds a 2-page English intro, replaces the Game Over `INPUT` retry prompt with `PRESS START`, resets sprite slots cleanly, and fixes `CHALLENGE` spelling. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 33/33 lines — Dual-pass scan transcription audited against Perfect Book listing and archive BG/NES ROM; Original preserves `320 INPUT` and `410 CHALENGE`, while MiSTer Edition converts retry to Start button and fixes spelling.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/10/moritas-mario/)).
