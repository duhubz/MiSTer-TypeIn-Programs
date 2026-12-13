# Star Wars Fight

An arcade space shooter for the NEC PC-8001: pilot the A-Wing Fighter against
waves of swooping TIE Fighters and rare Commander Fighters while managing your
time limit and beam ammo.

![Star Wars Fight gameplay](screenshots/gameplay.png)

- **Author:** ABESHI, 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** numpad **4/6** move the A-Wing left/right; **SPACE** fires the beam.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Star Wars Fight.t88` | Scan-verified reconstruction of the printed listing. |
| MiSTer Edition | `mister/Star Wars Fight.t88` | Two-page English intro/controls screen, corrected English status alerts, and a Game Over screen with score and intro-free Spacebar replay. |

### What the MiSTer Edition changes

- Replaces the slow startup banner animation with two centered English intro pages (title/credits, then controls and scoring rules) before starting gameplay.
- Fixes the status alerts `Bullet is no!` → `OUT OF AMMO!` and `Time is over ` → `TIME IS OVER!`.
- Replaces `Strike ｢s｣ key!` + `RUN` with a centered **GAME OVER** screen showing the final score and `PRESS SPACE TO PLAY AGAIN`, jumping straight back to gameplay (`R=1`) while resetting score, bonus count, and message state.
- Preserves numpad **4/6** + **SPACE** controls, enemy flight patterns, scoring (`40` pts per TIE Fighter, `300` pts per Commander Fighter), and 4-kill `TIME (200)` / `BU (20)` refills.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. Type `CLOAD"STWARS"` and press
Return, then type `RUN` once `Ok` appears. On the MiSTer Edition, press SPACE
to pass each intro page.

## Verification

- **Original:** Rebuilt from `source/original.txt` (92 lines) and verified against the *Program Pochette '84 Vol. 4* scan and archived `Star Wars Fight (ABESHI).t88`. Resolves the archive's `DATA` double-comma typo on line 900, restores scan-matched HUD spacing on line 90 and `0x7C` (`|`) glyphs on lines 500/540, and matches all 5 enemy movement `DATA` tables cleanly.
- **MiSTer Edition:** Rebuilt from `source/mister.txt` (113 lines) with zero `basic_checks` warnings and zero `flow.analyze` findings/unreachable lines.
- **CSCP PC-8001:** Both Original and MiSTer Edition pass headless CSCP PC-8001 probes (`CLOAD"STWARS"`, `RUN`, intro screens, Numpad `4/6` movement, Spacebar beam firing, out-of-ammo `GAME OVER`, and intro-free replay).

## Credits

Program by ABESHI. Transcribed by Hubz; verified and adapted for MiSTer. The
magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 4*, printed pages 18–19 (code on page 19).
