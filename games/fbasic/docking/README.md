# Docking

Guide your descending spacecraft onto the moving dock at the bottom of the screen while dodging 8-way energy blasts.

![Docking title](screenshots/title.png) ![Docking gameplay](screenshots/gameplay.png)

- **Author:** Goro Takahashi
- **Publication:** Micom BASIC, July 1985 (titled *ドッキング*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (18-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start:** Begin game
  - **D-Pad Left / Right:** Horizontal thrust
  - **A:** Hold to slow descent

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Docking.nes` | Faithful reconstruction of Goro Takahashi's Micom BASIC listing and 1 KB BG screen. |
| MiSTer Edition | `mister/Docking.nes` | Adds a 2-page English intro screen and translates the title prompt and author credit to English. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 18/18 lines — Dual-pass 18/18 scan reconstruction matched ximwix's Docking .nes archive token-for-token and layout-for-layout, embedded with 1 KB BG screen.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Goro Takahashi. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/03/docking-goro-takahashi/)).
