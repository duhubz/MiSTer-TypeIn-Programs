# FIRE BUG

An action-strategy maze game for the NEC PC-8001: sneak through the Diatron
plant, touch a fuse point (`♥`) to arm your time bomb, plant it inside each of
the 20 factory targets (`●` or `F-I-R-E-B-U-G`), and escape before detonation
while dodging patrolling police and blocking their bullets with stones.

![FIRE BUG gameplay](screenshots/gameplay.png)

- **Author:** PC-HITODAMA, 1984
- **Platform:** PC-8001, N-BASIC, 16 KB (plus Z80 machine-language police routine at `&HD000`–`&HD285`)
- **Controls:** numpad **2/4/6/8** move down/left/right/up. Touch `♥` to arm
  the timer, enter a `●` or letter (`F I R E B U G`) target to set the bomb, and
  clear out before it explodes. Collect the letters in `F-I-R-E-B-U-G` order
  for a bonus. Hold **X** while moving to drop a stone (`*`) that deflects
  bullets and blocks police; hold **Z** while moving onto a stone to clear it.
  Choose **1** (Pro) or **2** (Ama) on the title prompt.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Fire Bug.t88` | Reviewed reconstruction of the printed listing with scan- and CRT-confirmed PC-8001 graphic glyphs. |
| MiSTer Edition | `mister/Fire Bug.t88` | 2-page English intro/credits & controls (skipped on replay), translated loading/briefing/difficulty/Game Over prompts, and SPACE or RETURN replay. |

### What the MiSTer Edition changes

- Two English intro pages (title/credits, then controls) with SPACE release
  drain before the game's animated title screen, skipped on replay (`IF R=0 THEN R=1:GOSUB 1900`).
- Loading and title briefing translated (`ﾁｮｯﾄ ﾏｯﾃ !!` → `PLEASE WAIT!!`,
  `-- ｺﾞｸﾋ ｼﾚｲ --` → `-- TOP SECRET --`, mission briefing →
  `DESTROY THE DIATRON PLANT IN ORDER!!`, `ｹﾝﾄｳｦ ｲﾉﾙ ･･･` → `GOOD LUCK...`,
  `ﾌﾟﾛ=(1) or ｱﾏ=(2) ?` → `PRO=(1) or AMA=(2) ?`).
- Game Over screen fixed from `YOU SCORE=` → `YOUR SCORE=` and accepts either
  **SPACE** or **RETURN** to replay (`PRESS SPACE OR RETURN TO REPLAY`).
- Numpad **2/4/6/8** movement (`INP(0)`/`INP(1)`) is already native and works
  with the MiSTer PC-8001 core's default joystick-to-numpad mapping.
- Stage layouts, bomb timer, password bonus logic, and the Z80 machine-language
  police routine are untouched.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When ready, type `CLOAD"FIREBG"`
(or `CLOAD`) and press Return, then type `RUN` once the program has loaded. On
the MiSTer Edition, press SPACE to pass each intro page, then press **1** (Pro)
or **2** (Ama) to start.

## Verification

- **Original:** 182 lines transcribed via blind dual-pass review and verified
  against 2x/3x zoomed crops, the printed page 20 CRT screenshot, and PC-8001
  `FONT.ROM`. All 10 stage maps (`1330`–`1430`), 12 police entries
  (`1480`–`1510`), and 646 Z80 machine-code bytes (`1540`–`1820`) are
  byte-identical to Hubz's archived `Fire Bug (PC-HITODAMA).t88`.
- **MiSTer Edition:** rebuilt with the deterministic native encoder from
  `source/mister.txt` (206 lines). Round-trip `t88.parse_t88`, `flow.analyze`,
  and `basic_checks.check_listing` pass with zero warnings/findings. Both
  images pass headless CSCP PC-8001 probes (`CLOAD"FIREBG"`, `RUN`, intro flow,
  difficulty selection, gameplay graphics, Numpad movement, Z80 police patrol,
  and Game Over → SPACE intro-free replay).

## Credits

Program by PC-HITODAMA. Preserved by Hubz and reconstructed/verified for
MiSTer preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 4*, printed pages 20–23 (article and screenshots on
page 20; listing on pages 21–23).
