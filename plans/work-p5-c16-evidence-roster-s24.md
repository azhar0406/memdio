# P5 criterion-16 evidence and work-file roster (session 24)

**Task:** list every criterion-16 evidence and work file (manual review, crosscheck, disposition,
options, completion, truncation) with size, stated verdict/status and review state, plus the open
blockers.
**Mode:** READ-ONLY. Nothing was edited except this file; no review, evidence, decision, plan or
Git object was touched; no test, build, benchmark, network call or git mutation.
**Capture:** 2026-12-17T09:57:51Z, branch `phase5-parity`, HEAD `4563094` (HEAD moves under concurrent
sessions — every figure here is derived from file bytes and `st_mtime`, not from HEAD).
**Scope rule:** every file matching `plans/*c16*` plus the primary evidence file
`phase5-results/c16-divergence-review.md`. Result: **32 files, 254,017 B, 3,715 lines** (24 work/evidence
files + 8 reviews). A repo-wide search found no other criterion-16 path (`git ls-files | grep -i
'c16\|criterion-16\|divergence'` outside `plans/` and `phase5-results/` is empty).

**Criterion 16 contract** (`plans/phase5-exit-criteria.md:20`): “No divergent shipped path or unapproved
exception remains. Proof: record manual code-path review and confirm every intentional deviation has an
approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**”

**Bottom line:** criterion 16 is **not met and not claimable** from this set. Every substantive file
states PENDING, BLOCKED or NOT READY; none states PASS. Of 8 reviews, 3 are APPROVED (completion plan,
decision options, truncation audit) and 5 are CHANGES_REQUESTED (crosscheck, disposition, truncation
repair plan, manual sync, truncation context). 16 of the 24 work/evidence files have no review at all,
including all four fixes written in response to the CHANGES_REQUESTED reviews.

---

## 1. Method, and how to read the table

- Sizes and line counts are byte-accurate (`len(bytes)`, `len(splitlines())`); `sha256` prefixes were
  taken for the 32 files (the primary evidence hash is quoted in §5).
- The status column **quotes or summarises the file's own words**; it is not this task's judgment.
  Nine files state no status line at all; their cells begin with `no explicit status —` and give the
  file's operative conclusion (e.g. a synopsis or a prep note). Everything after that marker is a
  reading of the file, not a field.
- "Review" is the matching `plans/review-<name>.md` (or, for reviews, itself). Verdicts are extracted
  with `Verdict\s*:?[\s*_]*([A-Z][A-Z_ ]{3,30})`; times are the review's `st_mtime` in UTC.
  `—` marks a review row; `**none**` means no review file exists at capture time.
- mtime is a filesystem timestamp, not authorship time; the tree is being written concurrently
  (§7). The roster is a point-in-time read, reproducible with the commands in §8 only while these
  mtimes hold.

## 2. Totals by category

| Category | Files | Bytes | Lines |
|---|---:|---:|---:|
| Primary evidence (divergence review) | 1 | 15,496 | 244 |
| Manual review | 3 | 13,420 | 104 |
| Crosscheck | 3 | 27,781 | 503 |
| Disposition | 3 | 31,348 | 383 |
| Disposition (ECC) | 4 | 46,439 | 681 |
| Options | 3 | 15,116 | 283 |
| Completion | 5 | 38,330 | 476 |
| Truncation | 8 | 57,684 | 932 |
| Supporting | 2 | 8,403 | 109 |
| **Total** | **32** | **254,017** | **3,715** |

Largest files: `work-p5-c16-truncation-repair-plan-fix-s24.md` (24,357 B / 426 L),
`work-p5-c16-crosscheck-s24.md` (19,010 B / 392 L), `work-p5-c16-completion-plan-s24.md`
(17,730 B / 283 L), `phase5-results/c16-divergence-review.md` (15,496 B / 244 L).

## 3. The roster

