# Star Dust II

A multi-directional scrolling space shooter where you battle agile enemy fighters before confronting the stage boss.

![Star Dust II title](screenshots/title.png) ![Star Dust II gameplay](screenshots/gameplay.png)

- **Author:** Hisanori Takeuchi
- **Publication:** Micom BASIC, February 1986
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (42-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start:** Begin game
  - **D-Pad:** Up/Down control speed, Left/Right steer
  - **A / B:** Fire shot (one curves with steering, one flies straight)
  - **High-Score Entry:** **D-Pad Left/Right** select character, **A** confirm, **Select** backspace

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Star Dust II.nes` | Faithful reconstruction of Hisanori Takeuchi's Micom BASIC February 1986 listing with extracted starfield/boss BG. |
| MiSTer Edition | `mister/Star Dust II.nes` | Includes 2-page English title/instructions screen documenting controls and gamepad high-score entry (skipped on replay). |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 42/42 lines — Dual-pass scan reconstruction audited against Micom BASIC February 1986 listing and ximwix archive BG. High-score name entry natively uses gamepad (D-Pad/A/Select). Both Original and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Hisanori Takeuchi. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/11/star-dust-ii/)).
