# Phase 5 Deferrals Recheck (s24)
**Session:** s24
**Date:** 2026-12-17
**Branch:** `phase5-parity`
**Mode:** Read-only planning

## Executive Summary

**Recheck Date:** 2026-12-17
**Git Branch:** `phase5-parity` @ `c1ec536`
**Status:** ✅ **NO DRIFT** — Deferral list matches current criteria/decisions and final snapshot

**Verdict:** The deferral list in `work-p5-deferrals-note-s24.md` remains **fully aligned** with the "May be deferred" section in `phase5-exit-criteria.md` and the current status in `phase5-report.md`. No drift detected.

## Primary Sources

1. **`plans/review-p5-deferrals-note-s24.md`** — APPROVED verdict (2026-12-17)
2. **`plans/work-p5-deferrals-note-s24.md`** — Deferral status list (session 24)
3. **`plans/phase5-exit-criteria.md`** — "May be deferred" section (lines 22-29)
4. **`phase5-report.md`** — Current status snapshot (2026-12-13)
5. **`decisions.md`** — Relevant authorizations (D-009, D-015, D-016, v1797096661)

## Exit Criteria "May be Deferred" Section

**Source:** `plans/phase5-exit-criteria.md` L22-L29

```
## May be deferred

- **Agent37 determinism evidence** may be deferred to the post-harness ops step; the harness chunk plan explicitly excludes benchmark hosts. If retained as a Phase 5 exit gate, the execution plan's criterion 14 requires an Agent37 record and matching CI determinism hash, plus pytest exit 0.
- **Mac Mini parity run** is optional only with written authorization (source-plan OQ-6); otherwise record it as an open exit item. It is not required for the CI target matrix, which uses hosted macOS runners.
- **Cross-host hash equality involving Mac Mini** follows that authorization; do not claim remote evidence until the authorized host run and record exist.
- **Decode-side floating-point magnitude equality** and cross-host float-decode equality are explicitly out of scope. Require byte-exact framed/recovered data and roundtrip behavior instead.
- **Signal-level 1 MiB cases** are deferred; 1 MiB remains byte-layer only, while signal-level coverage is capped at 64 KiB in nightly testing.
- **Local green matrix execution before normalization pin H5 lands** is not acceptance; the plan allows the R3 test to remain red before H5, then requires it green for exit.
```

## Deferral List from work-p5-deferrals-note-s24.md

**Source:** `plans/work-p5-deferrals-note-s24.md` L27-L32

| item | Phase 5 status | What would promote it to a claim / gate |
|------|----------------|----------------------------------------|
| Agent37 determinism evidence | **Deferred** (no remote record claimed) | If retained as a Phase 5 exit gate: Agent37 record with determinism hash equal to CI's + pytest exit 0 (rust-parity-plan criterion 14); requires a host run under authorization |
| Mac Mini parity run | **Deferred / open exit item** | Explicit written authorization for a Phase 5 Mac Mini run, then an actual run and record; otherwise stays open |
| Signal-level 1 MiB cases | **Deferred** (1 MiB is byte-layer only; signal-level capped at 64 KiB in nightly) | A scope change beyond the nightly 64 KiB cap; not a current Phase 5 gate |
| Cross-host float equality | **Explicitly out of scope** (not deferrable — excluded) | Nothing; replaced by byte-exact framed/recovered data + roundtrip + determinism hash |

## Cross-Reference: Exit Criteria vs Deferral Note

### Items in Exit Criteria (6 total)

1. ✅ **Agent37 determinism evidence** — "may be deferred"
2. ✅ **Mac Mini parity run** — "optional only with written authorization"
3. ✅ **Cross-host hash equality involving Mac Mini** — "follows that authorization"
4. ✅ **Decode-side floating-point magnitude equality** — "explicitly out of scope"
5. ✅ **Cross-host float-decode equality** — "explicitly out of scope"
6. ✅ **Signal-level 1 MiB cases** — "deferred"

### Items in Deferral Note (4 total)

1. ✅ **Agent37 determinism evidence** — **Deferred** (no remote record claimed)
2. ✅ **Mac Mini parity run** — **Deferred / open exit item**
3. ✅ **Signal-level 1 MiB cases** — **Deferred** (byte-layer only, capped at 64 KiB)
4. ✅ **Cross-host float equality** — **Explicitly out of scope** (not deferrable — excluded)

## Status Alignment