32 files, grouped by role: primary evidence, then manual review, crosscheck, disposition (incl. ECC),
options, completion, truncation and supporting notes. Within a group, order is alphabetical; size and
mtime are as captured at 09:57:51Z. Bare filenames live under `plans/`; only the first row is under
`phase5-results/` (written out in full).

| # | File | Category | Bytes / lines | mtime UTC | Status / verdict as recorded (file's own words, or marked summary) | Review (verdict, time UTC) |
|---|---|---|---|---|---|---|
| 1 | `phase5-results/c16-divergence-review.md` | Primary evidence | 15,496 / 244 | 04:28:24 | TRUNCATED — ends mid-D5 source ref (`#[`); no overall verdict; 4 identical copies | **none** |
| 2 | `review-work-p5-c16-manual-sync-s24.md` | Manual review | 2,481 / 13 | 09:55:59 | CHANGES_REQUESTED (09:55:59) | — |
| 3 | `work-p5-c16-manual-review-s24.md` | Manual review | 5,489 / 55 | 07:58:25 | NOT READY — C16 not satisfiable as recorded | **none** |
| 4 | `work-p5-c16-manual-sync-s24.md` | Manual review | 5,450 / 36 | 09:49:49 | no explicit status — PENDING / CHANGES | CHANGES_REQUESTED 09:55:59 |
| 5 | `review-p5-c16-crosscheck-s24.md` | Crosscheck | 3,577 / 14 | 08:11:40 | CHANGES_REQUESTED (08:11:40) | — |
| 6 | `work-p5-c16-crosscheck-fix-s24.md` | Crosscheck | 5,194 / 97 | 08:15:21 | **Current Status: PENDING** (fix of the 4 RCs; unreviewed) | **none** |
| 7 | `work-p5-c16-crosscheck-s24.md` | Crosscheck | 19,010 / 392 | 08:04:15 | C16 pending; deviation register overstated | CHANGES_REQUESTED 08:11:40 |
| 8 | `review-p5-c16-deviation-disposition-s24.md` | Disposition | 3,014 / 13 | 08:25:19 | CHANGES_REQUESTED (08:25:19) | — |
| 9 | `work-p5-c16-deviation-disposition-fix-s24.md` | Disposition | 13,175 / 228 | 08:31:21 | C16 BLOCKED — not PASS; D3-ECC demonstrated | **none** |
| 10 | `work-p5-c16-deviation-disposition-s24.md` | Disposition | 15,159 / 142 | 08:09:40 | no explicit status — C16 pending; D4 misstated (pre-fix) | CHANGES_REQUESTED 08:25:19 |
| 11 | `work-p5-c16-ecc-matrix-review-prep-s24.md` | Disposition (ECC) | 13,200 / 183 | 08:56:45 | no explicit status — Reviewer prep; insists C16 stay BLOCKED | **none** |
| 12 | `work-p5-c16-ecc-mismatch-audit-s24.md` | Disposition (ECC) | 13,149 / 211 | 08:31:07 | No decision taken; C16 blocked | **none** |
| 13 | `work-p5-c16-ecc-static-check-s24.md` | Disposition (ECC) | 8,936 / 123 | 09:49:52 | no explicit status — Static check only; runtime outputs unproved | **none** |
| 14 | `work-p5-c16-ecc-test-matrix-s24.md` | Disposition (ECC) | 11,154 / 164 | 08:52:07 | DRAFT; BLOCKED pending D3 decisions.md entry | **none** |
| 15 | `review-p5-c16-decision-options-s24.md` | Options | 2,394 / 18 | 09:28:15 | APPROVED (09:28:15) | — |
| 16 | `work-p5-c16-decision-options-note-s24.md` | Options | 3,643 / 59 | 09:40:59 | no explicit status — Neutral summary; no decision recorded | **none** |
| 17 | `work-p5-c16-decision-options-s24.md` | Options | 9,079 / 206 | 09:00:06 | Neutral O1/O2/O3; no choice; C16 PENDING | APPROVED 09:28:15 |
| 18 | `review-p5-c16-completion-plan-s24.md` | Completion | 4,272 / 57 | 09:14:00 | APPROVED (09:14:00) | — |
| 19 | `work-p5-c16-approved-ah-extract-s24.md` | Completion | 2,951 / 51 | 09:54:48 | Verbatim §A–§H extract; §F requires C16=PENDING | **none** |
| 20 | `work-p5-c16-blockers-map-s24.md` | Completion | 10,159 / 33 | 09:44:47 | Consolidates 5 blockers; C16 PENDING/BLOCKED | **none** |
| 21 | `work-p5-c16-completion-plan-s24.md` | Completion | 17,730 / 283 | 08:38:33 | §A–§H spec; C16 stays PENDING | APPROVED 09:14:00 |
| 22 | `work-p5-c16-user-brief-s24.md` | Completion | 3,218 / 52 | 09:52:41 | no explicit status — User decision brief; D3 unresolved | **none** |
| 23 | `review-p5-c16-truncation-audit-s24.md` | Truncation | 1,535 / 16 | 09:05:46 | APPROVED (09:05:46) | — |
| 24 | `review-p5-c16-truncation-repair-plan-s24.md` | Truncation | 2,570 / 13 | 09:51:39 | CHANGES_REQUESTED (09:51:39) | — |
| 25 | `review-work-p5-c16-truncation-context-s24.md` | Truncation | 1,773 / 14 | 09:53:03 | CHANGES_REQUESTED (09:53:03) | — |
| 26 | `work-p5-c16-truncation-audit-s24.md` | Truncation | 8,060 / 141 | 08:32:52 | C16 incomplete/pending; truncation proven | APPROVED 09:05:46 |
| 27 | `work-p5-c16-truncation-context-fix-s24.md` | Truncation | 9,202 / 138 | 09:54:51 | Fix of RC1/RC2; unreviewed | **none** |
| 28 | `work-p5-c16-truncation-context-s24.md` | Truncation | 7,205 / 121 | 09:48:21 | no explicit status — Companion context memo; 2 material omissions | CHANGES_REQUESTED 09:53:03 |
| 29 | `work-p5-c16-truncation-repair-plan-fix-s24.md` | Truncation | 24,357 / 426 | 09:55:14 | C16 stays PENDING; unreviewed | **none** |
| 30 | `work-p5-c16-truncation-repair-plan-s24.md` | Truncation | 2,982 / 63 | 09:41:24 | no explicit status — Repair plan; not the requested spec | CHANGES_REQUESTED 09:51:39 |
| 31 | `work-p5-c14-c16-crossref-s24.md` | Supporting | 1,074 / 7 | 08:14:42 | no explicit status — C14/C16 cross-reference pointer | **none** |
| 32 | `work-p5-c16-evidence-sync-s24.md` | Supporting | 7,329 / 102 | 08:41:26 | C16 BLOCKED (evidence-table sync) | **none** |

