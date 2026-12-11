# Galaxy Wars

A rocket game for the NEC PC-6001: thrust upward, dodge meteors, and clear the
UFOs. The listing includes a construction mode where you draw your own meteor
characters.

| Title | Gameplay |
|---|---|
| ![Galaxy Wars title screen](screenshots/title.png) | ![Galaxy Wars gameplay](screenshots/gameplay.png) |

- **Author:** STAR-REM (STAR ONE SOFT), 1984
- **Platform:** PC-6001 / PC-6001mkII / PC-6601, N60-BASIC, 16 KB
- **Controls:** LEFT/RIGHT cursor keys move the rocket; SPACE thrusts upward.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Galaxy Wars.p6t` | The operator's play-tested DLE image, token-identical to the reviewed native export. |
| MiSTer Edition | `mister/Galaxy Wars.p6t` | Adds a two-page English intro/credits screen and translates the stage-clear and construction-error messages. The original title menu is kept. |

At the title menu, `1` starts the game and `2` enters construction.

## Running it on MiSTer

Mount the `.p6t` as a tape in the PC-6001 core. With **Tape auto-start** left
On (the default), the core loads and runs the game. If auto-start is Off, type
`CLOAD` and then `RUN`. On the MiSTer Edition, press SPACE to pass the intro.

The MiSTer Edition uses a DLE-compatible container with an auto-run footer. Its
tokenized program is identical to the documented English variant; only the
container name and padding differ.

## Verification

No archive tape exists. The 104-line listing passed an independent per-line
re-read (7 class-A corrections), and the operator play-tested the DLE image.

## Credits

Program by STAR-REM (STAR ONE SOFT). Transcribed and verified by Hubz for
preservation. The magazine listing remains the work of its original author.

## Source scan

The source is a standalone two-page scan, printed pages 26-27. Publication
details are not yet confirmed.
