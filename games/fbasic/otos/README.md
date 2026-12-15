# Otos

A 2-player battle game where players customize holes in the arena and knock each other off the board using momentum and jumps. First to 5 points wins.

![Otos title](screenshots/title.png) ![Otos gameplay](screenshots/gameplay.png)

- **Author:** Kato Junichi
- **Publication:** Micom BASIC, March 1986
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (35-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Setup (before match):** 1P D-Pad moves cursor, **A** toggles floor holes, **Start** begins the match
  - **Match:** **1P / 2P D-Pad** to move, **A** to jump

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Otos.nes` | Faithful reconstruction of Kato Junichi's Micom BASIC March 1986 listing with extracted BG arena. |
| MiSTer Edition | `mister/Otos.nes` | Includes 2-page English title/instructions screen, translated victory banners, and clean Start/A replay preserving setup access without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 35/35 lines — Dual-pass scan reconstruction audited against Micom BASIC March 1986 listing and ximwix archive BG. Both Original and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Kato Junichi. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2026/01/otos/)).
