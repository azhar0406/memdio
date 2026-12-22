# P5-C9-EVIDENCE-CLAIMS-S26 — Verify C9 no-tolerance grep facts (live)

**Task:** Verify the criterion-9 (no numeric tolerance) claims in `plans/work-p5-c9-grep-facts-s26.md`
against live files.
**Mode:** READ-ONLY. No source, plan, decision, index or evidence file was edited; no Git-mutating
command; no benchmark and no pytest run. The C9 grep itself was run (it is a read-only scan). Reads
used `grep`, `sed`, `od`, `wc`, `stat`, `sha256sum`, `git ls-files/--error-unmatch/log/status/rev-parse`,
`fnmatch`/`re` Python only. Only this report was written.
**Capture:** 2026-12-17 (UTC), root `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

**Every C9 grep fact asserted by `work-p5-c9-grep-facts-s26.md` reproduces live.** The evidence file
`phase5-results/c9-no-tolerance-grep.txt` is 720 B / 13 lines with SHA-256 `a3e5cb74…9e1d`, tracked and
clean, and its recorded command is byte-identical to criterion 9 at `plans/phase5-exit-criteria.md:13`.
The raw (inner) grep exits **1** with empty output; the negated criterion command exits **0**. All six
in-scope files carry **0** hits for the forbidden literal (and 0 for the broader `[0-9]e-[0-9]`
spellings). The out-of-scope DSP file is correctly excluded, its header/tool/host reproduce, and the
exit markers are verbatim. The only carried-over issues are the stale `INDEX.md` rows and a wording
conflation — both already flagged by the source report.

## 1. Evidence identity — exact

| Property | Claim | Live | Match |
|---|---|---|:---:|
| Bytes / lines | 720 / 13 | 720 B, `wc -l` 13 (ends with `\n`) | ✓ |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` | `a3e5cb74…9e1d` | ✓ |
| Git blob | `b191395581c1384684454a8bb4db1d6709346e85` | same | ✓ |
| Mode / mtime | 644 / 2026-12-16 18:45:20Z | 644, `2026-12-16 18:45:20` | ✓ |
| Tracked & clean | yes | `git ls-files` returns it; empty `git status --porcelain -- <path>` | ✓ |
| Copies outside `.git` | 4, all byte-identical (live + 3 snapshot trees) | 4 found, all `c9-no-tolerance-grep.txt` | ✓ |
| Other C9 artifacts | none in `phase5-results/` | only this file | ✓ |

## 2. Command identity and live execution

| Check | Result |
|---|---|
| Criterion 9 text (`exit-criteria.md:13`) | `` `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` `` exits 0; local-only; DSP scope note |
| Evidence line 2 vs criterion command | **identical, 169 chars each** (`sed`/`re` extract first backticked span) |
| Raw (inner) grep | **exit 1**, empty output ✓ |
| Negated criterion command | **exit 0** (`bash !` negates) ✓ |
| Exit markers lines 11–13 | `Exit code: 0 (expected: inverted grep found no matches)` / `Output:` / `    (no output — empty match set)` — verbatim; em dash U+2014 present once on line 13 ✓ |

## 3. File set and per-file hit counts

`tests/test_*parity*.py` expands live to **4** files; plus the two explicit paths (`test_codec_determinism.py`,
`byte_parity.rs`) → **6 unique** in-scope files, all present, all **0** hits:

| File | Hits |
|---|---:|
| `tests/test_codec_parity_matrix.py` | 0 |
| `tests/test_loader_pipeline_parity.py` | 0 |
| `tests/test_native_python_byte_parity.py` | 0 |
| `tests/test_parity_native_locator.py` | 0 |
| `tests/test_codec_determinism.py` | 0 |
| `memdio-rs/tests/byte_parity.rs` | 0 |

Broader check (`[0-9]e-[0-9]`) across the same six: **0** total — no alternative exponent spelling
escapes the literal pattern's blind spot in the current tree.

**Out-of-scope DSP file:** `tests/test_rust_dsp_cross_language.py` exists (26,423 B), does **not**
match `tests/test_*parity*.py` (`fnmatch → False`), and carries the documented guard
`abs(denom) > 1e-10` at **line 237** — excluded by `decisions.md:160–162` and never scanned. ✓

