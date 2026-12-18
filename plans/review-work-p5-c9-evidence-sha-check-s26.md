# REVIEW — work-p5-c9-evidence-sha-check-s26.md

**Verdict: CHANGES_REQUESTED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (these hold)
- **Path:** `phase5-results/c9-no-tolerance-grep.txt` exists.
- **SHA-256:** `a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d`. Exact.
- **Size:** 720 bytes. Exact.
- **Lines:** 13. Exact.
- **Command:** L2 is the criterion-9 command (`! grep -rnE ...` with the 6-file set), matching `phase5-exit-criteria.md:13`.
- **Exit code:** L11 records `Exit code: 0`.

## Required change
1. **The header-incompleteness claim is false (§2 and the §3 conclusion).** The report says the header "lacks the tool version, host OS, UTC timestamp, and working directory". Live, the evidence file has all four:
   - `:1` `Exact command (run from /home/node/work/memdio):` (working directory),
   - `:3` `Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release ...`,
   - `:4` `Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`,
   - `:5` `UTC timestamp: 2026-12-16T18:45:09Z`.
   Correct §2 and the §3 "all material claims ... accurate" conclusion: the header is complete on those four fields (the `❌ INCOMPLETE` claim in `work-p5-c9-evidence-sha-s26.md` is itself wrong and should be flagged, not repeated as verified).

## Non-blocking note
- The INDEX rows (`:19`, `:40`, `:51`, `:55`) still mark C9 untracked / wrong-command / no-header, which the live tracked, criterion-identical, header-complete file contradicts; the check report does not address this staleness.
