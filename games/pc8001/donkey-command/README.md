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
- Fixes `FOOD` -> `GREN`, `NO HANDGUN` -> `NO COUNTERATTACK`, `DASH` -> `SEIZE`, `14`-char room names (`DEMO POINT [●]` / `DASH POINT [○]` -> `BLASTED [●]` / `SEIZED [○]`) that previously overwrote the right room wall at column 32, spurious `## ` bonus prefixes, blank line gaps, equipment table column alignment, double `??` on `INPUT` prompts, clearer combat/room/camera prompts (`5=CANCEL` vs `5=NONE`, `CAUGHT ON CAMERA`, `NEXT FLR=[Y] STAY=[0]`, `KEEP GEAR?`), and grenade `EN` column fit.
- Includes all 10 published-listing bugfixes above.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core, type `CLOAD"DONKEY"` and press
Return, then type `RUN`. Press any key on the title screen and after rolling
stats/bonuses to proceed to equipment selection.

## How to Play

*Donkey Command* is a solo tactical infiltration game played across up to **4
floors** of a procedurally generated enemy base (`16 × 11` grid per floor).
You begin on Floor 1 at `START [S]` in the center of the base, gear up within
your Strength limit, fight through rooms and corridors to complete
**Demolition** and **Seize Intel** missions, and make it back to `START [S]`
or an `ELEVATOR [E]` to descend deeper (`Y`) or extract safely (`E`) for **2×
Seize VP**.

### 1. Character Stats, Bonuses & Power-Ups

At the start of a run, six attributes are rolled automatically. The first four
combat/skill stats show both their active **rating** (`raw ÷ 3`, rounded down)
and their raw `3d6` score in parentheses:

| Stat | Display | What it affects |
|---|---|---|
| `ENDUR` | `3–18` | Maximum **Wounds** before death (`WOUNDS > ENDUR`). Past half `ENDUR`, each excess wound also drains `STR.`; at `ENDUR / 2 + 3`, `REACT` and `ACCUR` each drop by `1` (which can remove a Bonus). |
| `STR.` | `10–16` | Maximum equipment weight (`LOAD NOW`). If wounds or bonus loot drop `STR.` below your carried weight, you must `DROP EQUIPMENT` immediately; `STR. < 0` is fatal. |
| `LUCK` | `1–6 (3–18)` | Door-entry **Accident** threshold (`1d6 >= LUCK` triggers an accident) and **Grenade** effectiveness. |
| `KNOW` | `1–6 (3–18)` | Mission success check (`1d6 < KNOW` succeeds and awards that die roll as VP); also reduces the chance of triggering an **Alert** after a failed mission. |
| `REACT` | `1–6 (3–18)` | Combat **Move Points** (`MOVE PTS`) per round: `(2d6 + REACT) × 1.5`. |
| `ACCUR` | `1–6 (3–18)` | Hit chance with firearms, knife, and grenades (subtracts `ACCUR` from the `2d6` roll needed to hit). |

- **Bonuses:** When your raw `REACT + ACCUR` reaches `20` or higher, you gain
  `1` Bonus (plus `1` more for every `+5` above `20`, up to `6` max). Bonuses
  either unlock special moves (`THROW KNIFE`, `KARATE`, `SUGGESTION`) or
  reduce MP costs / improve odds (`SMG` 4 MP, `ASSAULT` 1/4 MP, `PISTOL` 3 MP,
  `GRENADE` 5 MP, `MAG CHANGE` 2 MP, `FLEE` 2/3 chance).
- **Power-Ups:** Every `10` kills gives a **1-in-3** chance (`1–2` on `1d6`) to
  boost one random stat by `+1` (capped at `18`), award `+10` final score, and
  potentially unlock a new Bonus.

### 2. Choosing Equipment (`PICK EQUIPMENT`)

Enter item numbers `1–9` without exceeding your `STR.` limit (`LOAD NOW`).
Guns (`1–4`) and `DOC KIT` (`9`) are limited to `1` each; consumables (`5–8`)
prompt `HOW MANY`. When finished, enter **`10`** (`BIBLE (END)`, weight `0`):

