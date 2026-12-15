# Window Wiping Panic!

Ride the window-washing gondola to scrub dirty windows clean while dodging flying hazards across 8 rounds.

![Window Wiping Panic! title](screenshots/title.png) ![Window Wiping Panic! gameplay](screenshots/gameplay.png)

- **Author:** Hidemi.U
- **Publication:** Micom BASIC, August 1986 (titled *窓ふきパニック!*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (66-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start:** Begin / Pause
  - **Select:** Skip round start fanfare
  - **D-Pad:** Move gondola
  - **A (Hold):** Wipe window
  - **High-Score Entry:** **D-Pad Left/Right** choose character, **A** confirm, **B** backspace

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Window Wiping Panic.nes` | Faithful reconstruction of Hidemi.U's Micom BASIC August 1986 action listing with extracted building BG. |
| MiSTer Edition | `mister/Window Wiping Panic.nes` | Adds a 2-page English intro and translates remaining in-game status labels cleanly within Family BASIC V3 memory limits. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 66/66 lines — Dual-pass scan reconstruction audited against Micom BASIC August 1986 listing and Devan Wolf archive BG/NES ROM. Both Original and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Hidemi.U. Archive preservation by **Devan Wolf** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/10/window-wiping-panic-hidemi-u/)).
