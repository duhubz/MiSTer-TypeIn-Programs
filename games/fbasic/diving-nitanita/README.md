# Diving NitaNita

Hold A to dive to the ocean floor, gather all 8 pearls while dodging sea creatures, and surface regularly to refill your oxygen (`OX`).

![Diving NitaNita title](screenshots/title.png) ![Diving NitaNita gameplay](screenshots/gameplay.png)

- **Author:** Norio Yaguchi
- **Publication:** Micom BASIC, October 1985 (titled *DIVING ニタニタ*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (49-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **A:** Hold to dive, release to ascend
  - **D-Pad Left / Right:** Move horizontally
  - **Start:** Replay after Game Over

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Diving NitaNita.nes` | Faithful reconstruction of Norio Yaguchi's Micom BASIC listing in self-booting NROM-256 Family BASIC V3 format. |
| MiSTer Edition | `mister/Diving NitaNita.nes` | Adds a 2-page English intro screen and replays cleanly on Start without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 49/49 lines — Dual-pass scan reconstruction audited against Micom BASIC October 1985 listing; line 440 preserves printed value 220 accurately, and both editions passed CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Norio Yaguchi. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/10/diving-nitanita-norio-yaguchi/)).
