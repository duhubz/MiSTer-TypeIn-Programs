# Heading Volley 2

A 2-player head-to-head volleyball duel starring Mario and Luigi. Hop beneath the ball with A for a high arc or B for a fast low shot to drive it past your opponent's goal. First to 5 points (win by 2 with deuce) wins.

![Heading Volley 2 title](screenshots/title.png) ![Heading Volley 2 gameplay](screenshots/gameplay.png)

- **Author:** Motohiko Miyazaki
- **Publication:** Micom Basic, 1986-01 (titled *ヘディング・バレー2*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (66-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start / A (P1):** Advance intro pages
  - **P1 / P2 D-Pad Left / Right:** Move player
  - **P1 / P2 A Button:** High hop hit
  - **P1 / P2 B Button:** Fast low hit
  - **P1 Start / A (Match End, MiSTer Edition):** Play again

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Heading Volley 2.nes` | Faithful reconstruction of the printed Micom Basic Jan 1986 listing (hits ?SN ERROR IN 300 from printed 10RMS=2) with extracted BG. |
| Original (Bugfixed) | `original/Heading Volley 2 (Bugfixed).nes` | Fixes printed Micom Basic misprints (170 DEFSPRITE0 + B=13, 300/310 1 OR MS=2/1 OR LS=2, and MML 0 instead of letter O). |
| MiSTer Edition | `mister/Heading Volley 2.nes` | Fixes printed syntax/MML typos, adds a 2-page English intro, translates win/deuce messages, and adds clean Start/A rematch replay. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 66/66 lines — Dual-pass scan transcription verified against Micom Basic scan; printed 10RMS=2/O typos preserved in Original and fixed in Bugfixed and MiSTer Edition; CSCP tested.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Motohiko Miyazaki. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2025/07/heading-volley-2-motohiko-miyazaki/)).
