# Bomb Panic

Place bombs, fuse pieces, and ignition starters down into columns before the stack reaches the top. Light fuses to detonate chains and trigger the roulette for bonus clears.

![Bomb Panic title](screenshots/title.png) ![Bomb Panic gameplay](screenshots/gameplay.png)

- **Author:** Kenji Hosimoto
- **Publication:** Micom BASIC, February 1996 (titled *バクダンショリノテツジン*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (94-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start:** Begin game
  - **D-Pad Left / Right:** Choose piece and placement column
  - **A:** Drop piece immediately
  - **B:** Stop bomb roulette

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Bomb Panic.nes` | Scan-faithful rebuild of Kenji Hosimoto's Micom BASIC listing and 1 KB BG screen. |
| MiSTer Edition | `mister/Bomb Panic.nes` | Adds a 2-page English intro screen and trims comment-only REM headers so the program fits comfortably in V3 SRAM. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 94/94 lines — Dual-pass scan transcription verified against Micom BASIC February 1996 List 2 pages; all executable lines matched ozidual's .nes archive and restored 5-space RIGHT$ HUD alignment on lines 590-620; rebuilt with 1 KB BG and verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Kenji Hosimoto. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2022/10/bomb-panic-kenji-hosimoto/)).