## 4. Review coverage

### 4.1 The eight reviews

| Review | Targets | Verdict | Time (UTC) | Required changes |
|---|---|---|---:|---:|
| `review-p5-c16-crosscheck-s24.md` | `work-p5-c16-crosscheck-s24.md` | CHANGES_REQUESTED | 08:11:40 | 4 |
| `review-p5-c16-deviation-disposition-s24.md` | `work-p5-c16-deviation-disposition-s24.md` | CHANGES_REQUESTED | 08:25:19 | 3 |
| `review-p5-c16-truncation-audit-s24.md` | `work-p5-c16-truncation-audit-s24.md` | APPROVED | 09:05:46 | 0 |
| `review-p5-c16-completion-plan-s24.md` | `work-p5-c16-completion-plan-s24.md` | APPROVED | 09:14:00 | 0 |
| `review-p5-c16-decision-options-s24.md` | `work-p5-c16-decision-options-s24.md` | APPROVED | 09:28:15 | 0 |
| `review-p5-c16-truncation-repair-plan-s24.md` | `work-p5-c16-truncation-repair-plan-s24.md` | CHANGES_REQUESTED | 09:51:39 | 3 |
| `review-work-p5-c16-truncation-context-s24.md` | `work-p5-c16-truncation-context-s24.md` | CHANGES_REQUESTED | 09:53:03 | 2 |
| `review-work-p5-c16-manual-sync-s24.md` | `work-p5-c16-manual-sync-s24.md` | CHANGES_REQUESTED | 09:55:59 | 3 |

