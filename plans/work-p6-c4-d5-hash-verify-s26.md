# P6-C4 D5 Block Hash Verify (s26)

**Task:** Verify the D5 block hash and anchors from `plans/work-p6-c4-addendum-hash-s26.md` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:1xZ UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Block hash (live)

I extracted the D5 supersession fenced block from each of the three sources and hashed the 14 content lines joined with `\n` plus a trailing newline:

| Source | 14-line block | lines | bytes | SHA-256 |
|---|---|--:|--:|---|
| `plans/phase6-c4-execution-checklist-fix-s24.md` | present | 14 | 1,360 | `d31c9daebd1f17012da1959f692169e88bc337b193102762373deb4762d562dd` |
| `plans/phase6-c4-prep-s23.md` | present | 14 | 1,360 | same |
| `plans/work-phase6-c4-addendum-draft-s23.md` | present | 14 | 1,360 | same |

Recorded value `d31c9dae…62dd`: **MATCH**, all three sources byte-identical, one distinct hash.

Caveat: the marker `D5 supersession` appears in several fenced blocks in these files (2 in the checklist, 3 in prep, 2 in the draft). The verified hash belongs to the 14-line/1,360 B block only; other blocks have different hashes (e.g. 69 lines `13bcb731…`, 71 lines `4cce7e88…`, 1-line blocks `50f705b9…`). An extractor must select the 14-line block explicitly.

## 2. Anchors (live)

| # | Anchor | Expected | Live |
|---|---|---|---|
| A | `plans/phase-plan.md` `READY, NOT DELETED` | L55 | L55 (only) ✓ |
| B | `plans/phase-plan.md` whole-word `D5` | {55, 63, 75, 86} | 55, 63, 75, 86 ✓ |
| C | L55 / L63 / L86 content | duplicates / delete-item / work-order step | all three present ✓ |
| D | `decisions.md` D-006 L44–47 | heading L44 | heading at L44, body L45–47 (superseded artifacts moved, not deleted) ✓ |
| E | `status.md` L159 | D5 DONE table row | present: D5 delete 3 duplicate root files, DONE, root files absent ✓ |
| F | `plans/stale-claims-recheck.md` D5 title | present | L76 `### 4. D5 Deletion Status — ACTIVE` ✓ |
| G | `plans/phase6-ops-docs.md` L101 / L126 | present | both present ✓ |

All 7 anchors resolve; no drift.

## 3. Verdict

Confirmed: block hash `d31c9dae…62dd` (14 lines / 1,360 B) reproduces identically in all three sources, and all seven anchors resolve live. The only qualification is that the block must be selected by its 14-line content, since the marker string occurs in other fenced blocks too.