## 4. Header fields, tooling, freshness

| Field | Evidence | Live | Match |
|---|---|---|:---:|
| Tool version | `grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | `grep (GNU grep) 3.8`; `bash 5.2.15(1)-release (x86_64-pc-linux-gnu)` | ✓ |
| Host OS | `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64` | `/etc/os-release` + `uname -srm` match | ✓ |
| UTC timestamp | `2026-12-16T18:45:09Z` | mtime 18:45:20Z (+11 s) — consistent | ✓ |
| Scope note | verbatim criterion file set; DSP out of scope | matches criterion `:13` + `decisions.md:160–162` | ✓ |

Freshness: five scanned files carry mtimes after the 18:45:09Z capture
(`test_loader_pipeline_parity.py` 03:27, `test_native_python_byte_parity.py` 18:55,
`test_parity_native_locator.py` 03:27, `test_codec_determinism.py` 18:55, `byte_parity.rs` 07:16);
only `test_codec_parity_matrix.py` (12:49) predates it. C9 is a content property and the live re-run
is clean, so it holds now. (The source report also previously confirmed the pre-`dfdef82` and
`64fae9b` blobs are clean.)

## 5. Claims table — source report vs live

| Claim | Live | Status |
|---|---|:---:|
| Evidence 720 B / 13 lines / SHA `a3e5cb74…` / mtime 18:45:20 / tracked | exact | ✓ |
| "Exactly one C9 artifact in the live tree" | 1 in `phase5-results/` (4 copies incl. snapshots) | ✓ |
| Command identical to criterion (169 chars) | identical | ✓ |
| Raw grep exit 1 / empty; negated exit 0 | 1 / empty; 0 | ✓ |
| Exit marker `Exit code: 0` + empty output | verbatim lines 11–13 | ✓ |
| Glob = 4 files; 6-file criterion set all clean | 4 and 6, all 0 hits | ✓ |
| Out-of-scope DSP file exists, not scanned (`1e-10` at 237) | confirmed | ✓ |
| Tool versions / host / UTC header accurate | match live | ✓ |
| Scanned files touched after capture, content still clean | mtimes confirmed; live clean | ✓ |
| INDEX rows stale (D1) | still stale — see below | ✓ (defect carries) |

## 6. Carried-over notes (not re-fixed here)

- **D1 (documentation).** `phase5-results/INDEX.md` still describes C9 wrongly: `:5` "untracked";
  `:19` "PRESENT, NOT ACCEPTANCE-GRADE … Untracked … wrong command … Re-run needed"; `:66` "No header
  (untracked)". Live facts contradict all of it (tracked since `dfdef82`, command byte-identical to
  criterion 9, full header present, grep exits 0). The source report flags this; an owner reconciliation
  is still needed.
- **D2 (wording, low).** `work-p5-c9-evidence-size-s26.md` phrases the requirement as "exit code 0 (no
  matches found = PASS)" without naming the negated form; the requirement is correct (it quotes the
  negated command) but the bare sentence could read as if the raw grep must exit 0. No factual error in
  the evidence values.
- **N1 (scope nuance).** The six in-scope files *prose* about "no tolerance" (e.g.
  `test_codec_parity_matrix.py:14,418,460,491,493`; `byte_parity.rs:12`) are not matches for the
  criterion's literal pattern, which is deliberately assembled from fragments inside the guard test
  (`test_codec_parity_matrix.py:501`). The reports correctly claim only "no match for the literal
  pattern"; the property is additionally enforced by that guard test.

## 7. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline, present
before this task and untouched by it). No new tracked-file change; the only new artifact is this report.
No source, plan, decision, index or evidence file was modified; no Git-mutating command was run; no
test or benchmark was executed.

## 8. Conclusion

All C9 no-tolerance grep facts in `work-p5-c9-grep-facts-s26.md` are reproduced live: the evidence file
is byte-identical to its recorded identity and to `exit-criteria.md:13`, the raw grep exits 1 with empty
output while the negated criterion command exits 0, all six in-scope files are clean (0 hits), the
out-of-scope DSP file is correctly excluded, and the header/tool/host/UTC fields are accurate. The only
carried issues are the stale `INDEX.md` rows (D1) and a low-severity wording conflation (D2), both
already noted by the source report.
