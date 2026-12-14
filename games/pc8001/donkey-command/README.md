# Donkey Command

A solo-play tactical RPG / infiltration game for the NEC PC-8001 based on the
*TACTICS* solo RPG scenario: equip your Secret Commander within your Strength
limit, infiltrate a procedurally generated multi-floor enemy base, complete
demolition and intelligence-seizure missions, and return to the Elevator to
advance floors or extract (`*`).

![Donkey Command title](screenshots/title.png)

![Donkey Command gameplay](screenshots/gameplay.png)

- **Author:** Kazuya Ohrui & Hiromi Hiraumi (1983)
- **Platform:** PC-8001, N-BASIC, 32 KB (`WIDTH 40,25` title / `WIDTH 80,25` gameplay)
- **Controls:** **8/4/2/6** move North/West/South/East, **0** shows the floor
  map, **`*`** starts/confirms extraction; numeric inputs + Return select
  equipment, held weapon, and combat actions; **Y/N/E** answer mission and
  elevator prompts.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Donkey Command.t88` | Faithful reconstruction of the 485-line printed listing (`CLOAD"DONKEY"`). |
| Original (Bugfixed) | `original/Donkey Command (Bugfixed).t88` | Original listing with 10 printed magazine bugs fixed (489 lines). |
| MiSTer Edition | `mister/Donkey Command.t88` | Full English translation of all screens, tables, HUD, rooms, missions, and prompts aligned to the 80x25 grid, plus all 10 published-listing bugfixes. |

### What the Bugfixed and MiSTer Editions fix

1. **Line `810` — Anti-Tank Rifle kills:** Moves `SS=SS+TE` before `TE=0` so ATR kills are counted in `SS`.
2. **Line `890` — Close-range knife check:** Uses `AN(5)` instead of `AN(HO)` because the knife attacks your own square (`TE(5)`) without setting `HO`.
3. **Lines `920`, `950` — Reload / weapon-swap bounds:** Adds `NU<1` guard alongside `NU>4` to prevent wasted ammo/turns on `0` or `Subscript out of range` on negative input.
4. **Lines `1520–1522` — Advancing to the next floor:** Resets `RW$` and `RO` alongside `RX$` and `RP` at the Elevator (`[Y]`) so new floors generate fresh walls and rooms (`1710` Map Lost still preserves the current floor).
5. **Line `1546` — Alert search guard:** Adds `1546 GOTO1550` after `1545 NEXTI` so an empty search does not fall into `1548 I=1:NEXT:` (`Next without for`).
6. **Lines `1620–1621`, `2180–2181` — Bonus bounds & empty-slot crash:** Caps `BZ<6`, rolls back `BZ=BZ-1` on duplicate rolls (`CB=0`), and guards `2180–2181` against calling `GOSUB 2030` with `BO(I)=0` (`Illegal function call`).
7. **Lines `2140`, `2150` — Incremental Strength drain:** Tracks prior wounds in `W0` so repeated hits past half Endurance only subtract newly gained excess wounds.
8. **Line `2300` — Zero-weapon action menu:** Initializes `AE=1` so menu items remain aligned when carrying no items `1–6`.
9. **Lines `3290`, `3560`, `3690` — Negative quantity guard:** Rejects negative counts (`CO<0`) during equipment selection and drop prompts.
10. **Printed table/data polish:** Sets Bible weight in `DATA` (`4010`) to `0` to match the display (`3250`/`3510`); aligns JP Armory row `2` (`3430`) and fixes JP `"ｼｭｯﾊﾟﾂﾁﾃﾝ [S]"` (`4070`).

### What the MiSTer Edition changes

- Translates all stat screens, bonus descriptions, equipment tables, right-hand HUD, combat/accident/mission messages, room names, and prompts into English fitted to the 80x25 PC-8001 grid.
- Fixes `FOOD` -> `GREN`, `NO HANDGUN` -> `NO COUNTERATTACK`, `DASH` -> `SEIZE`, `14`-char room names (`DEMO POINT [●]` / `DASH POINT [○]` -> `BLASTED [●]` / `SEIZED [○]`) that previously overwrote the right room wall at column 32, spurious `## ` bonus prefixes, blank line gaps, equipment table column alignment, and double `??` on `INPUT` prompts.
- Includes all 10 published-listing bugfixes above.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core, type `CLOAD"DONKEY"` (or `CLOAD`)
and press Return, then type `RUN`. Press any key on the title screen and after
rolling stats/bonuses to proceed to equipment selection.

## Verification

- **Original:** All 485 printed lines verified line-by-line against 600 dpi scans (`image0170.jpg`–`image0173.jpg` and `Donkey Command Listing.pdf`), restoring line `1490` integer division (`SS\10-EE`) and the beveled diagonal `Donkey Command` title art (`3830–3990`). Verified via `parse_t88` and headless CSCP `pc8001` tests.
- **Original (Bugfixed) & MiSTer Edition:** 489 lines each, 0 DLE blockers, verified via `parse_t88` and headless CSCP `pc8001` tests across title, stats/bonuses, equipment tables, map, combat, Armory, score screen, and automated direct-mode checks for the bugfixes (2026-12-13).

## Credits

Program by Kazuya Ohrui and Hiromi Hiraumi (1983). Transcribed, bugfixed,
translated, and verified for MiSTer Type-In Programs.

## Source

*LOGiN* (ログイン), November 1983 (No. 11), printed pages 99–103 (article &
rules) and 166–169 (PC-8001/PC-8801 N-BASIC listing).
