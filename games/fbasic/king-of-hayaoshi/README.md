# King of Hayaoshi

A 2-player buzzer quiz game featuring 32 large character graphics revealed pixel-by-pixel. Buzz in to identify the mystery character from the eight lineup choices; reaching 3 points wins the match, while hitting 2 points triggers a block-chance showdown.

![King of Hayaoshi title](screenshots/title.png) ![King of Hayaoshi gameplay](screenshots/gameplay.png)

- **Author:** Shinichi Fujimoto
- **Publication:** Micom BASIC, January 1993 (titled *KING OF 早押し*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (101-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **P1 D-Pad Left / Right:** Select difficulty level (1–3) on title
  - **P1 Start:** Begin game
  - **P1 / P2 A:** Buzz in, then confirm character guess
  - **P1 / P2 D-Pad Up / Down:** Move character selection cursor

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/King of Hayaoshi.nes` | Scan-faithful Family BASIC V3 listing (restoring line 370 F=PEEK(&H73)) paired with the 1 KB BG scoreboard rebuilt from the magazine diagram. |
| MiSTer Edition | `mister/King of Hayaoshi.nes` | Adds a 2-page English intro, translates match-point and block prompts, and returns cleanly to the title screen without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 101/101 lines — Dual-pass scan transcription verified against archive ROM (catching archive typist error E->F on line 370); 1 KB BG scoreboard reconstructed from Micom BASIC Fig. 1; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Shinichi Fujimoto. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/king-of-hayaoshi-shinichi-fujimoto/)).
