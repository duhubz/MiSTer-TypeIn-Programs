# Boomerang

A 2-player court sport combining volleyball and block breaking. Hit the ball with your racket through the floating hoop so it locks on and smashes blocks to score (1 point on your side, 2 points on your opponent's side). First player to 15 points takes a set; first to 3 sets wins.

![Boomerang title](screenshots/title.png) ![Boomerang gameplay](screenshots/gameplay.png)

- **Author:** Terai Kusa
- **Publication:** Micom Basic, 1988-01 (titled *ブーメラン*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (76-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A (P1):** Advance intro pages
  - **P1 / P2 D-Pad:** Move active racket
  - **P1 / P2 A Button:** Hit ball
  - **P1 Start / A (Match End, MiSTer Edition):** Play again

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Boomerang.nes` | Faithful reconstruction of the Micom Basic Jan 1988 2-player hoop-and-block court duel with extracted BG. |
| MiSTer Edition | `mister/Boomerang.nes` | Adds a 2-page English intro and Start/A rematch reset without returning to the BASIC prompt. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 76/76 lines — Dual-pass scan transcription verified against upright Micom Basic Jan 1988 scan strips and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Terai Kusa. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/boomerang-terai-kusa/)).
