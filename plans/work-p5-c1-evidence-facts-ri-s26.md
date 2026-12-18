# P5 C1 — golden-vectors evidence facts, third dedicated pass (ri, s26)

**Task:** verify live that `phase5-results/c1-goldens-check.txt` is 3,003 B / 51 lines and
`phase5-results/c1-goldens-check-final-s24.txt` is 5,093 B / 80 lines; write
`plans/work-p5-c1-evidence-facts-ri-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark, and the recorded
`--check` command was **not** re-run.
**Capture:** 2026-12-18T03:53–03:56Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

**Citations.** `c1a :N` = `phase5-results/c1-goldens-check.txt` (51 lines);
`c1b :N` = `phase5-results/c1-goldens-check-final-s24.txt` (80 lines);
`c1c :N` = `phase5-results/c1-goldens-check-s24.txt` (22 lines, intermediate).

---

## 0. Verdict

**Both records are exactly as stated: 3,003 B / 51 lines and 5,093 B / 80 lines.**

| Property | `c1-goldens-check.txt` | `c1-goldens-check-final-s24.txt` |
|---|---|---|
| Bytes | **3,003** (`stat`, `wc -c`, `git cat-file -s`, both snapshot copies) | **5,093** (`stat`, `wc -c`, `git cat-file -s`) |
| Lines | **51** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) | **80** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` | `2232c07a9d5e5b89cf4febc1d2c3a9183175b038` |
| Tracked / dirty | yes / no | yes / no |
| Committed | `dfdef82` 2026-12-17 08:28:07Z | same commit |
| mtime (UTC) | 2026-12-17 03:27:59 | 2026-12-17 07:52:11 |
| Snapshots | **both** (`source-snapshot-s24` and `…-final-s24`), 3,003 B, same digest | **neither** (written 59 s after the 07:51:12Z capture) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 `c1a` = 3,003 B | **VERIFIED** | `stat -c %s`, `wc -c`, `git cat-file -s` and both snapshot copies all return 3,003 |
| K2 `c1a` = 51 lines | **VERIFIED** | `wc -l` 51, `awk END{NR}` 51, `grep -c ""` 51; LF-terminated |
| K3 `c1a` identity: sha `68f5344e…`, blob `4dea9ae1…`, tracked-clean, `dfdef82`, mtime 03:27:59Z | **VERIFIED** | Digest, blob and commit resolve live; porcelain empty; the mtime is 12 s after the recorded run end (03:23:59Z) |
| K4 `c1b` = 5,093 B | **VERIFIED** | `stat -c %s`, `wc -c`, `git cat-file -s` all agree |
| K5 `c1b` = 80 lines | **VERIFIED** | `wc -l` 80, `awk END{NR}` 80, `grep -c ""` 80; LF-terminated |
| K6 `c1b` identity: sha `0b8f76d4…`, blob `2232c07a…`, tracked-clean, `dfdef82`, mtime 07:52:11Z | **VERIFIED** | All resolve live; porcelain empty |
| K7 `c1b` in no snapshot; `c1a` in both | **VERIFIED** | `ls …/tree/phase5-results/ \| grep ^c1-` → 1 entry (`c1-goldens-check.txt`) in the s24 tree, 2 (`c1-goldens-check.txt`, `c1-goldens-check-s24.txt`) in the final tree; the final-freeze record is in neither, as its 07:52:11 mtime predicts |
| K8 The command is criterion 1's proof command (`c1a :31`; `c1b :51–52,:56`) | **VERIFIED** | `plans/phase5-exit-criteria.md:5` requires `python memdio-rs/tests/gen_parity_goldens.py --check` to exit 0. `c1a` runs `uv run python memdio-rs/tests/gen_parity_goldens.py --check`; `c1b` runs `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` twice — same script, same flag, only the interpreter launcher differs |
| K9 `--check OK: no drift` is the script's own success line (`c1a :37`; `c1b :63,:74`) | **VERIFIED** | `memdio-rs/tests/gen_parity_goldens.py:613` prints exactly that string; the drift path (`:605–610`) prints `DRIFT: …` + `--check FAILED: regenerate …` on stderr and `check()` returns non-zero, so the recorded string cannot come from a failing run. The `--check` flag is parsed at `:618` |
| K10 `output_bytes=21` (`c1b :78–79`) | **VERIFIED** | `--check OK: no drift` is 20 bytes; plus the recorded LF the output block is 21 bytes |
| K11 Exit codes and verdicts (`c1a :33` `Exit code : 0 → PASS`; `c1b :61,:72` `exit code: 0`, `:80` `C1-VERDICT=PASS`) | **VERIFIED as recorded** | Transcripts only (not re-run); they agree with the script's success path and with `c1b`'s two-run design |
| K12 `c1a` header: host OS, UTC window 03:23:47Z–03:23:59Z, HEAD `64fae9b`, Python 3.11.2, uv 0.13.5 (`c1a :4–7,:27–28`) | **VERIFIED** | Live host/os and `Linux 7.0.0-38-generic` match; `.venv/bin/python --version` → 3.11.2; `uv --version` → 0.13.5; `64fae9b` is the snapshot base commit |
| K13 `c1b` snapshot block: id `p5-final-s24-20261217T075112Z-faa149c6`, manifest `b3944c7e…`, identity `faa149c6…`, `1542 (527 tracked, 1014 untracked, 1 native .so)`, `total_bytes=30602759`, PASS (`c1b :8–14`) | **VERIFIED** | `sha256sum manifest.json` → `b3944c7e…dc435808`; `contents.entry_count=1542`, `tracked_count=527`, `untracked_count=1014`, `venv_binary_count=1`, `total_bytes=30602759`; `snapshot_id` and `identity_digest` agree |
| K14 Native build provenance: `.so` sha `d70bd1e9…`, `size: 9188200`, `mtime_utc: 2026-12-17T07:47:33Z` (`c1b :16–19`) | **VERIFIED** | Live `.so` at the recorded path is 9,188,200 B with sha256 `d70bd1e9…bfd6a5` and mtime 2026-12-17 07:47:33Z |
| K15 Eight `build_inputs_sha256` entries (`c1b :33–41`) | **VERIFIED** | All eight recomputed: **8/8 identical** |
| K16 Versions block: Python 3.11.2, rustc/cargo 1.85.0, maturin 1.16.0, pytest 9.2.0 (`c1b :42–49`) | **VERIFIED with nuance (D1)** | `maturin 1.16.0`, `pytest 9.2.0`, Python 3.11.2 as recorded; `rustc`/`cargo` report **1.85.0 only inside `memdio-rs/`**, where the toolchain file overrides the default |
| K17 The golden set named in `c1a :40–45` is exactly what `--check` reads, and it is unchanged | **VERIFIED** | The script's three constants are `VECTORS_JSON` (`:72`), `SIGNALS_BIN` (`:73`), `GOLDENS_RS` (`:74`) — the same three files listed. All exist (2,272,381 B / 829,440 B / 324,897 B), are tracked and clean, mtime 2026-12-16 12:49, i.e. older than both captures, so no drift can have appeared between capture and now |
| K18 HEAD `64fae9b` is the capture baseline (`c1a :7`; `c1b :4`) | **VERIFIED as baseline** | `64fae9b` is the manifest base commit; current HEAD `e1b9066` is post-capture drift |

