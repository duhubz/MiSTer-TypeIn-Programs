# Goal Goal!

Pong-style arcade sports game where a crab defends the left goal against increasingly faster opponents. First to 15 points (win by 2) takes a set; first to 3 sets wins.

![Goal Goal! title](screenshots/title.png) ![Goal Goal! gameplay](screenshots/gameplay.png)

- **Author:** Akira Terai
- **Publication:** Micom BASIC, August 1991 (titled *ゴール・ゴール！*)
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (71-line BASIC listing)
- **Controls:** (Port 1 gamepad)
  - **D-Pad:** Move crab (up/down/left/right)
  - **A (Hold):** Hit ball at an angle
  - **Start:** Replay after 3 sets

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Goal Goal.nes` | Faithful reconstruction of Akira Terai's Micom BASIC listing as printed (including line 210 diagonal GOSUB to 220 without RETURN). |
| Original (Bugfixed) | `original/Goal Goal (Bugfixed).nes` | Redirects diagonal ON STICK(0) GOSUB targets from 220 to 655 RETURN per archive notes so diagonal inputs do not leak stack frames into an ?OM ERROR. |
| MiSTer Edition | `mister/Goal Goal.nes` | Includes the line 210 GOSUB stack-leak fix, adds a 2-page English intro screen, and skips the intro after field initialization and replay. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 71/71 lines — Dual-pass scan reconstruction audited against Micom BASIC August 1991 listing. Bugfixed and MiSTer Edition patch line 210 diagonal GOSUB stack leak (655 RETURN); all three variants verified in CSCP.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Akira Terai. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2023/12/goal-goal-akira-terai/)).
