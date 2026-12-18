# P5 C9 — final approval bindings and latest review verdicts (s26)

**Task:** summarize C9's final approval bindings and latest review verdicts with citations.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence edit, no Git
mutation, no benchmark, no network. Criterion 9's proof is a read-only grep, re-run here.
**Cutoff:** 2026-12-17 **14:41:45–14:42:04Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). First
`CHANGES_REQUESTED|APPROVED|BLOCKED` marker per file, mtimes via `stat`; snapshot-tree copies
excluded. Point-in-time census; tree shifts under concurrent authoring.

## 1. Criterion and authorized scope

`plans/phase5-exit-criteria.md:13` — criterion **9**: "**Parity acceptance has no numeric
tolerance.** Proof: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]'
tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
memdio-rs/tests/byte_parity.rs` exits 0. **Local-only.**" Supervisor scoping decision
(`decisions.md:161–162`): grep runs on **exactly that verbatim file set**;
`tests/test_rust_dsp_cross_language.py` is out of scope (its `abs(denom) > 1e-10` is a
divide-by-zero guard inside `_PyMC` parabolic interpolation, not an acceptance predicate).

**Live re-check at 14:41:45Z:** inner grep `GREP_EXIT=1` (zero matches) → inverted criterion
command exits **0**: **green at this capture** (third independent observation: reviewer 13:53:43Z,
this session 14:17:03Z, exits review at 14:36:41Z).

## 2. Evidence artifact of record and its binding status

| Item | State |
|---|---|
| `phase5-results/c9-no-tolerance-grep.txt` | **TRACKED, clean**, 720 B, mtime 2026-12-16 18:45:20Z, **sha256 `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`** (measured here); header records the exact criterion command, GNU grep 3.8 / bash 5.2.15, `UTC timestamp: 2026-12-16T18:45:09Z`, the scope note, "Exit code: 0 (expected: inverted grep found no matches)", "Output: (no output — empty match set)" |
| **Hash/size binding** | **NONE by any APPROVED review.** `grep -l 'sha256'` across all C9-scoped reviews hits only `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` — a **CHANGES_REQUESTED** review whose RC *demands* such binding. No approved verdict pins the artifact's path+size+hash; the identity above is established by this capture, not by a review (same binding-gap class as C1's 5,093 B final file and C5's artifact) |
| `status.md:951` (07:44Z, "approved") | Supervisor-logged recheck approval: "C9/C10/C11 recheck s24: all three grep sub-criteria return exit 1 … stable snapshot `p5-stable-s24-202617T043400Z-07a76158`, manifest sha256 `dbaf5a1d…`" — binds the recheck **observation** to that frozen snapshot, not to this file's hash |
| `phase5-results/INDEX.md:19` (row 9) | **Stale**: still reads "PRESENT, NOT ACCEPTANCE-GRADE … Untracked; command `grep -r -v … plans/phase5-exit-criteria.md` … wrong file set" — contradicted by the tracked file's correct recorded command and by three green re-runs; row refresh still an open edit task |

## 3. Review census and latest verdicts (7 C9-scoped reviews at cutoff)

| Review | mtime (UTC) | Verdict | What it binds |
|---|---|---|---|
| `review-p5-c9101115-audit-s23.md` | 04:00:57 | **APPROVED** | audit batch; names `c9-no-tolerance-grep.txt` among reviewed files (`:5`); no size/hash binding |
| `review-work-p5-c9-c10-c15-status-s24.md` | 09:45:45 | CHANGES_REQUESTED | s24 status doc |
| `review-work-p5-c9-c10-c15-status-fix-s24.md` | 09:53:59 | **APPROVED** | description of commit diff scope; "without inferring acceptance" |
| `review-work-p5-c9-c10-c11-c15-recheck-s25.md` | 13:09:18 | CHANGES_REQUESTED | recheck doc |
| `review-work-p5-c9-verify-s26.md` | 13:53:43 | **APPROVED** | reproduces the criterion command (inner exit 1 → inverted 0, `:20`); `## Required changes` **empty** |
| `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | 14:06:43 | CHANGES_REQUESTED | demanded reproducible/time-bounded census, revalidated leads, restored gates; successor `work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` (14:10:24) **still unreviewed at 14:41:45Z** |
| `review-work-p5-c91011-exits-s26.md` | **14:36:41** | **APPROVED** | **newest C9-scoped verdict, superseding the 14:06:43 CR as "latest".** "All three named evidence files exist and contain `Exit code: 0`, expected no-match wording, and an empty-output statement. Re-ran each exact recorded command read-only … C9, C10, C11 each returned shell exit status 0 with no stdout or stderr"; wider-tree matches "do not contradict the recorded scopes"; "report accurately limits its conclusion to the markers and their inverted-grep interpretation"; `## Required changes: None.` |

Unreviewed C9 work docs at cutoff (non-exhaustive): `work-p5-c9-lastline-s26` (13:23:25),
`-c10-c11-grep-s26` (13:43:54), `-evidence-size-s26` (13:45:25), `-conditional-s26` (13:55:13),
`-evidence-header-s26` (14:03:14), `-grep-facts-s26` (14:07:09), `-evidence-sha-s26` (14:10:46),
`-evidence-claims-s26` (14:15:02), this session's `-approval-status-s26` (14:17:28),
`-claims-s26` (14:23:42), `-claims-check-s26` (14:28:13), `-evidence-count-s26` (14:29:58),
`-evidence-sha-check-s26` (14:30:56), plus the older s23/s24 audit/recheck set. The C9 artifact
set in `phase5-results` is unchanged (single file).

## 4. Bottom line — what is actually approved

**Criterion 9 is locally green (three independent green observations) and carries a fresh
APPROVED verdict, but is NOT closed and has NO artifact-level binding.** The approval chain at
cutoff binds, in order: the 07:44Z supervisor-logged recheck observation (tied to the
`p5-stable-s24…` snapshot), the s24/s26 verification reports (each explicitly avoiding acceptance
inference), and now — newest — the exit-marker verification report approval of **14:36:41Z**
(required changes: none). Open before any closure: (a) **no APPROVED review pins the
evidence file's size/hash** (`720 B` / `a3e5cb74…` measured here, bindingable by exactly that
review); (b) `recheck-fix2-s25` (14:10:24) unreviewed — the CR chain is mid-repair; (c)
`INDEX.md:19` row 9 still misdescribes the artifact as untracked/not-acceptance-grade; (d) no
criterion-9 closure verdict exists anywhere. Nothing was inferred as a verdict; none was created
here.

## 5. Read-only compliance

Commands: `date`, `git rev-parse`/`rev-parse`, `git ls-files`/`diff`, `stat`, `grep` (incl. the
criterion's own, `-q`), `sed`, `awk`, `find`, `ls`, `wc`, `sha256sum`. Only this file written;
no Git mutation, no test/build, no benchmark, no network.
