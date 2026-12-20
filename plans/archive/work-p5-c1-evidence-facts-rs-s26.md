# P5 C1 — golden-vector evidence facts, fourth dedicated pass (rs, s26)

**Task:** verify live that `phase5-results/c1-goldens-check.txt` is 3,003 B / 51 lines and
`phase5-results/c1-goldens-check-final-s24.txt` is 5,093 B / 80 lines; write
`plans/work-p5-c1-evidence-facts-rs-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded
`--check` command (in-memory comparison) and the snapshot verifier (read-only) were re-executed to test
their claims; both write nothing into the repository.
**Capture:** 2026-12-18T04:27–04:35Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched. Untracked count
4,212 at first read of this pass (shared, volatile worktree).

**Citations.** `c1a :N` = `phase5-results/c1-goldens-check.txt`;
`c1b :N` = `phase5-results/c1-goldens-check-final-s24.txt`;
`c1m :N` = `phase5-results/c1-goldens-check-s24.txt` (middle generation);
`gen` = `memdio-rs/tests/gen_parity_goldens.py`.

---

## 0. Verdict

**Both records are exactly as stated — 3,003 B / 51 lines and 5,093 B / 80 lines — and the `--check`
result they report reproduces today: exit 0, `--check OK: no drift`, exactly 21 output bytes, twice in
a row, with the three golden files unchanged before and after.**

| Property | `c1a` = `c1-goldens-check.txt` | `c1b` = `c1-goldens-check-final-s24.txt` |
|---|---|---|
| Bytes | **3,003** | **5,093** |
| Lines | **51** | **80** |
| SHA-256 | **`68f5344e85b7…26c5b739`** (prefix `68f5344e`) | **`0b8f76d477c1…ee0a6aea`** (prefix `0b8f76d4`) |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` | `2232c07a9d5e5b89cf4febc1d2c3a9183175b038` |
| Tracked / clean | tracked, `git status --porcelain` empty | tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 03:27:59 | 2026-12-17 07:52:11 |
| Snapshot copies | **both** trees, 3,003 B each, same digest | **neither** tree, 0 manifest entries |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 `c1a` is 3,003 B | **VERIFIED** | `stat -c %s`, `wc -c` and `git cat-file -s HEAD:c1a` all read 3,003; both snapshot copies read 3,003 |
| K2 `c1a` is 51 lines | **VERIFIED** | `wc -l` 51, `awk END{NR}` 51, `grep -c ""` 51; last byte `\n` |
| K3 `c1a` SHA-256 starts `68f5344e` | **VERIFIED** | Full digest `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| K4 `c1a` is tracked, committed, clean | **VERIFIED** | `git ls-files -s` → mode 100644, blob `4dea9ae1…`; `git hash-object` reproduces that blob; porcelain empty; `git log -1` → `dfdef82` 2026-12-17 08:28:07Z |
| K5 `c1a` sits in **both** snapshot trees | **VERIFIED** | `source-snapshot-s24/tree/…` and `source-snapshot-final-s24/tree/…` both present with sha `68f5344e…`; the final manifest carries a 3,003-byte entry for it |
| K6 `c1a`'s command/exit block reproduces (`c1a :31,:35–39`) | **VERIFIED (re-execution)** | Recorded `uv run python memdio-rs/tests/gen_parity_goldens.py --check` / `--check OK: no drift` / `EXIT=0`. Two read-only re-runs today: exit 0 each, stdout exactly `--check OK: no drift\n` (21 bytes), no stderr |
| K7 `c1a`'s 13-file dirty list is corroborated (`c1a :8–26`) | **VERIFIED** | All 13 named paths appear in `git diff --name-only 64fae9b dfdef82` (checked one by one: `parity.yml`, `dsp.rs`, `lib.rs`, `byte_parity.rs`, `gen_parity_goldens.py`, `phase5-test-mapping.md`, `phase5_verify.sh`, `status.md`, `_parity_native.py`, `test_codec_determinism.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py`) |
| K8 The three golden files named at `c1a :40–45` are unchanged | **VERIFIED (new blob check)** | `tests/parity_vectors/codec_vectors.json` 2,272,381 B blob `592649b5f1`; `tests/parity_vectors/signals.bin` 829,440 B blob `9bdc2c2e71`; `memdio-rs/tests/parity_goldens.rs` 324,897 B blob `f7f48cbd2d` — **identical at `64fae9b`, HEAD and in the worktree (3/3)** |
| K9 `c1a`'s `stable_document()` citation (`c1a :41–43`) matches the code that ran | **VERIFIED, with D1** | `stable_document` exists at `dfdef82`/HEAD/worktree (`gen:457`) but **not** at `64fae9b` (blob there is 19,658 B / sha `4bc877db`, vs 24,047 B / `7234676b` now: `dfdef82` added 128 lines, `stable_document` and `rust_tokens` among them). So the citation describes the uncommitted generator — which `c1a` itself lists as dirty (`:16`) |
| K10 `c1b` is 5,093 B | **VERIFIED** | `stat`, `wc -c`, `git cat-file -s HEAD:c1b` all read 5,093 |
| K11 `c1b` is 80 lines | **VERIFIED** | `wc -l` 80, `awk END{NR}` 80, `b.count(b"\n")` 80; last byte `\n` |
| K12 `c1b` SHA-256 starts `0b8f76d4` | **VERIFIED** | Full digest `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` |
| K13 `c1b` is tracked, committed, clean | **VERIFIED** | Blob `2232c07a…` from `dfdef82`; `git hash-object` reproduces it; porcelain empty; mtime 2026-12-17 07:52:11.609Z |
| K14 `c1b` is in **no** snapshot | **VERIFIED** | Absent from both `tree/` directories, and the final manifest has **0** entries whose path ends `c1-goldens-check-final-s24.txt`; it was written **59 s** after the 07:51:12Z capture |
| K15 Snapshot identity block (`c1b :8–14`) | **VERIFIED, verifier included** | Manifest sha `b3944c7e104e…dc435808`, `manifest.sha256` agrees; `snapshot_id p5-final-s24-20261217T075112Z-faa149c6`; `identity_digest faa149c6a9bf…`; base `64fae9b`, captured 07:51:12Z; **1542** entries (**527** tracked, **1014** untracked, **1** venv binary), `30,602,759` B. Read-only `verify_snapshot.py` → `RESULT: PASS`, `1542/1542 files` — exactly the claim at `c1b :14` |
| K16 Native build provenance (`c1b :15–32`) | **VERIFIED** | `.so` **9,188,200 B**, sha256 **`d70bd1e9227e1c05…8bfd6a5`**, mtime **07:47:33Z**, ELF 64-bit LSB shared object x86-64, Build ID **`142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`**, **81** undefined CPython symbols, NEEDED = `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`; the 5 NEEDED libs and the ELF/Build-ID strings at `c1b :21–23` match `readelf`/`file` verbatim |
| K17 Eight `build_inputs_sha256` (`c1b :33–41`) | **VERIFIED** | Recomputed all eight: **8/8 identical**, including `memdio-rs/rust-toolchain.toml: c5d4a3a3…` and `deny.toml: 65fe7562…` |
| K18 Versions block (`c1b :42–49`) | **VERIFIED** | `.venv/bin/python -VV` → `Python 3.11.2 (main, Oct  7 2026, 12:35:07) [GCC 12.2.0]` (the `c1b :43` string); `rustc 1.85.0 (4d91de4e4 2025-02-17)`; `cargo 1.85.0 (d73d2caf9 2024-12-31)`; `maturin 1.16.0`; `pytest 9.2.0` |
| K19 Both runs reproduce, with the recorded byte count (`c1b :55–79`) | **VERIFIED** | Two read-only re-runs: exit 0 each, **21 bytes** of stdout each, 0 stderr bytes — matching `output_bytes=21` at `c1b :78–79`; `len(b"--check OK: no drift\n") == 21` confirms the arithmetic (20 visible chars + LF) |
| K20 `C1-VERDICT=PASS` follows (`c1b :77–80`) | **VERIFIED** | Criterion 1 (`plans/phase5-exit-criteria.md:5`) requires `python memdio-rs/tests/gen_parity_goldens.py --check` to exit 0; both recorded runs exit 0 with the no-drift line |
| K21 `HEAD 64fae9b` is structurally pinned, twice over (new check) | **VERIFIED** | `git rev-parse dfdef82^1` → `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (the commit that contains both records has exactly this parent), **and** the cited snapshot manifest's `repo.base_commit_HEAD` is the same SHA. Current HEAD `e1b9066` is post-capture drift |
| K22 `--check` leaves the goldens untouched (new check) | **VERIFIED** | `stat -c '%n %s %Y'` of the three golden files captured before and after the two re-runs is byte-identical (`diff` empty). Source agrees: `check()` (`gen:578–616`) only reads, `generate()` (`gen:570`) is reachable only when `--check` is absent (`gen:618`) |

