# WORK — C9 evidence footer lines 7–13, live (s26-J)

**Task:** verify footer lines 7–13 of `phase5-results/c9-no-tolerance-grep.txt` live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `git status/ls-files/log`, `grep`, and in-memory Python. No source, test, evidence, plan,
decision or review file was edited; no Git-mutating command; no test or grep command was re-run; no
benchmark.

**Capture:** 2026-12-17T15:23:04Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only tracked change is the pre-existing
` M status.md`.

## File identity

| Property | Live |
|---|---|
| File | `phase5-results/c9-no-tolerance-grep.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Lines / size | 13 lines / 720 B |
| SHA-256 | `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d` |
| Commit / mtime | `dfdef82` / 2026-12-16T18:45:20Z |

## Footer lines 7–13 — verified verbatim

| Line | Live content |
|---:|---|
| **7** | `Scope: verbatim criterion-9 file set per plans/phase5-exit-criteria.md and the` |
| **8** | `supervisor decision in decisions.md (2026-12-13). tests/test_rust_dsp_cross_language.py` |
| **9** | `is out of scope and was not scanned.` |
| **10** | *(blank separator)* |
| **11** | `Exit code: 0 (expected: inverted grep found no matches)` |
| **12** | `Output:` |
| **13** | `    (no output — empty match set)` |

The footer is three logical elements — a 3-line scope note (L7–9), a blank line (L10), and the
exit/output block (L11–13). It ends with a newline. L13 is the last line of the 13-line file.

## Cross-checks of load-bearing footer references

- **Criterion source** — `plans/phase5-exit-criteria.md:13` states criterion 9's proof (the inverted
  `grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' …` exits 0), is Local-only, and carries the
  scope note naming `tests/test_rust_dsp_cross_language.py` as out of scope. ✓
- **Decision source** — `decisions.md:161` is "Supervisor decision 2026-12-13 — criterion-9 grep
  scoping (amended)", matching the footer's dated decision reference on L8. ✓
- **Out-of-scope file exists** — `tests/test_rust_dsp_cross_language.py` is present (so L8–9 name a
  real file), yet is correctly excluded from the scoped grep. ✓
- **Scoped grep targets exist** — all four files in the command (L2, context for the footer) are
  present: `test_native_python_byte_parity.py`, `test_codec_parity_matrix.py`,
  `test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`. ✓
- **Exit/output semantics** — L11 "Exit code: 0 (expected: inverted grep found no matches)" and
  L13 "no output — empty match set" are consistent with an inverted (`!`) grep that matched nothing:
  the wrapped command exits 0 with empty stdout. This matches how existing reports read C9
  (`work-p5-c9-c10-c15-status-fix-s24.md:113,155`).

## Consistency with existing reports

The footer content and identity match `work-p5-c9-approval-status-s26.md:34` (scope note, exit 0,
empty-output wording, 720 B / mtime 18:45:20Z), `work-p5-c9-claims-check-s26.md:13` (720 B / 13 lines /
sha `a3e5cb74…`), `work-p5-c9-claims-s26.md:22`, and
`work-p5-c9-c10-c15-status-fix-s24.md:44` (13 lines / 720 B). No discrepancy found.

## Verdict

Footer lines 7–13 reproduce live verbatim: the criterion-9 scope note with its 2026-12-13 decision
reference and out-of-scope exclusion (L7–9), blank separator (L10), and the exit-0 / empty-output
block (L11–13). All load-bearing references resolve to real, consistent sources. This was a read-only
verification — no grep or test was re-run, no acceptance performed, and no file modified.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-footer-j-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
