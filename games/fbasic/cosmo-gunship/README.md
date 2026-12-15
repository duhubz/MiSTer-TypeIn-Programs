# Cosmo Gunship

A 2-player gunship battle inside the deserted Planet Zeke base. Steer across destructible cover blocks, aim in 8 directions, and score 3 laser hits against your rival to win.

![Cosmo Gunship title](screenshots/title.png) ![Cosmo Gunship gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Family Computer Game Strategy Secret Techniques (Login) (titled *コスモガンシップ*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (55-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **P1 / P2 D-Pad:** Steer in 8 directions
  - **P1 / P2 A:** Fire laser
  - **P1 Start (Match End, MiSTer Edition):** Play again

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Cosmo Gunship.nes` | Faithful reconstruction of the Login Original Game Collection 2-player gunship arena shooter with extracted border BG. |
| MiSTer Edition | `mister/Cosmo Gunship.nes` | Adds a 2-page English intro, keeps the row-22 score HUD inside 28 columns, and uses Start + full sprite reset to start a rematch cleanly. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 55/55 lines — Dual-pass scan transcription verified against Login Original Game Collection listing and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/09/cosmo-gunship/)).
