# Review — P5 C11 evidence inventory (fd060806, s24)

**Verdict: APPROVED.** The submitted `plans/work-p5-c11-test-evidence-s24.md` (197 lines) is an
accurate, honestly-scoped evidence inventory for criterion 11. Every factual claim I re-checked
live matched, and the document's central honesty move — *not* claiming criterion 11 PASS — is
exactly right for the frozen final state.

## Verified claims (all re-run read-only)

- **Exit-criteria quote** (`plans/phase5-exit-criteria.md:15`) is verbatim, including the
  inverted-grep proof and "parity tests above pass".
- **Frozen-state anchors:** HEAD `64fae9b`, snapshot `p5-final-s24-…-faa149c6`, manifest sha
  `b3944c7e…`, identity digest, 1542 entries / 30,602,759 B, native `.so` `d70bd1e9…` with build
  window 07:47:29–33Z and rustc 1.85.0 — all match `c1-goldens-check-final-s24.txt` at the cited
  lines.
- **§2 hash table:** all 8 files' live sha256 equal the final manifest's recorded hashes
  (recomputed from `manifest.json`); the old `dbaf5a1d…` manifest's "before" values
  (27b19b82 / 710a5bee / 9c63da14 / 1b9e82a6 / ef01535a) match the work's stated pre-C12 hashes
  exactly.
- **Evidence rows 1–8:** c1 `C1-VERDICT=PASS` with two exit-0 runs; c2 `72 passed / 0 failed` +
  `C2-VERDICT=PASS`; c3 `11 passed` + `C3-VERDICT=PASS`; c4 12 passed ×2 legs at
  `04:35:06Z` (no HEAD/snapshot line — correctly flagged); c5 4 passed (06:50:49Z, `dbaf5a1d`);
  c6 12 passed (07:14:38–50Z, `dbaf5a1d`); c7 16 passed (06:51:07Z, `dbaf5a1d`); c8 red legs exit 1
  with `NativeExtensionRequired`, negative control 1 skipped, green 11 passed, timestamps
  03:34:42Z / 03:39–03:44Z. Every cited line number resolves.
- **Greps re-executed live:** `! grep 'except ImportError' memdio/core/encoder.py` → rc 0;
  c9/c10 greps → rc 0. `encoder.py` sha `d5532650…`, mtime 2026-12-16 12:49:57Z — older than every
  capture, so the ECC-grep result is genuinely state-independent. The stale-scope analysis for
  c9/c10 (byte_parity.rs changed 07:16:48Z; two test files modified 18:55Z after the 18:45Z
  capture) is correct.
- **Test definitions** at the cited line numbers (matrix :287/:409/:453/:493, determinism
  :108/:181/:189/:205, loader :256/:465, native parity :247/:405) all resolve to real `def`s.
- **Lineage:** `review-p5-c11-test-evidence-s24.md` (BLOCKED, "artifact does not exist") and
  `review-p5-c10-c11-c15-verify-fix-s24.md` ("CONDITIONAL / UNVERIFIED pending valid parity-test
  evidence") both exist as cited.

## Verdict quality

- The document's PARTIAL status is correct: 11(a) PASS (state-independent), criteria 1–3 PROVEN on
  the frozen state, criteria 4–8 + greps 9–10 PENDING with per-file/line gaps **G1–G6** and exact
  rerun commands, including the c8 red-leg scratch-venv recipe. The "minimum set to move 11 to
  PASS" summary is precise.
- §7 non-claims are clean: no test/cargo/maturin/venv runs, quoted values are the files' own,
  frozen-state status is about provenance matching only.
- Minor, non-blocking: the c9 capture cite `:1–9` is loose (the file is 13 lines; command/timestamp
  are within 1–9 but the Exit-code line is 10–11); row 8 attributes "81 passed" to `:11` when it is
  at `:10` (`:11` is the exit line). Both are cosmetic.

*Read-only review; no source edits, no git mutations; greps re-run once each.*
