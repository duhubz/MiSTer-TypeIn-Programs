# Blue Coin

Flap upward against gravity and collect every blue coin across 5 escalating stages without touching the walls.

![Blue Coin title](screenshots/title.png) ![Blue Coin gameplay](screenshots/gameplay.png)

- **Author:** Noboru Izakaya
- **Publication:** Micom BASIC, October 1985 (titled *ブルー・コイン*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (26-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Move horizontally (with inertia)
  - **A:** Hold to flap upward
  - **Start:** Replay after Game Over

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Blue Coin.nes` | Faithful reconstruction of Noboru Izakaya's Micom BASIC listing in self-booting NROM-256 Family BASIC V3 format. |
| MiSTer Edition | `mister/Blue Coin.nes` | Adds a 2-page English intro screen and replays cleanly from Round 1 on Start without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 26/26 lines — Dual-pass scan reconstruction audited against Micom BASIC October 1985 listing and ximwix archive; both Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Noboru Izakaya. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/10/blue-coin-noboru-izakaya/)).
