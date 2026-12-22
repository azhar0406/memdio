# P5 C9 — no-numeric-tolerance grep evidence facts (rl, s26)

**Task:** verify live that `phase5-results/c9-no-tolerance-grep.txt` is 720 B / 13 lines with SHA-256
prefix `a3e5cb74`; write `plans/work-p5-c9-evidence-facts-rl-s26.md`.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision or fixture file was edited; no Git mutation; no build, test or benchmark. The recorded grep
pipeline was re-executed (it writes nothing) to confirm its exit semantics.
**Capture:** 2026-12-18T04:09–04:13Z, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Capture-time tracked modifications were
` M decisions.md`, ` M memdio-issues.md`, ` M status.md` — none mine, none touched.

**Citation.** `c9 :N` = `phase5-results/c9-no-tolerance-grep.txt`.

---

## 0. Verdict

**The record is exactly as stated: 720 bytes, 13 lines, SHA-256 `a3e5cb74…`.**

| Property | Value |
|---|---|
| Path | `phase5-results/c9-no-tolerance-grep.txt` |
| Bytes | **720** (`stat -c %s`, `wc -c`, `git cat-file -s`, two snapshot copies — all agree) |
| Lines | **13** (`wc -l`, `awk END{NR}`, `grep -c ""`; last byte `\n`) |
| SHA-256 | **`a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** (prefix `a3e5cb74`) |
| Git blob | `b191395581c1384684454a8bb4db1d6709346e85`, tracked, `git status --porcelain` empty |
| Committed in | `dfdef82` 2026-12-17 08:28:07Z |
| mtime (UTC) | 2026-12-16 18:45:20 |
| Snapshot copies | **both** trees, 720 B each, identical SHA-256 |

| Claim | Verdict | Live fact |
|---|---|---|
| K1 720 B | **VERIFIED** | Four independent readings return 720 |
| K2 13 lines | **VERIFIED** | `wc -l` 13, `awk END{NR}` 13, `grep -c ""` 13; LF-terminated |
| K3 SHA-256 starts `a3e5cb74` | **VERIFIED** | Full digest `a3e5cb748619…a4d09e1d`; both snapshot copies carry it |
| K4 Tracked, committed, clean, mtime | **VERIFIED** | Blob `b1913955…` from `dfdef82`; porcelain empty; mtime 2026-12-16 18:45:20Z |
| K5 The recorded command is criterion 9's proof command **verbatim** (`c9 :1–2`) | **VERIFIED** | Python string comparison against `plans/phase5-exit-criteria.md:13` returns `equal: True` — `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` |
| K6 Header completeness (`c9 :1–13`) | **VERIFIED** | Working dir, exact command, grep 3.8 + bash 5.2.15, host OS, UTC timestamp, the scope paragraph, exit code and output are all present |
| K7 Recorded tool versions are current | **VERIFIED** | `grep --version` → `grep (GNU grep) 3.8`; `bash --version` → `GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)` |
| K8 `UTC timestamp: 2026-12-16T18:45:09Z` vs mtime `18:45:20Z` (`c9 :5`) | **VERIFIED** | 11 s between the recorded run second and the file write |
| K9 `Exit code: 0` and `Output: (no output — empty match set)` reproduce today (`c9 :11–13`) | **VERIFIED** | Re-ran the exact pipeline read-only: **exit status 0, zero output lines** |
| K10 No scope file contains any of the three alternation branches | **VERIFIED** | Per-file hit counts are **0** for the four `tests/test_*parity*.py` matches, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py` and `memdio-rs/tests/byte_parity.rs` |
| K11 The cited supervisor decision exists and says what the record claims (`c9 :7–9`) | **VERIFIED** | `decisions.md:161` heads a block `## Supervisor decision 2026-12-13 — criterion-9 grep scoping (amended)` that names the same verbatim file set and excludes `tests/test_rust_dsp_cross_language.py` |
| K12 The excluded file's tolerance-shaped line is the documented divide-by-zero guard | **VERIFIED** | `tests/test_rust_dsp_cross_language.py:237` reads `p = 0.5 * (alpha - gamma) / denom if abs(denom) > 1e-10 else 0.0` inside the `_PyMC` parabolic interpolation; the file contains no `pytest.approx` |
| K13 The empty result is stable across the scope files' later edits | **VERIFIED** | All seven files yield 0 hits at `64fae9b` and today. Three were edited after the capture — `test_loader_pipeline_parity.py` (+111 lines), `test_parity_native_locator.py` (+85), `memdio-rs/tests/byte_parity.rs` (+7/−1) — and none introduced a tolerance pattern, so re-running the criterion today still exits 0 |