| # | Item | Weight | Base Acc. | Ammo Drain | Notes |
|---|---|---|---|---|---|
| `1` | `SUBMACHINE` (`SMG`) | `2` | `10` | `4` (4/6) | Hits **all enemies** in one target tile per burst. |
| `2` | `ASSAULT` (`AR`) | `4` | `9–11` | `1–3` (1/6 or 3/6) | Choose `0` Single (`9` acc., 1 enemy) or `1` Burst (`11` acc., whole tile). |
| `3` | `PISTOL` (`P`) | `1` | `8` | `2` (2/6) | Hits 1 enemy; can fire straight from your **Belt (`B`)** without swapping. |
| `4` | `AT RIFLE` (`ATR`) | `7` | `12` | `6` (6/6) | Hits **all visible enemies in all tiles**; **must be `PRONE` (`DN`)**; empties every shot. |
| `5` | `GRENADE` | `0.2` | — | 1 per throw | Knocks out multiple enemies in one tile (scales with `LUCK + ACCUR`). |
| `6` | `KNIFE` | `0.2` | `11` | Unlimited | Melee in your own tile (`5=HERE`); consumed on a missed `THROW KNF` bonus attack. |
| `7` | `AMMO` | `0.2` | — | — | Spare magazine used to reload any empty (`○`) firearm. |
| `8` | `EXPLOSIVE` | `0.2` | — | — | Required (`1` per attempt) to blast Demolition rooms. |
| `9` | `DOC KIT` | `1` | — | Reusable | Required to seize intel in Records/General rooms. |
| `10` | `BIBLE (END)` | `0` | — | — | Ends equipment selection. |

> **What `ACCURACY` & `AMMO` mean:** You hit a regular enemy when `2d6 >= Base Acc. - ACCUR` (plus `+1` or `+2` against tougher enemies). After firing a gun, `1d6 <= Ammo Drain` empties its magazine (`●` → `○`).

After entering `10`, choose which weapon starts in your hand at `HOLD (1=SMG,2=AR,3=P,4=ATR,5=NONE)` (any other picked guns go to Shoulder `S` or Belt `B` for the Pistol), then answer `N` at `REDO ALL (Y or N)` to begin.

**Recommended starter loadout:** Take `SMG` (lightweight crowd-clearer) or `ASSAULT` (versatile single/burst) in your hand, a `PISTOL` (backup in Belt that needs no swap), a `DOC KIT`, `5–6 AMMO`, `4–6 EXPLOSIVE`, and a `GRENADE` or `KNIFE` if weight permits.

### 3. Exploring the Base, Walls & Accidents

At `WHICH WAY (N=8 W=4 S=2 E=6  MAP=0 )?`:
- **`8` / `4` / `2` / `6`** — Move North / West / South / East.
- **`0`** — Display the discovered **Floor Map** (`♠` marks your position; letters mark discovered rooms). Enter any movement key to return to the tactical view.
- **`*`** — Unlocks `END = *`. Entering `*` a second time immediately ends the mission as an emergency abort (**`1×` Seize VP** instead of the **`2×`** Elevator extraction bonus).

**Wall types** determine sightlines and risk:
- **Solid wall** (continuous white bar): Impassable; blocks sight.
- **Door wall** (bar with two gaps): Passable and blocks sight, but entering through a door rolls a Luck check (`1d6 >= LUCK` triggers an **Accident**):
  - **Map Lost:** Wipes your drawn Floor Map (the layout itself does not change).
  - **Stumbled:** Starts any combat on that tile with only `LUCK` Move Points.
  - **Caught on Camera:** Spawns an immediate ambush (`1d6 + floor`) in your square (`CAUGHT ON CAMERA.`).
  - **Sneezed:** Drops your held gun (`H` → `╳` on the floor).
  - **Hiccup:** Harmless scare.
- **Wide opening** (two corner posts with an open gap): Passable with **no** door accident; lets you see and shoot directly into adjacent open tiles.

