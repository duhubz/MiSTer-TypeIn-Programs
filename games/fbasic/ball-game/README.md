# Ball Game

Pilot your bouncing ball through obstacle-filled rounds: grab the flag to open the right-side exit before the timer runs out while dodging walls and blocks. Clearing 9 rounds unlocks Super Round 10.

![Ball Game title](screenshots/title.png) ![Ball Game gameplay](screenshots/gameplay.png)

- **Author:** Namukotto
- **Publication:** Family Computer Magazine, February 1986 (titled *ボールゲーム*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (29-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Move horizontally
  - **A:** Float upward
  - **B:** Dive downward
  - **A + B:** Break block directly ahead for a Special Bonus (costs 10 TIME)
  - **Start:** Advance intro / start game (color palette matches current title text color) / pause

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Ball Game.nes` | Scan-faithful Family BASIC V3 listing with corrected exit row LOCATE25,12 vs archive savestate typo. |
| MiSTer Edition | `mister/Ball Game.nes` | Adds a 2-page English intro, PRESS START prompt, aligned English HUD, and clean CLEAR/GOTO restart skipping the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 29/29 lines — Dual-pass scan transcription verified against archive .st0 savestate (fixing savestate typo LOCATE25,15 back to scan LOCATE25,12); Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Namukotto. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/ball-game-namukotto/)).
