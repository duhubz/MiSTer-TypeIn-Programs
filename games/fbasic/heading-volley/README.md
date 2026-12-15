# Heading Volley

Two-player head-to-head volleyball featuring Mario (1P) and Luigi (2P). First to 5 points wins (must win by 2 points in deuce).

![Heading Volley title](screenshots/title.png) ![Heading Volley gameplay](screenshots/gameplay.png)

- **Author:** Motohiko Miyazaki
- **Publication:** Micom BASIC, August 1985 (titled *ヘディング・バレー*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (53-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right (1P & 2P):** Move Mario / Luigi
  - **A:** High jump header
  - **B:** Fast jump header
  - **Start:** Replay after match over

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Heading Volley.nes` | Faithful reconstruction of Motohiko Miyazaki's Micom BASIC listing in self-booting NROM-256 Family BASIC V3 format with BG screen. |
| MiSTer Edition | `mister/Heading Volley.nes` | Adds a 2-page English intro screen, English winner/deuce prompts, and clean Start-button replay without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 53/53 lines — Dual-pass scan reconstruction audited against Micom BASIC August 1985 listing and ximwix archive BG; both Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Motohiko Miyazaki. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/03/heading-volley-motohiko-miyazaki/)).
