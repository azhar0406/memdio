# P5-C11 Evidence Claims Verify (s26)

**Task:** Verify the claims in `plans/work-p5-c11-header-facts-s26.md` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark (the recorded grep was re-run; no side effects). Only this report written.
**Capture:** 2026-12-17T14:12:08Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).

## 1. Claim-by-claim

Evidence file `phase5-results/c11-no-conditional-ecc-grep.txt`:

| # | Claim | Live | Match |
|---|---||---|:---:|
| 1 | 9 lines, 399 B, sha256 `8c002f6e…3ad11e` | `wc -l -c` → 9 / 399; sha256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | YES |
| 2 | Tracked and clean | `git ls-files` lists it; `git status --porcelain` empty | YES |
| 3 | Snapshot copy byte-identical | `cmp` against `source-snapshot-final-s24/tree/…` passes | YES |
| 4 | Header fields must lead the file (`phase5-ci-evidence-plan.md:73–75`) | lines 73–75 say exactly that | YES |
| 5 | L1–2 command, L3 tool, L4 host, L5 UTC, blank L6, L7–9 exit/output | `cat -n` matches exactly | YES |
| 6 | Compliant per `work-p5-evidence-header-audit-final-fix2-s24.md:78` | "Compliant · L1–2 · L3 · L4 · L5 · Body L7" | YES |
| 7 | PASS 4/4 per `work-p5-evidence-fields-leading-check-s24.md:103` | "PASS 4/4" with the same positions | YES |
| 8 | One of 4 passing L1–5 (`:283`) | "17 in-scope files; 4 PASS (c7, c9, c10, c11), 13 FAIL" | YES |
| 9 | L7 exit marker, L8 `Output:`, L9 empty match set | exact | YES |
| 10 | Re-run empty output, exit 0 | `bash -c "! grep -n 'except ImportError' memdio/core/encoder.py"` → rc 0, no output | YES |
| 11 | Positive control exits 1 | direct `grep` → rc 1, no matches | YES |
| 12 | GNU grep 3.8, bash 5.2.15(1) | live `grep --version` / `bash --version` match L3 | YES |
| 13 | 5/6, missing snapshot identity (`…audit-final-fix-s24.md:111`) | "5/6 · Missing snapshot identity"; no HEAD/manifest line in file | YES |
| 14 | F6 caveat: form-only (`…fields-leading-check-s24.md:186–189`) | paragraph says exactly that and disclaims command correctness/exit validity/output adequacy | YES |
| 15 | `memdio/core/encoder.py:174–183` unconditional ECC, hard `reedsolo` dep | comment block plus `from memdio.core.ecc import ReedSolomonECC` (at :180) within 174–183 | YES |

## 2. Verdict

**Approved.** All 15 checkable facts in `work-p5-c11-header-facts-s26.md` reproduce exactly live at HEAD `e1b9066`: file size/hash/tracking/snapshot identity, the four leading header fields, the L7 exit marker corroborated by a live re-run (rc 0; direct grep rc 1), tool versions, the 5/6 classification, the F6 form-only caveat and the encoder ECC block. No defect.
