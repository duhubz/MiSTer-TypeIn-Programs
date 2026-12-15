# MiSTer Type-In Programs

Playable, verified reconstructions of Japanese magazine type-in games for MiSTer
FPGA computer cores — with **untouched originals** and **MiSTer Editions** that
add English intros, credits, and quality-of-life fixes.

The collection currently targets the NEC PC-6001, NEC PC-8001, Fujitsu FM-7, and
Nintendo Family BASIC (NES) cores. More systems can be added by extending `systems.json`.

## Install on MiSTer

Add this section to `/media/fat/downloader.ini`:

```ini
[duhubz_typein_programs]
db_url = 'https://raw.githubusercontent.com/duhubz/MiSTer-TypeIn-Programs/db/db.json.zip'
```

Then run **Update All** (or the MiSTer Downloader). Files are installed as:

```text
/media/fat/games/PC6001/_Type-Ins/Original/
/media/fat/games/PC6001/_Type-Ins/MiSTer Edition/
/media/fat/games/PC8001/_Type-Ins/Original/
/media/fat/games/PC8001/_Type-Ins/MiSTer Edition/
/media/fat/games/FM-7/_Type-Ins/Original/
/media/fat/games/FM-7/_Type-Ins/MiSTer Edition/
/media/fat/games/NES/_Type-Ins/Original/
/media/fat/games/NES/_Type-Ins/MiSTer Edition/
```

The `_Type-Ins` folder sorts near the top of each core's tape picker. Files are
installed under `pext`-safe relative paths, so they still work if `games` lives
on external storage.

The database is opt-in. It does not modify any core, ROM, or existing game
folder, and it does not install anything unless you add the `db_url` above.

## Games

