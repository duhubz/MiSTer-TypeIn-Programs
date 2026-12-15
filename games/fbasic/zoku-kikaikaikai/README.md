# Zoku Kikaikaikai

Defend the shrine until 6:00 AM across 6 stages by dodging yokai projectiles and defeating stage bosses.

![Zoku Kikaikaikai title](screenshots/title.png) ![Zoku Kikaikaikai gameplay](screenshots/gameplay.png)

- **Author:** Takashi Endo
- **Publication:** Micom BASIC, October 1987 (titled *続・奇々怪界*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (73-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start:** Begin game
  - **D-Pad Left / Right:** Move
  - **A:** Jump
  - **B:** Throw talisman

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Zoku Kikaikaikai.nes` | Faithful reconstruction of Takashi Endo's Micom BASIC October 1987 action listing with extracted shrine BG. |
| MiSTer Edition | `mister/Zoku Kikaikaikai.nes` | Adds a 2-page English intro/how-to screen and translates Japanese title/stage messages without overflowing screen margins. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 73/73 lines — Dual-pass scan reconstruction audited against Micom BASIC October 1987 listing and ximwix archive BG/NES ROM. Both Original and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Takashi Endo. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2023/12/zoku-kikaikaikai-takashi-endo/)).
