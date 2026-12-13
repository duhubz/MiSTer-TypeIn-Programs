# THE THUNDER (ザ・カミナリ)

An action game for the NEC PC-8001: carry gold from the right house to the
left house while dodging lightning bolts, taking shelter under the two cyan
roofs when thunder approaches.

![THE THUNDER gameplay](screenshots/gameplay.png)

- **Author:** 奥村信人 (Okumura Nobuto), 1983
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** numpad **4** moves left, numpad **6** moves right.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/The Thunder.t88` | Reviewed reconstruction of the printed listing. |
| MiSTer Edition | `mister/The Thunder.t88` | English intro/credits, `LIVES` HUD label, PC-8001 graphic explosion glyphs, and case-insensitive `Y/N` replay skipping the intro. |

### What the MiSTer Edition changes

- Two English intro pages (title/credits, then controls) before the game starts,
  skipped on replay (`IF R=0 THEN R=1:GOSUB 900`).
- HUD label `ﾉｺﾘ` → `LIVES` (`SCORE ####  HI SCORE ####  LIVES #`).
- Lines 440–460 use PC-8001 graphic glyphs (`┃┃┃`, `╲   ╱`, `╲     ╱`) matching
  the magazine's CRT screenshots instead of the printout's ASCII fallback
  (`|||`, `\   /`, `\     /`), which otherwise renders `¥` on a PC-8001 CRT.
- Lines 640–650 accept both uppercase and lowercase `Y`/`y` and `N`/`n` at the
  `REPLAY ? (Y/N)` prompt.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. Type `CLOAD"KAM"` (or `CLOAD`)
and press Return, then type `RUN` once the program has loaded. On the MiSTer
Edition, press SPACE to pass each intro page.

## Verification

- **Original:** accepted against the archived `ザ・カミナリ.t88`: 86 lines,
  82/86 token-identical. The four remaining lines are line 270 (11 `=` vs 10 `=`
  in the printed `REM` banner) and lines 440–460 (printed ASCII `|||`, `\   /`,
  `\     /` vs archive PC-8001 graphics `┃┃┃`, `╲   ╱`, `╲     ╱`). Line 860
  (`1.3`) matches the archive tape verbatim.
- **MiSTer Edition:** rebuilt with the deterministic native encoder from
  `source/mister.txt`. Both images pass headless CSCP PC-8001 behavioral
  probes (`CLOAD"KAM"`, `RUN`, Numpad 4/6 movement, goal scoring, lightning
  strikes/explosions, life loss, and `GAME OVER` / `Y` intro-free replay).

## Credits

Program by 奥村信人 (Okumura Nobuto). Transcribed, reviewed, and verified by
Hubz for preservation. The magazine listing remains the work of its original
author.

## Source

*Program Pochette '84 Vol. 1*, printed pages 38–39 (PDF pages 41–42).
