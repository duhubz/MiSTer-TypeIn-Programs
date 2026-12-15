# Crab Carry the Flag

Guide a crab across 3 escalating stages filled with patrolling hazards to collect flags at the top of the screen and bring them back down. Deliver 5 flags to clear each scene.

![Crab Carry the Flag title](screenshots/title.png) ![Crab Carry the Flag gameplay](screenshots/gameplay.png)

- **Author:** Kazuyuki Nishiyama
- **Publication:** Micom BASIC, December 1984 (titled *かにさんのはたはこび*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (64-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad:** Move crab
  - **A / Start:** Begin game / Replay after Game Over

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Crab Carry the Flag.nes` | Scan-faithful rebuild of Kazuyuki Nishiyama's Micom BASIC listing and 1 KB BG screen. |
| MiSTer Edition | `mister/Crab Carry the Flag.nes` | Adds a 2-page English intro screen, translates the title banner to English, and cleanly loops back to the title screen with Start or A after Game Over. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 64/64 lines — Dual-pass scan transcription verified against Micom BASIC December 1984 page scan (restoring colon on line 670 and spacing on lines 630 and 680 vs archive .nes); rebuilt with 1 KB BG screen and verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Kazuyuki Nishiyama. Archive preservation by **Ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2022/09/crab-carry-the-flag-kazuyuki-nishiyama/)).
