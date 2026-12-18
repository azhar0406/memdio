# P5 criterion 11 — verification of the s26 approval-status report's claims (latest facts)

**Task:** verify the claims in `plans/work-p5-c11-approval-status-s26.md` against live files and
write the corrected/confirmed facts.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no build or benchmark. The single `grep` named by the criterion was re-run read-only
(no side effects).
**Capture:** 2026-12-17T14:24–14:25Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`; ~527 untracked plan/review files at capture.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `plan :N` =
`plans/phase5-ci-evidence-plan.md`; `INDEX :N` = `phase5-results/INDEX.md`; `map :N` =
`plans/work-p5-evidence-map-s26.md`; `path :N` = `plans/work-p5-exit-path-s26.md`; `c11rep :N` =
`plans/work-p5-c11-approval-status-s26.md`; `table :N` = `plans/work-p5-exit-table-s26.md`.

---

## 0. Bottom line

**The C11 report's substantive claims hold.** Criterion 11 is still **CONDITIONAL / UNVERIFIED**,
not re-approved: the ECC grep is a live PASS (exit 0, zero matches), the parity condition it was
conditioned on now has APPROVED C4–C8 reviews, and no review has re-issued the criterion verdict.
Two qualifications are worth recording: C7's approval is **narrow and predates its evidence file**,
and the label **"G6" is used for two different things** in the sources the report cites.

| Claim (`c11rep`) | Live check | Result |
|---|---|---|
| Criterion 11 = inverted ECC grep exits 0 **and** parity tests above pass; local-only | `exit :15` | **VERIFIED** (quoted accurately) |
| Evidence `c11-no-conditional-ecc-grep.txt`: 399 B, 9 lines, sha256 `8c002f6e…3ad11e`, tracked blob `004f8a8`, full header, `Exit code: 0`, empty output | `stat`, `wc`, `sha256sum`, `git ls-files -s`, `cat` | **VERIFIED** |
| Command still exits 0 at HEAD (`work-p5-c11-conditional-s26.md:7–12`) | independently re-ran `bash -c "! grep -n 'except ImportError' memdio/core/encoder.py"` → exit 0; raw match count 0 | **VERIFIED** |
| `INDEX :21` marks the evidence PRESENT (presence only) | `sed -n '21p' INDEX.md` | **VERIFIED** |
| Exit table says "PASS (local) — condition met, not re-approved" and "no review has re-issued C11" | `table :77`, `:100`, `:202–213` | **VERIFIED** (quoted accurately) |
| C4–C8 reviews APPROVED | `review-p5-c4-evidence-s24.md:3`, `c5-evidence:3`, `c6-evidence:3`, `c7-mapping-verify-s23:3`, `c8-ready-check-fix4-s24:3` | **VERIFIED**, with the C7 qualification in §4 |
| Latest C11-named review by recency: `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` CR, 14:06:43Z, required change is the C15 set-check | review text `:3–13` | **VERIFIED** |
| Remaining review-table verdicts/mtimes (three CR, two APPROVED, one BLOCKED) | `stat` + verdict lines | **VERIFIED** |
| No re-issued C11 approval exists | grep of all C11-named reviews; no APPROVED after 07:44:44Z | **VERIFIED** |
| "Supporting G6 greps pass" | `review-work-p5-c9-c10-c11-c15-recheck-s25.md` §1–§4; c9/c10/c11/c15 evidence grep results | **VERIFIED**, with the G6 label ambiguity in §5 |
| `work-p5-c11-evidence-claims-s26.md:1–5,29–31` verifies 15 facts and is not a verdict | read `:1–9,27–33` | **VERIFIED** (it self-labels "Approved", which is not a review verdict) |

---

## 1. Criterion and evidence

- **Text** (`exit :15`): "No conditional ECC wire-format path remains. Proof: `! grep -n 'except
  ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**" The report
  states both halves and the local-only scope correctly.
- **Evidence** `phase5-results/c11-no-conditional-ecc-grep.txt`: 399 B, 9 newline-terminated lines,
  `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`, tracked blob `004f8a83`,
  mtime 2026-12-16 18:45:20Z. Lines 1–5 give the exact command, grep 3.8 / bash 5.2.15, Debian 12 /
  Linux 7.0.0-38, and UTC 2026-12-16T18:45:09Z; line 7 records `Exit code: 0`; line 9 records
  "(no output — empty match set)".
- **Independent re-run at HEAD:** the negated grep exits **0**, and the raw (unnegated) grep returns
  **0** matching lines. So the grep component is a live PASS.
- **INDEX** `:21`: "No conditional ECC path | `c11-no-conditional-ecc-grep.txt` + pointer to c4 |
  **PRESENT** | |" — presence, not a criterion verdict, exactly as the report says.
- **Plan row** (`plan :35`) requires the grep evidence plus pairing with the parity evidence; the
  report's insistence that "parity tests above pass" is a second, separate condition is correct.

---

## 2. What the report says about approval, verified

- **`table :77`:** "11 | No conditional ECC path | **PASS (local) — condition met, not
  re-approved** | … | `review-p5-c10-c11-c15-verify-fix-s24.md` APPROVED **conditionally** …;
  `review-p5-c10-c11-status-recheck-fix-s24.md` CHANGES_REQUESTED (same condition)".
- **`table :100`:** C11 = "CONDITIONAL"; "C4-C8 are now approved (see #4-#8), so the stated
  condition is met, but no review has re-issued C11."
