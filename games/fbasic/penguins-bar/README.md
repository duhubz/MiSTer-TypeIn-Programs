# Penguin's Bar

Steer PenPen around an icy arena collecting gold coins while avoiding icebergs and walls, then grab the blue coin next to the bar to clear each round.

![Penguin's Bar title](screenshots/title.png) ![Penguin's Bar gameplay](screenshots/gameplay.png)

- **Author:** Kou Suzuki
- **Publication:** Micom BASIC, December 1985
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (39-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Turn PenPen 90 degrees
  - **Start:** Begin game

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Penguins Bar.nes` | Faithful reconstruction of Kou Suzuki's Micom BASIC listing as printed (with omitted non-ASCII box border characters and line 6650 spacing). |
| Original (Bugfixed) | `original/Penguins Bar (Bugfixed).nes` | Restores the omitted GRAPH border and UI diagram characters (lines 6000/6300/10000) and fixes line 6650 score spacing to match magazine screenshots. |
| MiSTer Edition | `mister/Penguins Bar.nes` | Builds on the Bugfixed listing with a 2-page English intro screen and fixed BUTTON spelling, starting new rounds cleanly without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 39/39 lines — Dual-pass scan reconstruction audited against Micom BASIC December 1985 listing. Original matches printed scan (blank unprinted box characters and line 6650 score wrap); Bugfixed restores missing GRAPH border/UI glyphs and fixes line 6650 spacing. All three variants verified in CSCP.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Kou Suzuki. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/10/penguins-bar-kou-suzuki/)).
