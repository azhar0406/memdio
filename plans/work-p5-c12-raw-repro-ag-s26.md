# P5-C12-RAW-REPRO-AG-S26 — raw file counts for `c12-raw-final-s24-fix2`, re-measured

**Capture cutoff: 2026-12-17 17:05:42Z–17:06:43Z.** Read-only: only this file written. No source edits, no git
mutations, no benchmarks. Repo `phase5-parity` @ `e1b90664…`.

## 1. The two numbers (the deliverable)

Target: `phase5-results/c12-raw-final-s24-fix2/` — the raw-log directory of the canonical C12 verification loop
(cited at `phase5-results/c12-rust-verification-loop.txt:99–100`).

| Measurement | Command | Result |
|---|---|---|
| Files on disk | `find phase5-results/c12-raw-final-s24-fix2 -type f \| wc -l` | **13** |
| Tracked files | `git ls-files phase5-results/c12-raw-final-s24-fix2 \| wc -l` | **6** |
| Difference | — | **7** (all seven `*.log`) |

Supporting measurements, same instant: `find … ! -type d` = 13, `find … -type l` = 0 (no symlinks),
`find … -maxdepth 1 -type f` = 13 and `find … -type d` = 1 → a **flat directory, no subdirectories**; bare
`find` = 14 (13 files + the directory itself). Total bytes of the 13 files = **10,771 B**. Directory mtime
2026-12-17 07:46:11.8Z, which equals its own `end_utc.txt` (see §4).

## 2. Per-file listing, with tracked state

| File | Bytes | mtime (Z) | git |
|---|---|---|---|
| `start_utc.txt` | 21 | 07:45:57 | tracked |
| `input-hashes.txt` | 1,090 | 07:45:59 | tracked |
| `versions.txt` | 195 | 07:45:59 | tracked |
| `fmt.log` | **0** | 07:46:04 | **ignored** |
| `clippy.log` | 137 | 07:46:07 | **ignored** |
| `test.log` | 6,549 | 07:46:08 | **ignored** |
| `machete.log` | 139 | 07:46:08 | **ignored** |
| `deny.log` | 638 | 07:46:09 | **ignored** |
| `maturin-develop.log` | 459 | 07:46:10 | **ignored** |
| `native-provenance.txt` | 377 | 07:46:10 | tracked |
| `pytest-native-parity.log` | 793 | 07:46:11 | **ignored** |
| `results.tsv` | 352 | 07:46:11 | tracked |
| `end_utc.txt` | 21 | 07:46:11 | tracked |

## 3. Why the two numbers differ — and why `git status` shows nothing

The 7-file gap is **not** untracked-and-visible work: `git status --porcelain` on the directory returns **0 lines**.
Each `.log` is matched by an ignore rule, verified per file with `git check-ignore -v`, all resolving to the same rule
`.gitignore:66` → `*.log`. So `git ls-files` = 6 is the *whole* git-visible footprint of the canonical C12 run, while
`find` = 13 is the true artifact count. Consequence for auditors: a `git status`- or `git ls-files`-based check of this
directory looks completely clean and reports only 6 of the 13 evidence files; the seven tool outputs (`fmt.log`
0 B, `clippy.log`, `test.log`, `machete.log`, `deny.log`, `maturin-develop.log`, `pytest-native-parity.log`) exist only
on this worktree and would be lost by a fresh clone or `git clean -x` — they cannot be re-derived from git history.
`fmt.log` being 0 B is legitimate (`cargo fmt --check` prints nothing on success) and still counts as a file.

## 4. Internal consistency of the directory (unchanged by this re-run)

* `start_utc.txt` = `2026-12-17T07:45:57Z`, `end_utc.txt` = `2026-12-17T07:46:11Z`.
* `results.tsv` = **7 tab-separated rows, no header**, one per loop step, all exit code **0**:
  `fmt` 07:46:04→05, `clippy` :05→:07, `test` :07→:08, `machete` :08→:08, `deny` :08→:09, `maturin` :09→:10,
  `pytest` :10→:11 — a monotone chain inside the recorded window, and the 7 logs match the 7 rows 1:1.
* `input-hashes.txt` lists **12** input files; `sha256sum -c` now reports **12 OK / 0 FAILED** — the pinned inputs are
  still byte-identical, so the run remains reproducible against today's tree.
* `native-provenance.txt` (377 B) records the built-extension provenance for the `pytest` leg.

## 5. Agreement with earlier C12 census reports, and the pattern across revisions

* 13 files: independently matches `plans/work-p5-c12-final-check-s24.md:35` ("all 13 present"),
  `plans/work-p5-c12-final-check-verify-s24.md:15,32` ("13 files … `ls` = exactly the 13 listed names"),
  `plans/work-p5-c12-raw-dir-count-e-s26.md:72` ("flat directory of **13 files**"), and
  `plans/work-p5-c12-raw-counts-w-s26.md:90` ("**13 files** (10,771 B; **6 tracked + 7 ignored `.log`**)"), which my
  byte total (10,771 B) and ignore-rule finding reproduce exactly.
* 7 rows in `results.tsv`: matches `plans/review-work-p5-c12-approval-status-s26.md:10` and
  `plans/review-work-p5-c12-loop-facts-s26.md:15` (rows 1–5 = fmt/clippy/test/machete/deny).
* Same split in every earlier revision, confirming the `*.log` rule is structural and not a one-off:
  `c12-raw-final-s24-fix` = 12 on disk / 6 tracked; `c12-raw-final-s24` = 11 / 5; `c12-raw-final-s23` = 6 / 1;
  `c12-raw-final-s23-retry2` = 6 / 1. In all four, the tracked count equals the non-`.log` count.

## 6. Verdict

**Both numbers re-verified: `find` = 13, `git ls-files` = 6, gap 7 = the seven `*.log` outputs ignored by
`.gitignore:66`.** The directory is flat, complete, internally consistent (run window, 7-row TSV, 12/12 input-hash
OK) and every count previously recorded for it is still correct. The only caution to carry forward: the canonical C12
evidence is **7/13 invisible to git**, so "C12 raw logs are tracked" is false and the run's raw outputs are not
protected by version control.
