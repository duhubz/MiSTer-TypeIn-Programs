# Mischievous Crow

Steer your flying crow across the sky and drop bombs on rival crows to clear each wave.

![Mischievous Crow title](screenshots/title.png) ![Mischievous Crow gameplay](screenshots/gameplay.png)

- **Author:** AOBA
- **Publication:** Micom BASIC, March 1985 (titled *イタズラ カラス*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (47-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start:** Begin / Replay
  - **D-Pad Left / Right:** Turn crow
  - **A:** Drop bomb

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Mischievous Crow.nes` | Scan-faithful rebuild of AOBA's Micom BASIC listing and 1 KB BG screen. |
| MiSTer Edition | `mister/Mischievous Crow.nes` | Adds a 2-page English intro screen and converts title prompt quotes to ASCII while preserving Game Over replay. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 47/47 lines — Dual-pass scan transcription verified against Micom BASIC March 1985 page scans (matching ASCII [START] brackets on line 50); rebuilt with 1 KB BG screen and verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by AOBA. Archive preservation by **Ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2022/09/mischievous-crow-aoba/)).