**Count:** 22 of 22 claims verified (K6/K15/K19/K22 by read-only re-execution, K7/K8/K17 by diff and
hash), 0 partial, 0 wrong. Five notes (D1–D5).

## 1. Three generations of C1 evidence coexist

| Record | Size / lines | sha prefix | mtime (UTC) | Snapshot | Shape |
|---|---|---|---|---|---|
| `c1-goldens-check.txt` (`c1a`) | 3,003 B / 51 | `68f5344e` | 2026-12-17 03:27:59 | s24 tree + final tree | prose block: header, self-disclosed dirty state (13 tracked files), `uv run python` command, `--check OK: no drift` / `EXIT=0`, golden list, notes |
| `c1-goldens-check-s24.txt` (`c1m`) | 1,264 B / 22 | `17d6f824` | 2026-12-17 07:45 | final tree only | header + two verbatim `--check OK: no drift` lines + `Result: PASS (both checks exit 0)`, citing manifest `dbaf5a1d…` |
| `c1-goldens-check-final-s24.txt` (`c1b`) | 5,093 B / 80 | `0b8f76d4` | 2026-12-17 07:52:11 | none (post-capture) | final-freeze template: snapshot identity, native provenance + 8 input hashes, versions, `RUN 1`/`RUN 2`, `output_bytes=21` twice, `C1-VERDICT=PASS` |

