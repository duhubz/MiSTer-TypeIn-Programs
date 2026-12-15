# Maze Game

Navigate the maze car from `START` in the top-left to `GOAL` in the bottom-left before timer Mario walks off the left side of the bottom bar. Remaining time adds bonus points before the next faster round begins.

![Maze Game title](screenshots/title.png) ![Maze Game gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Nintendo Family Computer and Family Basic Perfect Book (titled *迷路ゲーム*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (39-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **D-Pad:** Steer car through the maze
  - **Start (Game Over, MiSTer Edition):** Restart cleanly

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Maze Game.nes` | Faithful reconstruction of the Nintendo Family Basic Perfect Book maze racer listing (preserves printed 15-star scroll on line 56 and `LOCATE /7,9` typo on line 810). |
| Original (Bugfixed) | `original/Maze Game (Bugfixed).nes` | Fixes line 56 extra star character that caused bottom-row screen scroll and fixes line 810 `LOCATE /7,9` / `TR$` syntax errors. |
| MiSTer Edition | `mister/Maze Game.nes` | Adds a 2-page English intro, trims line 56 to 14 stars to prevent top-row scrolling, and replaces Game Over `INPUT` with Start-to-retry without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 39/39 lines — Dual-pass scan transcription confirmed printed line 56 extra `*` (15 stars causing row-23 scroll) and line 810 `LOCATE /7,9` typo; Original preserves printed listing, Bugfixed and MiSTer Edition fix both and verify in CSCP.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/10/maze-game/)).
