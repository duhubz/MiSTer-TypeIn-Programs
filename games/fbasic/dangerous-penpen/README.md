# Dangerous PENPEN

Catch falling bombs dropped from the UFO overhead before the fuse reaches Pauline below.

![Dangerous PENPEN title](screenshots/title.png) ![Dangerous PENPEN gameplay](screenshots/gameplay.png)

- **Author:** Tomokazu Taniyama
- **Publication:** Micom BASIC, February 1985 (titled *デンジャラス・ペンペン*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (19-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Move penguin left / right
  - **Start:** Replay after Game Over (MiSTer Edition)

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Dangerous PENPEN.nes` | Scan-faithful rebuild of Tomokazu Taniyama's Micom BASIC listing and 1 KB BG screen. |
| MiSTer Edition | `mister/Dangerous PENPEN.nes` | Adds a 2-page English intro screen and replaces the Game Over keyboard INPUT prompt with a Start button replay loop. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 19/19 lines — Dual-pass scan transcription verified against Micom BASIC February 1985 page scan (restoring line 1 A$="O" and line 40 colon before INPUT vs archive .nes); rebuilt with 1 KB BG screen and verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Tomokazu Taniyama. Archive preservation by **Ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2022/09/dangerous-penpen-tomokazu-taniyama/)).
