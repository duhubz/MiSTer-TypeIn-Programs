# Dungeon & Mario

Guide Mario through 11 monster-filled castle chambers. Eat apples to boost Hit Points, defeat enemies to raise Strength, and open the exit door once at least 2 of the room's 4 monsters are slain.

![Dungeon & Mario title](screenshots/title.png) ![Dungeon & Mario gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Family Computer Game Strategy Secret Techniques (Login) (titled *ダンジョン＆マリオ*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (50-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **D-Pad:** Move Mario, pick up apples, fight monsters, and exit through the left door
  - **Start (Victory / Death, MiSTer Edition):** Restart from Room 1

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Dungeon and Mario.nes` | Faithful reconstruction of the Login Original Game Collection 11-room dungeon action-RPG with brick chamber BG. |
| MiSTer Edition | `mister/Dungeon and Mario.nes` | Adds a 2-page English intro and replaces Game Over/Victory `END` statements with Start-to-retry without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 50/50 lines — Dual-pass scan transcription verified against Login Original Game Collection listing and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/09/dungeon-and-mario/)).
