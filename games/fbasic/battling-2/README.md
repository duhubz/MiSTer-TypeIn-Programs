# Battling 2

A 2-player gravity dogfight where Mario and Luigi battle with typhoon blasts while collecting roaming power-up creatures to heal or sabotage their rival's balance.

![Battling 2 title](screenshots/title.png) ![Battling 2 gameplay](screenshots/gameplay.png)

- **Author:** Keihiko Nakano
- **Publication:** Micom BASIC, December 1985
- **Platform:** Nintendo Family Computer / Sharp C1, Family BASIC V3 (105-line BASIC listing + 1 KB BG screen)
- **Controls:** (Port 1 gamepad)
  - **Start:** Begin match
  - **Select (Title):** Reset win counters
  - **P1 / P2 D-Pad Left / Right:** Rotate plane
  - **P1 / P2 A:** Thrusters
  - **P1 / P2 B:** Fire typhoon blast

## Variants

| Variant | File | What it is |
|---|---|---|
| Original | `original/Battling 2.nes` | Faithful reconstruction of Keihiko Nakano's Micom BASIC December 1985 2-player fighter listing with extracted starfield/cloud BG. |
| Original (Bugfixed) | `original/Battling 2 (Bugfixed).nes` | Fixes line 400 collision explosion X-coordinate typo `(X+Q)/2` -> `(X+G)/2` from the printed listing. |
| MiSTer Edition | `mister/Battling 2.nes` | Adds a 2-page English intro/controls guide, fixes the printed `(X+Q)/2` explosion coordinate and `BOTTUN` typo, and translates HUD/legend labels. |

## Running it on MiSTer

Load the `.nes` directly in the stock MiSTer **NES** core. Each ROM is a self-booting NROM-256 wrapper that loads both the `1 KB` BG nametable screen (`source/bg.bin`) and the BASIC program straight into `RUN` with **no Family BASIC keyboard or tape deck required**. Use a standard NES gamepad on Port 1; on the MiSTer Edition, press `START` or `A` to pass the two intro pages.

## Verification

- **Original:** 105/105 lines — Dual-pass scan reconstruction audited against Micom BASIC December 1985 listing and ximwix archive BG/NES ROM. Original preserves printed `(X+Q)/2` collision coordinate and `BOTTUN` spelling; Bugfixed fixes `(X+G)/2`; MiSTer Edition verified in live dogfight CSCP.
- **Headless CSCP smoke test:** Original, Original (Bugfixed), and MiSTer Edition verified in headless CSCP `familybasic` (`--boot-mode 1`) with controller input: clean autoboot, both English intro screens, title/gameplay controller loop, and zero BASIC errors.

## Credits

Program by Keihiko Nakano. Archive preservation by **ximwix** ([Gaming Alexandria](https://www.gamingalexandria.com/wp/2024/10/battling-2-keihiko-nakano/)).
