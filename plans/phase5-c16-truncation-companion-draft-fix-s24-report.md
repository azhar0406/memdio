# Report — P5-C16-TRUNCATION-COMPANION-DRAFT fix (s24)

**Deliverable:** `plans/phase5-c16-truncation-companion-draft-fix-s24.md` (570 lines, 45,572 B, sha256 `cfc6e668f41f7389c9391f87b31eacce8cbe7308b2a9c676cfdcf8088546b72e`).

## Review items addressed

1. **Helper vs full-frame separation** (§3 C.1). The asserted full-frame corruption observation
   ("fallback CRC rejects / native repairs") is removed and identified as an unsupported inference
   from `work-p5-c16-deviation-disposition-fix-s24.md:106–108`. Only the recorded clean full-frame
   round trips are carried forward. Both full-frame callers are quoted as CRC-before-ECC
   (`memdio-rs/src/lib.rs:549–555`; `memdio_rs/__init__.py:365–370`). CRC-valid reachability is kept
   open in §C.4; no same-frame experiment is claimed; the probe was not run.
2. **Criterion and D4 scope** (§D, §F, §B, §E, §5). Criterion 16 is now stated as two independent
   clauses (no divergent shipped path; every *intentional* deviation approved and recorded), with
   C16 **PENDING** on unresolved facts — the "failed only if intentional and shipped" wording is
   gone. D4 is recast as an allegation-specific withdrawal: the silent-substitution allegation is
   disproved in the checked paths, the current fail-loud `except ImportError: raise` in
   `memdio/core/multichannel.py:139–154` (`:150–152`) is distinguished from silent substitution, the
   encoder-only `c11` grep and Ruling A H7/H8 authorisation are explicitly not treated as proof, and
   the historical pre-H8 claim is preserved as unverified.

## Verification (read-only)

- Original `phase5-results/c16-divergence-review.md` unchanged: sha256
  `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, 15,496 B, `wc -l` 243,
  unterminated L244 ending `` (`#[ ``.
- HEAD at capture `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`, branch `phase5-parity`; searched paths
  clean (`git status --porcelain --untracked-files=all -- …` empty); repo-wide status only
  ` M status.md` + untracked `plans/*`.
- Re-read the three cited code anchors at this HEAD: `memdio-rs/src/lib.rs:541–557`,
  `memdio_rs/__init__.py:353–371`, `memdio/core/multichannel.py:139–154` — all consistent with the
  review's citations.
- Additional read-only check: `grep -rn 'except ImportError' memdio memdio_rs` → only
  `memdio/core/multichannel.py:150` on codec paths (plus unrelated `memdio/core/llm.py:80,105`).
- D5 six-name search re-run: 49 hits; shipped-Python-only (`memdio_rs memdio`) exit 1 (no matches).
- No source/evidence/ledger/`decisions.md` edits, no Git mutation, no tests, builds, benchmarks or
  probe runs. Only `plans/` files written (this fix and this report).

## Notes

- The s24 draft (`7fd5e929…5af01`) was not edited; the fix supersedes it for review.
- The companion write to `phase5-results/` remains behind the authorization gate; C16 stays
  PENDING/BLOCKED and no route/exception/approval is selected.
