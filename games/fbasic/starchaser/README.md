# Starchaser

Hunt an enemy starship camouflaged by rapidly cycling background palettes. Follow the proximity sonar tones, fly directly over the foe, and press A to blast it (+10 points) while dodging incoming fire.

![Starchaser title](screenshots/title.png) ![Starchaser gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Family Computer Game Strategy Secret Techniques (Login) (titled *スターチェイサー*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (59-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **D-Pad:** Steer starship
  - **A (when `FIRE OK!`):** Fire close-range beam directly over enemy
  - **Start (Game Over):** Restart match

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Starchaser.nes` | Faithful reconstruction of the Login Original Game Collection sonar/stealth dogfight listing with palette-cycling starfield BG. |
| MiSTer Edition | `mister/Starchaser.nes` | Adds a 2-page English intro/sonar guide and clears stray enemy/projectile sprites on Game Over retry. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 59/59 lines — Dual-pass scan transcription verified against Login Original Game Collection listing and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/11/starchaser-%e3%82%b9%e3%82%bf%e3%83%bc%e3%83%81%e3%82%a7%e3%82%a4%e3%82%b5%e3%83%bc/)).
