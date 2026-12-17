# P5 evidence INDEX stale rows, verification (s24)

**Task:** read `plans/work-p5-evidence-index-stale-rows-s24.md` and `phase5-results/INDEX.md`;
verify each cited stale claim/line against live evidence, read-only; list drift.
**Mode:** READ-ONLY. This file is the only write.
**Capture:** 2026-12-17T10:20:52Z · branch `phase5-parity` · HEAD `97c5c8c` (the audited doc stamped
`868db9a`, which exists as a commit).
**No review of the audited doc exists** at capture (`review-work-p5-evidence-index-stale-rows-s24.md`
absent).

## 1. INDEX target

`phase5-results/INDEX.md` re-read: **83 lines, 8,095 B** exactly as the audited doc states. Every
quoted INDEX line (L5, L12, L15–17, L19–23, L25–26, L28, L30–35, L39, L46, L50, L53–55, L63, L66–68,
L70, L79–83) matches the quoted text.

## 2. Per-cited-file re-check (existence, size, tracking)

| Evidence file | Audited claim | Live (10:21Z) | Result |
|---|---|---|---|
| `c5-codec-determinism-s24.txt` | exists, tracked, exit 0 | 858 B, tracked; L16 `4 passed in 2.42s`, L18 `exit_code=0` | ✅ |
| `c6-loader-pipeline-parity-s24.txt` | exists, tracked | 1,895 B, tracked; L20 `12 passed`, L23 `Exit code: 0` | ✅ |
| `c7-optout-leg-s24.txt` | exists, tracked | 1,256 B, tracked; L14 `16 passed`, L16 `Exit Code: 0` | ✅ |
| `c9-no-tolerance-grep.txt` | inverted `!`, header, tracked | 720 B, tracked; L2 starts `! grep -rnE 'pytest\.approx…` | ✅ |
| `c10-no-pymc-grep.txt` | header present, tracked | 447 B, tracked; L3–5 tool/Host/UTC | ✅ |
| `c11-no-conditional-ecc-grep.txt` | header present, tracked | 399 B, tracked; L3–5 tool/Host/UTC | ✅ |
| `c15-parity-doc-set-equality.txt` | header complete, tracked | 2,342 B, tracked; L33 `SET EQUALITY: PASS`, L34 `Exit code 1: 0` | ✅ |
| `c12-rust-verification-loop.txt` | all five exits 0, verdict PASS | 6,875 B, tracked; L63–67 fmt/clippy/test/machete/deny `exit 0`, L107 `# C12-VERDICT=PASS` | ✅ |
| `c16-divergence-review.md` | exists but truncated | 15,496 B, tracked, **244 lines**, sha `f8c77bdc…`, last line the fragment `` `memdia-rs/src/lib.rs:641-735` (`#[ ``; L3 HEAD `c1ec536` | ✅ |
| `c8-red-leg-scratch-venv.txt` | red leg nonzero, green passes | 35,134 B, tracked; L618–621 `red_full_rc=1, red_single_rc=1, neg_rc=0, green_rc=0`; L629 `11 passed` | ✅ |
| `c2-byte_parity-ubuntu.txt` | exists, PASS | 4,538 B, tracked; L31 `Exit code: 0 → PASS` | ✅ |
| `c2-byte_parity-macos.txt` | absent | absent | ✅ |
| `c13-parity-ci-run.json` | absent; CI-only hold accurate | absent; no `ci/` dir under `phase5-results/` | ✅ |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt` | 2,818/2,817 B | 2,818 / 2,817 B | ✅ |

Root tracking: **37/37 root files tracked**, matching the audited doc's census. The six root
`c12-raw-*.txt` files exist at the INDEX-listed sizes (299/740/3601/442/25155/835 B), and
`c12-raw-versions.txt` L3/L6 record `rustc/cargo 1.79.0`.

## 3. Drift

- **None found in the cited claims.** All sizes, line numbers, verdicts and tracking statuses
  reproduce at 10:21Z. The only movement since the audited capture is unrelated plan files (the
  drift noted in other s24 reports); no `phase5-results/` root file cited here changed.
- The audited doc's caution stands and is the only caveat: INDEX presence/status is a snapshot and
  acceptance for C5/C6/C7/C9/C12/C15/C16 is a separate governance determination (C13 and C2-macOS
  are genuinely absent; C16 is present but truncated).

## 4. Summary

All 13 evidence files cited by the audited doc verify against the live tree: 11 present with the
claimed sizes and content markers, 2 genuinely absent (c2 macOS, c13 JSON). The INDEX stale-row
findings (C5/C6/C7 PENDING, c9/c10/c11/c15 header/untracked claims, C12 BLOCKED, C8 Partial, C16
entirely-missing, L5 tracking paragraph) are confirmed as stale against live evidence; the "delete
c12-raw-*" framing is correctly flagged as unsafe. No drift, no mismatch.

*Read-only; no source/evidence/INDEX edit; no git mutation; no benchmark.*
