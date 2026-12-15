# Crab's Love Story

Guide the crab across brick floors full of gaps while dodging an exploding enemy crab and an overhead flying disc to reach your true love at the top of the screen.

![Crab's Love Story title](screenshots/title.png) ![Crab's Love Story gameplay](screenshots/gameplay.png)

- **Author:** Kazuma Furukawa
- **Publication:** Micom BASIC, April 1986
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (45-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Move crab
  - **A:** Jump
  - **B:** Fill gaps in current floor (2 uses)
  - **Start:** Replay after Game Over or ending

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Crabs Love Story.nes` | Faithful reconstruction of Kazuma Furukawa's Micom BASIC listing in self-booting NROM-256 Family BASIC V3 format. |
| MiSTer Edition | `mister/Crabs Love Story.nes` | Adds a 2-page English intro screen and clean replay via Start without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 45/45 lines — Dual-pass scan reconstruction audited against Micom BASIC April 1986 listing and ximwix archive; both Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Kazuma Furukawa. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2026/09/crabs-love-story/)).
