# テスト / TESUTO

A driving-school maze game for the NEC PC-8001: steer the car around an
invisible course and collect the `P` flags. Leaving the road costs points and
adds a miss.

![TESUTO gameplay](screenshots/gameplay.png)

- **Author:** 加藤友晴 (Kato Tomoharu), 1984
- **Platform:** PC-8001, N-BASIC, 16 KB
- **Controls:** numpad 2/4/6/8 drive down/left/right/up.

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Tesuto.t88` | Reviewed reconstruction of the printed listing. |
| MiSTer Edition | `mister/Tesuto.t88` | English intro/credits, English HUD and result messages, and a one-key replay. |

### What the MiSTer Edition changes

- Two English intro pages (title/credits, then controls) before the game.
- HUD `[ﾐｽ ｽｳ ###]` → `[MISS ####]`.
- `GAME OVRE!!!` → `GAME OVER!!!`.
- The result messages become `YOU PASSED!!`, `IDIOT!!!`, and
  `SIDE CHALLENGE!!` (the last is a literal rendering of the original joke).
- The restart after the result screen is `RESTORE:GOTO100`, so it returns to the
  game without re-running the intro. The original used `RUN`, which would have
  replayed it.
- The course, flags, scoring, timer, and miss rules are unchanged.

## Running it on MiSTer

Mount the `.t88` as a tape in the PC-8001 core. When the core's tape overlay
shows the load hint, type `CLOAD` and press Return, then type `RUN` once the
program has loaded. On the MiSTer Edition, press SPACE to pass each intro page.

## Verification

- **Original:** accepted against the archived `TESUTO.t88`: 54 lines, zero
  token-byte differences and zero link-address differences. Only the T88
  program-name block differs. DLE `Check!` reported no errors.
- **MiSTer Edition:** rebuilt with the deterministic native encoder from
  `source/mister.txt`; only the intended lines differ from the Original.
  Both images pass the headless CSCP PC-8001 behavior probe, including the game-over and intro-free replay path (12/12 assertions).

## Credits

Program by 加藤友晴. Transcribed, reviewed, and verified by Hubz for
preservation. The magazine listing remains the work of its original author.

## Source

*Program Pochette '84 Vol. 1*, printed page 32.
