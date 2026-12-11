# Contributing

Thanks for helping preserve and improve these programs. Two rules matter more
than anything else:

1. **Do not break the Original.** The faithful reconstruction stays faithful.
2. **Fixes must be reviewable as text.** Do not submit opaque binary diffs.

## Reporting a problem

Open an issue and say which game and variant you are using:

- `Original` (`original/<file>`)
- `MiSTer Edition` (`mister/<file>`)

Include the system, core version if known, and what you expected versus what
happened. A screenshot or a short note about the loading step helps.

## Two kinds of errors

### 1. Transcription errors

The reconstruction does not match the printed magazine or the archive tape: a
misread character, a wrong line number, a dropped `:` or `;`, a broken
`DATA` value.

- Fix **both** `Original` and the corresponding MiSTer Edition.
- Update the readable listing under `source/`.
- Regenerate the tape image from the corrected listing; do not hand-edit the
  `.p6t` or `.t88`.
- Bump the affected `sha256` and `size` in `game.json` and explain the change.

### 2. Bugs in the published listing

The magazine itself printed a typo, or the game has a genuine bug (for example
a replay that crashes).

- Keep `Original` as published. Fidelity is the point.
- Apply the fix to the **MiSTer Edition**.
- When preserving a playable Japanese original makes sense, also include a
  `bugfixed` variant (`original/<Game> (Bugfixed).<ext>` built from
  `source/bugfixed.txt`), which lives alongside the untouched original inside
  `Original/` on the SD card without creating a third folder.
- Record the change in `game.json` and the game `README.md`.
- If an official magazine errata exists, cite it in the game `README.md`.

## How to submit a fix

1. Open an issue or pull request that shows the change as a text diff of the
   listing in `source/`.
2. Cite the evidence: magazine page/scan crop, archive tape, or the exact
   runtime symptom.
3. Note whether it is a transcription error or a published-listing bug.
4. Wait for review. Binary-only pull requests are not accepted.

Maintainers regenerate the native image through the
[`typeinprograms`](https://github.com/duhubz/basic-magazine-transcription)
pipeline and re-run the game's verification before merging.

## Adding a game

1. Create `games/<system>/<game-id>/` with:
   - `game.json` — copy the shape of an existing manifest;
   - `README.md` — title, author, source, controls, loading notes, verification;
   - `source/` — the readable listing used to build the image;
   - `original/` — the verified tape image;
   - optionally `mister/` — a documented MiSTer Edition.
2. Use a **safe filename**: ASCII letters, digits, `.`, `_`, `-`, `(` `)`, and
   single interior spaces only. Download URLs are percent-encoded
   automatically by `scripts/build_db.py`.
3. Fill in `sha256` and `size` for every variant. `scripts/build_db.py
   --check` fails if they do not match.
4. Document provenance and verification in `game.json`:
   - `status`: `archive-match` or `no-reference`;
   - the source publication, printed pages, and author;
   - what the MiSTer Edition changes, if present.
5. Run:

   ```bash
   python3 scripts/build_db.py --check
   python3 -m unittest discover -s tests -v
   ```

6. Open a pull request. CI rebuilds the database from `main`.

## Style

- Keep changes small and focused.
- Do not rename a published file unless it is broken; releases replace files by
  path, and renames orphan the old file on users' SD cards.
- Do not add ROMs, magazine PDFs, scans, or archive tapes to this repository.
- Do not wrap a program listing in a new license. It belongs to its author.
