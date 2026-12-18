# WORK — C11 header facts verified live (session 26, read-only)

**Task:** verify the C11 header facts in `plans/work-p5-c11-header-s26.md` against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. The recorded grep was re-run (no side effects) as the note itself did. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Claim-by-claim

| # | Claim (s26 note) | Live check | Verdict |
|---|---|---|---|
| 1 | Evidence file is 9 lines, 399 B, sha256 `8c002f6e…3ad11e` | `wc -l -c` → 9 / 399; `sha256sum` → `8c002f6e…3ad11e` | ✅ |
| 2 | Git-tracked and clean | `git ls-files` lists it; `git status --porcelain` empty | ✅ |
| 3 | Snapshot copy byte-identical | `cmp` against `source-snapshot-final-s24/tree/…` passes | ✅ |
| 4 | Requirement: command, tool version, host OS, UTC must lead the file (`phase5-ci-evidence-plan.md:73–75`) | the three lines say exactly that | ✅ |
| 5 | L1–2 command, L3 tool version, L4 host OS, L5 UTC timestamp | `cat -n` shows exactly that, blank L6, exit/output L7–L9 | ✅ |
| 6 | Compliant per `work-p5-evidence-header-audit-final-fix2-s24.md:78` | line reads "Compliant · L1–2 · L3 · L4 · L5 · Body L7" for this file | ✅ |
| 7 | PASS 4/4 per `work-p5-evidence-fields-leading-check-s24.md:103` | line reads `PASS 4/4` with the same positions | ✅ |
| 8 | "One of only four files passing the strict L1–5 check" (`:283`) | line reads "17 in-scope files; 4 PASS (c7, c9, c10, c11); 13 FAIL" | ✅ |
| 9 | Exit marker L7 `Exit code: 0 (expected: inverted grep found no matches)` | L7 is exactly that line; L8 `Output:`, L9 `(no output — empty match set)` | ✅ |
| 10 | Re-run gives empty stdout/stderr and exit 0 | `bash -c "! grep -n 'except ImportError' memdio/core/encoder.py"` → exit 0, no output | ✅ |
| 11 | Positive control exits 1 | direct `grep` → exit 1, no matches | ✅ |
| 12 | Tool versions reproduce: GNU grep 3.8, bash 5.2.15(1) | live `grep --version` / `bash --version` match L3 exactly | ✅ |
| 13 | 5/6 under the six-field test, missing snapshot identity (`work-p5-evidence-header-audit-final-fix-s24.md:111`) | line reads "5/6 · Missing snapshot identity"; no HEAD/manifest line in the file | ✅ |
| 14 | F6 caveat: c9/c10/c11 pass on form only (`fields-leading-check-s24.md:186–189`) | the F6 paragraph says exactly that and disclaims command correctness/exit validity/output adequacy | ✅ |
| 15 | `memdio/core/encoder.py:174–183` applies ECC unconditionally with a hard `reedsolo` dependency | lines 174–183 contain that comment and `from memdio.core.ecc import ReedSolomonECC` | ✅ |

## 2. Result

All 15 checkable facts reproduce exactly: file size/hash/tracking, the four leading header fields at L1–L5, the exit marker at L7 with a live corroborating re-run, the tool versions, the 5/6 snapshot-identity classification, and the form-only caveat. No defect.

## 3. Commands used (read-only)

```bash
wc -l -c phase5-results/c11-no-conditional-ecc-grep.txt; sha256sum <same>
git ls-files / git status --porcelain -- <same>; cmp <same> phase5-results/source-snapshot-final-s24/tree/<same>
cat -n phase5-results/c11-no-conditional-ecc-grep.txt
grep --version; bash --version; uname -sr
bash -c "! grep -n 'except ImportError' memdio/core/encoder.py"
sed -n '73,75p' plans/phase5-ci-evidence-plan.md; sed -n '78p' plans/work-p5-evidence-header-audit-final-fix2-s24.md
sed -n '103p;186,189p;283p' plans/work-p5-evidence-fields-leading-check-s24.md
sed -n '111p' plans/work-p5-evidence-header-audit-final-fix-s24.md; sed -n '174,183p' memdio/core/encoder.py
```

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p5-c11-header-facts-s26.md` | created (this report) |
