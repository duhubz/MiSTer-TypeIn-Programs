# ALIEN

A tense invisible-maze game for the NEC PC-8001: collect every oxygen tank
while an alien hunts you. Use the radar to keep your bearings and break a wall
when you are trapped.

- **Author:** 斉藤匡邦 (M. Saito), 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** numpad 1/3 move left/right, 2/5 move down/up, `.` shows the
  radar, SPACE breaks a wall, RETURN checks the oxygen count.

## Variant

| Variant | File | What it is |
|---|---|---|
| Original | `original/Alien.t88` | Reviewed reconstruction of the printed listing. |

There is no MiSTer Edition yet.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay
shows the load hint, type `CLOAD` (the hint may show the tape name) and press
Return, then type `RUN` once the program has loaded. Tape loading runs at 5x by
default.

## Verification

This build was accepted against the archived `ALIEN.t88`: 113 lines, 108
token-identical. The five remaining lines are comment lines whose printed box
art differs from the archive; no executable line differs. DLE `Check!` reported
no errors.

## Credits

Program by 斉藤匡邦. Transcribed, reviewed, and verified by Hubz for
preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 1*, printed pages 28-30 (code on 29-30).
