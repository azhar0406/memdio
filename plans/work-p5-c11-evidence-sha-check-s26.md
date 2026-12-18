# P5-C11 Evidence SHA Check (s26)

**Task:** Verify the claims in `plans/work-p5-c11-evidence-sha-s26.md` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:31:12Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).

## 1. Claim-by-claim against `phase5-results/c11-no-conditional-ecc-grep.txt`

| Claim | Live | Match |
|---|---|:---:|
| File exists | present, tracked, `git status --porcelain` empty | YES |
| SHA-256 `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` | `sha256sum` → identical | YES |
| Size 399 bytes | `stat` → 399 | YES |
| Modified Dec 16 18:45 UTC | mtime `2026-12-16 18:45:20Z` | YES |
| Permissions `rw-r--r--` | mode 644 | YES |
| File type text | `file -b` → "Unicode text, UTF-8 text" | YES |

## 2. Criterion citation

- Source cited: `plans/phase5-exit-criteria.md` line 15. Live line 15 is criterion **11**: "No conditional ECC wire-format path remains. Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. Local-only." → citation and quoted proof command correct.
- The recorded proof command's exit behaviour was already verified in this session (`plans/work-p5-c11-exit-facts-s26.md`): inverted grep exit 0, positive control exit 1; the evidence file itself records `Exit code: 0`. The report does not claim a fresh re-run, and none was needed for its claims.

## 3. Verdict

**Approved.** Every factual claim in `work-p5-c11-evidence-sha-s26.md` (path, SHA-256, 399 B, mtime, 644 permissions, text type, criterion line 15) reproduces exactly live. No defect found. (The report is descriptive only: it records the file's identity and does not itself assert criterion-level approval.)
