# マジックハンド / Magic Hand

Catch the falling bomb with the magic hand.

![Magic Hand gameplay](screenshots/gameplay.png)

- **Author:** もりあきら (A. Mori)
- **Platform:** PC-6001 / PC-6001mkII / PC-6601, N60-BASIC, 16 KB
- **Controls:** cursor keys or joystick to move; SPACE or the joystick button
  (`STRIG(0)`) to extend the hand.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Magic Hand.p6t` | Faithful reconstruction of the printed listing. |
| MiSTer Edition | `mister/Magic Hand.p6t` | Adds a two-page English intro/credits screen. |

The game is already short and self-explanatory, so the MiSTer Edition only adds
the intro. The hand, bomb, scoring, and the original fire-to-replay loop are
unchanged.

## Running it on MiSTer

Mount the `.p6t` as a tape in the PC-6001 core. With **Tape auto-start** left
On (the default), the core loads and runs the game. If auto-start is Off, type
`CLOAD` and then `RUN`. On the MiSTer Edition, press SPACE to pass each intro
page.

## Verification

- **Original:** no archive tape exists. The 10-line listing matched an
  independent per-line re-read, and the studio export carries the DLE-compatible
  auto-run footer.
- **MiSTer Edition:** rebuilt with the deterministic native encoder from
  `source/mister.txt`; only line 1 and the new intro lines differ. The P6T
  footer parses as version 2 with `CLOAD`/`RUN` auto-start.

## Credits

Program by もりあきら. Transcribed and verified by Hubz for preservation. The
magazine listing remains the work of its original author.

## Source scan

The scan is filed as `PC-6001 Games.pdf` page 29. Publisher details are not yet
confirmed.
