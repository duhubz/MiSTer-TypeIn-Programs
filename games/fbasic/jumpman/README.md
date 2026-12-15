# Jumpman

Jump into descending flies before they reach the ground. Reach 10,000 points to win and trigger the ending celebration.

![Jumpman title](screenshots/title.png) ![Jumpman gameplay](screenshots/gameplay.png)

- **Author:** Noboru Izakaya
- **Publication:** Micom BASIC, June 1985
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (32-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Move
  - **A:** Jump
  - **Start:** Replay after Game Over

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Jumpman.nes` | Faithful reconstruction of Noboru Izakaya's Micom BASIC listing in self-booting NROM-256 Family BASIC V3 format. |
| MiSTer Edition | `mister/Jumpman.nes` | Adds a 2-page English intro screen and replays cleanly on Start without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 32/32 lines — Dual-pass scan reconstruction audited against Micom BASIC June 1985 listing and ximwix archive; both Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Noboru Izakaya. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/03/jumpman-noboru-izakaya/)).
