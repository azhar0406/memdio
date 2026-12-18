# REVIEW — work-p5-c8-evidence-heads-r-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **File identity (§1):** green `c8-native-green-run.txt` = 11 lines / 1,212 B, sha256 prefix `49e12730d1c8706a`; red `c8-red-leg-scratch-venv.txt` = 634 lines / 35,134 B, prefix `c2c29cfbe7b89724`; both tracked-clean. Exact.
- **First 5 lines, green (§2):** all 5 quoted lines are byte-identical to live L1-L5. Exact.
- **First 5 lines, red (§3):** all 5 quoted lines are byte-identical to live L1-L5. Exact.
- **Cross-check (§4):** UTC at L1 and the commands at L2 (green) / L4-L5 (red) are correct; the red-leg rc values (`red_full_rc=1`, `red_single_rc=1`, `neg_rc=0`, `green_rc=0`) are present in the red file. Exact.

## Required change
1. **Wrong green-leg result in §4.** The report says the green file records "`11 passed in 38.12s`". Live, `c8-native-green-run.txt:10` is **`81 passed in 38.12s`** (with `# exit: 0` at L11). The `11 passed` figure belongs to the red-leg file's green control run (`green_rc=0; 11 passed`), not the green-leg evidence file. Correct it to `81 passed in 38.12s`.

## Why changes
The identities and all ten quoted lines reproduce, but one recorded result is misattributed, which would misstate the green leg's outcome (81 vs 11 tests).
