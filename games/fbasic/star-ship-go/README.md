# Star Ship Go!!

Pilot your starship through 4 pursuing enemy craft and homing shots while firing missiles upward.

![Star Ship Go!! title](screenshots/title.png) ![Star Ship Go!! gameplay](screenshots/gameplay.png)

- **Author:** Gokudon
- **Publication:** Micom BASIC, April 1985 (titled *スターシップGO!!*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (51-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad:** Fly (4 directions)
  - **A:** Fire upward
  - **Start:** Replay after Game Over (MiSTer Edition)

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Star Ship Go.nes` | Scan-faithful rebuild of the Micom BASIC April 1985 listing and 1 KB background screen (restoring line 300 `<5` collision, line 362 1UP flag erase, and line 390 `O4EA` MML). |
| MiSTer Edition | `mister/Star Ship Go.nes` | Adds a 2-page English intro screen and adds a Game Over / Start replay loop that skips the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 51/51 lines — Dual-pass scan transcription verified against Micom BASIC April 1985 page scan, restoring line 300 <5 threshold, omitted 1UP flag erase on line 362, and line 390 O4EA MML vs archive .nes; rebuilt with 1 KB BG and verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Gokudon. Archive preservation by **Ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2022/09/star-ship-go-gokudon/)).
