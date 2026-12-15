# Lady's Aerial Swimming

Move the paddle horizontally to bounce Lady upward into flying enemies while preventing her from falling off the bottom.

![Lady's Aerial Swimming title](screenshots/title.png) ![Lady's Aerial Swimming gameplay](screenshots/gameplay.png)

- **Author:** Takayuki Marunaka
- **Publication:** Micom BASIC, November 1985 (titled *レディの空中遊泳*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (30-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **D-Pad Left / Right:** Move paddle
  - **Start:** Replay after Game Over

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Ladys Aerial Swimming.nes` | Faithful reconstruction of Takayuki Marunaka's Micom BASIC listing as printed (with line 32 unclosed-quote '=' misprint and line 210 INPUT). |
| Original (Bugfixed) | `original/Ladys Aerial Swimming (Bugfixed).nes` | Closes line 32 MML quote typo and removes line 210 keyboard INPUT"NEME";A$ so gameplay and high-score replay work with a gamepad alone. |
| MiSTer Edition | `mister/Ladys Aerial Swimming.nes` | Based on the Bugfixed listing with a 2-page English intro screen and clean Start replay preserving high scores without re-showing the intro. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 30/30 lines — Dual-pass scan reconstruction audited against Micom BASIC November 1985 listing and ximwix archive BG. Original faithfully reproduces the printed line 32 PLAY="...=" syntax error; Bugfixed closes line 32 quotes and removes keyboard INPUT"NEME" at line 210. Bugfixed and MiSTer Edition verified clean in CSCP.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Takayuki Marunaka. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/10/ladys-aerial-swimming-takayuki-marunaka/)).
