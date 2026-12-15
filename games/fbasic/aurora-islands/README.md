# Aurora Islands

Guide Pen Kuuga across 5 islands of 7 vertical screens each, firing Auroras to defeat enemies or ride upward as temporary platforms.

![Aurora Islands title](screenshots/title.png) ![Aurora Islands gameplay](screenshots/gameplay.png)

- **Author:** Takashi Endo
- **Publication:** Micom BASIC, October 1988
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (65-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **Start:** Begin game
  - **D-Pad Left / Right:** Move
  - **A:** Jump
  - **B:** Fire Aurora

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Aurora Islands.nes` | Faithful reconstruction of Takashi Endo's Micom BASIC October 1988 vertical platformer listing. |
| MiSTer Edition | `mister/Aurora Islands.nes` | Adds a 2-page English intro/how-to screen, trims redundant display strings to preserve runtime RAM headroom, and fixes the printed PUAH title typo. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 65/65 lines — Dual-pass scan reconstruction audited against Micom BASIC October 1988 listing and Devan Wolf archive NES ROM. Both Original (preserving printed PUAH typo) and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Takashi Endo. Archive preservation by **Devan Wolf** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/10/aurora-islands-takashi-endo/)).