Three APPROVED reviews approve **method artefacts only** — the completion-plan skeleton, the neutral
options draft and the truncation audit. None approves criterion 16 itself, and each says so: the
options review (Ruling: "the options are exactly fix (A) or approved exception (B)… Criterion 16 is
correctly the governing contract"), the completion-plan review (the plan "stays PENDING"), the audit
review (the evidence file is truncated).

### 4.2 The sixteen unreviewed work/evidence files

The four fixes of the CHANGES_REQUESTED findings, the analysis drafts and the supporting notes are
unreviewed at capture time:

| File | Written | Why unreviewed / what it is waiting for |
|---|---:|---|
| `phase5-results/c16-divergence-review.md` | 04:28:24 | primary evidence; cannot be "reviewed" while truncated — it is the object to repair |
| `work-p5-c16-manual-review-s24.md` | 07:58:25 | manual-review record; pre-dates the disposition fix (D3 open); no peer review |
| `work-p5-c16-crosscheck-fix-s24.md` | 08:15:21 | fix of `review-…-crosscheck` (4 RCs) — no review since |
| `work-p5-c16-deviation-disposition-fix-s24.md` | 08:31:21 | fix of `review-…-deviation-disposition` (3 RCs) — no review since |
| `work-p5-c16-ecc-mismatch-audit-s24.md` | 08:31:07 | ECC analysis draft |
| `work-p5-c16-evidence-sync-s24.md` | 08:41:26 | evidence-table sync draft |
| `work-p5-c16-ecc-test-matrix-s24.md` | 08:52:07 | DRAFT test matrix |
| `work-p5-c16-ecc-matrix-review-prep-s24.md` | 08:56:45 | reviewer prep note |
| `work-p5-c16-decision-options-note-s24.md` | 09:40:59 | summary of the approved options; no review |
| `work-p5-c16-ecc-static-check-s24.md` | 09:49:52 | static probe of the ECC paths; runtime unproved |
| `work-p5-c16-blockers-map-s24.md` | 09:44:47 | blocker consolidation; no review |
| `work-p5-c16-user-brief-s24.md` | 09:52:41 | user decision brief; no review |
| `work-p5-c16-truncation-context-fix-s24.md` | 09:54:51 | fix of `review-work-…-truncation-context` (2 RCs) — no review since |
| `work-p5-c16-approved-ah-extract-s24.md` | 09:54:48 | verbatim §A–§H extract; no review |
| `work-p5-c16-truncation-repair-plan-fix-s24.md` | 09:55:14 | fix of `review-…-truncation-repair-plan` (3 RCs) — no review since |
| `work-p5-c14-c16-crossref-s24.md` | 08:14:42 | C14/C16 pointer note |

**Consequence:** the four repairs exist only as unreviewed text. The CHANGES_REQUESTED verdicts of
08:11:40, 08:25:19, 09:51:39 and 09:53:03 are therefore still the last recorded verdicts on their
subjects, and `work-p5-c16-manual-sync-s24.md` was CHANGES_REQUESTED at 09:55:59 with no fix yet.

## 5. Open blockers

### 5.1 The five substantive blockers (from `work-p5-c16-blockers-map-s24.md:18–22`)

| # | Blocker | Evidence and exact references | What closes it |
|---|---|---|---|
| B1 | **Truncated primary divergence review** | `phase5-results/c16-divergence-review.md` is 15,496 B / 244 lines and ends mid-D5 at the source reference `` `memdia-rs/src/lib.rs:641-735` (`#[ `` — `sha256 f8c77bdc7f50f5ba…`; D5 appears only as a section heading (`:242`) with no body, no `## Summary`/`## Conclusion` and no overall verdict; **4 byte-identical copies** exist in `source-snapshot-s24/` and `source-snapshot-final-s24/` (nested twice) | author the companion completion required by `plans/work-p5-c16-completion-plan-s24.md`; never rewrite the pinned original |
| B2 | **D3-ECC: demonstrated fallback/native ECC mismatch** | `plans/work-p5-c16-deviation-disposition-fix-s24.md:29–40,201–210` — installed-pair valid partial-codeword discrepancy (37-byte example: 37 bytes in Python fallback, 5 in native) | code fix, or a user-approved `decisions.md` exception, plus a same-surface test |
| B3 | **D3: corrupt partial-block decision boundary** | `plans/work-p5-c16-decision-options-s24.md:126–152` — same-input CRC-valid frame with a short corrupt final RS block is unclassified; Rust `decode_bytes_with_header` behaviour unproven | independent full/partial test + disposition |
| B4 | **D1: retracted framing claim, inventory reconciliation open** | `plans/work-p5-c16-deviation-disposition-fix-s24.md:169–179,201–206` — retraction proves both paths frame zlib+RS+header, not that all bytes/edge cases match; stale page headings remain | reconcile the register/record, not just the claim |
| B5 | **D5: PyO3/export and shipped-scope decision** | `plans/work-p5-c16-deviation-disposition-fix-s24.md:183–197,201–210` — test references are definitions only, not an executed run; API-surface asymmetry unclassified | classify export asymmetry as shipped divergence or out-of-scope, with evidence |

### 5.2 Governance and record blockers

| # | Blocker | Evidence |
|---|---|---|
| G1 | **No user decision on the C16 route (O1 fix vs O2 approved exception)** | `plans/work-p5-c16-decision-options-s24.md` (neutral, no choice; APPROVED 09:28:15); `plans/work-p5-c16-user-brief-s24.md:52` — “User intervention is required to select between O1 (Code Change) and O2 (Exception Acceptance)”; `plans/work-p5-c16-decision-options-note-s24.md:23` — the option “is not itself C16 approval” |
| G2 | **No C16 exception entry in `decisions.md`** | verified read of `decisions.md` (206 lines): the C16-adjacent content is the Phase-0/E6 rulings (D-007/D-009, E3=B), not a criterion-16 deviation exception; `plans/work-p5-c16-evidence-sync-s24.md:18` records “D3 approved entry in decisions.md \| ❌ MISSING \| **CRITICAL RISK** — blocks criterion 16” |
| G3 | **Stale exception ledger** | `plans/phase5-exception-ledger.md` (mtime 2026-12-16T12:49:57Z) says E2 is “**OPEN** … `dsp.rs`/`lib.rs` still call libm … no shared polynomial … H8 has not landed” (`:10`, `:18`), while `memdio-rs/src/dsp.rs:109–135` defines `sincos_poly`/`poly_sin`/`poly_cos` and `memdio/core/encoder.py:43` defines `_sincos_poly` (imported at `memdio/core/multichannel.py:28`). `review-work-p5-c16-truncation-context-s24.md` RC2 already requires this reconciliation; it is **not yet done** |
| G4 | **Five open CHANGES_REQUESTED reviews, four unreviewed fixes** | §4.1 and §4.2; `review-work-p5-c16-manual-sync-s24.md` (09:55:59) still has no fix at all |
| G5 | **Four identical copies of the truncated evidence** | `sha256 f8c77bdc…` identical at `phase5-results/c16-divergence-review.md`, `phase5-results/source-snapshot-s24/tree/…`, `phase5-results/source-snapshot-final-s24/tree/…` and the nested `source-snapshot-final-s24/tree/source-snapshot-s24/tree/…`. Any repair must be additive (companion file); the copies must not be silently rewritten |

### 5.3 Secondary contradiction to be settled by an authorized reviewer, not here

The exception ledger's E2 row and the manual review disagree on what is closed. Source inspection
during this roster shows **both** statements are partly right and neither is a clean proof:

- synthesis paths use the shared polynomial — `memdio-rs/src/dsp.rs:142` (`poly_cos` window) and
  `:258` (`poly_sin` tone synthesis), matching `memdio/core/multichannel.py:200–210` (`_sincos_poly`);
- the Rust FFT butterfly still computes its twiddles with libm — `memdio-rs/src/dsp.rs:174–175`
  (`ang.cos()` / `ang.sin()`) — while the Python encoder uses `np.fft.rfft`
  (`memdio/core/encoder.py:136,272`; `memdio/core/multichannel.py:253`), so that path has no
  manual-twiddle counterpart to compare against.

So E2's "H8 has not landed" is stale as a whole-ledger statement, and "E2 CLOSED" is not established
by the source scan either. This roster records the discrepancy with line references and takes no
position (B2/B5 remain the decisive blockers).

## 6. What is and is not established

**Established by this roster (file bytes, checked):** the file inventory and sizes; the stated
statuses; the review verdicts and times; the 16 unreviewed work files; the truncated evidence's end
position, hash and four copies; the absence of a criterion-16 exception in `decisions.md`; the
exception ledger's staleness; the five blockers in §5.1.

**Not established:** that any file's stated finding is correct (B2's ECC example, B4's retraction,
B5's scope call are quoted, not re-run); that the passage of any review implies criterion-16 progress;
that an APPROVED review of a plan/options/audit artefact is an approval of criterion 16 — each of the
three approved reviews treats criterion 16 as still open.

**Not done:** no review written, no evidence repaired, no decision recorded, no option selected, no
test or command re-run, no git operation. The truncated evidence was not opened for write, and the
four copies are untouched.

## 7. Drift and limits

The tree moved during the scan: `HEAD` advanced `6a8e587` (09:53:24Z) → `4563094` (09:57:46Z), and
`plans/work-p5-c16-truncation-repair-plan-fix-s24.md` (09:55:14), `work-p5-c16-truncation-context-fix-s24.md`
(09:54:51), `work-p5-c16-approved-ah-extract-s24.md` (09:54:48) and `review-work-p5-c16-manual-sync-s24.md`
(09:55:59) appeared within minutes of the first pass. A later scan may list more files and different
mtimes; the inventory is reproducible only with the §8 commands and the stated capture time.

## 8. Reproduction

```bash
cd /home/node/work/memdio
# inventory + sizes + mtimes + hashes
python3 - <<'PY'
import pathlib, hashlib, datetime
files = sorted(set(pathlib.Path('plans').glob('*c16*')) | {pathlib.Path('phase5-results/c16-divergence-review.md')})
for p in files:
    b = p.read_bytes()
    print(len(b), len(b.splitlines()), datetime.datetime.utcfromtimestamp(p.stat().st_mtime).strftime('%H:%M:%S'),
          hashlib.sha256(b).hexdigest()[:12], p)
PY
# review verdicts
grep -l '^# Review' plans/review-*c16*.md | xargs grep -H -m1 'Verdict'
# truncation and copies
tail -c 40 phase5-results/c16-divergence-review.md | od -c
sha256sum $(find phase5-results -name c16-divergence-review.md)
# exception ledger staleness
sed -n '10p;18p' plans/phase5-exception-ledger.md
grep -n 'sincos_poly\|poly_sin\|poly_cos' memdio-rs/src/dsp.rs | head
```

*Read-only; this file is the only write. No review, evidence, decision, plan, source or Git object was
modified; no test, build, benchmark or network call was made.*
