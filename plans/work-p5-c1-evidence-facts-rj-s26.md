# P5 C1 — golden-vectors evidence facts, fourth dedicated pass (rj, s26)

**Task:** verify live that `phase5-results/c1-goldens-check.txt` is 3,003 B / 51 lines and
`phase5-results/c1-goldens-check-final-s24.txt` is 5,093 B / 80 lines; write
`plans/work-p5-c1-evidence-facts-rj-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test, benchmark, and the recorded
`--check` command was **not** re-run.
**Capture:** 2026-12-18T03:58–04:01Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none of them mine, none touched.

**Citations.** `c1a :N` = `phase5-results/c1-goldens-check.txt` (51 lines);
`c1b :N` = `phase5-results/c1-goldens-check-final-s24.txt` (80 lines);
`c1c :N` = `phase5-results/c1-goldens-check-s24.txt` (22 lines, intermediate).

---

## 0. Verdict

**Both records are exactly as stated: 3,003 B / 51 lines and 5,093 B / 80 lines.**

| Property | `c1a` — `c1-goldens-check.txt` | `c1b` — `c1-goldens-check-final-s24.txt` |
|---|---|---|
| Bytes | **3,003** (`stat`, `wc -c`, `git cat-file -s`, two snapshot copies) | **5,093** (`stat`, `wc -c`, `git cat-file -s`) |
| Lines | **51** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) | **80** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` | `2232c07a9d5e5b89cf4febc1d2c3a9183175b038` |
| Tracked / dirty | yes / no | yes / no |
| Committed | `dfdef82` 2026-12-17 08:28:07Z | same commit |
| mtime (UTC) | 2026-12-17 03:27:59 | 2026-12-17 07:52:11 |
| Snapshot presence | **both** trees, 3,003 B, digest `68f5344e…` in each | **neither** tree (written 59 s after the 07:51:12Z capture) |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 `c1a` = 3,003 B | **VERIFIED** | Four independent readings (stat, wc -c, git cat-file -s, snapshot copies) return 3,003 |
| K2 `c1a` = 51 lines | **VERIFIED** | `wc -l` 51, `awk END{NR}` 51, `grep -c ""` 51; LF-terminated |
| K3 `c1a` identity: sha `68f5344e…`, blob `4dea9ae1…`, clean, `dfdef82`, mtime 03:27:59Z | **VERIFIED** | Digest, blob and commit resolve live; `git status --porcelain` empty; mtime is 12 s after the recorded run end (03:23:59Z) |
| K4 `c1a` snapshot copies are byte-identical to the worktree file | **VERIFIED** | Both `source-snapshot-s24/tree` and `source-snapshot-final-s24/tree` copies hash to `68f5344e…`, same 3,003 B |
| K5 `c1b` = 5,093 B | **VERIFIED** | stat, wc -c and git cat-file -s agree |
| K6 `c1b` = 80 lines | **VERIFIED** | `wc -l` 80, `awk END{NR}` 80, `grep -c ""` 80; LF-terminated |
| K7 `c1b` identity: sha `0b8f76d4…`, blob `2232c07a…`, clean, `dfdef82`, mtime 07:52:11Z | **VERIFIED** | All four resolve live; porcelain empty |
| K8 `c1b` is in no snapshot tree | **VERIFIED** | `ls …/tree/phase5-results/c1-goldens-check-final-s24.txt` → no such file in either tree; the final tree's c1 entries are `c1a` (3,003 B) and `c1c` (1,264 B) |
| K9 The command is criterion 1's proof command (`c1a :31`; `c1b :51–52,:56,:67`) | **VERIFIED** | `plans/phase5-exit-criteria.md:5` requires `python memdio-rs/tests/gen_parity_goldens.py --check` to exit 0. `c1a` runs it under `uv run python`; `c1b` runs it twice under `.venv/bin/python`. Same script, same flag, launcher only |
| K10 `--check OK: no drift` is the script's success branch, not a paraphrase | **VERIFIED** | `memdio-rs/tests/gen_parity_goldens.py:613` prints exactly that string; the failure path prints `DRIFT: …` and `--check FAILED: regenerate …` (`:605–610`) and returns non-zero; the flag is parsed at `:618`. Neither evidence file contains `DRIFT` or `FAILED` (grep count 0 in both) |
| K11 `output_bytes=21` in both runs (`c1b :78–79`) | **VERIFIED** | Lines 63 and 74 are each exactly `--check OK: no drift` (20 chars); with the terminating LF each output block is 21 bytes |
| K12 The two `c1b` runs are byte-identical, i.e. the twice-check claim holds | **VERIFIED** | Lines 63 and 74 compare equal (`len=20` each, same text), and both runs record `exit code: 0`; `c1b :80` records `C1-VERDICT=PASS` |
| K13 Exit-code lines (`c1a :33` `Exit code : 0 → PASS`, `:38` `EXIT=0`; `c1b :61,:72` `exit code: 0`) | **VERIFIED as recorded** | Transcript-only (not re-run); consistent with the success branch in K10 |
| K14 `c1b` snapshot block (`c1b :8–14`) | **VERIFIED** | `sha256sum manifest.json` → `b3944c7e…dc435808`; `contents.entry_count=1542`, `tracked_count=527`, `untracked_count=1014`, `venv_binary_count=1`, `total_bytes=30602759`; `snapshot_id=p5-final-s24-20261217T075112Z-faa149c6`, `identity_digest=faa149c6…` |
| K15 Native build provenance (`c1b :16–19`) | **VERIFIED** | `.so` sha256 `d70bd1e9…bfd6a5`, size 9,188,200 B, mtime 2026-12-17 07:47:33Z at the recorded path |
| K16 Eight `build_inputs_sha256` entries (`c1b :33–41`) | **VERIFIED** | Recomputed all eight: **8/8 identical** |
| K17 Versions block (`c1b :42–49`; `c1a :27–28`) | **VERIFIED with a wording nuance (D1)** | Python 3.11.2, uv 0.13.5, maturin 1.16.0, pytest 9.2.0 as recorded; rustc/cargo 1.85.0 as recorded **inside `memdio-rs/`**, where the toolchain file overrides the default |
| K18 The compared golden set matches the script and is unchanged (`c1a :40–45`) | **VERIFIED** | The script's constants are `VECTORS_JSON` (`:72`), `SIGNALS_BIN` (`:73`), `GOLDENS_RS` (`:74`) — the same three files listed. All exist (2,272,381 / 829,440 / 324,897 B), tracked, clean, mtime 2026-12-16 12:49, i.e. older than both captures, so no drift can have arisen since |
| K19 All three C1 records entered Git in one commit and no earlier C1 blob exists | **VERIFIED** | `git log --all -- phase5-results/c1-goldens-check*.txt` → only `dfdef82`; `git rev-list --all --objects \| grep c1-goldens` → three objects (`4dea9ae1`, `1d18d9db`, `2232c07a`). Consequently `c1a`'s "previous file (2026-12-16T18:47Z) is superseded" cannot be checked against any stored blob (D2) |
| K20 HEAD `64fae9b` is the capture baseline (`c1a :7`; `c1b :4`) | **VERIFIED as baseline** | `64fae9b` is the manifest base commit; current HEAD `e1b9066` is post-capture drift |

