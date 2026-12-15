# Kawagoe Panic III

Scuttle along the riverbank collecting drifting apples and coins (`$`) while jumping to avoid rocks. Collecting 10 apples heals 1 life and awards 10 bonus points.

![Kawagoe Panic III title](screenshots/title.png) ![Kawagoe Panic III gameplay](screenshots/gameplay.png)

- **Author:** Tenor Fukusuke
- **Publication:** Micom BASIC, January 1995 (titled *川こえパニックIII*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (59-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / Any Button:** Begin game
  - **D-Pad Left / Right:** Move crab
  - **A:** Jump

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Kawagoe Panic III.nes` | Faithful reconstruction of Tenor Fukusuke's Micom BASIC January 1995 river-catching listing with extracted BG. |
| MiSTer Edition | `mister/Kawagoe Panic III.nes` | Adds a 2-page English title/instructions screen (skipped on replay). |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 59/59 lines — Dual-pass scan reconstruction audited against Micom BASIC January 1995 listing and ozidual archive BG/NES ROM. Both Original and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Tenor Fukusuke. Archive preservation by **ozidual** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/11/kawagoe-panic-iii-tenor-fukusuke/)).
