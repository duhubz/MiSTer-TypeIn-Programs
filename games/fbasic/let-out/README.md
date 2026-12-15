# Let Out

A billiards-style sliding puzzle spanning 8 rounds. Once you or an ink bottle start sliding, you don't stop until hitting an obstacle; knock every ink bottle through the outer bricks, then slide into the exit.

![Let Out title](screenshots/title.png) ![Let Out gameplay](screenshots/gameplay.png)

- **Author:** Shigenori Hayase
- **Publication:** Micom BASIC, January 1989
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (29-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **D-Pad:** Select direction shown on the HUD
  - **A or B:** Launch in the selected direction (tap quickly)

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Let Out.nes` | Faithful reconstruction of Shigenori Hayase's Micom BASIC January 1989 sliding-block puzzle with extracted BG. |
| MiSTer Edition | `mister/Let Out.nes` | Adds a 2-page English intro and translates the bottom-right direction indicator (`RIGHT`/`LEFT`/`DOWN`/`UP`) and error prompt to ASCII. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 29/29 lines — Dual-pass scan transcription expanded function-key macros and verified all 8 stage DATA checksums in CSCP; Original and MiSTer Edition verified.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Shigenori Hayase. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/let-out-shigenori-hayase/)).
