# Star Dust

Launch your rocket from the lunar surface and dodge horizontal asteroid streams to reach the top of the screen before fuel runs out.

![Star Dust title](screenshots/title.png) ![Star Dust gameplay](screenshots/gameplay.png)

- **Author:** Hisanori Takeuchi
- **Publication:** Micom BASIC, January 1985 (titled *スターダスト*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (51-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Hold A:** Thrust upward
  - **D-Pad Left / Right:** Steer ship
  - **Start:** Replay after Game Over

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Star Dust.nes` | Scan-faithful rebuild of the Micom BASIC January 1985 listing and 1 KB background screen (restoring line 320 `Y2=41` and line 480 Enemy 4 collision omitted in the archive `.nes`). |
| MiSTer Edition | `mister/Star Dust.nes` | Adds a 2-page English intro screen and a Start-to-replay prompt on Game Over (with the scan-verified line 320 and 480 fixes). |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 51/51 lines — Dual-pass scan transcription verified against Micom BASIC January 1985 page scan, fixing archive .nes errors on line 320 (T2=4 -> Y2=41) and omitted line 480 (Enemy 4 collision); rebuilt with 1 KB BG screen and verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Hisanori Takeuchi. Archive preservation by **Ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2022/09/star-dust-hisanori-takeuchi/)).
