# REVIEW — work-p5-c9-claims-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **Evidence identity:** `c9-no-tolerance-grep.txt` = 720 B / 13 lines, SHA-256 `a3e5cb74...`, blob `b1913955...`, mode 0644, mtime 18:45:20Z, tracked-clean; 0 CRLF, 3 non-ASCII bytes. Exact.
- **4 copies** outside `.git` (live + 2 snapshot trees + nested); s24 manifest 691 entries/1 hit, final manifest 1,542 entries/2 hits, all size 720 / sha a3e5cb74. Exact.
- **Six in-scope files** (4 from the glob + 2 named, all unique) exist with 0 literal-pattern hits each; inner grep rc=1 empty, negated rc=0. Exact.
- **DSP exclusion:** `tests/test_rust_dsp_cross_language.py` does not match the glob (fnmatch False) and has the `abs(denom) > 1e-10` guard at line 237. Exact.
- **INDEX staleness (D1):** rows `:5, :19, :40, :51, :55, :66, :79` still say untracked / wrong-command / no-header, contradicted by the tracked, criterion-identical, header-complete file. Exact.

## Required changes
None. Evidence identity, copies, manifests, the six-file zero-hit set, DSP exclusion and INDEX staleness all reproduce exactly.
