# Review — Phase 6 C2 Q5 perf-table options fix (s24)

**Verdict: APPROVED.** Dev a7cccead's revised checklist addresses all three review required
changes: current-state/ruling/edit-boundary corrected (§1, §3.1, §5), the Option A evidence plan
repaired (§2), and the fact/citation errors fixed (§1.1, §2.1–2.2, §4). README untouched.

## Verified independently (read-only)

- **Required change 1 (current state/ruling/boundary):** README live check confirms 353 lines,
  13,663 bytes, sha256 `0ecf3e35…` — all match §1; L18–28 quoted verbatim and correct; no UNVERIFIED
  banner exists. Execution plan L155–158 confirms C2's window is "L18–26 only" and L195–201 gates
  Q5 on a user decision (item 5 at L201); `decisions.md` has no Q5/UNVERIFIED ruling, so "Option B
  is a recommendation only" is accurate. The corrected in-window insertion (between original L19
  and L20, inside L18–26) is the right placement; the after-table L27 placement is correctly
  blocked pending scope expansion, and the doc states the banner still changes README (353→358).
  §3.3 gives post-edit diff (`git diff --numstat` = `5 0`) and full-gate checks as required.
- **Required change 2 (Option A plan):** §2.2 cleanly separates verification of the old single-run
  figures from new replacement measurements; §2.3 mandates separately authorized owner/host,
  per-operation workload definitions, ≥5 repeats, median+IQR, full provenance, immutable artifacts
  in a new versioned dir (not frozen `phase4-results/`), and traceable per-row summary; frozen
  artifacts preserved byte-for-byte; the unsupported "breaks parity tests" claim is removed and
  replaced with the concrete checker dependency (§3.3 item 6).
- **Required change 3 (facts/citations):** every cited value re-checked live — raw bench_gate
  `20.015 ms` (a37 short r02), `3.215 ms` (mac2 long r01), `3.243 ms` (mac long r01) at L25 with
  the standalone-MEM3 label; a37 **long** semantic median `67.7275 ms` (IQR [56.7253, 72.0229]) at
  `postfix-parity-summary.md:31`; `profiling/run_memdio.py` absent, `profile_memdio.py` present
  with `percentiles(qs=(50,95,99))` at L100 and the numpy-proxy/stale-.so limitations at
  `profiling/README.md:38–47`; D-007 (`decisions.md:50,60`) defers the ≥1.3x gate, does not bar
  supported latency; C14 JSON records 4 fixtures + overall PASS as historical evidence;
  provenance search: 0 hits for `67ms/15ms/<1ms/150ms/127ms` across 153 `phase4-results/` files
  (count matches). `tests/test_check_relative_links.py::test_real_repo_checker_runs` exists and
  asserts `scanned_files > 0`, `ok >= 1` — README contributes 0 broken findings to the checker.
- **Capture discipline:** HEAD `64fae9b`, capture timestamp, and baseline (`FAIL=172`, exit 2)
  match my live run (919 files now vs 911 at capture — expected time-sensitive drift, documented).

## Minor observations (non-blocking)

- §3.3 says "README has 0 relative links"; README L129 has one absolute `https://` link (not
  relative, so checker-neutral). The claim is checker-accurate; wording could say "0 relative
  links and 0 broken findings".
- Baseline scan-count drift (911 → 919) is inherent to the shared worktree; the doc's own
  time-sensitive caveat covers it.

*Read-only review; no Git mutations; no benchmarks.*
