# Review — Phase 5 C16 final sign-off (criterion 16, s30)

**Verdict: APPROVED** (re-review: all 3 required changes resolved — see §4)

Read-only review at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch `phase5-parity`, dirty tree). Only this file was written. Criterion 16 (`plans/phase5-exit-criteria.md:20`: "No divergent shipped path or unapproved exception remains…") is **not yet certifiable**, because the reviewed C16 record on disk still records its own disposition as PENDING and the exception ledger still lists D3/D5 as PENDING.

## 1. What holds live (all confirmed)

- All 13 named artifact reviews exist and are APPROVED (verdict lines): ecc-fix `review-work-p5-c16-ecc-fix-s27.md:4`; ecc-tests-fix `…ecc-tests-fix-s27.md:3`; ecc-test-coverage-fix `…-s27.md:3`; d3-live-experiment-fix `…-s27.md:3`; probe-verify `…-s27.md:3`; orig-identity-fix2 `…-s27.md:3`; d5-readme-fix2 `…-s27.md:3`; companion-precheck-fix `…-s27.md:3`; companion-fix-s29 `…-s29.md:3`; final-approval-fix `…-s27.md:3`; native-surface-list-fix3 `…-s27.md:3`; d5-export-scope-fix `…-s27.md:3`; d4-citation-audit-fix `…-s30.md:3`. Each mentions CHANGES_REQUESTED only as the earlier review it fixes, not as its own verdict.
- Pinned hashes reproduce live: companion `phase5-results/c16-divergence-review-completion-s24.md` = `089670d8bf60…c8acd`, 169 lines, 12,205 B (matches `plans/review-work-p5-c16-companion-fix-s29.md:4`); primary `phase5-results/c16-divergence-review.md` = `f8c77bdc7f50…c1da`, 15,496 B, unterminated final line `` `#[ `` (matches `plans/work-p5-c16-orig-identity-fix2-s27.md:12`); `memdio_rs/__init__.py` HEAD `3ba5d3b0…0fdd` / worktree `79db5302…6ee4`; `plans/work-p5-c16-probe.py` `52e91923…`; `probe2.py` `97ae6d50…`.
- `decisions.md` D5-h (`:234-244`, v1797597553, "Decision: D5-h: harness-only internal surface", 6 of 9) is consistent with the live surface check: loader contract `memdio_rs/_loader.py:56-70` imports 13 codec names present on both backends; `encode_to_signal_py`/`decode_from_signal_py` are used only by `tests/_parity_native.py:62-63` and `tests/test_rust_dsp_cross_language.py:395-535`, none in `memdio/`; `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` are `pub fn` only (`memdio-rs/src/multichannel.rs:582,600`, 0 `pyfunction` in that file). D3-ECC has its own approved ruling (`decisions.md:223-232`, option A: code fix, no exception).

## 2. Required changes (blocking certification)

1. **Refresh the reviewed C16 record's criterion-16 disposition.** The signed-off companion `phase5-results/c16-divergence-review-completion-s24.md:120` (§F) states "**Criterion-16 disposition: PENDING (do not record APPROVED)**", and `:124-127` says the D3 fix and D5 settlement are "uncommitted and unreviewed". Its sha `089670d8…` is pinned APPROVED by `review-work-p5-c16-companion-fix-s29.md`, so an APPROVED review currently certifies a document that itself declines to record criterion 16 as met. Since the reviews now exist, either (a) re-generate the companion with the reviewed status and re-pin/re-review it, or (b) write a sign-off artifact that supersedes §F with explicit references to the 13 reviews.
2. **Update the exception ledger.** `plans/phase5-exception-ledger.md:19` still reads "D3 … and D5 … remain PENDING with no approved decisions.md entry, so criterion 16 … stays PENDING on D3/D5". This is stale against `decisions.md:223-232` (D3, no exception needed under option A) and `:234-244` (D5-h, no exception). Ledger must be reconciled (read-only for me) before a sign-off certifies no unapproved exception remains.
3. **Record the uncommitted state explicitly.** The D3/D5 fixes (`memdio_rs/__init__.py`, `memdio-rs/README.md`) are still uncommitted in the working tree; the sign-off should say whether criterion 16 is judged over the working tree or a committed revision, given `plans/phase5-exit-criteria.md:20` is Local-only but the evidence must be durable.

## 3. Non-blocking notes

- `plans/work-p5-c16-final-approval-fix-s27.md:96` (the sign-off row) still says "Final sign-off | Pending" with basis "no review names the final evidence/companion and certifies criterion 16" — accurate at its s27 capture; this review is the first attempt and returns CHANGES_REQUESTED.
- `plans/work-p5-c16-status-s27.md:11-14,27,35-40` still carries unchecked D3/D5 boxes and the s26 blocker line; stale relative to the 13 approvals.
- The companion `:98-100` correctly notes D3/D5 need no exception entries if path 1/path 2 land; the ledger line and the companion's own §F are the only remaining self-contradictions.

## 4. Re-review (fix delivered: `plans/work-p5-c16-final-signoff-fix-s30.md`)

**All 3 required changes are resolved. Criterion 16 is certified MET for the captured working tree.**

Live checks re-run this session at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (branch `phase5-parity`):

1. **Pinned companion intact.** `sha256sum phase5-results/c16-divergence-review-completion-s24.md` = `089670d8bf606f18793534d3e00914846d2a0023aa2483ba44b94606bcdc8acd`, `169` lines, `12,205` B — unchanged, still the artifact APPROVED at `plans/review-work-p5-c16-companion-fix-s29.md:4`. Superseding its §F in a separate artifact (`work-p5-c16-final-signoff-fix-s30.md:7-19`) rather than editing it keeps the pinned hash honest.
2. **Ledger reconciled.** `plans/phase5-exception-ledger.md:19` no longer says D3/D5 remain PENDING: it now records D3 settled without exception by `decisions.md:223-232` (v1797581928, option A code fix) and D5 settled without exception by `decisions.md:234-244` (v1797597553, D5-h harness-only), and states criterion 16 is clear on D3/D5. Live: `rg 'PENDING' plans/phase5-exception-ledger.md` → no matches (exit 1); no exception entries exist for any deviation.
3. **Criterion-16 MET + 13 references + working-tree basis.** `plans/work-p5-c16-final-signoff-fix-s30.md:18-19` states criterion 16 (`plans/phase5-exit-criteria.md:20`) is MET superseding companion §F; `:25-37` lists all 13 APPROVED reviews with their verdict lines (each re-checked on disk); `:57-72` states the working-tree basis (HEAD + the 2 uncommitted source blobs) and its durability limit. Live hashes match the stated table: `memdio_rs/__init__.py` HEAD `3ba5d3b0…0fdd` → worktree `79db5302…6ee4`; `memdio-rs/README.md` HEAD `fbf6e9ee…9896` → worktree `2f99c7ad…84c8`.

Rationale for certification: (a) no divergent shipped path remains — D3-ECC fixed to native parity and unreachable through the shipped `decode()` path, D5 native-only exports outside the shipped contract per D5-h; (b) every intentional deviation has an approved `decisions.md` entry (`:223-232`, `:234-244`) and is recorded in Phase 5 evidence (companion + 13 reviews). Residual, not blocking: the D3/D5 fixes are uncommitted, so durability requires committing `memdio_rs/__init__.py` and `memdio-rs/README.md` to `phase5-parity`; the MET disposition is valid for the pinned working-tree content until then.
