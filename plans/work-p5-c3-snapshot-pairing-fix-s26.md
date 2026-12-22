# P5-C3-SNAPSHOT-PAIRING-FIX-S26 — C3 evidence paired to the final-s24 snapshot and manifest

**Task:** revise `plans/work-p5-c3-snapshot-pairing-s26.md` per
`plans/review-work-p5-c3-snapshot-pairing-s26.md` (two required changes): complete the assigned
evidence-pairing check (identify the C3 evidence file; verify its snapshot ID, manifest digest and
native/build identity against the manifest and the live files; qualify the conclusion), and correct
the SHA-256 suffix at `report :14`.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, plan, decision,
INDEX, config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. Reads used `sed`, `grep`, `wc`, `sha256sum`, `stat`, `readelf -n`,
`git ls-files`, `git status`, `git cat-file`, `git rev-parse`/`rev-list`, and an in-memory Python
recomputation of the manifest identity digest and of the captured output byte count.
**Capture:** 2026-12-18T03:40–03:52Z (UTC, s26). **Repo:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked
changes: ` M memdio-issues.md`, ` M status.md` (neither touched here).

**Citations.** `report :N` = the reviewed report `plans/work-p5-c3-snapshot-pairing-s26.md`;
`review :N` = `plans/review-work-p5-c3-snapshot-pairing-s26.md`; `c3 :N` =
`phase5-results/c3-native-python-byte-parity-final-s24.txt`; `manifest` =
`phase5-results/source-snapshot-final-s24/manifest.json`; `INDEX :N` = `phase5-results/INDEX.md`;
`criteria :N` = `plans/phase5-exit-criteria.md`; `options :N` =
`plans/work-p5-c16-decision-options-s24.md`.

## 0. What this fix changes

| Review RC | Requirement | Where it is fixed here |
|---|---|---|
| RC1 (`review :7`) | Complete the evidence-pairing check (identify the C3 evidence file; verify snapshot ID, manifest digest, native/build identity against manifest and live files); the four test-file hashes alone do not establish baseline integrity; qualify the conclusion | §1 identifies the artifact; §2 pairs the header to the manifest; §3 pairs the native/build identity; §4 pairs the four test files; §5 pairs the recorded run; §6 states exactly what is and is not established and replaces the reviewed report's baseline-wide claim |
| RC2 (`review :8`) | First hash suffix is `ba3383`, not the non-hexadecimal `la3383` | §4 records all four full SHA-256 digests; the first now ends `...ba3383` |

The reviewed report's conclusion ("ensuring the integrity of the parity evidence baseline",
`report :19–20`) is withdrawn as over-broad and replaced by the bounded statement in §6. Nothing else
in the reviewed report is contradicted: `review :12` independently confirmed that all four listed
live test-file hashes match their manifest entries, and that is re-verified here with full digests.

## 1. Which file is the C3 evidence file

Three C3 records exist; only one carries the final-freeze header:

| Path | Size | Lines | SHA-256 (prefix) | Git state | In the snapshot manifest? |
|---|---:|---:|---|---|---|
| `phase5-results/c3-native-python-byte-parity.txt` | 4,562 B | — | `e4b223e60651…` | untracked | **yes** (same size, same digest, origin `untracked`) |
| `phase5-results/c3-native-python-byte-parity-s24.txt` | 2,919 B | — | `30b2458797a0…` | untracked | **yes** (same size, same digest, origin `untracked`) |
| `phase5-results/c3-native-python-byte-parity-final-s24.txt` | 5,516 B | 73 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` | tracked, clean | **no** |

The criterion-3 artifact of the final freeze is the third file. Evidence:

- its title line is `# CRITERION 3 — NATIVE-REQUIRED PYTHON BYTE-PARITY / AUTHORITY / ECC PYTEST
  (FINAL FREEZE s24)` (`c3 :1`); the other two do not carry a final-freeze header;
- it is the only one with a frozen-snapshot block (`c3 :8–14`) and native/build-provenance block
  (`c3 :15–42`);
- its own header stamp `2026-12-17T07:52:14Z` (`c3 :7`) matches its mtime
  `2026-12-17 07:52:14.896806238Z`, so the header describes the file it is written into;
- `INDEX :13` (row 3) still names the **older** `c3-native-python-byte-parity.txt` plus a CI log,
  which is one of the two files the snapshot does carry — the INDEX row therefore does not name the
  final-s24 artifact, and the artifact is not manifest-covered (see §6, item 2).

## 2. Pairing A — the header's snapshot claims against the manifest

All checks were run live at 2026-12-18T03:4xZ. `manifest` is 523,936 B; `manifest`'s own digest is
`b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808`.

| Header claim | Header line | Manifest / live check | Result |
|---|---|---|---|
| frozen snapshot dir `phase5-results/source-snapshot-final-s24` | `c3 :8` | directory exists with `README.md`, `git-info.txt`, `git-status-porcelain.txt`, `manifest.json`, `manifest.sha256`, `native/`, `tree/` | ✅ |
| `snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` | `c3 :9` | manifest field `snapshot_id` is the same string; `captured_at_utc` = `2026-12-17T07:51:12Z` | ✅ |
| `manifest.json sha256: b3944c7e…3808` | `c3 :10` | `sha256sum` of `manifest.json` = `b3944c7e…3808` | ✅ |
| `manifest.sha256 matches: True` | `c3 :11` | `phase5-results/source-snapshot-final-s24/manifest.sha256` (80 B) records the same digest; `sha256sum -c manifest.sha256` → `manifest.json: OK` | ✅ |
| `identity_digest: faa149c6…2e88` | `c3 :12` | manifest field equals it, and the digest was **recomputed** over all 1,542 `files[]` entries with the manifest's own recipe (`sha256` over sorted `<path>\t<sha256>\n` lines) → `faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` | ✅ |
| `entries: 1542 (527 tracked, 1014 untracked, 1 native .so)` | `c3 :13` | `files[]` length 1,542; origin census `{tracked: 527, untracked: 1014, venv-binary: 1}`; exactly one `.so` entry | ✅ |
| `total_bytes=30602759` | `c3 :13` | Σ `size` over `files[]` = 30,602,759 | ✅ |
| `snapshot self-verification: RESULT: PASS` | `c3 :14` | quoted as recorded; its substance is the manifest-level checks above, which all hold | ✅ (as recorded) |

What this proves: the header's snapshot identity block is not a paraphrase — every value in it is the
manifest's own value, and the manifest is internally consistent (its recorded identity digest is
exactly the digest of its 1,542 recorded file digests). It does **not** prove that the live tree still
matches all 1,542 entries; that would require re-hashing each entry (not done, see §6).

## 3. Pairing B — native extension and build identity

`manifest` has a dedicated `native` block; the header repeats the same facts at `c3 :15–32`.

| Claim | Header | Manifest `native` | Live measurement | Result |
|---|---|---|---|---|
| path `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | `c3 :16` | same `repo_path` (`snapshot_path native/…so`) | file exists | ✅ |
| `sha256: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5` | `c3 :17` | same | same (hashed live) | ✅ |
| `size: 9188200` | `c3 :18` | same | 9,188,200 B | ✅ |
| `mtime_utc: 2026-12-17T07:47:33Z` | `c3 :19` | same | `2026-12-17 07:47:33.473Z` | ✅ |
| `elf_file` / `elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` | `c3 :21–22` | `native.elf.build_id` same | `readelf -n` → `Build ID: 142fc95a…d1da6`; `file` → `ELF 64-bit LSB shared object, x86-64` | ✅ |
| `abi`, `dt_needed`, `undefined_cpython_symbols: 81`, `exact_build_command`, `working_directory`, `build_window_utc 07:47:29Z..07:47:33Z`, `build_task P5-C12-TOOLCHAIN-FIX (s24)`, `raw_build_log`, `toolchain` (maturin 1.16.0, rustc/cargo 1.85.0), `rustup_active_toolchain` | `c3 :20,23–31` | quoted provenance, no independent measurement recorded in the manifest block | not re-measured (read-only scope); consistent with the `.so` digest/mtime that were re-measured | ⚪ as recorded |
| `source_matches_build_inputs: True` + 8 `build_inputs_sha256` entries | `c3 :32–41` | each path is a manifest entry | see the table below | ✅ (8/8) |

Build inputs — header digest vs manifest entry vs live file vs committed HEAD tree:

| Path | Header = manifest = live | At `64fae9b` |
|---|---|---|
| `deny.toml` | `65fe7562248ff247…dff8` ✅ | **absent** (`git cat-file -e 64fae9b:deny.toml` fails) |
| `memdio-rs/Cargo.lock` | `d424815f1702c7a3…ea95` ✅ | present, different content |
| `memdio-rs/Cargo.toml` | `326053e5692fa636…c223` ✅ | present, different content |
| `memdio-rs/build.rs` | `deab561bc6e48bc3…9379` ✅ | present, different content |
| `memdio-rs/rust-toolchain.toml` | `c5d4a3a35d649b5d…b9bd` ✅ | present, different content |
| `memdio-rs/src/dsp.rs` | `114e732ac35fb6b5…fa10` ✅ | present, different content |
| `memdio-rs/src/lib.rs` | `d670863078920ff0…2461` ✅ | present, different content |
| `memdio-rs/src/multichannel.rs` | `bfa3b2f15f1a8747…987a` ✅ | present, different content |