`c1m :10`'s manifest SHA is also verified: `dbaf5a1d4f64…5cd91` is the **s24** snapshot manifest
(`snapshot_id p5-stable-s24-20261217T043400Z-07a76158`, base `64fae9b`, captured 04:34:00Z, 691
entries, 18,850,739 B) — so the middle record points at the earlier tree, consistent with its 07:45
timestamp and with `c1a` being the only record present in both trees.

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor (citation vs cited revision)** | `c1a :41–43` tells the reader that host-metadata fields "are excluded from the stable comparison, see `stable_document()`". That function does **not** exist at the HEAD `c1a` names: `64fae9b:memdio-rs/tests/gen_parity_goldens.py` is 19,658 B / sha `4bc877db` and its `check()` compares raw JSON text and raw Rust text; `stable_document()` and `rust_tokens()` were added in `dfdef82` (128 insertions, 5 deletions). The citation is correct for the generator that actually ran — the worktree file, which `c1a :16` itself lists as one of the 13 dirty files — but a reader at `64fae9b` will not find the symbol |
| D2 | **Minor (imprecise "Rust not used")** | `c1a :29–30` says "Rust toolchain not used by this command". In fact `check()` calls `rustfmt_text()` (`gen:352–372`), which shells out to `rustfmt` via `subprocess.run` whenever the binary is on PATH, with a deterministic in-process fallback otherwise; `rustfmt 1.11.0-stable (20ddd01716)` (from the 1.100.1 toolchain) is on PATH today. The verdict is insensitive to formatting because `rust_tokens()` strips comments and whitespace, but the statement is not literally true and a broken `rustfmt` would surface as an exception rather than a drift message |
| D3 | **Minor (reproducibility)** | `c1b` pairs `HEAD: 64fae9be…` (`:4`) with `pin=1.85.0`, `rustc 1.85.0`, `rustup_active_toolchain: 1.85.0…` (`:30–31,:45–47`), but at `64fae9b` the committed `memdio-rs/rust-toolchain.toml` still pinned **1.79.0**; the 1.85.0 file (sha `c5d4a3a3…`, mtime 07:15:06Z) was an uncommitted worktree edit that entered Git only in `dfdef82`. `c1b` has no dirty-state paragraph, unlike `c1a`. Mitigation: its own `build_inputs_sha256` pins the file actually used, and repo-root `rustc` now reports the default `stable` 1.100.1 while 1.85.0 is the `memdio-rs/` override |
| D4 | Minor (template boilerplate) | `c1b :58` and `:69` state `env_extra: <none> (MEMDIO_PARITY_REQUIRE removed unless set here)`, but the string `MEMDIO_PARITY_REQUIRE` occurs **0** times in the generator at `64fae9b`, `dfdef82` or HEAD — the line is runner-template text shared verbatim with `c2-byte-parity-final-s24.txt` and `c3-native-python-byte-parity-final-s24.txt` (3 files). Harmless, but it advertises an environment dependency that does not exist for criterion 1 |
| D5 | Informational (timing) | `c1b` records RUN 1 at 07:52:10→07:52:11 and RUN 2 at 07:52:11→07:52:11, with the file's mtime 07:52:11.609Z, i.e. both runs inside ~1.6 s and the second inside a single wall-clock second. Today's two re-runs took **1.03 s** and **0.84 s** (subprocess, including interpreter startup), so the recorded windows are plausible only as truncated-to-second values of short runs; they are not independently reproducible timing evidence. Related: the header says "captured 07:52:11Z", later than RUN 1's 07:52:10 start, so the header must have been filled in after the runs |