**Count:** 18 of 18 claims verified (K11 as recorded transcript, K16 with a documented nuance), 0
partial, 0 wrong. Three notes (D1–D3).

## 1. Shape of the two records

| Record | Structure |
|---|---|
| `c1a` (51 lines) | Banner (1) · title (2) · evidence path, host OS, UTC start–end, repo/branch/HEAD, dirty-state paragraph with 13 modified tracked files (3–26) · interpreter and tool versions (27–30) · exact command, working dir, exit code (31–33) · command output `--check OK: no drift` / `EXIT=0` (35–38) · the three compared golden files (40–45) · notes (47–51) |
| `c1b` (80 lines) | Title/repo/branch/HEAD/host/OS/UTC (1–7) · frozen-snapshot identity (8–14) · native build provenance + 8 input hashes (15–41) · versions (42–49) · commands to run (50–53) · `RUN 1` and `RUN 2` with command, cwd, env, UTC window, exit code, verbatim output (54–75) · `VERIFY SUMMARY` with `output_bytes=21` twice and `C1-VERDICT=PASS` (76–80) |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | Toolchain wording. `c1a :29–30` says "the crate side of the repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml", which is true of commit `64fae9b` (`git show 64fae9b:memdio-rs/rust-toolchain.toml` → `channel = "1.79.0"`), while `c1b :30–31` records `pin=1.85.0` / `rustup_active_toolchain: 1.85.0…`. The pin therefore changed **between the two captures** (03:27Z vs 07:52Z) and entered Git only in `dfdef82` (live file still `channel = "1.85.0"`, blob identical to HEAD). Neither record says the 1.85.0 pin was uncommitted at its own HEAD. Related: from the repo root `rustc --version` now reports the default `stable` 1.100.1; the recorded 1.85.0 is the `memdio-rs/` override, which is the correct toolchain for the build but is not the repo-root default |
| D2 | Minor | Three C1 records coexist and `phase5-results/INDEX.md:11` names only `c1-goldens-check.txt`. The final-freeze two-run record checked here (`c1b`) and the intermediate `c1c` (`1,264 B / 22 L`, sha `17d6f824…`, two-run format, also PASS) are unindexed, so the index cannot tell a reader which record is current |
| D3 | Minor | `c1a`'s "Dirty state" paragraph is a capture-time statement: it counted 13 modified tracked files and 63–72 porcelain entries at 03:27Z. Today `git status --short` shows 2 modified tracked files (`status.md`, `memdio-issues.md`), so the paragraph describes the tree it measured, not the tree as it stands; the record itself flags this ("it is not a clean-HEAD claim") |

Neither the identity set nor the criterion depends on a snapshot copy or the index: both files are
tracked and clean, the digests and blobs resolve live, and the recorded output string is the script's
success branch, byte-length-consistent with `output_bytes=21`.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and `gen_parity_goldens.py --check` was **not** re-executed. Facts came from `stat`, `wc`,
`sha256sum`, `git cat-file -s`, `git ls-files -s`, `git rev-parse`, `git show`, `git log`,
`git status`, `ls`, `grep`, `awk`, `od`, `python3` (manifest parsing and byte counting only),
`.venv/bin/python --version`, `uv --version`, `rustc --version`, `cargo --version`,
`.venv/bin/maturin --version` and a read-only `import pytest` version print. Caveats: (a) the worktree
is shared and volatile, so HEAD, status and snapshot facts are point-in-time; (b) both records are
tracked and clean, so any later edit would appear in `git status`; (c) the pass is established from the
recorded transcript plus the script's control flow (`check()` at `:578`, success print at `:613`,
`--check` parse at `:618`) and from the golden files being older than both captures — not by executing
the command.
