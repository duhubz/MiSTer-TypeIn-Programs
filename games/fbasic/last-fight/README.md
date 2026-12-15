# Last Fight

Rotate the stationary starship at the center of the screen to shoot incoming colored spinners across rounds. Mode A is standard; Mode B adds a fog starfield.

![Last Fight title](screenshots/title.png) ![Last Fight gameplay](screenshots/gameplay.png)

- **Author:** Noboru Izakaya
- **Publication:** Micom BASIC, August 1985
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (23-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Rotate ship (8 directions)
  - **A:** Select Normal mode / Fire beam
  - **B:** Select Fog mode
  - **Start:** Replay after Game Over (MiSTer Edition)

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Last Fight.nes` | Faithful reconstruction of Noboru Izakaya's Micom BASIC listing in self-booting NROM-256 Family BASIC V3 format. |
| MiSTer Edition | `mister/Last Fight.nes` | Adds a 2-page English intro screen, translates remaining enemy/mode banners to English, and replays cleanly on Start without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 23/23 lines — Dual-pass scan reconstruction audited against Micom BASIC August 1985 listing and ximwix archive; both Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Noboru Izakaya. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/03/last-fight-noboru-izakaya/)).
