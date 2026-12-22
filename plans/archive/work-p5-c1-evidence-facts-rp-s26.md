# P5 C1 — golden-vector evidence facts, two records (rp, s26)

**Task:** verify live that `phase5-results/c1-goldens-check.txt` is 3,003 B / 51 lines and
`phase5-results/c1-goldens-check-final-s24.txt` is 5,093 B / 80 lines; write
`plans/work-p5-c1-evidence-facts-rp-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build and no benchmark. The recorded
`--check` command (a pure in-memory comparison) and the snapshot verifier (read-only) were re-executed
to confirm exit semantics; both write nothing.
**Capture:** 2026-12-18T04:20–04:30Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citations.** `c1a :N` = `phase5-results/c1-goldens-check.txt`;
`c1b :N` = `phase5-results/c1-goldens-check-final-s24.txt`;
`chk` = `memdio-rs/tests/gen_parity_goldens.py --check`.

---

## 0. Verdict

**Both records are exactly as stated (3,003 B / 51 lines and 5,093 B / 80 lines), and the `--check`
result they report reproduces today: exit 0 with `--check OK: no drift`, 21 output bytes.**

| Property | `c1-goldens-check.txt` | `c1-goldens-check-final-s24.txt` |
|---|---|---|
| Bytes | **3,003** | **5,093** |
| Lines | **51** | **80** |
| SHA-256 | **`68f5344e85b7…26c5b739`** (prefix `68f5344e`) | **`0b8f76d477c1…ee0a6aea`** (prefix `0b8f76d4`) |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` | `2232c07a9d5e5b89cf4febc1d2c3a9183175b038` |
| Tracked / clean | tracked, porcelain empty | tracked, porcelain empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-17 03:27:59 | 2026-12-17 07:52:11 |
| Snapshot copies | **both** trees, same digest | **neither** — written 59 s after the 07:51:12Z capture |

A third, middle record also exists — `phase5-results/c1-goldens-check-s24.txt` (1,264 B / 22 lines,
sha `17d6f824…`, final tree only, mtime 07:45) — so C1 has three generations of evidence file.