- **`table :202–213` (gap G6):** "C11: no re-issued approval after its condition was met"; the
  demanded evidence now exists and is approved, listing `review-p5-c4-evidence-s24.md`,
  `review-p5-c5-evidence-s24.md`, `review-p5-c6-evidence-s24.md`,
  `review-p5-c7-mapping-verify-s23.md`, `review-p5-c8-ready-check-fix4-s24.md`; "the G6 greps pass
  live (`plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §1-§4)"; closing condition is one review note
  that the condition is satisfied, or an accepted documentation decision.
- **`work-p5-c11-conditional-s26.md` (13:53:58Z, 2,508 B):** re-verifies the marker live (399 B,
  same SHA-256, tracked clean), re-runs the command (exit 0, zero matches), and states C11 is still
  CONDITIONAL pending a re-issuing review. The report's reliance on it is sound, with the caveat
  that this doc is itself unreviewed (as it says).

**No later re-issue.** The C11-named review set ends at 14:06:43Z; every C11-named verdict after the
07:44:44Z conditional approval is CHANGES_REQUESTED, and none approves a criterion-level C11 PASS.
The report's core conclusion — do not convert "condition met" into "approved" — is correct.

---

## 3. Review verdicts (all verified)

| Review | mtime (UTC) | Verdict | Verified content |
|---|---|---|---|
| `review-p5-c11-test-evidence-s24.md` | 07:54:11 | **BLOCKED** | requested artifact absent at that capture |
| `review-p5-c11-evidence-inventory-s24.md` | 08:20:52 | **APPROVED** | inventory accurate/honestly scoped; no C11 PASS claim |
| `review-p5-c10-c11-status-recheck-s24.md` | 08:26:54 | **CHANGES_REQUESTED** | recheck errors; C10 verdict reproduced |
| `review-p5-c10-c11-status-recheck-fix-s24.md` | 09:06:42 | **CHANGES_REQUESTED** | narrows rerun need to C4–C8 + G6 greps; keep C11 conditional |
| `review-work-p5-c11-interpretation-crosscheck-s24.md` | 10:01:14 | **CHANGES_REQUESTED** | accepts conditional status/G1–G6; corrects c8 triggers |
| `review-work-p5-c11-conditional-check-s25.md` | 12:56:00 | **CHANGES_REQUESTED** | 6 corrections: HEAD, evidence mtime, tree-clean, INDEX citation, section citation, header wording |
| `review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` | 14:06:43 | **CHANGES_REQUESTED** | single required change is C15 set-check error-awareness; C11 conditional corrections accepted |

The report's table matches these verdicts and mtimes. Its note that the 14:06:43Z review is the
latest C11-named review and that its required change concerns the **C15** set check is accurate
(`review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md:7–13,27–33`).

---

## 4. Qualification: C7's approval is narrow and predates its evidence file

`table :208–210` and `c11rep` both count C7 among the approved conditions. The verdict is real but
scoped: `review-p5-c7-mapping-verify-s23.md:3` (04:27:17Z) is "**APPROVED for the narrow
collection, selector, naming, and provenance verification**" — and 04:27 predates
`phase5-results/c7-optout-leg-s24.txt` (mtime 06:51:07Z). So "the C4–C8 reviews are approved" is
literally true (each has an APPROVED review) but the C7 leg rests on a narrow, pre-evidence review.
`map :134–135` records C7 as one of the criteria without a binding approval. This does not change
the C11 conclusion (needing a re-issued C11 verdict), but it weakens the phrase "condition met" if
read as "all five parity legs are bound".

---

## 5. Ambiguity the report reproduces: two different "G6" labels

- In `plans/work-p5-c11-test-evidence-s24.md:176`, **G6** is the gap "c9/c10/c11 grep captures
  re-dated to the frozen state"; `table :207/:211` uses "the G6 greps pass live" in that sense.
- In `table :202`, **G6** is the exit-table gap "C11: no re-issued approval after its condition was
  met".
  `c11rep` uses both in adjacent paragraphs ("the supporting G6 greps pass" and "leaves G6 open
  specifically because no C11 verdict has been re-issued"). Both statements are individually true of
  their own G6, but a reader can conflate them. This is a source-document labelling collision, not a
  false claim; the corrected reading is: the c9/c10/c11/c15 greps pass, and separately the C11
  approval gap (also labelled G6) remains open.

---

## 6. Corrected/confirmed status statement

- **ECC-grep component:** PASS — recorded exit 0/empty match set, independently re-run exit 0 with
  0 matches at HEAD.
- **Parity condition:** substantially met on disk — C4, C5, C6, C8 have APPROVED evidence reviews;
  C7 has a narrow APPROVED verification that predates its evidence file. No single document records
  the condition as closed for C11.
- **Criterion-level approval:** **none re-issued.** C11 remains CONDITIONAL / UNVERIFIED. The
  closing options remain as `table :213` states: one review note that the condition is satisfied, or
  an accepted documentation decision to treat the C11 row as PASS on the strength of the C4–C8
  approvals.
- **Document status:** `work-p5-c11-approval-status-s26.md` (14:19Z, 5,829 B) is itself unreviewed;
  this verification confirms its claims and records the two qualifications above.

---

## 7. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test execution, no
build, no benchmark. Sizes/hashes/mtimes came from `stat`, `sha256sum`, `git ls-files`, `git log`;
the criterion grep was re-run read-only; quotes were read at the cited lines.

Caveats: (a) the worktree is shared and its untracked set moves (about 527 at capture); (b) the C11
"condition met" reading depends on how C7's narrow approval is weighted — the report and the exit
table both count it, this verification records the scope rather than re-deciding it; (c) the "G6"
collision in §5 is inherited from the exit table and the C11 inventory, not introduced by the C11
report.
