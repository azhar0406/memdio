# P5-C4-APPROVAL-STATUS-CHECK-S26 — work-p5-c4-approval-status-s26.md claims, live verification

**Task:** Verify the claims in `plans/work-p5-c4-approval-status-s26.md` against the live files.
**Mode:** READ-ONLY. Only this file is written. No source edits, no git mutations, no network,
no test/build/benchmark run (evidence files are static records; nothing executed).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. Criterion-4 evidence (the two local legs)

| Claim | Live | Match |
|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` = **2,818 B / 34 L** | `wc -lc` ⇒ **34 L / 2,818 B**; sha `8787971e98844e41…` | ✓ |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` = **2,817 B / 34 L** | `wc -lc` ⇒ **34 L / 2,817 B**; sha `8d94c63ba0a6a146…` | ✓ |
| RUST0: L20 12 dots `[100%]`; L21 `12 passed in 14.66s`; L23 `Exit code: 0`; L25 `PASS. 12 passed / 0 failed / 0 skipped / 0 errored` | L20 = 12 dots + `[100%]`; L21 exact; L23 exact; L25 exact | ✓ |
| RUST1: L21 `12 passed in 9.34s` | L21 exact | ✓ |
| External pin: snapshot manifest `source-snapshot-final-s24` (identity `faa149c6…`, manifest `b3944c7e…`) lists both with exact size/sha; **not** written in the headers | pin grep over both evidence files: `HEAD=0, commit=0, snapshot=0, sha256=0, hash=0` (each file), `norm pin=1` (normalization pin string only) ⇒ **no header pin** in either leg | ✓ |

The two legs are the live `2,818 / 2,817 B` pair (total 5,635 B); the source's §2 measurement
reproduces byte-for-byte.

## 2. Review verdicts (all six on-disk C4 reviews)

| Review | Claimed verdict / time | Live verdict | Live mtime | Match |
|---|---|---|---|---|
| `review-p5-c4-evidence-s24.md` | APPROVED, 06:51 | **APPROVED** | 2026-12-17 06:51:34 | ✓ |
| `review-work-p5-c4-recheck-s25.md` | CHANGES_REQUESTED, 13:05:59 | **CHANGES_REQUESTED** | 2026-12-17 13:05:59 | ✓ |
| `review-work-p5-c4567-recheck-s26.md` | CHANGES_REQUESTED, 13:44:27 | **CHANGES_REQUESTED** | 2026-12-17 13:44:27 | ✓ |
| `review-work-p5-c4-recheck-fix-s25.md` | APPROVED, 14:08:01 | **APPROVED** | 2026-12-17 14:08:01 | ✓ |
| `review-work-p5-c4-files-s26.md` | APPROVED, 14:10:42 | **APPROVED** | 2026-12-17 14:10:42 | ✓ |
| `review-p5-c4-c7-mapping-s23.md` | CHANGES_REQUESTED, 03:51:46 | **CHANGES_REQUESTED** | 2026-12-17 03:51:46 | ✓ |

**6/6 verdicts and 6/6 timestamps reproduce exactly** (verdict line = the `**Verdict:**` line of
each file; mtime = the file's on-disk timestamp).

## 3. Unreviewed reports (six names) — absence confirmed

All six claimed-unreviewed reports exist on disk but have **no matching review file**:
`review-work-p5-c4567-recheck-fix-s26.md`, `review-work-p5-c4-pins-s26.md`,
`review-work-p5-c4-headers-s26.md`, `review-work-p5-c4-header-lines-s26.md`,
`review-work-p5-c4-evidence-header-s26.md`, `review-work-p5-c4-header-compliance-s26.md` ⇒
all **absent** from `plans/`. ✓

The report-inventory timestamps (§4 of the source) match the live mtimes:
`work-p5-c4-evidence-s24.md` 04:36, `work-p5-c4-recheck-s25.md` 11:48, `work-p5-c4-recheck-fix-s25.md`
13:13, `work-p5-c4567-recheck-s26.md` 13:03, `work-p5-c4567-recheck-fix-s26.md` 13:55,
`work-p5-c4-files-s26.md` 13:16, `work-p5-c4-headers-s26.md` 13:03, `work-p5-c4-evidence-header-s26.md`
13:59, `work-p5-c4-header-lines-s26.md` 14:06, `work-p5-c4-header-compliance-s26.md` 14:06,
`work-p5-c4-pins-s26.md` 14:10. ✓

## 4. Defect claims (D1–D4) — live-confirmed

- **D1 (wrong sizes 2,835 B):** `work-p5-c4-evidence-header-s26.md` contains `2,835` in **5**
  places; `work-p5-c4-header-lines-s26.md` in **3** — while the live sizes are 2,818 / 2,817
  (total 5,635, not 5,670). The D1 defect is real. ✓
- **D2–D4:** `work-p5-c4-pins-s26.md` carries the D2 (false missing-tool-version gap),
  D4 (HEAD-pin-not-required) and the D1/D3 size/field-count defects in its §5–§7 defect log
  (the file's section headings confirm the D1–D4 structure; pin-absence conclusion itself
  correct). ✓
- **Pin absence (the one confirmed conclusion):** 0 hits for HEAD/commit/snapshot/sha256/hash in
  both evidence files, only the `norm pin` (normalization) string; the pins live in the snapshot
  manifest, not the headers. ✓

## 5. Bottom line (reproduced)

Criterion 4 = **PASS (local, Debian py3.11)** with an **APPROVED** local-evidence review
(`review-p5-c4-evidence-s24.md`, 06:51:34Z). The recheck correction (s25) and the file inventory
(s26) are **APPROVED**; the C4–C7 recheck review and the c4-c7 mapping review are
**CHANGES_REQUESTED**; the six s26 header/pin reports are **unreviewed**. Provenance is
source-bound to `64fae9b` (no `e1b9066` rerun — gap G8). No claim in the source report is stale.

## Conclusion

All verifiable claims in `work-p5-c4-approval-status-s26.md` reproduce live: the two evidence
files (2,818/2,817 B, 34 L each) with their exact result lines (12 passed / exit 0 / PASS
summary); the six review verdicts and timestamps (6/6); the six unreviewed reports (all their
review files absent); the report-inventory mtimes; and the D1–D4 defect claims (D1's 2,835 B
sizes present in the two named reports; pin absence confirmed by direct grep). **0 defects found
in the source report.** The criterion-4 approval status is exactly as recorded.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no test/build/benchmark run.*