| Claim | Verdict | Live fact |
|---|---|---|
| K1 `c1a` is 3,003 B | **VERIFIED** | `stat`, `wc -c`, `git cat-file -s` and both snapshot copies all read 3,003 |
| K2 `c1a` is 51 lines | **VERIFIED** | `wc -l` 51, `awk END{NR}` 51, `grep -c ""` 51; LF-terminated |
| K3 `c1a` SHA-256 starts `68f5344e` | **VERIFIED** | Full digest `68f5344e85b7…26c5b739`; both snapshot copies carry it |
| K4 `c1a` tracked, committed, clean, mtime, snapshot presence | **VERIFIED** | Blob `4dea9ae1…` from `dfdef82`; porcelain empty; mtime 03:27:59Z; present in `source-snapshot-s24/tree` **and** `source-snapshot-final-s24/tree` at 3,003 B each |
| K5 `c1a` header is complete (`c1a :1–34`) | **VERIFIED** | Title + criterion name, its own evidence path, host OS, UTC window 03:23:47Z–03:23:59Z (**12 s**), repo/branch/HEAD `64fae9b`, interpreter path, `uv 0.13.5` + Python 3.11.2, exact command, cwd, `Exit code: 0 → PASS`. The file's mtime is **4 min 0 s** after the recorded window ends, which matches its own "72 entries while composing this file" note |
| K6 `c1a`'s dirty-state paragraph is corroborated | **VERIFIED (new check)** | It lists 13 modified tracked files and all 13 appear in `git diff --name-only 64fae9b dfdef82`: `parity.yml`, `dsp.rs`, `lib.rs`, `byte_parity.rs`, `gen_parity_goldens.py`, `phase5-test-mapping.md`, `phase5_verify.sh`, `status.md`, `_parity_native.py`, `test_codec_determinism.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` |
| K7 `c1a`'s output block (`c1a :35–39`) reproduces | **VERIFIED** | Re-ran `chk` read-only: stdout `--check OK: no drift`, exit 0 — exactly the two lines recorded (`--check OK: no drift`, `EXIT=0`) |
| K8 The three golden paths `c1a` names exist and are unchanged (`c1a :40–45`) | **VERIFIED** | `tests/parity_vectors/codec_vectors.json` (2,272,381 B), `tests/parity_vectors/signals.bin` (829,440 B), `memdio-rs/tests/parity_goldens.rs` (324,897 B) — blob-identical at `64fae9b`, HEAD and in the clean worktree |
| K9 `c1a`'s toolchain note ("pinned to 1.79.0") is right for the run | **VERIFIED** | `64fae9b:memdio-rs/rust-toolchain.toml` is sha `ef01535a…` with `channel = "1.79.0"`, and the live file's mtime is 07:15:06Z — **after** the 03:23Z run — so the worktree still held 1.79.0 when `c1a` was written |
| K10 `c1b` is 5,093 B | **VERIFIED** | `stat`, `wc -c`, `git cat-file -s` all read 5,093 |
| K11 `c1b` is 80 lines | **VERIFIED** | `wc -l` 80, `awk END{NR}` 80, `grep -c ""` 80; LF-terminated |
| K12 `c1b` SHA-256 starts `0b8f76d4` | **VERIFIED** | Full digest `0b8f76d477c1…ee0a6aea` |
| K13 `c1b` tracked/clean, and absent from both snapshot trees | **VERIFIED** | Blob `2232c07a…` from `dfdef82`; porcelain empty; mtime 07:52:11Z, i.e. **59 s** after the final capture at 07:51:12Z, so neither tree holds it |
| K14 `c1b`'s snapshot identity block (`c1b :8–14`) | **VERIFIED, including the verifier itself** | Live manifest: sha `b3944c7e104e…dc435808`, `manifest.sha256` file matches, `snapshot_id p5-final-s24-20261217T075112Z-faa149c6`, `identity_digest faa149c6…`, `1542` entries (`527` tracked, `1014` untracked, `1` venv binary), `30,602,759` B. Running `verify_snapshot.py` read-only prints `OK snapshot p5-final-s24-…: 1542/1542 files, 30602759 bytes` / `RESULT: PASS`, exactly the claim at `c1b :14` |
| K15 Native build provenance (`c1b :15–32`) | **VERIFIED** | `.so` size **9,188,200**, sha256 **`d70bd1e9…bfd6a5`**, mtime **07:47:33Z**; `file` → ELF 64-bit LSB shared object, x86-64; Build ID **`142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`**; `nm -D -u \| grep -c Py` → **81** undefined CPython symbols; `readelf -d` NEEDED = `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`, `libc.so.6`, `ld-linux-x86-64.so.2`; maturin 1.16.0, rustc/cargo 1.85.0, pyo3 **0.29.3** from `Cargo.lock`, pin 1.85.0 |
| K16 `c1b`'s eight `build_inputs_sha256` entries (`c1b :33–41`) | **VERIFIED** | Recomputed all eight: **8/8 identical**, including `memdio-rs/rust-toolchain.toml: c5d4a3a3…` (the 1.85.0 file) |
| K17 Both runs reproduce, with the recorded byte count (`c1b :55–79`) | **VERIFIED** | Re-ran `chk` twice read-only: run 1 exit 0, run 2 exit 0, **21 bytes** of output each (`--check OK: no drift\n` = 20 + LF) — the record's `output_bytes=21` twice. Recorded windows 07:52:10–11 and 07:52:11–11 are consistent with a sub-second check and with the file's 07:52:11.609 mtime |
| K18 `C1-VERDICT=PASS` follows from the parts (`c1b :77–80`) | **VERIFIED** | Both runs exit 0 with the no-drift line; criterion 1 (`plans/phase5-exit-criteria.md:5`) requires exactly `python memdio-rs/tests/gen_parity_goldens.py --check` to exit 0, which it does |

**Count:** 18 of 18 claims verified (K7/K14/K17 by read-only re-execution, K6/K16 by diff and hash),
0 partial, 0 wrong. Four notes (D1–D4).

## 1. Shapes of the two records

