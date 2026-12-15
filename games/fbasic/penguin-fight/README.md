# Penguin Fight

A 2-player tactical brick-arena duel. Collect randomly spawned stars (+3 points), strike your rival with aimed spinners (-5 points), or sneak across tiles while invisible before the timer turtle reaches the goal.

![Penguin Fight title](screenshots/title.png) ![Penguin Fight gameplay](screenshots/gameplay.png)

- **Author:** Mr.X
- **Publication:** Micom BASIC, January 1988
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (36-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **P1 / P2 D-Pad:** Move penguin or aim spawned projectile
  - **P1 / P2 B:** Spawn projectile at your location; press a direction after aiming to launch it
  - **P1 / P2 A + D-Pad:** Move stealthily (invisible)
  - **P1 Start (Match End):** Play another match

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Penguin Fight.nes` | Faithful reconstruction of Mr.X's Micom BASIC January 1988 listing (preserves printed `O4COEG` MML typo which triggers `?SN ERROR IN 30`). |
| Original (Bugfixed) | `original/Penguin Fight (Bugfixed).nes` | Fixes printed `O` instead of `0` inside MML `PLAY` strings on lines 30 (`O4C0EG`) and 150 (`0C0#CD...`), which caused `?SN ERROR IN 30`. |
| MiSTer Edition | `mister/Penguin Fight.nes` | Adds a 2-page English intro, fixes both `O`->`0` MML typos, translates victory banner, and restarts cleanly via Start without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 36/36 lines — Dual-pass scan transcription exposed printed letter `O` vs zero `0` typo in `PLAY` MML strings on lines 30 (`O4COEG`) and 150 (`OCO#CD...`). Original preserves scan; Bugfixed and MiSTer Edition fix both MML strings and verify in live CSCP.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Mr.X. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/penguin-fight-mr-x/)).
