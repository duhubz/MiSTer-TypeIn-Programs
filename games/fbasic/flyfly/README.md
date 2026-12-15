# FLYFLY

Pilot the Starship above asteroid S3612-09 with inertial thrusters. Shoot down Fighter Flies and scout NitaNitas while collecting Spinners for +50 fuel and avoiding invincible rising Fireballs.

![FLYFLY title](screenshots/title.png) ![FLYFLY gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Famicom Software Collection 001: Famicom Strategy, Vol. 1
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (65-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **Start:** Launch from title / Replay after Game Over
  - **D-Pad Left / Right:** Fire thrusters (consumes fuel; reverse thrust to brake)
  - **A:** Fire shot upward

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/FLYFLY.nes` | Faithful reconstruction of the Famicom Software Collection 001 inertial space shooter listing with starfield/HUD BG. |
| MiSTer Edition | `mister/FLYFLY.nes` | Adds a 2-page English intro and controls guide; Start-to-replay already skips the intro cleanly. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 65/65 lines — Dual-pass scan transcription verified against Famicom Software Collection 001 listing and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/09/flyfly/)).
