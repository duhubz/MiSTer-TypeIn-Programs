# BALL POINT

A block-breaker variant for the NEC PC-8001: move the paddle, bounce the ball,
and clear the `P` targets before the 1:30 timer expires.

- **Author:** 河野義宣 (Kouno Yoshinobu), HITODAMA SOFT (JA5YDB), 1983
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** numpad 2/4/6/8 move the paddle down/left/right/up.

## Variant

| Variant | File | What it is |
|---|---|---|
| Original | `original/Ball-Point.t88` | Reviewed reconstruction of the printed listing. |

There is no MiSTer Edition yet.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay
shows the load hint, type `CLOAD` and press Return, then type `RUN` once the
program has loaded.

## Verification

Accepted against the archived `BALL-POINT.t88`: 74 lines, zero token-byte
differences and zero link-address differences. Only the T88 program-name block
differs, which is container metadata. DLE `Check!` reported no errors.

## Credits

Program by 河野義宣 / HITODAMA SOFT. Transcribed, reviewed, and verified by Hubz
for preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 1*, printed page 40.
