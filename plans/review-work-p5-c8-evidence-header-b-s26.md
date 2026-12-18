# REVIEW — work-p5-c8-evidence-header-b-s26.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)
- **File identity (§1):** `c8-red-leg-scratch-venv.txt` = 634 lines / 35,134 B, mtime 03:45:28Z; `c8-native-green-run.txt` = 11 lines / 1,212 B, mtime 03:35:21Z; both tracked-clean at `dfdef82`. Exact.
- **Red leg (§2):** `:1` UTC line verbatim; `:4-7` the four CMD lines (identified test, whole file, negative control, paired green control); `:18` host line; `:26` Python 3.11.2, `:27` scratch interpreter, `:28` pytest 9.2.0, `:29-30` numpy 2.4.6 / reedsolo 1.7.0. Exact. Supporting context `:9-16`, `:19` HEAD 64fae9b, `:21-25` source hashes also present.
- **Exit lines (§2):** `:14` setup exit 0, `:107` red_single_rc=1, `:421` red_full_rc=1, `:437` neg_rc=0 (1 skipped), `:449` green_rc=0 (11 passed); result block `:617-621` restates locator_probe 0 / red_full 1 / red_single 1 / neg 0 / green 0. Exact. (The only other `exit` matches - `:426`, `:441`, `:451` - are prose, not exit records.)
- **Green run (§3):** `:1` UTC 03:34:42Z, `:2` the five-file command (5 `tests/` args), `:10` 81 passed in 38.12s, `:11` exit 0. Exact. Host and tool-version lines are indeed absent (an 11-line minimal control), and `review-p5-evidence-header-audit-fix-s24.md:18` does say it "correctly reported missing Ver+Host (it has UTC and CMD lines only)". Exact.
- **Host cross-check (§4):** live `uname -a` and `PRETTY_NAME` match the recorded `:18` marks (Debian 12; 7.0.0-38-generic with the `#38-Ubuntu SMP` kernel string). Exact.

## Required changes
None. Every cited line in both evidence files reproduces, the sizes and mtimes match, and the green file's missing host/tool lines are correctly treated as a documented, non-defective characteristic.
