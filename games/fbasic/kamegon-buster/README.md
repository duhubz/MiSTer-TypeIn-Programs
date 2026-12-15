# Kamegon Buster

Battle through 5 monster rooms with randomized pre-battle items to rescue the princess in this action-RPG arena game.

![Kamegon Buster title](screenshots/title.png) ![Kamegon Buster gameplay](screenshots/gameplay.png)

- **Author:** Hidetaka Nanbo
- **Publication:** Micom BASIC, February 1986
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (123-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start:** Advance monster/item screens / Use Swap Potion during battle
  - **D-Pad Left / Right:** Move (wraps at screen edges)
  - **A (Hold):** Attack mode (clash into monsters)
  - **B:** Shoot fireball

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Kamegon Buster.nes` | Faithful reconstruction of Hidetaka Nanbo's Micom BASIC February 1986 action RPG listing with extracted BG. |
| MiSTer Edition | `mister/Kamegon Buster.nes` | Adds a 2-page English intro/how-to screen, fixes printed spelling typos, and trims comments/labels for Family BASIC V3 RAM headroom. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 123/123 lines — Dual-pass scan reconstruction audited against Micom BASIC February 1986 listing and ximwix archive BG/NES ROM. Both Original and MiSTer Edition verified clean through live combat in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Hidetaka Nanbo. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/11/kamegon-buster/)).