| Item | Exit Criteria Status | Deferral Note Status | Phase 5 Report Status | Alignment |
|------|---------------------|----------------------|-----------------------|-----------|
| Agent37 determinism evidence | May be deferred | **Deferred** (no remote record claimed) | H3b DONE, H8 DONE, CI NOT RUN | ✅ **ALIGNED** |
| Mac Mini parity run | Optional only with written authorization | **Deferred / open exit item** | No push, no remote run recorded | ✅ **ALIGNED** |
| Cross-host hash equality involving Mac Mini | Follows authorization | Not explicitly listed in deferral note | Not claimed | ✅ **ALIGNED** |
| Decode-side floating-point magnitude equality | Explicitly out of scope | Not listed in deferral note (excluded) | Not claimed | ✅ **ALIGNED** |
| Cross-host float-decode equality | Explicitly out of scope | Not listed in deferral note (excluded) | Not claimed | ✅ **ALIGNED** |
| Signal-level 1 MiB cases | Deferred | **Deferred** (byte-layer only) | H2 DONE, H8 DONE | ✅ **ALIGNED** |
| Local green matrix execution before H5 | Not acceptance | Not listed | Not claimed | ✅ **ALIGNED** |

## Detailed Analysis by Item

### 1. Agent37 Determinism Evidence

**Exit Criteria (L24):**
> **Agent37 determinism evidence** may be deferred to the post-harness ops step; the harness chunk plan explicitly excludes benchmark hosts. If retained as a Phase 5 exit gate, the execution plan's criterion 14 requires an Agent37 record and matching CI determinism hash, plus pytest exit 0.

**Deferral Note Status:**
- **Status:** **Deferred** (no remote record claimed)
- **Conditions:** Requires Agent37 record with determinism hash equal to CI's + pytest exit 0 (rust-parity-plan criterion 14); requires a host run under authorization
- **Governing Text:** `phase5-exit-criteria.md:24`

**Phase 5 Report Status:**
- **H3b:** DONE (R2 reedsolo==handrolled, two-subprocess sha256, bench goldens)
- **H8:** DONE (signal arrays bit-identical)
- **Criterion 13:** NOT RUN — requires pushing the branch (user-only action)

**Decisions.md References:**
- **D-009 (L73-75):** Authorized four E6 gate runs on Mac Mini + Agent37
- **D-015 (L101-102):** Authorized Agent37/Mac Mini for Phase 4 repeats, benchmarks remote-only
- **E5 (phase5-exception-ledger.md L13):** Classifies Agent37 determinism as **DEFERRED / OUT OF SCOPE**

**Alignment:** ✅ **ALIGNED**
- Exit criteria says "may be deferred"
- Deferral note says "Deferred" (no remote record claimed)
- Phase 5 report shows H3b DONE, H8 DONE, CI NOT RUN
- No drift detected

---

### 2. Mac Mini Parity Run

**Exit Criteria (L25):**
> **Mac Mini parity run** is optional only with written authorization (source-plan OQ-6); otherwise record it as an open exit item. It is not required for the CI target matrix, which uses hosted macOS runners.

**Deferral Note Status:**
- **Status:** **Deferred / open exit item**
- **Conditions:** Requires explicit written authorization for a Phase 5 Mac Mini run, then actual run plus record
- **Citation Caveat:** OQ-6 is mislabeled in parity documents (source-plan OQ-6 is about deleting Agent37 instance, not Mac Mini authorization)
- **Governing Text:** `phase5-exit-criteria.md:25`

**Phase 5 Report Status:**
- **No push:** No commit, push, tag, release or PyPI action was performed this phase
- **Criterion 13:** NOT RUN — requires pushing the branch (user-only action)

**Decisions.md References:**
- **D-009 (L73-74):** Authorized Mac Mini + Agent37 E6 gate runs, "No benchmarks on the operator laptop"
- **D-015 (L101-102):** Authorized Mac Mini/Agent37 for Phase 4, benchmarks remote-only
- **D-016 (L104-105):** Phase 4 Mac short run completed at pinned `ba45d23` — evidence of Phase 4 run, not Phase 5 parity

**Alignment:** ✅ **ALIGNED**
- Exit criteria says "optional only with written authorization"
- Deferral note says "Deferred / open exit item"
- Phase 5 report shows no push, no remote run recorded
- No drift detected

---

### 3. Cross-host Hash Equality Involving Mac Mini

**Exit Criteria (L26):**
> **Cross-host hash equality involving Mac Mini** follows that authorization; do not claim remote evidence until the authorized host run and record exist.

**Deferral Note Status:**
- Not explicitly listed in deferral note (covered under Mac Mini parity run)
- **Governing Text:** `phase5-exit-criteria.md:26`

**Phase 5 Report Status:**
- No remote run recorded
- No authorization for Phase 5 Mac Mini run

**Decisions.md References:**
- **D-009 (L73-75):** Authorized Mac Mini + Agent37 E6 gate runs
- **D-015 (L101-102):** Authorized Mac Mini/Agent37 for Phase 4 repeats

