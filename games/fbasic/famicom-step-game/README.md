# Famicom Daisakusen Family Basic Step Game

Move Penpen around a walled arena to paint every empty tile with apples before the chasing fly catches you. Each cleared room adds an extra barrier tile.

![Famicom Daisakusen Family Basic Step Game title](screenshots/title.png) ![Famicom Daisakusen Family Basic Step Game gameplay](screenshots/gameplay.png)

- **Author:** Shogakukan
- **Publication:** Famicom Daisakusen Family Basic Step (Shogakukan), Vol. 2 (titled *ファミコン大作戦 ファミリーベーシック ステップ*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (52-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **D-Pad:** Move Penpen in 4 directions
  - **Start (Game Over, MiSTer Edition):** Restart cleanly

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Famicom Daisakusen Family Basic Step Game.nes` | Faithful reconstruction of the Famicom Daisakusen Step book maze-painting game with extracted BG walls. |
| MiSTer Edition | `mister/Famicom Daisakusen Family Basic Step Game.nes` | Adds a 2-page English intro and replaces the Game Over `PAUSE`/`RUN` prompt with Start-to-replay without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 52/52 lines — Dual-pass 52/52 scan transcription matched Step Game.nes archive token-for-token; Original preserves `3030 PAUSE` and MiSTer Edition adds gamepad Start replay.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Shogakukan. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/09/famicom-daisakusen-family-basic-step-game/)).
