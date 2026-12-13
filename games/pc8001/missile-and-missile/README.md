# Missile & Missile (ミサイル&ミサイル)

An arcade action game for the NEC PC-8001: steer your falling missile `V` past
rising enemy missiles `♠` and crash dead-center into the `♦` core of all 12
ground bases (`◢♦◣`) to clear each wave.

![Missile & Missile gameplay](screenshots/gameplay.png)

- **Author:** 七海善久 (Nanami Yoshihisa), 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** Numpad **4** / **6** steer left / right; **SPACE** (MiSTer
  Edition) or **RETURN** (Original) starts from the title/demo screen and
  replays after Game Over.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Missile and Missile.t88` | Reviewed reconstruction of the printed listing. |
| MiSTer Edition | `mister/Missile and Missile.t88` | Centered 2-page English intro/demo with SPACE release drain (skipped on replay) and a `PRESS SPACE TO PLAY AGAIN` replay loop. |

### What the MiSTer Edition changes

- Adds a centered English title/credits screen (Page 1) before the animated
  `MISSILE & MISSILE` demo screen (Page 2), each advancing on **SPACE** with a
  key-release drain and skipped automatically on replay.
- Adds `HOW TO PLAY`, `(+50)` scoring note on the `ENEMY BASE` legend entry, and
  `PRESS SPACE TO START` inside the demo screen frame.
- Replaces `Hit RETURN key` on the Game Over screen with centered
  `PRESS SPACE TO PLAY AGAIN` and SPACE release drain, preserving `GREAT` high
  score on replay.
- Movement (numpad **4** / **6**), HUD (`SCORE`, `GREAT`, `LEFT`), enemy
  spawning, scoring (+50 per base, +500 stage clear bonus), and wave progression
  are untouched.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay
shows the load hint, type `CLOAD"KA"` (or `CLOAD`) and press Return, then type
`RUN` once the program has loaded. On the MiSTer Edition, press SPACE to pass
the title screen and start from the animated demo screen.

## Verification

- **Original:** 96 lines rebuilt with the deterministic native encoder from
  `source/original.txt` and cross-checked against both the `typeinarchive`
  (`498`) tape and the Gaming Alexandria archive tape:
  - Fixes `typeinarchive` line 560 (`OUT81.34` typo -> `OUT81,34`), line 640
    comment (`ｵｰﾊｰ` -> `ｵｰﾊﾞｰ`), line 760 banner (`■■` -> `▉■`), and lines
    870–900 (`･･･` -> `...`).
  - Fixes Gaming Alexandria typos on line 420 (`"X"` -> `"╳"`), line 650
    (`IFSC>HSTHENH=SC` -> `IFSC>HSTHENHS=SC`), box art (lines 20, 30, 70, 80),
    and kana comments (lines 100, 310, 480, 640, 700).
  - Adds closing `"` at EOL on 19 string lines for the deterministic encoder
    (identical N-BASIC runtime behavior).
- **MiSTer Edition:** 111 lines rebuilt with the deterministic native encoder
  from `source/mister.txt`.
- Both images pass `t88.parse_t88` round-trip, `flow.analyze` (0 findings),
  `basic_checks.check_listing` (0 warnings), and headless CSCP PC-8001
  verification (`CLOAD"KA"` -> `RUN` -> intro/demo -> gameplay -> Game Over ->
  replay).

## Credits

Program by 七海善久 (Nanami Yoshihisa). Transcribed, reviewed, and verified by
Hubz for preservation. The magazine listing remains the work of its original
author.

## Source

*Program Pochette '84 Vol. 1*, printed pages 36–38 (code on 37–38).
