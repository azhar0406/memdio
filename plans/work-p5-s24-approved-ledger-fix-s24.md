# P5/P6 s24 approved-review ledger, FIX (session 24)

**Task:** revise `plans/work-p5-s24-approved-ledger-s24.md` to satisfy the three required changes of
`plans/review-p5-s24-approved-ledger-s24.md` (**CHANGES_REQUESTED**).
**Mode:** READ-ONLY. No review, artifact, source, evidence or Git object was modified; no test,
build or benchmark was run. This file is the only write.
**Refreshed census capture:** `2026-12-17T09:35:19Z` · **Branch:** `phase5-parity` · HEAD advanced
past the original capture (was `c53a224`; see §1).

**Supersedes:** the census, the stale-verdict sections and the successor statuses of the audited
ledger. Its READ-ONLY method, mtime caveats, directory cross-checks and "what this task did not
do" stand.

**Reproducible census command (the ledger's source of truth):**

```bash
python3 - <<'PY'
import pathlib, re, datetime
pat=re.compile(r'Verdict\s*:?\s*\**\s*([A-Z][A-Z _-]{3,40})')
rows=[]
for p in pathlib.Path('plans').glob('review-*s24.md'):
    m=pat.search(p.read_text(errors='ignore'))
    v=(m.group(1).strip() if m else None)
    rows.append((datetime.datetime.utcfromtimestamp(p.stat().st_mtime).strftime('%H:%M:%S'), p.name, v))
for r in sorted(rows): print(*r, sep='\t')
PY
```

---

## 1. RC1 — complete, timestamped census

**Why the old census was short.** `plans/review-p6-readiness-gate-table-s24.md` (mtime
**08:56:58Z**, APPROVED at its L2; it reviews `plans/work-p6-readiness-gate-table-s24.md`,
mtime 08:26:44Z) existed before the 08:57:39Z capture but was missing from the 39-row ledger.

**Recomputed distribution by mtime (no assertion of an atomic cutoff):**

| Measure | Old ledger | Recomputed |
|---|---:|---:|
| `review-*s24.md` files with mtime ≤ 08:57:39Z | 112 | **113** |
| of which APPROVED | 39 | **40** |
| of which CHANGES_REQUESTED / CHANGES REQUESTED | 72 | 72 |
| of which BLOCKED | 1 | 1 |
| Total now (09:35Z, still moving) | 112 | **155** (APPROVED 56, CHANGES 97, BLOCKED 1, no missing verdict) |

The 40th approval is the readiness review (08:56:58Z, artifact 08:26:44Z). Concurrent writes mean
the ≤08:57:39Z subset is reproducible from mtimes but is not an atomic snapshot of a moment: a
review edited later moves out of the subset. This ledger is therefore **frozen at 09:35:19Z** and
the cutoff subset is stated as a mtime filter, not a captured instant.

**Filename/session scope.** `review-*s24.md` is a session-suffix convention, not proof of session
authorship: files are named by whoever writes them and several carry no in-file date. Some
conventionally named reviews are absent while their artifacts exist (e.g. no
`review-phase6-c1-readme-ref-inventory-fix2-s24.md` exists), so a missing name is not evidence of
no review; conversely a name present is not proof the review belongs to s24.

**Mapping rule (corrected).** A review is mapped to the artifact named in its **content** (header
"Reviewed:" line or opening paragraph), not from the filename stem or the first similarly named
file. Example: `review-p5-c11-evidence-inventory-s24.md` reviews
`work-p5-c11-test-evidence-s24.md`, a file whose stem differs from the review's.

---

## 2. RC2 — staleness semantics and lineage

**Corrected definition.** An approval applies to the **reviewed version**. A newer document of the
same family does not retroactively invalidate it. Distinguish four cases:

| Case | Meaning | Ledger treatment |
|---|---|---|
| **Recheck** | independently re-verifies the approved artifact | approval stands; note the confirmation |
| **Rework** | newer fix of the same artifact | approval stands for the old version; flag the successor as **unreviewed/changed coverage**, not the approval as STALE |
| **Supersession** | a review or artifact explicitly replaces the approved one | the approval is superseded, with the superseding review cited |
| **Historical snapshot** | the approved file is a point-in-time capture | approval stands; its numbers are historical |

**Lineage corrections to the old §2:**

- **§2.1 C14 (was STALE):** `work-p5-c14-repro-recheck-s24.md` (08:07:12Z, reviewed CHANGES_REQUESTED
  08:16:54Z) is a recheck; its successor `work-p5-c14-repro-recheck-fix-s24.md` (08:21:35Z,
  APPROVED 08:28:43Z) is a rework. The original fix2 approval (07:15:24Z) still applies to fix2; the
  current artifact has its own approval. Not a superseded approval.
- **§2.2 C6 (was STALE + "unreviewed"):** `work-phase6-c6-test-matrix-fix2-s24.md` (08:24:23Z) was
  reviewed and **APPROVED at 08:59:55Z** (`review-phase6-c6-test-matrix-fix2-s24.md`). The old
  "no review file exists / itself unreviewed" claim held only at the 08:57:39Z capture.
- **§2.3 C7 (was STALE + "fix3 unreviewed"):** `phase6-c7-deferred-plan-fix3-s24.md` (08:54:38Z) was
  reviewed by `review-phase6-c7-deferred-plan-fix3-s24.md` (09:17:50Z) → **CHANGES_REQUESTED**.
  The approval of fix applies to fix; fix3 is still not approved.
- **C10/C11 status report:** `work-p5-c10-c11-status-recheck-s24.md` (08:23:01Z, reviewed
  CHANGES_REQUESTED 08:26:54Z, then `…-status-recheck-fix-s24.md` at 08:31:46Z) supersedes the
  *status statements* of the approved `work-p5-c10-c11-c15-verify-fix-s24.md`; it is a different
  artifact with its own (failed) review, so it is not counted as a stale-claim flag on the approval.
- **Provenance conflict, not a resolved chain:** `work-phase6-c6-test-matrix-fix2-s24.md:4` states
  it fixes changes from `review-phase6-c6-test-matrix-fix-s24.md` with verdict
  **CHANGES_REQUESTED**, but that review now reads **APPROVED** (mtime 07:59:22Z, committed in
  `dfdef82`). Either the fix2 relied on an older version of the review or the verdict text changed;
  mtimes cannot settle which. The chain is unresolved and must be checked by content at execution.

---

## 3. RC3 — successor statuses, historical at the capture

Statuses as of the **original 08:57:39Z capture** (not present-tense facts):

| Successor | Review | Status at 08:57:39Z | Status now |
|---|---|---|---|
| `work-phase6-c6-test-matrix-fix2-s24.md` | `review-phase6-c6-test-matrix-fix2-s24.md` | no review yet (capture cut it off) | **APPROVED 08:59:55Z** |
| `phase6-c7-deferred-plan-fix3-s24.md` | `review-phase6-c7-deferred-plan-fix3-s24.md` | no review yet | **CHANGES_REQUESTED** (09:17:50Z) |
| `work-phase6-c1-readme-ref-inventory-fix2-s24.md` | (none found) | unreviewed | still no review file; not inferable as "no review" from the name alone (§1 mapping rule) |

Eighteen further approvals landed after 08:57:39Z (e.g. `review-p6-c2-q1-final-note-s24.md`
09:09:39Z, `review-p5-c12-evidence-header-check-fix2-s24.md` 09:16:20Z, `review-p6-c1-checker-path-audit-fix2-s24.md`
09:21:05Z); they are outside this ledger's 08:57:39Z cutoff and are listed by the census command.

---

## 4. Limits (unchanged from the audited ledger §5)

mtime is not authorship time; the tree moves concurrently; staleness is judged by content lineage,
not by file recency; approved ≠ exit criterion satisfied; the BLOCKED and CHANGES_REQUESTED reviews
are out of scope except for lineage checks.

*Read-only; no review, artifact, source, evidence or Git object modified; no test, build or benchmark run.*
