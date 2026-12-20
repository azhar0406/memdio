# P5 C1 — golden-vector evidence facts, second pass this session (rr, s26)

**Task:** verify live that `phase5-results/c1-goldens-check.txt` is 3,003 B / 51 lines and
`phase5-results/c1-goldens-check-final-s24.txt` is 5,093 B / 80 lines; write
`plans/work-p5-c1-evidence-facts-rr-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded `--check`
(pure in-memory comparison) and the snapshot verifier (read-only) were re-executed to test their claims;
neither writes into the repository.
**Capture:** 2026-12-18T04:23–04:32Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c1a :N` = `phase5-results/c1-goldens-check.txt`;
`c1b :N` = `phase5-results/c1-goldens-check-final-s24.txt`;
`c1m :N` = `phase5-results/c1-goldens-check-s24.txt` (the middle generation).

---

## 0. Verdict

**Both files are byte-exact against the stated sizes, line counts and hashes, and the `--check` result
they report reproduces today: exit 0, `--check OK: no drift`, 21 output bytes, twice in a row, with the
golden files left untouched.**

| Property | `c1a` = `c1-goldens-check.txt` | `c1b` = `c1-goldens-check-final-s24.txt` |
|---|---|---|
| Bytes | **3,003** | **5,093** |
| Lines | **51** | **80** |
| SHA-256 | **`68f5344e85b7…26c5b739`** (prefix `68f5344e`) | **`0b8f76d477c1…ee0a6aea`** (prefix `0b8f76d4`) |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` | `2232c07a9d5e5b89cf4febc1d2c3a9183175b038` |
| Tracked / clean | tracked, porcelain empty | tracked, porcelain empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 03:27:59 | 2026-12-17 07:52:11 |
| Snapshot copies | **both** trees, same digest | **neither** tree, and 0 manifest entries |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 `c1a` is 3,003 B | **VERIFIED** | `stat`, `wc -c`, `git cat-file -s` and both snapshot copies all read 3,003 |
| K2 `c1a` is 51 lines | **VERIFIED** | `wc -l` 51, `awk END{NR}` 51, `grep -c ""` 51; LF-terminated |
| K3 `c1a` SHA-256 starts `68f5344e` | **VERIFIED** | Full digest `68f5344e85b7…26c5b739`; both snapshot copies carry the same digest |
| K4 `c1a` tracked, committed, clean, mtime | **VERIFIED** | Blob `4dea9ae1…` from `dfdef82`; porcelain empty; mtime 03:27:59Z |
| K5 `c1a` present in **both** snapshot trees | **VERIFIED** | `source-snapshot-s24/tree` **and** `source-snapshot-final-s24/tree` each hold 3,003 B with sha `68f5344e…` |
| K6 `c1a` header is complete (`c1a :1–34`) | **VERIFIED** | Title + criterion name, its own evidence path, host OS, UTC window 03:23:47Z–03:23:59Z (**12 s**), repo/branch, HEAD `64fae9b`, interpreter path, `uv 0.13.5` + Python 3.11.2, exact command, cwd, `Exit code: 0 → PASS`. Its mtime is **4 min 0 s** after the window closes, consistent with its own "72 entries while composing this file" |
| K7 `c1a`'s 13-file dirty list is corroborated | **VERIFIED (new check)** | All 13 named paths appear in `git diff --name-only 64fae9b dfdef82`: `parity.yml`, `dsp.rs`, `lib.rs`, `byte_parity.rs`, `gen_parity_goldens.py`, `phase5-test-mapping.md`, `phase5_verify.sh`, `status.md`, `_parity_native.py`, `test_codec_determinism.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` |
| K8 `c1a`'s output block reproduces (`c1a :35–39`) | **VERIFIED** | Re-ran `--check` twice read-only: stdout `--check OK: no drift`, exit 0 — exactly the recorded `--check OK: no drift` / `EXIT=0` |
| K9 The three golden paths `c1a` names exist and are unchanged (`c1a :40–45`) | **VERIFIED** | `tests/parity_vectors/codec_vectors.json` (2,272,381 B), `tests/parity_vectors/signals.bin` (829,440 B), `memdio-rs/tests/parity_goldens.rs` (324,897 B); blobs identical at `64fae9b`, HEAD and in the clean worktree |
| K10 `c1a`'s 1.79.0 toolchain note is right for the run | **VERIFIED** | `64fae9b:memdio-rs/rust-toolchain.toml` is sha `ef01535a…` with `channel = "1.79.0"`, and the live file's mtime is 07:15:06Z — **after** the 03:23Z run — so the worktree still held 1.79.0 when `c1a` was written |
| K11 `c1b` is 5,093 B | **VERIFIED** | `stat`, `wc -c`, `git cat-file -s` all read 5,093 |
| K12 `c1b` is 80 lines | **VERIFIED** | `wc -l` 80, `awk END{NR}` 80, `grep -c ""` 80; LF-terminated |
| K13 `c1b` SHA-256 starts `0b8f76d4` | **VERIFIED** | Full digest `0b8f76d477c1…ee0a6aea` |
| K14 `c1b` tracked/clean and in **no** snapshot | **VERIFIED** | Blob `2232c07a…` from `dfdef82`; porcelain empty; mtime 07:52:11Z, **59 s** after the final capture at 07:51:12Z; neither tree holds it and the final manifest has **0** entries for it |
| K15 `c1b`'s snapshot identity block (`c1b :8–14`) | **VERIFIED, verifier included** | Manifest sha `b3944c7e104e…dc435808` (and `manifest.sha256` agrees), `snapshot_id p5-final-s24-20261217T075112Z-faa149c6`, `identity_digest faa149c6…`, base `64fae9b`, captured 07:51:12Z, `1542` entries (**527** tracked, **1014** untracked, **1** venv binary), `30,602,759` B. Read-only `verify_snapshot.py` → `RESULT: PASS`, `1542/1542 files` — the claim at `c1b :14` |
| K16 `c1b`'s native build provenance (`c1b :15–32`) | **VERIFIED** | `.so` **9,188,200 B**, sha256 **`d70bd1e9…bfd6a5`**, mtime **07:47:33Z**, ELF 64-bit LSB shared object x86-64, Build ID **`142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`**, **81** undefined CPython symbols, NEEDED = `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`, maturin 1.16.0, rustc/cargo 1.85.0, pyo3 **0.29.3** |
| K17 `c1b`'s eight `build_inputs_sha256` (`c1b :33–41`) | **VERIFIED** | Recomputed all eight: **8/8 identical**, including `rust-toolchain.toml: c5d4a3a3…` (the 1.85.0 file) |
| K18 Both runs reproduce with the recorded byte count (`c1b :55–79`) | **VERIFIED** | Two read-only re-runs: exit 0 each, **21 bytes** each (`--check OK: no drift\n` = 20 + LF), matching `output_bytes=21` twice; Windows 07:52:10–11 and 07:52:11–11 are consistent with a sub-second check and the 07:52:11.609 mtime |
| K19 `C1-VERDICT=PASS` follows (`c1b :77–80`) | **VERIFIED** | Criterion 1 (`plans/phase5-exit-criteria.md:5`) requires `python memdio-rs/tests/gen_parity_goldens.py --check` to exit 0; both runs do, with the no-drift line |
| K20 The `HEAD 64fae9b` line is structurally pinned (new check) | **VERIFIED** | `git rev-parse dfdef82^1` → `64fae9be3e4e729893fcbe87dc66d3e42e71062e`: the commit that contains both records has exactly `64fae9b` as its parent, so no other commit could have been HEAD at either run |
| K21 `--check` is genuinely read-only on the goldens (new check) | **VERIFIED** | Sizes and mtimes (`stat -c %s %Y`) of all three golden files are identical before and after the two re-runs (`diff` of the before/after captures is empty); the source confirms it: `check()` (`:578–616`) only reads and compares, and `main()` (`:618`) calls `generate()` only when `--check` is absent |
| K22 The golden set is internally consistent (new check) | **VERIFIED** | `codec_vectors.json` holds **46** vectors and **2** `signal_refs`; `metadata.signals_sha256` = `3c2ad100…` equals the live `signals.bin` digest, and both `signal_refs` slices (414,720 B each) hash to their recorded `sha256` — **2/2**. `parity_goldens.rs` carries **338** `GOLDEN*` consts and **167** `_SHA256` pins |

**Count:** 22 of 22 claims verified (K8/K15/K18/K21 by read-only re-execution, K7/K17/K22 by diff and
hash), 0 partial, 0 wrong. Five notes (D1–D5).

## 1. Three generations of C1 evidence coexist

| Record | Size / lines | sha prefix | mtime (UTC) | Snapshot | Shape |
|---|---|---|---|---|---|
| `c1-goldens-check.txt` (`c1a`) | 3,003 B / 51 | `68f5344e` | 2026-12-17 03:27:59 | s24 tree + final tree | prose block: header, dirty-state disclosure, `--check OK: no drift` / `EXIT=0`, golden-file list, notes |
| `c1-goldens-check-s24.txt` (`c1m`) | 1,264 B / 22 | `17d6f824` | 2026-12-17 07:45 | final tree only | header + two verbatim `--check OK: no drift` lines + `Result: PASS (both checks exit 0)`, cites the s24 manifest `dbaf5a1d…` |
| `c1-goldens-check-final-s24.txt` (`c1b`) | 5,093 B / 80 | `0b8f76d4` | 2026-12-17 07:52:11 | none (post-capture) | final-freeze template: snapshot identity, native build provenance + 8 input hashes, versions, `RUN 1`/`RUN 2`, `output_bytes=21` twice, `C1-VERDICT=PASS` |

`c1a` and `c1b` bracket the same requirement with different depth: `c1a` is the only one that discloses
the dirty worktree (13 tracked modifications), `c1b` is the only one that pins the snapshot and the
native binary. Neither is a superset of the other.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor (unverifiable history)** | `c1a`'s two worktree counts ("63 entries just before the run and 72 while composing this file") cannot be re-measured — the worktree is shared and volatile and the counts were never archived. Its claim that a `2026-12-16T18:47Z` predecessor "is superseded" also cannot be checked: the path has a single commit (`dfdef82`) and no earlier blob exists. The 13-file dirty list, by contrast, is corroborated (K7) |
| D2 | Informational | None of the three records runs the criterion's literal command. `c1a` uses `uv run python … --check`, `c1m` and `c1b` use `.venv/bin/python … --check`, while `plans/phase5-exit-criteria.md:5` says `python memdio-rs/tests/gen_parity_goldens.py --check`. All three are equivalent invocations of the same script (`uv 0.13.5` is installed, the venv interpreter is 3.11.2), but a checker comparing command strings will see differences the C9/C10/C11 records do not have |
| D3 | **Minor (reproducibility)** | `c1b` pairs `HEAD: 64fae9be…` with a **1.85.0** toolchain, but at `64fae9b` the committed `memdio-rs/rust-toolchain.toml` still pinned **1.79.0** (sha `ef01535a…`). The 1.85.0 pin was an uncommitted worktree edit (mtime 07:15:06Z) that entered Git only in `dfdef82`, and `c1b` has no dirty-state paragraph. Mitigation: its `build_inputs_sha256` pins the actual file (`c5d4a3a3…`), which matches today's committed file, so the build is reproducible from the hashes even though the HEAD line alone is not sufficient |
| D4 | Minor | `phase5-results/INDEX.md` names only the oldest artefact: row 1 (`:11`) lists `c1-goldens-check.txt` with "Command echo + exit 0 + empty diff", which `c1a` satisfies — but the 5,093 B final record and the 1,264 B middle record are unindexed, so the index gives no pointer to the current C1 proof. `INDEX.md:5`'s "only `local-evidence.md` and `INDEX.md` committed" is stale |
| D5 | Informational | `codec_vectors.json`'s `metadata` records the **generation** host, not the checking host: `platform: macOS-27.2.1-arm64`, `python_version: 3.14.6`, `zlib_version: 1.2.12`, while `--check` runs on Debian 12 / Python 3.11.2 / zlib of this venv. That is by design — `c1a :41–43` says host-metadata fields are excluded from the stable comparison via `stable_document()` — but a reader comparing metadata to the run host will see a mismatch that is not drift |

None of the notes changes the fact set: both target files are byte-exact, `c1a` sits in both snapshot
trees with the same digest, `c1b` postdates the last capture by 59 s and is in neither tree nor
manifest, its snapshot and native blocks verify against live data, the goldens are internally
consistent, and `--check` still exits 0 with 21 output bytes on consecutive runs while leaving the
golden files untouched.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git hash-object`, `git diff`, `git log`, `git status`, `ls`, `grep`,
`awk`, `od`, `sed`, `file`, `readelf`, `nm`, `uname`, `.venv/bin/python --version`,
`.venv/bin/maturin --version`, `rustc --version`, `cargo --version`, `uv --version`, `python3`
(manifest and golden-JSON parsing, hash recomputation, byte arithmetic), two read-only re-runs of
`gen_parity_goldens.py --check` (`PYTHONDONTWRITEBYTECODE=1`, before/after `stat` comparison proving the
goldens are untouched) and one read-only run of `source-snapshot-final-s24/verify_snapshot.py`, whose
only output file was `/tmp/opencode/rr_snap.out` outside the repository. Caveats: (a) the worktree is
shared and volatile, so HEAD, status and any dirty count are point-in-time; (b) both records are
tracked and clean, so a later edit would appear in `git status`; (c) the historical dirty counts in
`c1a` (63/72) and its superseded predecessor are not re-verifiable from the repository.
