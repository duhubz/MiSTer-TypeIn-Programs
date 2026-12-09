# テスト / TESUTO

A driving-school maze game for the NEC PC-8001: steer the car around an
invisible course and collect the `P` flags. Leaving the road costs points and
adds a miss.

- **Author:** 加藤友晴 (Kato Tomoharu), 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** numpad 2/4/6/8 drive down/left/right/up.

## Variant

| Variant | File | What it is |
|---|---|---|
| Original | `original/Tesuto.t88` | Reviewed reconstruction of the printed listing. |

There is no MiSTer Edition yet.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay
shows the load hint, type `CLOAD` and press Return, then type `RUN` once the
program has loaded.

## Verification

Accepted against the archived `TESUTO.t88`: 54 lines, zero token-byte
differences and zero link-address differences. Only the T88 program-name block
differs, which is container metadata. DLE `Check!` reported no errors.

## Credits

Program by 加藤友晴. Transcribed, reviewed, and verified by Hubz for
preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 1*, printed page 32.
