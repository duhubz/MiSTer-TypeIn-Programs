# Space Rocky II

Navigate an asteroid belt and launch your scout to retrieve rare space minerals and return them to your ship across 9 stages.

![Space Rocky II title](screenshots/title.png) ![Space Rocky II gameplay](screenshots/gameplay.png)

- **Author:** Muramoto Toshiaki
- **Publication:** Micom BASIC, March 1986
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (34-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Steer ship
  - **D-Pad Up / Down:** Steer scout vertically
  - **B:** Launch scout
  - **Start:** Begin game

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Space Rocky II.nes` | Faithful reconstruction of Muramoto Toshiaki's Micom BASIC March 1986 listing as printed (with line 143 F=F-0 misprint). |
| Original (Bugfixed) | `original/Space Rocky II (Bugfixed).nes` | Fixes printed line 143 typo F=F-0 to F=F-O so rising sparks move toward the player. |
| MiSTer Edition | `mister/Space Rocky II.nes` | Based on Bugfixed with a 2-page English title/instructions screen (skipped on replay). |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 34/34 lines — Dual-pass scan reconstruction audited against Micom BASIC March 1986 listing and ximwix archive BG. Original preserves the printed F=F-0 misprint on line 143; Bugfixed and MiSTer Edition restore F=F-O so sparks rise normally. All three ROMs verified clean in CSCP.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Muramoto Toshiaki. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2026/01/space-rocky-ii/)).
