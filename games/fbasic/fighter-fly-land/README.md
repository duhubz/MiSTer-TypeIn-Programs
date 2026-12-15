# Fighter Fly Land

Guide Pen Pen across the arena, stun incoming Fighter Flies with the A button spark, and collide with stunned gray flies to defeat them.

![Fighter Fly Land title](screenshots/title.png) ![Fighter Fly Land gameplay](screenshots/gameplay.png)

- **Author:** Toshiaki Muramoto
- **Publication:** Micom BASIC, September 1985
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (32-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad:** Move Pen Pen
  - **A:** Shoot spark
  - **Start:** Replay after Game Over (MiSTer Edition)

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Fighter Fly Land.nes` | Faithful reconstruction of Toshiaki Muramoto's Micom BASIC listing in self-booting NROM-256 Family BASIC V3 format with BG screen. |
| MiSTer Edition | `mister/Fighter Fly Land.nes` | Adds a 2-page English intro screen and clean Start-button replay after Game Over without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 32/32 lines — Dual-pass scan reconstruction audited against Micom BASIC September 1985 listing and ximwix archive BG; both Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Toshiaki Muramoto. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/10/fighter-fly-land-toshiaki-muramoto/)).