**Count:** 13 of 13 claims verified (K5 by exact string equality, K9 by read-only re-execution, K13 by
revision comparison), 0 partial, 0 wrong. Three notes (D1–D3).

## 1. The record (all 13 lines)

| Lines | Content |
|---|---|
| 1–2 | `Exact command (run from /home/node/work/memdio):` / the inverted `grep -rnE` with the three-branch alternation and the four-path file set |
| 3–4 | `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` / `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` |
| 5 | `UTC timestamp: 2026-12-16T18:45:09Z` |
| 6 | blank |
| 7–9 | Scope paragraph: verbatim criterion-9 file set per `plans/phase5-exit-criteria.md` and the supervisor decision in `decisions.md` (2026-12-13); `tests/test_rust_dsp_cross_language.py` out of scope and not scanned |
| 10 | blank |
| 11 | `Exit code: 0 (expected: inverted grep found no matches)` |
| 12–13 | `Output:` / `    (no output — empty match set)` |

## 2. Notes

| # | Severity | Note |
|---|---|---|
| D1 | **Minor** | Line 11's parenthetical again describes only the filtered pipeline status, and `! A \| B`-style inversion would read 0 for an empty match set as well; here the two coincide because the raw set is genuinely empty. The record also gives no evidence-file path line and no explicit "no numeric tolerance in parity acceptance" restatement, so a reader must take the meaning from the criterion it quotes |
| D2 | Minor | The record does not pin the content of the files it scanned. Three of the seven files were edited after the capture (`test_loader_pipeline_parity.py` +111 lines, `test_parity_native_locator.py` +85, `memdio-rs/tests/byte_parity.rs` +7/−1), so the empty result was measured on older revisions of them. This pass re-checked all three at `64fae9b` and today and found 0 hits in each, so the conclusion survives, but the record itself does not carry that guarantee |
| D3 | Informational | Tolerance-shaped assertions do exist outside the criterion's scope: `tests/test_atto_benchmark.py:105–107` uses three `pytest.approx(..., abs=1e-9)` checks (benchmark statistics, not parity acceptance) and the DSP file has the divide-by-zero guard. The scope note names only the DSP file; the benchmark file is excluded implicitly by the filename pattern, which is reasonable but unstated |

None of the notes changes the fact set: the size, line count and hash are exact, both snapshot copies
are byte-identical, the command matches the criterion character for character, and re-running that
pipeline today still gives exit 0 with no output.

## 3. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no build, test or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git cat-file -s`, `git ls-files -s`,
`git rev-parse`, `git show`, `git diff`, `git log`, `git status`, `ls`, `grep`, `awk`, `od`,
`bash --version`, `grep --version`, `python3` (string comparison of the recorded command against the
criterion line) and one read-only re-run of the recorded grep pipeline, whose only output file was
`/tmp/opencode/c9pipe.out` outside the repository. Caveats: (a) the worktree is shared and volatile, so
HEAD and index states are point-in-time; (b) the record is tracked and clean, so any later edit would
appear in `git status`; (c) the per-file hit counts were taken against the current worktree and against
`64fae9b` via `git show`, not by trusting the recorded transcript.