Reading of the build identity (stated precisely, because it limits the pairing):

- the header's `HEAD: 64fae9be…` (`c3 :4`, committed `2026-12-16T13:25:25Z`) **is** the branch tip at
  the snapshot capture time (`git rev-list -1 --before=2026-12-17T07:51:12Z HEAD` = `64fae9b`), so
  the recorded HEAD is correct for that moment;
- the eight build inputs are **working-tree** contents, not the tree of `64fae9b` (`deny.toml` did
  not exist there and the other seven differ), which is expected for a capture of uncommitted s24
  work; those contents are now committed at `HEAD` and still match live;
- the binary was built `2026-12-17T07:47:29–33Z`, i.e. **40 m 34 s** before the s24 record commit
  `dfdef82` (`2026-12-17T08:28:07Z`) — the "~41 min" predating noted in `options :34–40`;
- therefore the native binary is bound to the evidence run by digest (`d70bd1e9…`, same file that
  the manifest carries and that is live now) and by the eight build-input digests, but **not** by a
  source-matched rebuild tied to commit `64fae9b`; `source_matches_build_inputs: True` says the eight
  inputs matched the build window's source, not that the frozen commit's tree was built.
## 4. Pairing C — the four listed test files (full digests)

All four are manifest entries with origin `tracked`; every digest below was read from the manifest, read
from the live file, and hashed in memory. Full digests are recorded so that a truncated suffix cannot
be mistyped again (RC2).