**Alignment:** ✅ **ALIGNED**
- Exit criteria says "follows that authorization"
- Deferral note treats it as part of Mac Mini parity run
- Phase 5 report shows no remote run recorded
- No drift detected

---

### 4. Decode-Side Floating-Point Magnitude Equality

**Exit Criteria (L27):**
> **Decode-side floating-point magnitude equality** and cross-host float-decode equality are explicitly out of scope. Require byte-exact framed/recovered data and roundtrip behavior instead.

**Deferral Note Status:**
- Not listed in deferral note (explicitly **out of scope**, not deferrable)
- **Governing Text:** `phase5-exit-criteria.md:27`

**Phase 5 Report Status:**
- Not claimed
- H5a DONE (1e-9/1e-6 acceptance retired)

**Decisions.md References:**
- **v1797096661 (L155-156):** Decision A authorizes H7 and H8 (full byte parity, no exception)
- **v1797096661 (L161-162):** Scopes zero-tolerance grep to verbatim file set
- **phase5-report.md (L17):** Records H5a DONE with "1e-9/1e-6 acceptance retired"

**Alignment:** ✅ **ALIGNED**
- Exit criteria says "explicitly out of scope"
- Deferral note says "Explicitly out of scope" (not deferrable — excluded)
- Phase 5 report shows not claimed
- No drift detected

---

### 5. Cross-Host Float-Decode Equality

**Exit Criteria (L27):**
> **Decode-side floating-point magnitude equality** and cross-host float-decode equality are explicitly out of scope. Require byte-exact framed/recovered data and roundtrip behavior instead.

**Deferral Note Status:**
- Not listed in deferral note (explicitly **out of scope**, not deferrable)
- **Governing Text:** `phase5-exit-criteria.md:27`

**Phase 5 Report Status:**
- Not claimed
- H5a DONE (1e-9/1e-6 acceptance retired)

**Decisions.md References:**
- **v1797096661 (L155-156):** Decision A authorizes H7 and H8 (full byte parity, no exception)
- **v1797096661 (L161-162):** Scopes zero-tolerance grep to verbatim file set
- **phase5-report.md (L17):** Records H5a DONE with "1e-9/1e-6 acceptance retired"

**Alignment:** ✅ **ALIGNED**
- Exit criteria says "explicitly out of scope"
- Deferral note says "Explicitly out of scope" (not deferrable — excluded)
- Phase 5 report shows not claimed
- No drift detected

---

### 6. Signal-Level 1 MiB Cases

**Exit Criteria (L28):**
> **Signal-level 1 MiB cases** are deferred; 1 MiB remains byte-layer only, while signal-level coverage is capped at 64 KiB in nightly testing.

**Deferral Note Status:**
- **Status:** **Deferred** (1 MiB is byte-layer only; signal-level capped at 64 KiB in nightly)
- **Conditions:** Requires widening the nightly 64 KiB signal-level cap; not a Phase 5 exit gate
- **Governing Text:** `phase5-exit-criteria.md:28`

**Phase 5 Report Status:**
- **H2:** DONE (72 tests pass, 0 ignored; all C0-C6 surfaces)
- **H8:** DONE (signal arrays bit-identical)
- No signal-level 1 MiB cases exist above the 64 KiB cap

**Decisions.md References:**
- **v1797096661 (L155-156):** Decision A authorizes H7 and H8 (full byte parity, no exception)
- **v1797096661 (L147-148):** R3 signal-level byte parity would have been deferred to Phase 6 as an exception (lost 5-2-1 vote)

**Alignment:** ✅ **ALIGNED**
- Exit criteria says "deferred"
- Deferral note says "Deferred" (byte-layer only, capped at 64 KiB)
- Phase 5 report shows H2 DONE, H8 DONE, no signal-level 1 MiB cases
- No drift detected

---

### 7. Local Green Matrix Execution Before Normalization Pin H5

**Exit Criteria (L29):**
> **Local green matrix execution before normalization pin H5 lands** is not acceptance; the plan allows the R3 test to remain red before H5, then requires it green for exit.

**Deferral Note Status:**
- Not listed in deferral note (not a deferral, just a plan constraint)
- **Governing Text:** `phase5-exit-criteria.md:29`

**Phase 5 Report Status:**
- Not claimed
- H2 DONE (72 tests pass, 0 ignored; all C0-C6 surfaces)
- H8 DONE (signal arrays bit-identical)

