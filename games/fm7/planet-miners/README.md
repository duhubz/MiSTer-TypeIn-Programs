# Planet Miners

A 1–4 player strategic space-mining simulation for the Fujitsu FM-7, ported in
1982 by Kiya Overseas Industry from Avalon Hill's *Planet Miners*. Four
families compete across the 9 planets of the solar system and Ceres—deploying
ships, filing political protests, jump-claiming rival concessions, and dodging
patrol boats—until all concessions are awarded or the Association ends the game
after ~40 days.

![Planet Miners gameplay](screenshots/gameplay.png)

- **Author:** Kiya Overseas Industry Co. Ltd. / Avalon Hill (1980, 1982)
- **Platform:** Fujitsu FM-7, F-BASIC V3.0
- **Controls:** Keyboard-driven menu & prompts:
  - **Startup:** Answer `Y`/`N` for each of the 4 families and enter player
    names (`N` lets the AI play that family).
  - **Turn commands:** Type **`0`** for the Command Menu, **`1`**–**`10`** for
    maps, travel-time tables, status reports, ship orders, protests, claim
    jumps, or sabotage, and **`11`** to end your turn for the day.
  - **MiSTer Edition intro:** Press **SPACE** (or **B** with **Joypad keys: On**)
    to pass both intro screens.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Planet Miners.t77` | Faithful reconstruction of the printed F-BASIC V3.0 listing. |
| Original (Bugfixed) | `original/Planet Miners (Bugfixed).t77` | Japanese original listing with fixes for 8 printed magazine bugs (installed in `Original/`). |
| MiSTer Edition | `mister/Planet Miners.t77` | Two-page English intro, full English translation of all menus/prompts/reports, and fixes for 8 printed magazine bugs. |

### What the MiSTer Edition changes

- **Two-page English intro** (`3300`–`3500`, called once from line `15` with
  SPACE key-release drain; skipped on replay from line `3240`).
- **Full English translation** of all Japanese half-width katakana strings,
  including default family names (`270`: `IKENO`, `TAKEICHI`, `MACHIDA`,
  `NARUMI`), setup prompts (`290`–`310`), Command Menu (`460`–`570`), prompts
  and table headers (`620`, `650`, `710`, `760`–`780`, `1030`, `1230`),
  protest/sabotage/claim-jump messages (`1370`–`2170`), turn arrivals and
  concession grants (`2870`, `3030`–`3070`, `3160`–`3170`), and End of Game
  report (`3200`–`3210`).
- **Fixes for authentic printed magazine bugs** (kept untouched in `Original`;
  fixed in both `Original (Bugfixed)` and `MiSTer Edition`):
  - `30`: corrected `"SOLER SYSTEM"` typo to `"SOLAR SYSTEM"`.
  - `330`: fixed `P%(K-1)=0` to `P(K-1)=0` so political penalties reset on
    replay.
  - `350`: fixed un-DIMmed `M%(J,0)` to `M1%(J,0)` in AI target-planet scoring.
  - `390`: fixed un-DIMmed `D(0)=0` to `Q(0)=0` in cumulative probability setup.
  - `1080`, `1130`, `3120`: fixed letter-O `DO` to `D0` (zero) so the day
    counter advances beyond Day 1 and triggers the ~40-day game-end check.
  - `1820`: fixed `S5%(5)=3` to `S5%(F)=3` so the captured patrol ship's own
    destination is updated to Earth.
  - `2350`: fixed `X3=X3-F` (uninitialized `X3`) to `X3=F` in AI fleet
    advantage evaluation.
  - `3000`: fixed `INT(65*RND(1))` typo to `INT(6*RND(1))` for the 2d6
    concession-grant roll.

## Running it on MiSTer

Load `Planet Miners.t77` via **Load Tape** in the `FM-7_MiSTer` core OSD. At
the F-BASIC `Ready` prompt, type `RUN""` and press Enter (quotes are **Shift+2**
on the FM-7 JIS keyboard) — or type `LOAD`, wait for `Ready`, and then type
`RUN`. Tape loading runs at **3x** by default with a bottom-left **Tape
overlay** (**Tape Rewind** is in the OSD if you want to reload).

## Verification

- **Original:** `327/327` lines verified via strictly blind two-pass scan
  transcription, 2x crop and 44px monospace column-ruler inspection, and
  token-by-token comparison against Hubz's Gaming Alexandria `.t77` (`272/327`
  byte-identical; 4 printed magazine bugs were fixed in Hubz's copy, plus
  minor katakana/spacing differences), plus headless CSCP smoke check (`LOAD` →
  `RUN` to setup prompt).
- **Original (Bugfixed):** built with the native FM-7 `.t77` encoder from
  `source/bugfixed.txt` (`327` lines, `317/327` byte-identical to `Original`
  with only the `10` bugfix lines changed), static `flow`/`basic_checks` (0
  findings), and headless CSCP smoke check (`LOAD` → `RUN` to setup prompt).
- **MiSTer Edition:** rebuilt with the deterministic native FM-7 `.t77`
  encoder from `source/mister.txt` and verified via round-trip `.t77` parsing
  (checksum OK, `349` lines, max `96` payload bytes, `13,919` total program
  bytes), static `flow`/`basic_checks` (0 warnings), token-by-token diff
  against Original (all `249` unmodified lines are token-identical), and
  headless CSCP smoke checks across both intro screens, the Command Menu, and
  the Solar System map.

## Credits

Originally by Avalon Hill Microcomputer Games, Inc. (1980); Japanese port by
Kiya Overseas Industry Co. Ltd. (1982). Transcribed, reviewed, and verified by
Hubz for preservation.

## Source

*Loop Magazine* (Summer 1983), Simulation Game List supplement pages 1–9
(rules pp. 1–3; F-BASIC V3.0 listing pp. 4–9).