| File | Size | SHA-256 (full) | Manifest = live |
|---|---:|---|---|
| `tests/test_codec_parity_matrix.py` | 22,337 B | `32f66104e24a2f97901e640ae800f3ad3d89f563854cb48c97da6ca4f4ba3383` | ✅ (ends `ba3383`) |
| `tests/test_loader_pipeline_parity.py` | 18,049 B | `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0` | ✅ (ends `8d76d0`) |
| `tests/test_native_python_byte_parity.py` | 17,529 B | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` | ✅ (ends `205379`) |
| `tests/test_parity_native_locator.py` | 5,247 B | `558a16bf8de351b49fb84c46040116c2628249e62a7c14d6941258a99d3baf22` | ✅ (ends `3baf22`) |

RC2 correction: the reviewed report printed `32f66104... la3383` at `report :14`; `la3383` is not
hexadecimal and no such digest exists. The live and manifest digest ends `...f4ba3383`. The suffix was
the only numeric error found in the reviewed table — the reviewed report's other three suffixes
(`76d0`, `5379`, `baf22`) are correct tails of the full digests above, and `review :12` confirms all
four live hashes matched the manifest.

The test file that the C3 run actually executed is the third one:
`c3 :51–52` records `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
tests/test_native_python_byte_parity.py`, so the executed test file is covered by the digest pairing
above. The other three are adjacent parity tests that the C3 command does not run.

## 5. Pairing D — the recorded run inside the evidence file

`c3 :55–70` records one run:

- `UTC start: 2026-12-17T07:52:13Z`, `UTC end: 2026-12-17T07:52:14Z` (`c3 :58–59`);
- `exit code: 0` (`c3 :60`);
- captured output `c3 :63–69`: the pytest-asyncio deprecation warning, `...........  [100%]`,
  `11 passed in 1.29s`;
- `VERIFY SUMMARY: run 1: exit code 0; output_bytes=793` and `C3-VERDICT=PASS` (`c3 :70–72`).

Internal consistency check: the captured stdout+stderr block (`c3 :63–69`) measures **793 content
bytes** (794 including its final LF) when recomputed in memory, which matches the recorded
`output_bytes=793`. The recorded run postdates the snapshot capture (`2026-12-17T07:51:12Z`) by
61–62 s, and it was not re-executed here.

## 6. What the pairing establishes — and what it does not (RC1)

Established, live-measured at 2026-12-18T03:40–03:52Z:

1. the C3 header's snapshot id, manifest digest, identity digest, entry counts and total bytes equal
   the manifest's own values, and the manifest is self-consistent: its recorded identity digest was
   recomputed over all 1,542 recorded entries and matches;
2. `manifest.sha256` verifies against `manifest.json` (`sha256sum -c` → OK);
3. the native-extension identity in the header equals both the manifest `native` block and the live
   `.so` (digest, size, mtime, ELF Build ID);
4. the eight recorded build inputs equal their manifest entries, the live files, and the committed
   HEAD tree (8/8), which is what `source_matches_build_inputs: True` asserts;
5. the four listed test files — including the one the C3 run executed — equal their manifest entries
   and their live bytes;
6. the evidence file's own summary is arithmetically consistent with its captured output
   (`output_bytes=793`, 793 recomputed).

Not established, and therefore not claimed:

1. **Baseline-wide integrity.** Twelve files were paired individually (four test files, eight build
   inputs) plus the native binary; the remaining ~1,530 manifest entries were not re-hashed against
   the live tree. Recomputing the identity digest validates the manifest's internal consistency (its
   digests are what the identity digest was computed from), not live agreement of every entry. The
   reviewed report's claim that the pairing "ensur[es] the integrity of the parity evidence baseline"
   (`report :19–20`) is withdrawn as unsupported by its evidence.
2. **Snapshot membership of the C3 artifact.** `phase5-results/c3-native-python-byte-parity-final-s24.txt`
   is not a manifest entry: the snapshot was captured at `2026-12-17T07:51:12Z` and the artifact was
   written at `2026-12-17T07:52:14.897Z`. Its pairing is header-claim-versus-live, not manifest
   membership. The snapshot does carry the two older C3 records (`c3-native-python-byte-parity.txt`,
   4,562 B, `e4b223e60651…`; `c3-native-python-byte-parity-s24.txt`, 2,919 B, `30b2458797a0…`), and
   `INDEX :13` names the first of those, not the final-s24 artifact.
3. **Source attribution beyond the build inputs.** The binary was built from uncommitted working-tree
   state at `07:47:29–33Z` and is not digest-bound to commit `64fae9b`'s tree (`deny.toml` does not
   exist there; the other seven files differ). A source-matched rebuild tied to a commit is not
   recorded for it.
4. **The run's environment and result.** The run was not re-executed (read-only task, no tests). Its
   Python/pytest/toolchain lines (`c3 :43–49`) and its `PASS` verdict are quoted as recorded; only the
   `.so` identity they depend on was independently re-measured.

**Bounded conclusion.** The final-s24 C3 evidence header is correctly paired to the snapshot it names:
its snapshot id, manifest digest, identity digest, entry census and total bytes are the manifest's own
values and the manifest's `manifest.sha256` verifies; its native/build identity matches the manifest
`native` block, the live `.so` and all eight build-input digests; and the four listed test files,
including the one the C3 command executes, match both the manifest and the live bytes. This is a
verified pairing of the C3 evidence to the snapshot for the checked identities and files — it is **not**
a proof that the entire 1,542-entry evidence baseline is intact, and the C3 artifact itself lies
outside the snapshot's coverage because it postdates the capture.

## 7. Cross-checks

| Cited record | Claim | Live check |
|---|---|---|
| `criteria :7` (criterion 3) | `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` exits 0, local-only | ✅ the command at `c3 :51` is the same invocation; the recorded exit is 0 (`c3 :60`) and the verdict is `C3-VERDICT=PASS`; not re-executed |
| `INDEX :13` (row 3) | C3 evidence `c3-native-python-byte-parity.txt` + CI log, status **PRESENT**, "must pair with c8 red leg" | ⚠️ the row names the older file, which the snapshot does carry (4,562 B, `e4b223e60651…`); it does not name the final-s24 artifact checked here; the c8 pairing named in the note is outside this task's scope and was not checked |
| `manifest` `native` block | `.so` digest `d70bd1e9…`, size 9,188,200, mtime `2026-12-17T07:47:33Z`, Build ID `142fc95a…` | ✅ all four match the live file |
| `options :34–40` (different document, same binary) | "no source-matched `.so` rebuild; binary predates the frozen commit by ~41 min" | ✅ consistent with the measured build window `07:47:29–33Z` and commit `dfdef82` at `08:28:07Z` (40 m 34 s); stated there as a record-level claim and not re-derived here |

## 8. Read-only statement

This report is `plans/work-p5-c3-snapshot-pairing-fix-s26.md`. No other file was created, edited,
moved or deleted. `git` was used only for read-only queries (`ls-files`, `status`, `cat-file`,
`rev-list`, `show`); no `add`, `commit`, `checkout`, `restore`, `stash` or branch operation. No cargo,
maturin, pytest or benchmark command was run; the recorded C3 run was not repeated. The writable
side-effect of this task is this one report file plus a best-effort `memdio encode` attempt for the
session memory (reported in the task summary, not treated as evidence here).
