# D.I.Y. Iron Man

Float and steer a carpenter's hammer to pound every nail flush into the brick wall before the timer runs out. Hitting a nail head at speed drives it deeper while glancing blows knock it upward, and crashing into walls costs 5 seconds.

![D.I.Y. Iron Man title](screenshots/title.png) ![D.I.Y. Iron Man gameplay](screenshots/gameplay.png)

- **Author:** Kenji Hosimoto
- **Publication:** Micom Basic, 1995-11 (titled *日曜大工の鉄人*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (111-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **Start:** Begin Round 1 / Toggle pause during gameplay
  - **D-Pad Left / Right:** Move hammer horizontally
  - **A Button (Hold):** Rise / Release to drop

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/D.I.Y. Iron Man.nes` | Faithful reconstruction of the Micom Basic Nov 1995 nail-hammering action game with extracted border BG. |
| MiSTer Edition | `mister/D.I.Y. Iron Man.nes` | Adds a 2-page English intro, translates title and level rank messages, fixes YOUR MISTAKE spelling, and trims comments for SRAM headroom. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 111/111 lines — Dual-pass scan transcription verified against Micom Basic Nov 1995 listing (including original comments); Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Kenji Hosimoto. Archive preservation by **Devan Wolf** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/10/d-i-y-iron-man-kenji-hosimoto/)).
