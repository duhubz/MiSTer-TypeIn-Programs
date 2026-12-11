# Bees!

A short reaction game for the NEC PC-6001: dodge the bees as they scroll
diagonally across the screen.

![Bees! gameplay](screenshots/gameplay.png)

- **Author:** 横田 啓 (Yokota Kei)
- **Platform:** PC-6001 / PC-6001mkII / PC-6601, N60-BASIC, 16 KB
- **Controls:** cursor keys or joystick to move.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Bees.p6t` | Faithful reconstruction of the printed listing. |
| MiSTer Edition | `mister/Bees.p6t` | Adds a two-page English intro/credits screen and a game-over screen that waits for SPACE and restarts without `RUN`. |

## Running it on MiSTer

Mount the `.p6t` as a tape in the PC-6001 core. With **Tape auto-start** left
On (the default), the core loads and runs the game. If auto-start is Off, type
`CLOAD` and then `RUN`. On the MiSTer Edition, press SPACE to pass the intro.

## Verification

No archive tape exists. The 9-line listing matched an independent per-line
re-read, and the native export is byte-identical to the operator's working DLE
build apart from the internal tape name.

## Credits

Program by 横田 啓. Transcribed and verified by Hubz for preservation. The
magazine listing remains the work of its original author.

## Source scan

The scan is filed as `PC-6001 Games.pdf` page 28. Publisher details are not yet
confirmed.