| System | Game | Author | Original | MiSTer Edition |
|---|---|---|---|---|
| PC-6001 | [3-D Fighter](games/pc6001/3d-fighter/) | K.M. | ✅ | ✅ |
| PC-6001 | [Bees!](games/pc6001/bees/) | 横田 啓 | ✅ | ✅ |
| PC-6001 | [Magic Hand](games/pc6001/magic-hand/) | もりあきら | ✅ | ✅ |
| PC-6001 | [Galaxy Wars](games/pc6001/galaxy-wars/) | STAR-REM | ✅ | ✅ |
| PC-6001 | [Rocket Journey](games/pc6001/rocket-journey/) | KAJA | ✅ | ✅ |
| PC-6001 | [Crush Circles](games/pc6001/crush-circles/) | PoM | ✅ | ✅ |
| PC-6001 | [Mosquito](games/pc6001/mosquito/) | Mr. Slump | ✅ (+ Bugfixed) | ✅ |
| PC-6001 | [Tom and Jerry](games/pc6001/tom-and-jerry/) | Takuo Miyazaki | ✅ | ✅ |
| PC-8001 | [ALIEN](games/pc8001/alien/) | 斉藤匡邦 | ✅ | ✅ |
| PC-8001 | [BALL POINT](games/pc8001/ball-point/) | 河野義宣 | ✅ | ✅ |
| PC-8001 | [TESUTO](games/pc8001/tesuto/) | 加藤友晴 | ✅ | ✅ |
| PC-8001 | [Fighter](games/pc8001/fighter/) | 杉原光昭 | ✅ (+ Bugfixed) | ✅ |
| PC-8001 | [The Thunder](games/pc8001/the-thunder/) | 奥村信人 | ✅ | ✅ |
| PC-8001 | [Thief](games/pc8001/thief/) | 時岡良平 | ✅ | ✅ |
| PC-8001 | [2001 Car Race](games/pc8001/2001-car-race/) | 大村一也 | ✅ | ✅ |
| PC-8001 | [Missile & Missile](games/pc8001/missile-and-missile/) | 七海善久 | ✅ | ✅ |
| PC-8001 | [Warp Door](games/pc8001/warp-door/) | Kamidora Soft | ✅ (+ Bugfixed) | ✅ |
| PC-8001 | [Eat Eat](games/pc8001/eat-eat/) | 倉方俊輔 | ✅ (+ Bugfixed) | ✅ |
| PC-8001 | [Fire Bug](games/pc8001/fire-bug/) | PC-HITODAMA | ✅ | ✅ |
| PC-8001 | [Right Right](games/pc8001/right-right/) | 根津光伸 | ✅ | ✅ |
| PC-8001 | [Star Wars Fight](games/pc8001/star-wars-fight/) | ABESHI | ✅ | ✅ |
| PC-8001 | [The 29](games/pc8001/the-29/) | 尾崎陽一 | ✅ (+ Bugfixed) | ✅ |
| PC-8001 | [Vixiv](games/pc8001/vixiv/) | 山本 浩 | ✅ (+ Bugfixed) | ✅ |
| PC-8001 | [Wave](games/pc8001/wave/) | 加藤 充 | ✅ | ✅ |
| PC-8001 | [Donkey Command](games/pc8001/donkey-command/) | Kazuya Ohrui & Hiromi Hiraumi | ✅ (+ Bugfixed) | ✅ |
| FM-7 | [GOLD RUSH](games/fm7/gold-rush/) | 浅川 徹 | ✅ | ✅ |
| FM-7 | [JS-70](games/fm7/js-70/) | ..G | ✅ | ✅ |
| FM-7 | [Tire-Pulling Race](games/fm7/tire-pulling-race/) | 天下のPC1250 | ✅ | ✅ |
| FM-7 | [AIR BATTLE](games/fm7/air-battle/) | 飯尾真也 | ✅ | ✅ |
| FM-7 | [Front](games/fm7/front/) | 久保田直行 | ✅ | ✅ |
| FM-7 | [Popping Crusher](games/fm7/popping-crusher/) | 中越 靖行 | ✅ | ✅ |
| FM-7 | [Planet Miners](games/fm7/planet-miners/) | Kiya Overseas / Avalon Hill | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Trampoline Mario](games/fbasic/trampoline-mario/) | 谷本 伸太郎 | ✅ | ✅ |
| Family BASIC | [Asteroid](games/fbasic/asteroid/) | Nakanishi Akifumi | ✅ | ✅ |
| Family BASIC | [BLOCK HIT](games/fbasic/block-hit/) | Katsuhisa Tagaki | ✅ | ✅ |
| Family BASIC | [Crab Carry the Flag](games/fbasic/crab-carry-the-flag/) | Kazuyuki Nishiyama | ✅ | ✅ |
| Family BASIC | [Fruit Panic](games/fbasic/fruit-panic/) | Kimura-kun | ✅ | ✅ |
| Family BASIC | [Bomb Panic](games/fbasic/bomb-panic/) | Kenji Hosimoto | ✅ | ✅ |
| Family BASIC | [Dangerous PENPEN](games/fbasic/dangerous-penpen/) | Tomokazu Taniyama | ✅ | ✅ |
| Family BASIC | [Mischievous Crow](games/fbasic/mischievous-crow/) | AOBA | ✅ | ✅ |
| Family BASIC | [Star Dust](games/fbasic/star-dust/) | Hisanori Takeuchi | ✅ | ✅ |
| Family BASIC | [Star Ship Go!!](games/fbasic/star-ship-go/) | Gokudon | ✅ | ✅ |
| Family BASIC | [Blue Coin](games/fbasic/blue-coin/) | Noboru Izakaya | ✅ | ✅ |
| Family BASIC | [Diving NitaNita](games/fbasic/diving-nitanita/) | Norio Yaguchi | ✅ | ✅ |
| Family BASIC | [Docking](games/fbasic/docking/) | Goro Takahashi | ✅ | ✅ |
| Family BASIC | [Famicom Daisakusen Family Basic Hop Game](games/fbasic/famicom-hop-game/) | Shogakukan | ✅ | ✅ |
| Family BASIC | [War Game](games/fbasic/war-game/) | Junichi Kato | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Crab's Love Story](games/fbasic/crabs-love-story/) | Kazuma Furukawa | ✅ | ✅ |
| Family BASIC | [Fighter Fly Land](games/fbasic/fighter-fly-land/) | Toshiaki Muramoto | ✅ | ✅ |
| Family BASIC | [Heading Volley](games/fbasic/heading-volley/) | Motohiko Miyazaki | ✅ | ✅ |
| Family BASIC | [Jumpman](games/fbasic/jumpman/) | Noboru Izakaya | ✅ | ✅ |
| Family BASIC | [Lady's Aerial Swimming](games/fbasic/ladys-aerial-swimming/) | Takayuki Marunaka | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Goal Goal!](games/fbasic/goal-goal/) | Akira Terai | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Last Fight](games/fbasic/last-fight/) | Noboru Izakaya | ✅ | ✅ |
| Family BASIC | [Marble Wars 2](games/fbasic/marble-wars-2/) | LAP | ✅ | ✅ |
| Family BASIC | [Mario in China](games/fbasic/mario-in-china/) | Dr. D | ✅ | ✅ |
| Family BASIC | [Penguin's Bar](games/fbasic/penguins-bar/) | Kou Suzuki | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Otos](games/fbasic/otos/) | Kato Junichi | ✅ | ✅ |
| Family BASIC | [Reverse](games/fbasic/reverse/) | Satoshi Tateoka | ✅ | ✅ |
| Family BASIC | [Space Rocky II](games/fbasic/space-rocky-ii/) | Muramoto Toshiaki | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Space War](games/fbasic/space-war/) | Dr. D | ✅ | ✅ |
| Family BASIC | [Star Dust II](games/fbasic/star-dust-ii/) | Hisanori Takeuchi | ✅ | ✅ |
| Family BASIC | [Aurora Islands](games/fbasic/aurora-islands/) | Takashi Endo | ✅ | ✅ |
| Family BASIC | [High Speed](games/fbasic/high-speed/) | Hisanori Takeuchi | ✅ | ✅ |
| Family BASIC | [Turn](games/fbasic/turn/) | Studio-Crawl | ✅ | ✅ |
| Family BASIC | [Window Wiping Panic!](games/fbasic/window-wiping-panic/) | Hidemi.U | ✅ | ✅ |
| Family BASIC | [Zoku Kikaikaikai](games/fbasic/zoku-kikaikaikai/) | Takashi Endo | ✅ | ✅ |
| Family BASIC | [Battling 2](games/fbasic/battling-2/) | Keihiko Nakano | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Driving School -Basic Operations-](games/fbasic/driving-school/) | Akira Terai | ✅ | ✅ |
| Family BASIC | [Kamegon Buster](games/fbasic/kamegon-buster/) | Hidetaka Nanbo | ✅ | ✅ |
| Family BASIC | [Kawagoe Panic III](games/fbasic/kawagoe-panic-iii/) | Tenor Fukusuke | ✅ | ✅ |
| Family BASIC | [Famicom Daisakusen Family Basic Step Game](games/fbasic/famicom-step-game/) | Shogakukan | ✅ | ✅ |
| Family BASIC | [Full Power Olympic](games/fbasic/full-power-olympic/) | Hiroshi Araki | ✅ | ✅ |
| Family BASIC | [Jumping Mario](games/fbasic/jumping-mario/) | Unknown | ✅ | ✅ |
| Family BASIC | [Morita's Mario](games/fbasic/moritas-mario/) | Unknown | ✅ | ✅ |
| Family BASIC | [Penguin Fight](games/fbasic/penguin-fight/) | Mr.X | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Cross](games/fbasic/cross/) | Kazunori | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Flak Game](games/fbasic/flak-game/) | Unknown | ✅ | ✅ |
| Family BASIC | [Let Out](games/fbasic/let-out/) | Shigenori Hayase | ✅ | ✅ |
| Family BASIC | [Maze Game](games/fbasic/maze-game/) | Unknown | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [One and Only Human PART 2](games/fbasic/one-and-only-human-2/) | Goro-Chin | ✅ | ✅ |
| Family BASIC | [Cosmo Gunship](games/fbasic/cosmo-gunship/) | Unknown | ✅ | ✅ |
| Family BASIC | [Dungeon & Mario](games/fbasic/dungeon-and-mario/) | Unknown | ✅ | ✅ |
| Family BASIC | [FLYFLY](games/fbasic/flyfly/) | Unknown | ✅ | ✅ |
| Family BASIC | [Soccer Shoot Game](games/fbasic/soccer-shoot-game/) | Unknown | ✅ | ✅ |
| Family BASIC | [Starchaser](games/fbasic/starchaser/) | Unknown | ✅ | ✅ |
| Family BASIC | [Boomerang](games/fbasic/boomerang/) | Terai Kusa | ✅ | ✅ |
| Family BASIC | [D.I.Y. Iron Man](games/fbasic/diy-iron-man/) | Kenji Hosimoto | ✅ | ✅ |
| Family BASIC | [Heading Volley 2](games/fbasic/heading-volley-2/) | Motohiko Miyazaki | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Jump Game](games/fbasic/jump-game/) | Unknown | ✅ (+ Bugfixed) | ✅ |
| Family BASIC | [Penpen's Great Adventure](games/fbasic/penpens-great-adventure/) | Unknown | ✅ | ✅ |
| Family BASIC | [Battling](games/fbasic/battling/) | Keihiko Nakano | ✅ | ✅ |
| Family BASIC | [Crisis Zone](games/fbasic/crisis-zone/) | Takahashi Tsukasa | ✅ | ✅ |
| Family BASIC | [Kudzu Sankai 2](games/fbasic/kudzu-sankai-2/) | Mitochi | ✅ | ✅ |
| Family BASIC | [Othello Panel](games/fbasic/othello-panel/) | Mabby | ✅ | ✅ |
| Family BASIC | [Well of Alka](games/fbasic/well-of-alka/) | Takanori Ishii | ✅ | ✅ |
| Family BASIC | [Act Hands](games/fbasic/act-hands/) | Rapas | ✅ | ✅ |
| Family BASIC | [Ball Game](games/fbasic/ball-game/) | Namukotto | ✅ | ✅ |
| Family BASIC | [King of Hayaoshi](games/fbasic/king-of-hayaoshi/) | Shinichi Fujimoto | ✅ | ✅ |
| Family BASIC | [Mario's Transformation Panic](games/fbasic/marios-transformation-panic/) | Programmer Takeshi | ✅ | ✅ |

Each game folder has a `README.md` with controls, loading notes, and exactly
what the MiSTer Edition changes. The plain-text listing used to build each
image is in its `source/` folder.

## Original vs MiSTer Edition

**Original** is the faithful reconstruction: the printed listing as published,
with no gameplay changes. Bug-for-bug fidelity is intentional. When a
published magazine listing contains genuine bugs, an optional
`<Game> (Bugfixed)` image is included alongside the untouched listing inside
the same `Original/` folder (no extra folder).

**MiSTer Edition** is a clearly documented derivative. Typical changes are:

- a two-page English title/credits/instructions screen;
- English translations of on-screen Japanese messages;
- a replay or game-over loop that does not require typing `RUN`;
- auto-run metadata in the tape footer where the core supports it.

MiSTer Editions never replace the Original. Both are installed side by side, and
every difference is recorded in the game's `game.json` and `README.md`.

## Loading notes

- **PC-6001:** mount the `.p6t` as a tape. With `Tape auto-start` On (the
  default), the core answers the mode prompts and types `CLOAD`/`RUN`. If it is
  Off, type `CLOAD` then `RUN`.
- **PC-8001:** mount the `.t88` as a tape. Follow the core's tape overlay:
  type `CLOAD` and Return, then `RUN` once the program has loaded. The PC-8001
  core does not auto-type for T88 tapes. On a MiSTer Edition, press SPACE to
  pass the English intro pages.
- **FM-7:** mount the `.t77` via **Load Tape** in the FM-7 core OSD, then type
  `RUN""` (quotes are **Shift+2** on the FM-7 JIS keyboard) — or type `LOAD`
  and Return followed by `RUN` without needing quotes. Tape loading runs at
  **3x** by default with a bottom-left **Tape overlay** (**Tape Rewind** is
  also in the OSD if reloading). Setting **Joypad keys: On** in the OSD maps
  pad 1 to the FM-7 keypad (`1`–`9`), **B** → `SPACE`, **R** → `Y`, and **L**
  → `N`. On a MiSTer Edition, press SPACE (or **B** with Joypad keys On) to
  pass the English intro pages.
- **Family BASIC (NES):** launch the `.nes` directly in the stock MiSTer
  **NES** core. Each build is a self-booting NROM-256 wrapper with no keyboard
  or tape loading required; use a gamepad on Port 1 (on the MiSTer Edition,
  press START to pass the two English intro pages).

## Verification

Every game records how it was checked in `game.json`:

- `archive-match` — compared against an archived tape or human transcription
  with token-by-token acceptance (e.g. `accept-t88`).
- `no-reference` — no archive exists; verified by independent per-line re-read
  of the scan, deterministic checks, and an operator play-test.

The binary in this repository is always the artifact that was verified. The
readable listing in `source/` is kept beside it so fixes can be discussed as
text, not binary blobs.

## Repository layout

```text
games/<system>/<game>/
  game.json        metadata, provenance, hashes, controls
  README.md        player notes, controls, and MiSTer Edition changes
  source/          readable listing(s); not installed on the MiSTer
  original/        faithful tape image
  mister/          MiSTer Edition tape image
scripts/build_db.py  validates the catalog and builds db.json.zip
systems.json      db_id, base URL, system -> core folder mapping
```

## Contributing

Found a transcription error, a magazine bug, or want to add a game? See
[CONTRIBUTING.md](CONTRIBUTING.md).

## Credits and copyright

The original programs remain the work of their authors and the magazines that
published them. This repository is a preservation and playability project; see
[NOTICE.md](NOTICE.md) for attribution and takedown policy.

Transcription, verification, and MiSTer Editions by **Hubz**.

## Development

```bash
python3 scripts/build_db.py --check                 # validate metadata + hashes
python3 scripts/build_db.py --out-dir dist          # write db.json + db.json.zip
python3 -m unittest discover -s tests -v            # offline tests
```

The `db` branch is generated by GitHub Actions from `main`; do not edit it by
hand.

**Never change `db_id` in `systems.json`** after the database is published.
The Downloader uses it to track the collection; changing it creates duplicate
installs and breaks cleanup. The `db_url` section name in `downloader.ini` must
match it.
