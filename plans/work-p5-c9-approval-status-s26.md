# P5 C9 — criterion 9 approval status and latest review verdicts (s26)

**Task:** record criterion 9's approval status and latest review verdicts with citations.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence edit, no Git
mutation, no benchmark, no network. Criterion 9's proof is a read-only grep, re-run here.
**Cutoff:** 2026-12-17 **14:14:26–14:17:03Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Verdicts = first
`CHANGES_REQUESTED|APPROVED|BLOCKED` marker per file, mtimes via `stat`; snapshot copies under
`phase5-results/source-snapshot*/` excluded. The tree shifts between runs — this is a point-in-time
census.

## 1. The criterion and its authorized scope

`plans/phase5-exit-criteria.md:13` — criterion **9**: "**Parity acceptance has no numeric
tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'
tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.**" The line carries the scope note:
supervisor decision (2026-12-13), in `decisions.md:161–162` — the grep runs on **exactly that
verbatim file set**; `tests/test_rust_dsp_cross_language.py` is **out of scope entirely** (its
`abs(denom) > 1e-10` is a divide-by-zero guard inside `_PyMC` parabolic interpolation, not an
acceptance predicate; no allowlist filter needed).

## 2. Live re-check at this cutoff

`grep -rqE 'pytest\.approx|max_diff *<|1e-[0-9]' <the four verbatim file groups>` at **14:17:03Z**:
`GREP_EXIT=1` (zero matches) → the **inverted** criterion grep exits 0 → **green observation at
this capture**, consistent with the reviewer's own re-run (below). Matches inside
`tests/test_rust_dsp_cross_language.py` were not searched, per the recorded scoping decision.

## 3. Evidence artifact state

| Item | State | Citation |
|---|---|---|
| `phase5-results/c9-no-tolerance-grep.txt` | **TRACKED**, 720 B, mtime 2026-12-16 18:45:20Z | Header records the **exact** criterion command, GNU grep 3.8 / bash 5.2.15, host, `UTC timestamp: 2026-12-16T18:45:09Z`, scope note ("`test_rust_dsp_cross_language.py` … out of scope and was not scanned"), "Exit code: 0 (expected: inverted grep found no matches)", "Output: (no output — empty match set)" |
| `phase5-results/INDEX.md:19` (row 9) | **stale against that file** | Row reads "**PRESENT, NOT ACCEPTANCE-GRADE** … its command (`grep -r -v … plans/phase5-exit-criteria.md`) is not the criterion-9 grep: no inverted `!`, wrong file set. Re-run needed." — a description of the **earlier** artifact; the tracked file now contains the correct command + exit record, and the criterion re-ran green at 13:53Z review and at 14:17:03Z here. The INDEX row's "Untracked" claim is also contradicted (`git ls-files --error-unmatch` → tracked). **Row refresh is a follow-up edit task, not executed here (read-only).** |
| Stable-snapshot approval | `status.md:951` (07:44Z, **approved**): "P5 C9/C10/C11 recheck s24: all three grep sub-criteria return exit 1 (no forbidden matches); stable snapshot `p5-stable-s24-20261217T043400Z-07a76158`" | supervisor-logged approval of the recheck |

## 4. Review lineage and latest verdicts (time-bound)

Census of `plans/review-*c9*` (6 files at 14:14:26Z; mtimes shown):

| Review | mtime (UTC) | Verdict | Scope |
|---|---|---|---|
| `review-p5-c9101115-audit-s23.md` | 04:00:57 | **APPROVED** | s23 multi-criterion audit |
| `review-work-p5-c9-c10-c15-status-s24.md` | 09:45:45 | CHANGES_REQUESTED | s24 status doc |
| `review-work-p5-c9-c10-c15-status-fix-s24.md` | 09:53:59 | **APPROVED** | its "Verified": commit diff touches three parity-glob files + determinism + Rust byte-parity tests; matrix and `PARITY.md` unchanged; C14 comparison withdrawn; "without inferring acceptance" |
| `review-work-p5-c9-c10-c11-c15-recheck-s25.md` | 13:09:18 | CHANGES_REQUESTED | recheck doc |
| `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | **14:06:43** | CHANGES_REQUESTED | latest verdict in the chain; its successor `work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` (14:10:24) is **unreviewed** at cutoff |
| `review-work-p5-c9-verify-s26.md` | 13:53:43 | **APPROVED** | C9 command **re-run: exit 1, no output**; reference accuracy vs `work-p5-c9-grep-quick-s25.md` confirmed; "Verdicts: PASS for both sub-criteria is correct"; "## Required changes: **None.**" |

**No review carries a criterion-9 CLOSURE verdict.** The three approvals bind to their own
deliverables (audit scope; status-fix description; verify reproduction), each explicitly avoiding
acceptance inference.

## 5. Bottom line

**Criterion 9: GREEN (local, re-verified) / NOT YET CLOSED.**
The command is green on the authorized file set (reviewer re-run 13:53:43Z; independent re-run
14:17:03Z, `GREP_EXIT=1` → inverted 0), with the only `1e-10` occurrence in the tree outside
scope by recorded supervisor decision (`decisions.md:161–162`). Open items keeping it unclosed:
(a) the **recheck-fix chain is mid-repair** — recheck-fix CR 14:06:43Z, its fix2 (14:10:24Z)
unreviewed; (b) `INDEX.md:19` still flags the evidence file as not-acceptance-grade though the
tracked file now records the correct command/exit — the row needs the same refresh pattern as the
C12 row; (c) no closure verdict exists. Nothing was inferred as a verdict; none was created here.

## 6. Read-only compliance

Commands: `date`, `git rev-parse HEAD`, `git ls-files --error-unmatch`, `stat`, `grep` (including
the criterion's own grep, run non-destructively with `-q`), `sed`, `head`. Only this file was
written; no `git` mutation, no test/build execution, no benchmark, no network.