### 4. Reading the HUD

- **Gun status:** `●` = loaded, `○` = empty (`MAG CHANGE` to reload).
- **Carry slot:** `H` = in Hand, `S` = slung on Shoulder (`SWAP` to draw), `B` = in Belt (`PISTOL` fires directly from `B`), `╳` = dropped on the floor (recoverable after combat unless you flee).
- **`C.P.`:** Move Point cost for each action (`1or4` for `AR` shows Single vs. Burst).
- **`RATE`:** Hit percentage against regular enemies (or expected enemies defeated `EN` for Grenades; `AR` shows Single% then Burst%).
- **`MOVE PTS` / `WOUNDS` / `STATUS`:** Remaining MP this round, current wounds, and stance (`UP` standing / `DN` prone).

### 5. Combat

When enemies appear (color-coded by strength: **Cyan** = regular guards, **Yellow** = veterans, **Red** = elite Elevator guards), you act first with `(2d6 + REACT) × 1.5` Move Points. Enter an `ACTION NUMBER` (`0` ends your turn early), and when prompted `ATTACK DIR (8=N 4=W 2=S 6=E 5=HERE)`, enter a direction (`8/4/2/6/5`) containing enemies (any other key cancels). When your MP runs out or you enter `0`, surviving enemies counterattack.

| Action | MP (`Bonus`) | Stance | Notes |
|---|---|---|---|
| `SMG` | `5` (`4`) | Any | Bursts all enemies in one visible tile (`8/4/2/6/5`). |
| `AR` | `2`/`5` (`1`/`4`) | Any | `0` = Single shot (1 enemy); `1` = Burst (all enemies in tile). |
| `P` (Pistol) | `4` (`3`) | Any | Fires 1 shot from `H` **or `B`**; cannot fire if `S` or `╳`. |
| `ATR` (AT Rifle) | `7` | **`DN` only** | Must go `PRONE` first; wipes **all** visible enemies on `1` roll; empties every shot. |
| `GREN` (Grenade) | `6` (`5`) | Any | Multi-target blast; disallowed in `[S]`, `[E]`, `[A]`. While `PRONE`, hits `5=HERE` only. |
| `KNIFE` / `MELEE` | `6` / `7` | `UP` only | Attacks 1 enemy in your own tile (`5=HERE`). `MELEE` needs no knife (2/3 hit). |
| `MAG CHANGE` | `3` (`2`) | `UP` only | Reloads an empty (`○`) gun in `H`/`S`/`B` using `1 AMMO`. |
| `SWAP` | `4` | `UP` only | Equips a `S`/`B` gun to `H` (or enter `5=CANCEL` at no MP cost), **dropping your old `H` gun (`╳`) on the floor**. |
| `PRONE` / `STAND` | `3` | Toggle | Drops to `DN` (cuts enemy counterattack damage by 1 tier; needed for `ATR`) or stands back `UP`. |
| `FLEE` | `7` | `UP` only | Retreats to your previous tile (`5–6` on `1d6`, or `3–6` w/ Bonus). Fails right after `*` or an Alert; failing zeroes MP; fleeing permanently loses any dropped (`╳`) guns. |
| `THROW KNF` *(Bonus)* | `3` | `UP` only | 2/3 chance to kill 1 enemy in any visible tile; loses 1 knife on a miss. |
| `KARATE` *(Bonus)* | `4` | `UP` only | 2/3 chance to kill 1 enemy in any visible tile without ammo. |
| `SUGGEST` *(Bonus)* | All (`>=7`) | `UP` only | Uses all remaining MP; 2/3 chance all enemies surrender at once. |
| `BIG-K-GUN` *(Lab)* | `8` | Any | Found in `LAB [L]`; uses no ammo; 2/3 chance to wipe all visible enemies. |

### 6. Rooms, Missions & Post-Combat Adjustment

A tile becomes a named room once **all four sides** are walls or doors (not wide openings) and all enemies there are cleared:

| Room | Map Symbol | Effect / Mission |
|---|---|---|
| `START [S]` / `ELEVATOR [E]` | `S` / `E` | Enter `E` to **extract** (**2× Seize VP**), `Y` to descend to the next floor (up to Floor 4), or `0` to stay. |
| `COMMAND [H]`, `RADIO [R]`, `GENERATOR [D]` | `H`, `R`, `D` | **Demolition:** Press `Y` with an `EXPLOSIVE` (`1d6 < KNOW` succeeds → `BLASTED [●]` + `1–5` Blast VP). |
| `LAB [L]` | `L` | **Demolition:** Blasting it also lets you take the **`BIG-K-GUN`** (`+20` Seize VP, costs `6` weight). |
| `RECORDS [M]`, `GENERAL [G]` | `M`, `G` | **Seize Intel:** Press `Y` with `DOC KIT` (`1d6 < KNOW` succeeds → `SEIZED [○]` + `1–5` Seize VP). |
| `ARMORY [A]` | `A` | Press `Y` to keep your gear, or `N` to re-pick your full loadout (refills gun magazines). |
| `MEDICAL [C]` | `C` | Automatically heals `2d6` wounds. |
| `BARRACKS [P]` | `P` | Heavy guard post (`9` guards spawn on entry); no mission reward. |
| `STORAGE [T]` | `T` | Empty room. |

- **Failed missions & Alerts:** Failing a Demolition still consumes the `EXPLOSIVE`; failing any mission gives `1d6 <= KNOW` chance of an **Alert**, teleporting you up to `4` squares away to a previously enclosed tile.
- **Bonus Loot:** Completing any mission has a `10%` chance to uncover special loot (`SECRET WEAPON`, `PC-8001`, `MONEY`, `DESIGNS`, `MICROFILM`, or `A-BOMB`) worth `1–10` extra Seize VP at a `1–6` `STR.` weight penalty if taken.
- **Adjustment Phase:** After every turn/room clear (and before descending), you can pick up dropped (`╳`) guns, reload empty guns for free using `AMMO`, and automatically heal **1 wound**.

### 7. Scoring & Ranks

Final score is calculated when you extract (`E`), abort (`*`), or die:

`SCORE = (Power-Ups × 10) + (VP(BLAST) × 10) + (VP(SEIZE) × 5 × ExtractionMultiplier)`

(`ExtractionMultiplier` is **`2`** if you quit safely via `START [S]` or `ELEVATOR [E]`, or **`1`** if you abort with `*` or die.)

| Score | Rank |
|---|---|
| `< 50` | `NOT ENOUGH TRAINING!` |
| `50–199` | `TOO SOFT! TRY AGAIN!!` |
| `200–749` | `NOT BAD. TRY AGAIN!!` |
| `750–1499` | `GOOD! CLASS B SABOTEUR!!` |
| `1500+` | `INCREDIBLE! CLASS A SABOTEUR!!` |

## Verification

- **Original:** All 485 printed lines verified line-by-line against 600 dpi scans (`image0170.jpg`–`image0173.jpg` and `Donkey Command Listing.pdf`), restoring line `1490` integer division (`SS\10-EE`) and the beveled diagonal `Donkey Command` title art (`3830–3990`). Verified via `parse_t88` and headless CSCP `pc8001` tests.
- **Original (Bugfixed) & MiSTer Edition:** 489 lines each, 0 DLE blockers, verified via `parse_t88` and headless CSCP `pc8001` tests across title, stats/bonuses, equipment tables, map, combat, Armory, score screen, solid `0x87` (`■`) room-wall rendering (`6110–6220`) matched against the 1983 *LOGiN* CRT photograph, and automated direct-mode checks for the bugfixes (2026-12-13).

## Credits

Program by Kazuya Ohrui and Hiromi Hiraumi (1983). Transcribed, bugfixed,
translated, and verified for MiSTer Type-In Programs.

## Source

*LOGiN* (ログイン), November 1983 (No. 11), printed pages 99–103 (article &
rules) and 166–169 (PC-8001/PC-8801 N-BASIC listing).
