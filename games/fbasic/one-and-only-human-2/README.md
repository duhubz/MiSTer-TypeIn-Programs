# One and Only Human PART 2

Collect every mark in the walled `$` chamber while dodging interior walls and the chaser. Special tiles trigger cloak (`+`), enemy invisibility (`¥`), screen blackout (`!`), nonstop glide (`-`), or reset (`?`).

![One and Only Human PART 2 title](screenshots/title.png) ![One and Only Human PART 2 gameplay](screenshots/gameplay.png)

- **Author:** Goro-Chin
- **Publication:** Program Pochette, Vol. 11 (titled *と一め一人間 PART2*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (56-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **Start:** Begin from title / Retry after Game Over (MiSTer Edition; Original uses Select on Game Over)
  - **D-Pad:** Move character

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/One and Only Human PART 2.nes` | Faithful reconstruction of Goro-Chin's Program Pochette Vol. 11 maze/stealth chase game. |
| MiSTer Edition | `mister/One and Only Human PART 2.nes` | Adds a 2-page English intro/item guide, translates title/credit to ASCII, and changes Game Over retry from Select+`RUN` to Start without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 56/56 lines — Dual-pass scan transcription matched archive `.nes` oracle; Original and MiSTer Edition verified through title and live gameplay in headless CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Goro-Chin. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/11/one-and-only-human-part-2-%e3%81%a8%e4%b8%80%e3%82%81%e4%b8%80%e4%ba%ba%e9%96%93/)).
