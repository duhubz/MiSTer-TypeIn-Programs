# Trampoline Mario

An arcade dodge-and-bounce action game for Nintendo Family BASIC V3: bounce Mario across five trampolines, press LEFT or RIGHT while rising to shift between lanes, dodge patrolling fireballs and the side walls, reach the ceiling for bonus points, and grab the occasional `S` flag for an extra life.

![Trampoline Mario gameplay](screenshots/gameplay.png)

- **Author:** Shintaro Tanimoto (谷本 伸太郎)
- **Publication:** Micom BASIC Magazine (マイコンBASICマガジン), September 1985, pp. 61–62 (titled *トランポリン・マリオ*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (53-line BASIC listing + 1 KB BG screen)
- **Controls:** Controller 1 — `SELECT` on the title screen cycles Speed Level (`1` = fastest, `3` = slowest, default `3`); `START` begins the game; `LEFT` / `RIGHT` while bouncing upward shifts Mario horizontally.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Trampoline Mario.nes` | Faithful reconstruction of the 53-line printed listing + 1 KB `bg.bin` packaged as a self-booting NROM-256 `.nes` ROM. |
| MiSTer Edition | `mister/Trampoline Mario.nes` | Adds a two-page English title/credits and controls intro (skipped on replay), translates the title screen's Start prompt (`** PRESS START BUTTON **`), and cleanly resets sprites/variables when returning to the title screen after `GAME OVER!`. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` to pass the two intro pages.

## Verification

- **Original:** 53/53 lines verified by blind dual-pass transcription + crop audit against the *Micom BASIC Magazine* scan and compared against ximwix's Gaming Alexandria STTONES `.nes` oracle. 52/53 lines match byte-for-byte; line 430 in the scan omits an extraneous trailing `ELSE` token (`0x95`) present in the archive ROM.
- **Headless CSCP smoke test:** Both Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, `SELECT` speed cycling (`3` → `1`), `START` launch, active trampoline/fireball gameplay, and live score updates without BASIC errors.

## Credits

Program by Shintaro Tanimoto (谷本 伸太郎). Original archive preservation and BG graphic reconstruction by **ximwix** (Gaming Alexandria). Reconstructed, verified, and adapted for MiSTer by **Hubz**.
