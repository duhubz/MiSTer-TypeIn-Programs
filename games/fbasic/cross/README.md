# Cross

Guide Penpen across four lanes of traffic and a river of turtles to retrieve all four airplane parts one by one and assemble your plane at the top dock.

![Cross title](screenshots/title.png) ![Cross gameplay](screenshots/gameplay.png)

- **Author:** Kazunori
- **Publication:** Micom BASIC, January 1987
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (62-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **D-Pad:** Move Penpen across lanes and turtles
  - **Start (Game Over / Win):** Restart match

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Cross.nes` | Faithful reconstruction of Kazunori's Micom BASIC January 1987 Frogger-style action game (preserves printed `1-3*(I>3)` bug on line 110 causing `?IL ERROR`). |
| Original (Bugfixed) | `original/Cross (Bugfixed).nes` | Fixes printed line 110 palette bug `1-3*(I>3)` -> `1-2*(I>3)` per Gaming Alexandria correction notes (which otherwise caused `?IL ERROR`). |
| MiSTer Edition | `mister/Cross.nes` | Adds a 2-page English intro, applies the line 110 `1-2*(I>3)` palette fix, and restarts cleanly on Start without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 62/62 lines — Dual-pass scan transcription confirmed printed line 110 `1-3*(I>3)` triggers `?IL ERROR` on boot; Bugfixed and MiSTer Edition apply the `1-2*(I>3)` fix and verify in live CSCP.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Kazunori. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/cross-kazunori/)).
