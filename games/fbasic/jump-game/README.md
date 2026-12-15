# Jump Game

Move Penpen between four horizontal lanes and send rock-paper-scissors fighters across the board against CPU waves. Crab beats Turtle, Turtle beats Crow, Crow beats Crab, and Fly defeats any enemy for 10 points.

![Jump Game title](screenshots/title.png) ![Jump Game gameplay](screenshots/gameplay.png)

- **Author:** Unknown
- **Publication:** Shogakukan Introductory Encyclopedia Series 191: You Can Make It Too!! Family Computer Games (titled *ジャンペンゲーム*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (85-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A:** Advance intro pages
  - **D-Pad Up / Down:** Move Penpen between lanes
  - **A Button:** Cycle selected fighter (Crab, Turtle, Crow, Fly)
  - **B Button:** Launch fighter
  - **Start / A (Game Over, MiSTer Edition):** Play again

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Jump Game.nes` | Faithful reconstruction of the printed Shogakukan Series 191 lane-battle game (preserves printed TR=STRIG(0) causing ?SN ERROR IN 1010) with extracted BG. |
| Original (Bugfixed) | `original/Jump Game (Bugfixed).nes` | Fixes printed TR=STRIG(0) reserved-token syntax error (?SN ERROR IN 1010) using T=STRIG(0) while preserving the rest of the magazine listing. |
| MiSTer Edition | `mister/Jump Game.nes` | Fixes TR=STRIG(0), adds a 2-page English intro, translates GAME OVER, and replays cleanly via Start/A without returning to END. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 85/85 lines — Dual-pass scan transcription verified against Shogakukan 191 scans; printed TR=STRIG(0) bug preserved in Original and fixed in Bugfixed and MiSTer Edition; CSCP tested.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Original author unknown. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/09/jump-game/)).
