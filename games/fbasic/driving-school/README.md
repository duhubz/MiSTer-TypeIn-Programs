# Driving School -Basic Operations-

A realistic manual-transmission driving simulator where you start the ignition, match gear changes (`1`/`2`/`3`/`R`) to your speed to avoid knocking or stalling, obey traffic signals, and clear all 5 road checkpoints.

![Driving School -Basic Operations- title](screenshots/title.png) ![Driving School -Basic Operations- gameplay](screenshots/gameplay.png)

- **Author:** Akira Terai
- **Publication:** Micom BASIC, January 1992 (titled *自動車学校 ～基本操作編～*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (85-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start (Hold):** Clutch pedal (also restarts after Game Over)
  - **Start + D-Pad:** Shift gears (`Left`=1, `Up`=2, `Down`=3, `Right`=R; back to Neutral when opposing)
  - **Select:** Starter ignition
  - **D-Pad Left / Right:** Steer while driving
  - **A:** Accelerator
  - **B:** Brake

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Driving School.nes` | Faithful reconstruction of Akira Terai's Micom BASIC January 1992 manual-transmission driving simulator with extracted course BG. |
| MiSTer Edition | `mister/Driving School.nes` | Adds a 2-page English control guide (essential for clutch/starter/gearshift controls) and translates police/instructor messages cleanly. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 85/85 lines — Dual-pass scan reconstruction audited against Micom BASIC January 1992 listing and ozidual archive BG/NES ROM. Both Original and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Akira Terai. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/driving-school-basic-operations-akira-terai/)).
