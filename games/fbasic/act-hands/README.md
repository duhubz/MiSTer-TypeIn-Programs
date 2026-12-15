# Act Hands

A 1P/2P falling-block rock-scissors-paper puzzle duel. Stack matching or winning hand chains to clear blocks toward your goal, or stack three special `JA` blocks to trigger a live Janken duel.

![Act Hands title](screenshots/title.png) ![Act Hands gameplay](screenshots/gameplay.png)

- **Author:** Rapas
- **Publication:** Micom BASIC, January 1991
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (96-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages / start game
  - **Select:** Cycle 1P / 2P / Color options on title
  - **B:** Move option cursor on settings screen / cycle values
  - **P1 / P2 D-Pad Left / Right / Down:** Move / fast-drop falling piece
  - **RPS Duel (D-Pad):** Down = Rock, Right = Scissors, Up = Paper

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Act Hands.nes` | Scan-faithful Family BASIC V3 listing with extracted 1 KB playfield BG. |
| MiSTer Edition | `mister/Act Hands.nes` | Adds a 2-page English intro, English RPS duel prompt, and clean sprite/array rematch reset. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 96/96 lines — Dual-pass scan transcription verified against archive ROM; Original and MiSTer Edition with 1 KB BG verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Rapas. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/act-hands-rapas/)).