**Count:** 20 of 20 claims verified (K13 as recorded transcript, K17 with a documented nuance), 0
partial, 0 wrong. Three notes (D1–D3).

## 1. Shape of the two records

| Record | Structure |
|---|---|
| `c1a` (51 lines) | Banner · title · evidence path, host OS, UTC window, repo/branch/HEAD, dirty-state paragraph listing 13 modified tracked files (1–26) · interpreter and tool versions (27–30) · exact command, cwd, exit code (31–33) · `--check OK: no drift` / `EXIT=0` (35–38) · the three compared golden files (40–45) · notes (47–51) |
| `c1b` (80 lines) | Title/repo/branch/HEAD/host/OS/UTC (1–7) · frozen-snapshot identity (8–14) · native build provenance + 8 input hashes (15–41) · versions (42–49) · commands (50–53) · `RUN 1`/`RUN 2` with command, cwd, env, UTC window, exit code, verbatim output (54–75) · `VERIFY SUMMARY` with `output_bytes=21` twice and `C1-VERDICT=PASS` (76–80) |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | Toolchain wording across the pair. `c1a :29–30` says the crate side is "pinned to 1.79.0 by memdio-rs/rust-toolchain.toml" — true at `64fae9b` (`git show 64fae9b:memdio-rs/rust-toolchain.toml` → `channel = "1.79.0"`), whereas `c1b :30–31` records `pin=1.85.0` / `rustup_active_toolchain: 1.85.0…`. The pin changed between the two captures (03:27Z vs 07:52Z) and entered Git only in `dfdef82` (live file still `channel = "1.85.0"`, blob identical to HEAD). Neither record discloses that its pin was uncommitted at its own HEAD. Also: from the repo root `rustc --version` now reports the default `stable` 1.100.1; the recorded 1.85.0 is the `memdio-rs/` override, correct for the build but not the repo-root default |
| D2 | Minor | Redundancy without a pointer. Three C1 records coexist (`c1a` 3,003/51, `c1c` 1,264/22, `c1b` 5,093/80) and `phase5-results/INDEX.md:11` names only `c1a`. Additionally `c1a`'s claim that a 2026-12-16T18:47Z predecessor is "superseded" has no stored counterpart: no object from that date exists, so the claim is unverifiable from the repository |
| D3 | Minor | `c1a`'s "Dirty state" paragraph is capture-time only: 13 modified tracked files and 63–72 porcelain entries at 03:27Z. Today the tracked modifications are 3 (`decisions.md`, `memdio-issues.md`, `status.md`), so the paragraph describes the tree it measured; the record itself says it "is not a clean-HEAD claim" |

Neither the identity set nor the criterion depends on a snapshot copy or on the index: both files are
tracked and clean, the digests and blobs resolve live, the recorded output string is the script's
success branch, and both transcripts are 21-byte-consistent with `output_bytes=21`.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark, and `gen_parity_goldens.py --check` was **not** re-executed. Facts came from `stat`, `wc`,
`sha256sum`, `git cat-file -s`, `git ls-files -s`, `git rev-parse`, `git show`, `git log`,
`git rev-list`, `git status`, `ls`, `grep`, `awk`, `od`, `python3` (manifest parsing and byte counting
only), `.venv/bin/python --version`, `uv --version`, `rustc --version`, `cargo --version` (both from
`memdio-rs/`), `.venv/bin/maturin --version` and a read-only `import pytest` version print. Caveats:
(a) the worktree is shared and volatile — a third tracked modification (`decisions.md`) appeared
between passes, which is why every count here is labelled capture-time; (b) both records are tracked
and clean, so any later edit would appear in `git status`; (c) the pass is established from the
recorded transcript plus the script's control flow (`check()` at `:578`, success print at `:613`,
flag parse at `:618`) and from the goldens predating both captures — not by executing the command.