**Alignment:** ✅ **ALIGNED**
- Exit criteria says "not acceptance"
- Deferral note does not list it (correct, it's not a deferral)
- Phase 5 report shows not claimed
- No drift detected

---

## Cross-Reference with review-p5-deferrals-note-s24.md

**Verdict:** ✅ **APPROVED**

**Review Highlights:**
1. ✅ Criteria §22–28 align with the four summarized statuses
2. ✅ Note correctly flags the Mac Mini "OQ-6" cross-reference as erroneous
3. ✅ Agent37 criterion-14 citation correctly disambiguates phase5-rust-parity-plan.md from exit criteria criterion 14
4. ✅ H8/Decision A treatment is temporally sound (H8 DONE in phase5-report.md, ledger's E2 status is stale)
5. ✅ Cross-host byte-level acceptance and no-float-equality scope match the parity plan and Decision A
6. ✅ Checked cited decision entries and source line references, including zero-tolerance scope note
7. ✅ No material citation or status discrepancy found

**No drift detected.**

---

## Drift Analysis

### Deferral List Changes Over Time

| Item | s23 Note | s24 Note | Exit Criteria | Phase 5 Report | Drift? |
|------|----------|----------|---------------|----------------|--------|
| Agent37 determinism evidence | Deferred | **Deferred** | May be deferred | H3b DONE, H8 DONE, CI NOT RUN | ❌ No |
| Mac Mini parity run | Deferred | **Deferred / open exit item** | Optional only with authorization | No push, no remote run | ❌ No |
| Signal-level 1 MiB cases | Deferred | **Deferred** (byte-layer only) | Deferred | H2 DONE, H8 DONE | ❌ No |
| Cross-host float equality | Out of scope | **Explicitly out of scope** (excluded) | Explicitly out of scope | Not claimed | ❌ No |

### Status Changes

| Item | s23 Status | s24 Status | Current Status | Change |
|------|-----------|-----------|----------------|--------|
| Agent37 determinism evidence | Deferred | **Deferred** | **Deferred** (H3b DONE, H8 DONE, CI NOT RUN) | ❌ No change |
| Mac Mini parity run | Deferred | **Deferred / open exit item** | **Deferred / open exit item** (no push, no remote run) | ❌ No change |
| Signal-level 1 MiB cases | Deferred | **Deferred** (byte-layer only) | **Deferred** (H2 DONE, H8 DONE) | ❌ No change |
| Cross-host float equality | Out of scope | **Explicitly out of scope** (excluded) | **Explicitly out of scope** (not claimed) | ❌ No change |

---

## Risk Assessment

| Risk | Severity | Description | Impact |
|------|----------|-------------|--------|
| No drift detected | 🟢 LOW | Deferral list remains aligned with exit criteria | No impact |

---

## Recommendations

### Immediate

1. ✅ **No action required** — Deferral list is aligned with exit criteria and current status
2. ✅ **No drift detected** — All items remain consistent
3. ✅ **review-p5-deferrals-note-s24.md APPROVED** — No changes needed

### Optional

4. **Consider updating deferral note** (optional, not required):
   - Add "Cross-host hash equality involving Mac Mini" as a separate item for clarity
   - Add "Local green matrix execution before normalization pin H5 lands" as a separate item for clarity
   - Not required for correctness, but could improve documentation

---

## Conclusion

**All deferral items remain aligned** with the exit criteria and current status.

**Deferral List (4 items):**
1. ✅ Agent37 determinism evidence — **Deferred** (no remote record claimed)
2. ✅ Mac Mini parity run — **Deferred / open exit item**
3. ✅ Signal-level 1 MiB cases — **Deferred** (byte-layer only, capped at 64 KiB)
4. ✅ Cross-host float equality — **Explicitly out of scope** (excluded)

**Out-of-Scope Items (2 items):**
1. ✅ Decode-side floating-point magnitude equality — **Explicitly out of scope**
2. ✅ Cross-host float-decode equality — **Explicitly out of scope**

**Status:** ✅ **NO DRIFT**

**Alignment:** ✅ **FULLY ALIGNED** with exit criteria (L22-L29) and phase5-report.md (2026-12-13)

**Action Required:** None (deferral list is correct and complete)

---

## References

- **Review Verdict:** `plans/review-p5-deferrals-note-s24.md` (APPROVED)
- **Deferral Note:** `plans/work-p5-deferrals-note-s24.md` (session 24)
- **Exit Criteria:** `plans/phase5-exit-criteria.md` L22-L29 ("May be deferred")
- **Phase 5 Report:** `phase5-report.md` (2026-12-13)
- **Decisions.md:** D-009 (L73-75), D-015 (L101-102), D-016 (L104-105), v1797096661 (L155-156, L161-162)
- **Exception Ledger:** `plans/phase5-exception-ledger.md` L13 (E5)

---

## Final Verdict

**Deferral List Status:** ✅ **NO DRIFT**

**Alignment:** ✅ **FULLY ALIGNED** with exit criteria and current status

**Action Required:** None

**Report Date:** 2026-12-17
**Report Location:** `/home/node/work/memdio/plans/work-p5-deferrals-recheck-s24.md`
