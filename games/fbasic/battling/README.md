# Battling

A tense 2-player dark-arena duel where neither Mario nor Luigi is visible. Watch where shots appear to track movement, spend limited flares with B to light the arena and expose your rival, and shoot wandering creatures for extra HP or flares.

![Battling title](screenshots/title.png) ![Battling gameplay](screenshots/gameplay.png)

- **Author:** Keihiko Nakano
- **Publication:** Micom Basic, 1985-08 (titled *バトリング*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (78-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **Start / A (P1):** Advance intro pages
  - **Start (Title Screen):** Hold until match starts
  - **P1 / P2 D-Pad:** Move (8/4 directions)
  - **P1 / P2 A Button:** Fire shot
  - **P1 / P2 B Button:** Fire illumination flare

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Battling.nes` | Faithful reconstruction of the Micom Basic Aug 1985 2-player invisible arena shooter. |
| MiSTer Edition | `mister/Battling.nes` | Adds a 2-page English intro, translates title legend and victory/HUD labels, and resets sprites cleanly after victory without returning to BASIC. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 78/78 lines — Dual-pass scan transcription verified against Micom Basic Aug 1985 listing and archive ROM; Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Keihiko Nakano. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/battling-keihiko-nakano/)).
