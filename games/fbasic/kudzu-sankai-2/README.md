# Kudzu Sankai 2

A 12-stage block-breaking arcade game featuring inertial paddle physics and unbreakable barriers starting in Round 3. Break every destructible tile to advance; use Continue on the title screen to retry from your last stage.

![Kudzu Sankai 2 title](screenshots/title.png) ![Kudzu Sankai 2 gameplay](screenshots/gameplay.png)

- **Author:** Mitochi
- **Publication:** Micom Basic, 1989-01 (titled *くずさんかい2*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (69-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **Select:** Toggle START / CONTINUE on title screen
  - **Start:** Launch round
  - **D-Pad Left / Right:** Move paddle (with momentum)

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Kudzu Sankai 2.nes` | Faithful reconstruction of the Micom Basic Jan 1989 12-stage inertial Arkanoid-style game with extracted border BG. |
| MiSTer Edition | `mister/Kudzu Sankai 2.nes` | Adds a 2-page English intro, romanizes title and author text, and resets back to the title screen after clearing stage 12 without re-showing intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 69/69 lines — Dual-pass scan transcription verified against upright Micom Basic Jan 1989 listing (preserving complete line 430 string) and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Mitochi. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/kudzu-sankai-2-mitochi/)).
