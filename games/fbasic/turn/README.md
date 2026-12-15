# Turn

A clean Family BASIC adaptation of Reversi supporting both VS CPU and VS HUMAN play.

![Turn title](screenshots/title.png) ![Turn gameplay](screenshots/gameplay.png)

- **Author:** Studio-Crawl
- **Publication:** Micom BASIC, January 1996
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (46-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **Select:** Pick VS CPU / VS HUMAN on the title screen
  - **D-Pad:** Move cursor on the board
  - **A / B / Start:** Confirm mode / Place disc

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Turn.nes` | Faithful reconstruction of Studio-Crawl's Micom BASIC January 1996 Reversi listing. |
| MiSTer Edition | `mister/Turn.nes` | Adds a 2-page English title/instructions screen documenting mode selection and controls (skipped on replay). |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 46/46 lines — Dual-pass scan reconstruction audited against Micom BASIC January 1996 listing and ozidual archive NES ROM. Both Original and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Studio-Crawl. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/turn-studio-crawl/)).
