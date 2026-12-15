# Reverse

Walk across every black tile to flip it orange across 10 puzzle stages before the timer expires. Moving directly opposite your previous direction spends one of your 20 reverses.

![Reverse title](screenshots/title.png) ![Reverse gameplay](screenshots/gameplay.png)

- **Author:** Satoshi Tateoka
- **Publication:** Micom BASIC, February 1986 (titled *リバース*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (37-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad:** Move across board
  - **Start:** Begin stage (and **Start / A** to replay on MiSTer Edition)

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Reverse.nes` | Faithful reconstruction of Satoshi Tateoka's Micom BASIC February 1986 listing with extracted brick-maze BG. |
| MiSTer Edition | `mister/Reverse.nes` | Includes 2-page English intro and Start/A replay after Game Over that cleanly restores stage data without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 37/37 lines — Dual-pass scan reconstruction audited against Micom BASIC February 1986 listing and ximwix archive BG. Both Original and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Satoshi Tateoka. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/11/reverse/)).
