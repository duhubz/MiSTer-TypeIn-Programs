# BLOCK HIT

An arcade block-smashing action game for Nintendo Family BASIC: move Penpen left and right along the top bar using `B` and `A` to crush rising blue blocks before any column breaks through the top line.

![BLOCK HIT gameplay](screenshots/gameplay.png)

- **Author:** Katsuhisa Tagaki (田垣 勝久)
- **Publication:** Program Pochette No. 11 (プログラムポシェット No. 11), July 1985, p. 65 (titled *ブロック ヒット*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC (8-line BASIC listing)
- **Controls:** Controller 1 — `B` moves Penpen left, `A` moves Penpen right; stand directly above a rising block to smash it (`+1` point). On Game Over, press `START` to replay.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Block Hit.nes` | Faithful reconstruction of the 8-line printed listing packaged as a self-booting NROM-256 `.nes` ROM. |
| MiSTer Edition | `mister/Block Hit.nes` | Adds a two-page English title/credits and controls intro (skipped on replay) and a `PRESS START TO REPLAY` prompt on `GAME OVER`. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` to pass the two intro pages.

## Verification

- **Original:** 8/8 lines verified by blind dual-pass transcription + crop audit against the *Program Pochette No. 11* scan and compared against ozidual's Gaming Alexandria STTONES `.nes` oracle (8/8 lines match byte-for-byte).
- **Headless CSCP smoke test:** Both Original and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, `B`/`A` movement, block smashing, and live score updates without BASIC errors.

## Credits

Program by Katsuhisa Tagaki (田垣 勝久). Archive preservation by **ozidual** (Gaming Alexandria).
