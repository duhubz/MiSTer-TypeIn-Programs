# Famicom Daisakusen Family Basic Hop Game

Slide left and right along the bottom of the screen and shoot down the descending enemy craft for 10 points each across 3 lives.

![Famicom Daisakusen Family Basic Hop Game title](screenshots/title.png) ![Famicom Daisakusen Family Basic Hop Game gameplay](screenshots/gameplay.png)

- **Author:** Shogakukan
- **Publication:** Famicom Daisakusen Family Basic Hop (Shogakukan), Vol. 1 (titled *ファミコン大作戦 ファミリーベーシック ホップ*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (46-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Move ship
  - **A:** Fire upward
  - **Start:** Replay after Game Over (MiSTer Edition)

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Famicom Daisakusen Family Basic Hop Game.nes` | Faithful reconstruction of the Famicom Daisakusen book listing in self-booting NROM-256 Family BASIC V3 format. |
| MiSTer Edition | `mister/Famicom Daisakusen Family Basic Hop Game.nes` | Adds a 2-page English intro screen, translates the remaining lives counter to English, and adds a clean Start-to-replay Game Over loop. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 46/46 lines — Dual-pass 46/46 scan transcription matched Hop Game.nes archive token-for-token and layout-for-layout; both Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Shogakukan. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/09/famicom-daisakusen-family-basic-hop-game/)).
