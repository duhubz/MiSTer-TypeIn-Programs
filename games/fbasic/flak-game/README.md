# Flak Game

Slide the mountain anti-aircraft cannon left and right to shoot down flying Spinners (300 pts), Knit Pickers (100 pts), and Fighter Flies (50 pts). Each hit refunds your Achilles ammo; running out ends the game.

![Flak Game title](screenshots/title.png) ![Flak Game gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Shogakukan Introductory Encyclopedia Series 191: You Can Make It Too!! Family Computer Games (titled *高射砲ゲーム*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (70-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **D-Pad Left / Right:** Aim cannon
  - **A:** Fire shot
  - **Start (Game Over):** Restart with preserved high score

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Flak Game.nes` | Faithful reconstruction of the Shogakukan Encyclopedia 191 anti-aircraft shooter listing with mountain/starfield BG. |
| MiSTer Edition | `mister/Flak Game.nes` | Adds a 2-page English intro and controls guide; Start-to-replay already skips the intro cleanly. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 70/70 lines — Dual-pass 70/70 scan transcription verified directly against printed Shogakukan listing; Original and MiSTer Edition verified in live shooting CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/09/flak-game/)).
