# Crush Circles

A fast-paced arcade shooter for the NEC PC-6001: slide your beam cannon along
the bottom of the playfield and shoot down bouncing UFOs. Shoot 15 UFOs to
clear each stage; the number of simultaneous UFOs increases by 1 per stage
(cycling 1–5) while points per UFO increase by 10 each stage.

![Crush Circles gameplay](screenshots/gameplay.png)

- **Author:** PoM
- **Publication:** Micom BASIC Magazine (マイコンBASICマガジン), December 1984, pp. 114–115
- **Platform:** PC-6001 / PC-6001mkII / PC-6601, N60-BASIC Mode 2, 32 KB, 2 pages
- **Controls:** Left/Right cursor keys to move beam cannon; Spacebar to fire.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Crush Circles.p6t` | Faithful reconstruction of the 101-line printed listing (Mode 2, 2 pages, auto-run footer). |
| MiSTer Edition | `mister/Crush Circles.p6t` | Adds a two-page English intro/instructions screen (skipped on replay), `LOADING...` indicator during the 789-byte Z80 DATA load, Stage 26 `POKE` overflow guard, and a `PRESS SPACE TO PLAY AGAIN` replay loop. |

## Running it on MiSTer

Mount the `.p6t` as a tape in the PC-6001 core with **32 KB RAM**, **BASIC Mode 2**,
and **2 pages** (`How many pages? 2`). With **Tape auto-start** left On, the core
loads and runs the game automatically. If auto-start is Off, type `CLOAD` and then
`RUN`. On the MiSTer Edition, press SPACE to advance past the two intro screens.

## Verification

- **Original:** 101/101 lines verified by blind dual-pass transcription + 2x zoom crop audit and compared against Hubz's Gaming Alexandria `.p6t` (`Crush Circles (PoM) {m2p2}.p6t`). All 50 `DATA` lines (789 bytes at `&HD6E0`–`&HD9F4`) and all executable BASIC statements are byte-identical; the 6 token-byte differences are purely cosmetic whitespace (`REM` bracket spacing on lines 570, 690, 770, 900 and `SOUND` spacing on lines 720–730) where our build matches the printed magazine scan.
- **Headless CSCP smoke test:** Verified clean `CLOAD` -> `RUN` boot in Mode 2 / 2 pages, both English intro screens, active gameplay, `GAME OVER` screen, and `PRESS SPACE TO PLAY AGAIN` replay loop without errors.

## Credits

Program by PoM. Original preservation by Dustin Hubbard (Hubz). Reconstructed,
verified, and adapted for MiSTer by the Type-In preservation pipeline.