| Lines | `c1a` (51) | `c1b` (80) |
|---|---|---|
| header | ruled title, evidence path, host OS, UTC window, repo/branch/HEAD, dirty-state paragraph with the 13 modified files, interpreter, `uv`/Python versions, exact command, cwd, exit code | 53 `#` lines: criterion/repo/branch/HEAD, host/uname, OS, snapshot identity block, native build provenance and 8 build-input hashes, versions, the two commands to run |
| body | `COMMAND OUTPUT` → `--check OK: no drift`, `EXIT=0`; the three golden files compared; notes (supersedes the 2026-12-16T18:47Z file, no source edited) | `RUN 1` and `RUN 2` blocks (command, cwd, `env_extra: <none>`, UTC windows, exit 0, verbatim output) and `VERIFY SUMMARY` with `output_bytes=21` twice and `C1-VERDICT=PASS` |
| style | prose evidence with an explicit dirty-state disclosure | final-freeze template with snapshot + native provenance |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor (unverifiable history)** | `c1a`'s two worktree counts ("63 entries just before the run and 72 while composing this file") cannot be re-measured: the worktree is shared and volatile, and the counts were never archived. Likewise its claim that a `2026-12-16T18:47Z` predecessor "is superseded" cannot be checked — that path has a single commit (`dfdef82`) and no earlier blob exists, so the superseded file is not recoverable from Git. The 13-file dirty list, by contrast, is corroborated (K6) |
| D2 | Informational | `c1a`'s exact command is `uv run python … --check` while criterion 1 names `python … --check`. Effectively the same invocation (uv resolves the venv interpreter; `uv 0.13.5` is installed and matches the recorded version), but a literal-minded checker comparing the criterion's command string will see a prefix difference, unlike the C9/C10/C11 records whose commands match character for character |
| D3 | **Minor (reproducibility)** | `c1b` pairs `HEAD: 64fae9be…` with a **1.85.0** toolchain (`pin=1.85.0`, `rustc 1.85.0`, `rustup_active_toolchain: 1.85.0…`), but at `64fae9b` the committed `memdio-rs/rust-toolchain.toml` still pinned **1.79.0** (sha `ef01535a…`). The 1.85.0 pin was an uncommitted worktree edit (mtime 07:15:06Z) that entered Git only in `dfdef82`. The record has no dirty-state paragraph, unlike `c1a`. Mitigation: its own `build_inputs_sha256` pins the actual file (`c5d4a3a3…`), which matches today's committed file, so the build is reproducible from the hashes even though the HEAD line alone is not sufficient |
| D4 | Minor | `phase5-results/INDEX.md` names only the oldest artefact: row 1 (`:11`) lists `c1-goldens-check.txt` and demands "Command echo + exit 0 + empty diff", which `c1a` satisfies — but the final 5,093 B record and the middle 1,264 B record are unindexed, so the index gives no pointer to the final C1 proof. `INDEX.md:5`'s "only `local-evidence.md` and `INDEX.md` committed" remains stale |

None of the notes changes the fact set: both files are byte-exact against the stated sizes, line counts
and hashes, the 3,003 B record sits in both snapshot trees, the 5,093 B record postdates the last
capture by 59 s, its snapshot and native blocks verify against live data, and `--check` still exits 0
with 21 output bytes on two consecutive runs.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git hash-object`, `git diff`, `git log`, `git status`, `ls`, `grep`,
`awk`, `od`, `sed`, `file`, `readelf`, `nm`, `uname`, `.venv/bin/python --version`,
`.venv/bin/maturin --version`, `rustc --version`, `cargo --version`, `uv --version`, `python3`
(manifest parsing, hash recomputation, byte arithmetic), two read-only re-runs of
`gen_parity_goldens.py --check` (in-memory comparison only; `PYTHONDONTWRITEBYTECODE=1` set so no
`__pycache__` is created inside the repo) and one read-only run of
`source-snapshot-final-s24/verify_snapshot.py`, whose only output file was
`/tmp/opencode/verifsnap.out` outside the repository. Caveats: (a) the worktree is shared and
volatile, so HEAD, status and dirty counts are point-in-time; (b) both records are tracked and clean,
so any later edit would appear in `git status`; (c) the historical dirty counts in `c1a` (63/72) and
its superseded predecessor are not re-verifiable from the repository.
