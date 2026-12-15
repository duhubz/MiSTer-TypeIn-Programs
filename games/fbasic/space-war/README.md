# Space War

Pilot a momentum-based fighter above a lunar base and shoot down the descending enemy saucer while dodging its shots.

![Space War title](screenshots/title.png) ![Space War gameplay](screenshots/gameplay.png)

- **Author:** Dr. D
- **Publication:** Micom BASIC, July 1985
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (49-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad:** Thrust (Up/Down/Left/Right; diagonals ignored)
  - **A:** Fire laser
  - **Start / A (MiSTer Edition):** Advance intro and replay after Game Over

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Space War.nes` | Faithful reconstruction of Dr. D's Micom BASIC July 1985 listing (ends with END at line 700). |
| MiSTer Edition | `mister/Space War.nes` | Includes 2-page English title/instructions screen and Start/A Game Over replay loop skipping the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 49/49 lines — Dual-pass scan reconstruction audited against Micom BASIC July 1985 listing (0 disagreements) and ximwix reconstructed BG. Both Original and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Dr. D. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/03/space-war-dr-d/)).
