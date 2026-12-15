# Crisis Zone

Control MEGA across a scrolling ground field, constantly bouncing upward while fighting Spaceships and Starkillers with kicks and beam shots. Defeat all foes in a jump for chain points, or clear every enemy in a wave for an extra life.

![Crisis Zone title](screenshots/title.png) ![Crisis Zone gameplay](screenshots/gameplay.png)

- **Author:** Takahashi Tsukasa
- **Publication:** Family Computer Magazine, 1985-10 Issue 3 (titled *クライシスゾーン*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (99-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **Start:** Begin game
  - **D-Pad Left / Right:** Move MEGA
  - **A Button:** Fire beam gun
  - **B Button:** Kick

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Crisis Zone.nes` | Faithful reconstruction of the Family Computer Magazine Oct 1985 action shooter (preserves printed PARFECT spelling on line 540) with extracted BG. |
| MiSTer Edition | `mister/Crisis Zone.nes` | Adds a 2-page English intro and corrects the line 540 PARFECT typo to PERFECT while returning to the title screen cleanly. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 99/99 lines — Dual-pass scan transcription verified across all 6 Family Computer Magazine listing pages (10..990) and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Takahashi Tsukasa. Archive preservation by **Devan Wolf** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/crisis-zone-takahashi-tsukasa/)).
