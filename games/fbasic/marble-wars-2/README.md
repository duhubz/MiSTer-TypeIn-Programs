# Marble Wars 2

Two-player momentum physics duel where each player tries to knock the opponent marble off the edges of the arena.

![Marble Wars 2 title](screenshots/title.png) ![Marble Wars 2 gameplay](screenshots/gameplay.png)

- **Author:** LAP
- **Publication:** Micom BASIC, February 1986 (titled *マーブル・ウォーズ2*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (10-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **D-Pad (1P & 2P):** Accelerate marble
  - **Start:** Begin / Play again

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Marble Wars 2.nes` | Faithful reconstruction of LAP's Micom BASIC listing in self-booting NROM-256 Family BASIC V3 format. |
| MiSTer Edition | `mister/Marble Wars 2.nes` | Adds a 2-page English intro screen, restores the starfield dot in line 20 (PRINT CHR$(205)), and replays via Start without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 10/10 lines — Dual-pass scan reconstruction audited against Micom BASIC February 1986 listing using the printed GRAPH key legend; both Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by LAP. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/11/marble-wars-2/)).
