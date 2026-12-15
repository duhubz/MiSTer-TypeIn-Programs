# Full Power Olympic

An Olympic 100m sprint duel against Luigi across an Egyptian pyramid course where each won race increases Luigi's speed.

![Full Power Olympic title](screenshots/title.png) ![Full Power Olympic gameplay](screenshots/gameplay.png)

- **Author:** Hiroshi Araki
- **Publication:** Family Computer Magazine, August 1985 (titled *フルパワーオリンピック*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (24-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **A & B (Alternate rapidly):** Sprint toward the goal
  - **Start (Game Over):** Restart from Race 1

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Full Power Olympic.nes` | Faithful reconstruction of Hiroshi Araki's Family Computer Magazine August 1985 track sprint listing with extracted pyramid BG. |
| MiSTer Edition | `mister/Full Power Olympic.nes` | Adds a 2-page English intro, translates title/race/victory/Game Over messages, and restarts cleanly without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 24/24 lines — Dual-pass 24/24 scan transcription matched archive listing; Original and MiSTer Edition verified in headless CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Hiroshi Araki. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/full-power-olympic-hiroshi-araki/)).
