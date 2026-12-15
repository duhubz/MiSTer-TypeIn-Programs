# Penpen's Great Adventure

Guide Penpen 4,000 km to Penguin Land while dodging swarms of oncoming enemies that change every 500 km. Blue sprite #1 enemies boost Power (which increases running speed), and rare flashing Spinners grant temporary invincibility.

![Penpen's Great Adventure title](screenshots/title.png) ![Penpen's Great Adventure gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Family Computer Encyclopedia Part 8 (titled *ペンペンの大冒険*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (146-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **D-Pad Left / Right:** Move Penpen
  - **A Button:** Jump
  - **Start / A (Stage Clear / Game Over):** Continue to next stage / Replay

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Penpens Great Adventure.nes` | Faithful reconstruction of the Family Computer Encyclopedia Part 8 endless side-scrolling action game. |
| MiSTer Edition | `mister/Penpens Great Adventure.nes` | Adds a 2-page English intro (skipped on replay), translates stage and distance HUD labels, and supports Start/A stage clear and replay. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 146/146 lines — Dual-pass scan transcription verified across all three Encyclopedia Part 8 scan pages (10..1460) and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/11/penpens-great-adventure/)).
