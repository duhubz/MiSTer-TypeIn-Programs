# 3-D Fighter

A wireframe-style arcade shooter for the NEC PC-6001, published in
*Program Pochette '84 Vol. 1* (printed pages 24-25).

![3-D Fighter gameplay](screenshots/gameplay.png)

- **Author:** K.M. (1984)
- **Platform:** PC-6001 / PC-6001mkII / PC-6601, N60-BASIC, 16 KB
- **Controls:** cursor keys or joystick to move; SPACE or the joystick button
  to fire.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/3-D Fighter.p6t` | Faithful reconstruction of the printed listing. |
| MiSTer Edition | `mister/3-D Fighter.p6t` | Adds a two-page English intro/credits screen and a replay fix. The original Japanese title routine is kept in the listing but is no longer called. |

## Running it on MiSTer

Mount the `.p6t` as a tape in the PC-6001 core. With **Tape auto-start** left
On (the default), the core answers the mode prompts, types `CLOAD`, and runs
the game. If auto-start is Off, type `CLOAD` and then `RUN`.

## Verification

No archive tape exists for this title. The build passed an 83/83 independent
per-line re-read against 600 dpi crops, the DLE 0.85 export is token-identical
to the studio native image, and the operator played the build.

## Credits

Program by K.M. Transcribed and verified by Hubz for preservation. The magazine
listing remains the work of its original author.
