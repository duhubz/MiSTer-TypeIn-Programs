# The 29

A 5×6 sliding CG-girl picture puzzle for the NEC PC-8001. Press any key to watch
the blank square scramble the portrait, press any key again to stop scrambling
and start the timer, then slide the tiles back into place.

![The 29 gameplay](screenshots/gameplay.png)

- **Author:** 尾崎陽一 (Yoichi Ozaki / Midnight･Sun), May 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** **2/4/6/8** (numpad or number row) move the blank square
  down/left/right/up, **5** briefly peeks at the original picture, **RETURN**
  checks completion, and **f·1** toggles screen reverse (`OUT 81,32`).

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/The 29.t88` | Exact scan-verified reconstruction of the printed listing (includes three printed magazine bugs). |
| Bugfixed | `original/The 29 (Bugfixed).t88` | Scan-accurate listing with the three printed magazine bugs fixed (`150` trailing `;`, `230` `;` typo, `540` `DATA` zero count). |
| MiSTer Edition | `mister/The 29.t88` | Bugfixed listing plus a two-page English intro/controls screen and a completion prompt with intro-free SPACE replay. |

### Printed magazine bugs fixed in Bugfixed & MiSTer Edition

1. **Line 150 (`PRINTA$:` → `PRINTA$;:`):** The printed listing omits the
   trailing semicolon before `:`, causing `LOCATE 4,24: PRINT A$` to wrap and
   scroll the 25-row screen up one line and wipe the bottom banner text.
2. **Line 230 (`PRINT"Level:":TI;` → `PRINT"Level:";TI;`):** A printed colon `:`
   instead of `;` raises `Syntax error in 230` immediately when starting the
   scramble phase.
3. **Line 540 (`DATA` zero alignment):** The printed `DATA` table has four zeros
   before `112` and seven trailing zeros (instead of `0,0,0,112` and eight
   trailing zeros for row 25), shifting `JD` check values in `SY=3..5` so
   `GOSUB 370` never recognizes a solved board on `RETURN`.

### What the MiSTer Edition changes

- Adds a two-page English intro and controls screen (`WIDTH 80,25`) before
  switching to reverse video and drawing the CG portrait.
- Fixes the three printed bugs in lines `150`, `230`, and `540`.
- Replaces the win-screen `INPUT$(1):RUN` reset with `COMPLETE! PRESS SPACE TO
  PLAY AGAIN` and an intro-free replay jump (`GOTO 120`).
- Printed `2/4/6/8` movement already matches the MiSTer PC-8001 core's
  default numpad/joystick mapping; puzzle drawing, Z80 VRAM swap routines, and
  timer mechanics are untouched.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay
shows the load hint, type `CLOAD` (or `CLOAD"THE29"`) and press Return, then
type `RUN` once loaded. On the MiSTer Edition, press SPACE to pass each intro
page, then press any key to begin scrambling and any key to start solving.

## Verification

- **Original:** built from `source/original.txt` (60 lines) and compared
  against Hubz's archived `The 29 (Yoichi Ozaki).t88`: 24 line-record
  differences and 1 missing line (`205`), all confirmed against the scan and
  crops (`10`–`90` comment formatting/nakaten, `150` printed `PRINTA$:` bug and
  double spacing, `200`/`205` archive workaround, `230` printed `"Level:":TI;`
  bug, `430`–`510` DATA tuple spaces, `540` printed 4+7 zeros vs archive 3+8,
  `590` printed `5,88,43` vs archive typo `5,B8,43`, `600` comment casing/spaces).
- **Bugfixed & MiSTer Edition:** rebuilt with the deterministic native encoder
  from `source/bugfixed.txt` (60 lines) and `source/mister.txt` (83 lines);
  round-trip `parse_t88`, `flow.analyze`, and `basic_checks.check_listing` pass
  with zero warnings/findings. Headless CSCP PC-8001 probes pass on Original
  (reproducing `Syntax error in 230`), Bugfixed (clean render, scramble, and
  play), and MiSTer Edition (both intro pages, scramble, play, peek `5`, win
  prompt, and intro-free replay).

## Credits

Program by 尾崎陽一 (Yoichi Ozaki). Transcribed, reviewed, and verified by Hubz
for preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 4*, printed pages 16-17 (article on 16, code on 17).
