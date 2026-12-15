# High Speed

A top-down F1 racer where you steer through 5 curved courses and finish each leg before running out of fuel.

![High Speed title](screenshots/title.png) ![High Speed gameplay](screenshots/gameplay.png)

- **Author:** Hisanori Takeuchi
- **Publication:** Micom BASIC, February 1987
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (54-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start:** Begin race
  - **Select (Title):** Toggle Beginner mode (disables opponent collision)
  - **D-Pad Left / Right:** Steer
  - **A:** Accelerate
  - **B:** Brake

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/High Speed.nes` | Faithful reconstruction of Hisanori Takeuchi's Micom BASIC February 1987 F1 racing listing with extracted road/dashboard BG. |
| MiSTer Edition | `mister/High Speed.nes` | Adds a 2-page English intro and concise stage/fuel status banners while staying within Family BASIC V3 SRAM/RAM limits. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 54/54 lines — Dual-pass scan reconstruction audited against Micom BASIC February 1987 listing and Devan Wolf archive BG/NES ROM. Both Original and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Hisanori Takeuchi. Archive preservation by **Devan Wolf** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/10/high-speed-hisanori-takeuchi/)).
