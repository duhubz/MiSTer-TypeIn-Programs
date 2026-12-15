# Soccer Shoot Game

A 4-shot penalty kick duel where Lady races in from the left flag and kicks spinning shots toward goalkeeper Mario. Kick timing determines power, curve, and height.

![Soccer Shoot Game title](screenshots/title.png) ![Soccer Shoot Game gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Shogakukan Introductory Encyclopedia Series 191: You Can Make It Too!! Family Computer Games (titled *サッカーシュートゲーム*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (101-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **B:** Send Lady running in
  - **A:** Time your kick at the ball
  - **Start (Match End):** Play another 4-kick match

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Soccer Shoot Game.nes` | Faithful reconstruction of the printed Shogakukan Encyclopedia 191 soccer timing listing (fixing two typos in the earlier tape/NES archive) with extracted scoreboard/goal BG. |
| MiSTer Edition | `mister/Soccer Shoot Game.nes` | Adds a 2-page English intro/controls guide, translates match results (`YOU LOSE!`/`DRAW!`/`YOU WIN!`), removes `SELECT -> END`, and replays cleanly without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 101/101 lines — Dual-pass 101/101 scan transcription caught two typos in the Gaming Alexandria `.nes` archive (`180 ヒキクケ` and `2620 KY=1` vs printed `ヒキワケ` and `KY=14`). Original built from verified print listing; MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/11/soccer-shoot-%e3%82%b5%e3%83%83%e3%82%ab%e3%83%bc%e3%82%b7%e3%83%a5%e3%83%bc%e3%83%88%e3%82%b2%e3%83%bc%e3%83%a0/)).