None of the notes changes the fact set: both files are byte-exact against the stated sizes, line counts
and hashes; `c1a` sits in both snapshot trees with the same digest and the final manifest carries its
3,003-byte entry; `c1b` postdates the last capture by 59 s and is in neither tree nor manifest; its
snapshot block verifies by running the verifier; the native block, the versions and all eight build
inputs match live data; the three golden blobs are identical at `64fae9b`, HEAD and worktree; and
`--check` still exits 0 with exactly 21 output bytes on consecutive runs while leaving the goldens
untouched.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git hash-object`, `git diff`, `git log`, `git status`, `ls`, `grep`,
`awk`, `od`, `sed`, `file`, `readelf`, `nm`, `uname`, `.venv/bin/python -VV`,
`.venv/bin/maturin --version`, `rustc --version`, `cargo --version`, `rustfmt --version`, `python3`
(manifest parsing, hash recomputation, byte and timing arithmetic), two read-only re-runs of
`gen_parity_goldens.py --check` (`PYTHONDONTWRITEBYTECODE=1`; golden `stat` before/after identical) and
one read-only run of `source-snapshot-final-s24/verify_snapshot.py`, whose only output file was
`/tmp/opencode/rs_snap.out` outside the repository. Caveats: (a) the worktree is shared and volatile,
so HEAD, status and untracked counts are point-in-time; (b) both records are tracked and clean, so any
later edit would appear in `git status`; (c) the historical count pair in `c1a` (63/72) and its
superseded 2026-12-16T18:47Z predecessor remain unverifiable from the repository.
