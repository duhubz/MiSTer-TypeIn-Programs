# ドロボウくん / Thief

An arcade maze-chase game for the NEC PC-8001 inspired by Taito's *Lupin III* (*Money Panic*): slip past the patrolling spade (`♠`) and diamond (`♦`) guards, grab `$` bags from the top row, and carry them down to the vault slots at the bottom.

![Thief gameplay](screenshots/gameplay.png)

- **Author:** 時岡良平 (Ryohei Tokioka), 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:**
  - **Numpad 2 / 4 / 6 / 8:** move down / left / right / up
  - **SPACE:** warp to a random corridor (`5` warps per stage)
  - *(Original printed mystery key: **RETURN** triggers the stage-clear bonus routine)*

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Thief.t88` | Faithful 89-line reconstruction of the printed N-BASIC listing. |
| MiSTer Edition | `mister/Thief.t88` | English intro/controls, `LIVES` HUD label, 11-column `○` vault display matching the magazine TV photo, clean screen clears, and SPACE/Y/N replay loop. |

### What the MiSTer Edition changes

- **Two-page English intro** (`1000`–`1140`, called once from line `190` via `IF R=0 THEN R=1:GOSUB 1000` with SPACE key-release drain; skipped on replay).
- **HUD & prompt translation:** `MAN ...` → `LIVES: ` (`370`) and `TRY AGAIN (Y/N)?` → `PRESS SPACE TO REPLAY` (`950`–`990`, accepting `SPACE`, `y`/`Y` to replay without the intro, or `n`/`N` to exit).
- **Magazine TV-photo vault alignment:** updates lines `490`, `510`, `600`, and `610` to use the PC-8001 circle glyph `○` (`0xED`) and restores the 11-column top vault wall (`■■○■■○■■○■■` on line `490`, matching `500`/`510` and the printed magazine photograph).
- **Clean screen clears:** adds `PRINT CHR$(12);` at lines `200` and `210` for flicker-free life respawns and replays.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. Type `CLOAD"DORO"` (or `CLOAD` when the tape overlay shows `DORO`) and press Return, then type `RUN` once loaded. On the MiSTer Edition, press SPACE to pass each intro page.

## Verification

- **Original:** `89/89` printed lines verified via blind two-pass transcription and 2x/3x zoom + pixel-pitch cell-map checks, and compared against `typeinarchive` (`466_ドロボウくん.t88`: `80/89` token-identical; remaining 9 lines reflect authentic scan differences on lines `160`, `190`, `490`, `510`, `600`, `610`, `660`, `840`, `860`) and Hubz's Gaming Alexandria `.t88` (`68/89` token-identical). Passes headless CSCP PC-8001 smoke check.
- **MiSTer Edition:** `107` lines, verified via round-trip `t88` parse, `flow.analyze` (`0` findings), `basic_checks.check_listing` (`0` warnings), and headless CSCP PC-8001 probes covering both intro pages, active gameplay, stage clear, game-over, and intro-free SPACE replay.

## Credits

Program by 時岡良平 (Ryohei Tokioka). Transcribed, reviewed, and verified by Hubz for preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 1*, printed pages 33–34 (article and lines `100`–`230` on p. 33; lines `240`–`980` on p. 34).
