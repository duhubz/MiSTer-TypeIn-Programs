# War Game

Pilot your starfighter against 3 endlessly respawning enemy ships in deep space.

![War Game title](screenshots/title.png) ![War Game gameplay](screenshots/gameplay.png)

- **Author:** Junichi Kato
- **Publication:** Micom BASIC, May 1985 (titled *ウォーゲーム*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (49-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad:** Fly (4 directions)
  - **A:** Fire laser
  - **Start:** Replay after Game Over

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/War Game.nes` | Scan-faithful rebuild of Junichi Kato's printed Micom BASIC listing (preserving printed line 250 IFY2<50 typo) and 1 KB BG screen. |
| Original (Bugfixed) | `original/War Game (Bugfixed).nes` | Fixes printed line 250 IFY2<50 typo to IFY3<50 so enemy 3 pulls up cleanly on its own Y coordinate. |
| MiSTer Edition | `mister/War Game.nes` | Adds a 2-page English intro screen, applies the line 250 fix, and updates the Game Over prompt cleanly for gamepad replay. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 49/49 lines — Dual-pass scan transcription verified against Micom BASIC May 1985 page scan: Original preserves the printed line 250 IFY2<50 typo and [START] brackets; Bugfixed and MiSTer Edition apply the line 250 IFY3<50 fix; all variants rebuilt with 1 KB BG and verified in CSCP.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Junichi Kato. Archive preservation by **Ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2022/09/war-game-junichi-kato/)).
