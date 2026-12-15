# Mario in China

Move Mario around the courtyard, press A to leap into the air, and land squarely on enemies to defeat them while avoiding walking into them.

![Mario in China title](screenshots/title.png) ![Mario in China gameplay](screenshots/gameplay.png)

- **Author:** Dr. D
- **Publication:** Micom BASIC, June 1985 (titled *マリオ・イン・チャイナ*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (49-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad:** Move Mario
  - **A:** Jump
  - **Start:** Begin / Replay

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Mario in China.nes` | Faithful reconstruction of Dr. D's Micom BASIC listing in self-booting NROM-256 Family BASIC V3 format with BG screen. |
| MiSTer Edition | `mister/Mario in China.nes` | Adds a 2-page English intro screen, uses >= checks on score enemy thresholds, and replays cleanly without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 49/49 lines — Dual-pass scan reconstruction audited against Micom BASIC June 1985 listing and ximwix archive BG; both Original and MiSTer Edition verified in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Dr. D. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/03/mario-in-china-dr-d/)).
