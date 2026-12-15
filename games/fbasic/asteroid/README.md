# Asteroid

Steer your spacecraft left and right through an endless asteroid field (`GAME A` or `GAME B`). Screen wrap-around lets you slip from edge to edge, flags award +20 bonus points, and periodic blue slow-down phases offer a brief breather.

![Asteroid title](screenshots/title.png) ![Asteroid gameplay](screenshots/gameplay.png)

- **Author:** Nakanishi Akifumi
- **Publication:** Micom BASIC, February 1986 (titled *アステロイド*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (67-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **Select:** Choose `GAME A` or `GAME B` on the title screen
  - **Start:** Begin / Restart after Game Over
  - **D-Pad Left / Right:** Steer ship

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Asteroid.nes` | Faithful reconstruction of Nakanishi Akifumi's Micom BASIC listing in self-booting NROM-256 Family BASIC V3 format. |
| MiSTer Edition | `mister/Asteroid.nes` | Adds a 2-page English intro screen, translates Japanese score ranks to English, and returns cleanly to the title screen on Start. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 67/67 lines — Reconstructed faithfully from Micom BASIC February 1986 listing scan with M5 (0xFD) title banner verified via pixel grid and Gaming Alexandria preservation notes.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Nakanishi Akifumi. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/11/asteroid/)).
