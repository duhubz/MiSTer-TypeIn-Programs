# Tom and Jerry

A cat-and-mouse arcade chase game for the NEC PC-6001: steer Tom the cat in
8 directions to catch Jerry mice before 5 appear on screen at once, or press
SPACE to arm mousetraps (up to 10 active) that Tom drops behind him on his next
move.

![Tom and Jerry gameplay](screenshots/gameplay.png)

- **Author:** Takuo Miyazaki (宮崎 沢男)
- **Publication:** Micom BASIC Magazine (マイコンBASICマガジン), December 1984, pp. 112–113 (titled *ハム＆チェリー* in the magazine prose and *TOM and JERRY* in the listing)
- **Platform:** PC-6001 / PC-6001mkII / PC-6601, N60-BASIC Mode 1, 16 KB, 2 pages
- **Controls:** Cursor keys or joystick to move in 8 directions; SPACE (or joystick trigger) to arm a mousetrap.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Tom and Jerry.p6t` | Faithful reconstruction of the 74-line printed listing (Mode 1, 2 pages, auto-run footer). |
| MiSTer Edition | `mister/Tom and Jerry.p6t` | Adds a two-page English intro/instructions screen (skipped on replay), translates the in-program instruction text to English, and replaces the `(y/n)` prompt with a `PRESS SPACE TO PLAY AGAIN` replay loop. |

## Running it on MiSTer

Mount the `.p6t` as a tape in the PC-6001 core with **16 KB RAM** (or higher),
**BASIC Mode 1**, and **2 pages** (`How many pages? 2`). With **Tape auto-start**
left On, the core loads and runs the game automatically. If auto-start is Off,
type `CLOAD` and then `RUN`. On the MiSTer Edition, press SPACE to pass the two
intro screens and again on Game Over to replay.

## Verification

- **Original:** 74/74 lines verified by blind dual-pass transcription + 2x/3x zoom crop audit and compared against Hubz's Gaming Alexandria `.cas` tape (`Tom and Jerry (Mr. Takuo Miyazaki) {m1p2}.cas`). All 74 lines are present; compared to the scan, Hubz's tape had 11 transcription typos (including missing `さ` on line 9, missing spaces/punctuation spacing on lines 10–11 and 23, off-by-one `=` counts on REM banners 13/21/35/37/60, and a dropped wrapped `8` on line 51 turning `THEN 48` into `THEN 4`) plus PC-6001 box-drawing glyphs added inside `REM` lines 1–5 to mimic the magazine's hand-drawn title box.
- **Headless CSCP smoke test:** Verified clean `CLOAD` -> `RUN` boot in Mode 1 / 2 pages, both English intro screens, translated instructions, active gameplay (cat movement, mouse spawning, mousetrap placement, trap collision), `GAME OVER!` screen, and `PRESS SPACE TO PLAY AGAIN` replay loop without errors.

## Credits

Program by Takuo Miyazaki (宮崎 沢男). Original preservation by Dustin Hubbard
(Hubz). Reconstructed, verified, and adapted for MiSTer by the Type-In
preservation pipeline.
