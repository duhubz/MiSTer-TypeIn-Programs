# Mario's Transformation Panic

A relentless enemy sprite hunts you down while changing forms. Morph to match its current character before impact to score +10 points—a mismatch deals 1 damage (10 damage ends the game). Use screen wraparound to outmaneuver your pursuer.

![Mario's Transformation Panic title](screenshots/title.png) ![Mario's Transformation Panic gameplay](screenshots/gameplay.png)

- **Author:** Programmer Takeshi
- **Publication:** Family Computer Magazine, March 1986 (titled *マリオの変身パニック*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (45-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **D-Pad:** Move (wraps across screen edges)
  - **A / B:** Cycle forward / backward through 9 character forms
  - **Start:** Advance intro / restart after Game Over

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Marios Transformation Panic.nes` | Scan-faithful Family BASIC V3 listing matching the archive savestate. |
| MiSTer Edition | `mister/Marios Transformation Panic.nes` | Adds a 2-page English intro, translated title and retry prompt, and clean CLEAR/GOTO 8 rematch reset. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 45/45 lines — Dual-pass scan transcription matched archive .st0 savestate; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Programmer Takeshi. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/marios-transformation-panic-programmer-takeshi/)).
