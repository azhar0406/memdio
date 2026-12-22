# Review — Phase 5 C16 divergence-review completion plan (developer 47f1f012), s24

**Verdict: APPROVED.** The plan is a genuinely read-only, fully verified specification: every
truncation fact, live source reference, corrected number, quote, and verification command
reproduces against the tree at `387ac31`.

## What verifies

- **Truncation facts (§1):** `c16-divergence-review.md` = 15,496 bytes; 244 lines (243
  newline-terminated + 1 unterminated final line); sha256 `f8c77bdc…c1da`; last byte `[` with no
  trailing newline; D5 heading at L242, blank L243, fragment at L244 ending at `` (`#[ `` — all
  re-measured live ✓.
- **Live references (§3) at `387ac31`** (the plan's pinned HEAD, committed 08:31:46Z, three
  minutes before the plan's 08:35Z capture): `lib.rs:519` `pub fn encode` ✓; `:81/:90`
  `encode_to_signal`/`decode_from_signal` ✓; `:160–198` `ReedSolomonECC::decode` with the
  partial-block guard at L157/L164 and keep-prefix at L178/L188 ✓; `:541`
  `decode_bytes_with_header` ✓; `:712–713` wrap exactly `mc3m_encode_py`/`mc3m_decode_py` and
  `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` **not** PyO3-wrapped ✓; `:42` re-export ✓;
  `__init__.py:344` `def encode` ✓; `:163–178` `ecc_decode` ✓; `:353–374` `decode` ✓;
  `:323` the `np.fft.rfftfreq` path ✓; `dsp.rs:204–222` "zero-padding to the next power-of-two
  ≥ 4× the segment length" ✓ (the code comment even names the Python convention).
- **Corrected D2 numbers:** 960 samples @ 48 kHz → 481 bins @ 50 Hz (48000/960); Rust pad to
  pow2 ≥ 4×960 = 4096 → 2049 bins @ 11.71875 Hz (48000/4096) — arithmetic checks ✓, and the
  primary review's "480/1024/46.875 Hz" is indeed wrong.
- **Deviation statuses:** D1 retraction inside L40–74 ("I **RETRACT** this as a 'data-format
  divergence.' The pipeline is **identical.**") ✓; D1′ "NOT a real divergence" at L76 ✓; D4
  rescinded pre-H8 with zero `except ImportError` in `__init__.py` ✓; D5 export scope
  unestablished ✓; D3 kept as open risk (no pre-filled verdict) ✓ — matching crosscheck RC1/RC2.
- **Crosscheck quotes (§4):** all four RC paragraphs match
  `review-p5-c16-crosscheck-s24.md` verbatim in substance (D3 control flow, no pre-authorized
  exception, D1/D4/D5 + H8 reconciliation with the stale E2 ledger claim, numbers + provenance) ✓.
  The E2 staleness is real: the ledger (3,955 B, 2026-12-16 12:49Z) says "H8 has not landed"
  while live code has `sincos_poly` at `dsp.rs:109` and `_sincos_poly` at `__init__.py:220` ✓.
- **Provenance (§5 §G, §9):** `decisions.md` L127 (`v1797096405`) / L144 (`v1797096661`) ✓;
  `PARITY.md:43` (N2 row: "same accept/reject at the same stage; when both accept, identical
  output bytes") ✓; `git diff --name-status c1ec536..387ac31` = 2,710 paths including the seven
  named modified files ✓; `c1ec536` is an ancestor of HEAD ✓.
- **All eleven §7 verification commands reproduce** against the tree (sha256/wc/tail pin,
  rev-parse/merge-base, the sed line ranges, both greps for encode paths, the sincos_poly and
  vote-id greps) ✓. The plan's read-only claim holds: the c16 review and this plan file are both
  git-clean.

## Notes (non-blocking)

- §2's "Present (L1–241)" label sits next to a bullet listing the D5 heading (L242) as present —
  the document self-clarifies (the heading is present-but-truncated, and the Missing list names
  "the export/caller-scope analysis the heading promises"), so the range reads as "the intact
  base," not an error.
- D3's evidence cell "none (no corruption test run)" mirrors the crosscheck's own Verified
  wording; `c4-codec-matrix-…-USE_RUST1.txt` does record `test_p_c06_c4_corruption`, but that is
  the Python-side codec-matrix corruption test, not a D3 partial-block test — defensible.
- HEAD has since drifted (now `c53a224`); the plan anchors everything to `387ac31` explicitly and
  flags the drift in §9.5, so the completing session re-anchors as instructed.

*Read-only review: c16 review re-measured and re-hashed; all live refs resolved at 387ac31 via
git show; arithmetic re-derived; crosscheck review, exception ledger, decisions.md, PARITY.md
re-read; all §7 commands re-run; git status checked; no edits, no git mutations.*
