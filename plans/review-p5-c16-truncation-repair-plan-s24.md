# Review — P5 C16 truncation repair plan, s24

**Verdict: CHANGES_REQUESTED.** The truncation size and final fragment reproduce, but this plan is neither the exact repair specification requested nor consistent with the approved completion plan.

## Required changes

1. **Preserve and pin the original; specify a forward completion** (`plans/work-p5-c16-truncation-repair-plan-s24.md:9–16,49–56`). Do not instruct rewriting the existing 243 lines or claim the missing text can be restored to its unknown original state. Pin the full original SHA-256, 15,496 bytes, 243 newline-terminated lines plus unterminated L244 ending in `[`, then preserve it unchanged and specify the approved companion completion path. Require explicit authorization before any evidence write and a hash check before/after.
2. **Incorporate the approved plan's complete A–H repair content and safe disposition** (`:20–29,43–57`). Require corrected D1/D1′/D4 status and H8 ledger reconciliation, D2 grid arithmetic, D3 independent full/partial ECC and caller/CRC/zlib analysis without inventing an outcome, D5 shipped caller/export investigation, the per-deviation decision and evidence crosswalk, provenance/drift and read-only closing. Leave D3 open and D5 unfinished absent new reviewed evidence; keep C16 PENDING, never pre-label D5 intentional or approved. Describe separate authorized corrective, no-divergence-proof, or user-approved-exception routes without choosing or preauthorizing one.
3. **Fix paths, scope and reproducibility** (`:15,26,31–47,55–57`). The real paths are `memdio-rs/` and `memdio_rs/`; distinguish the original file's literal `memdia-rs` typo from live source references. PyO3 wraps `mc3m_encode_py`/`mc3m_decode_py`, not the internal slot-conversion functions; establish actual usage before classification. Supply exact read-only source/provenance verification commands and concrete evidence-field capture including command, tool version, host, UTC, result, source identity and dirty state; re-anchor against actual current HEAD rather than example OS/SHA values. State clearly that a rewritten header or matching file length alone cannot validate the code-path review.

## Verified

The live file is 15,496 bytes with SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`; `wc -l` reports 243 and line 244 is unterminated. The approved completion review identifies D3 as an open risk, D5 scope as unestablished, and the required forward completion. No source/evidence edits, tests, Git mutation or benchmarks were performed.
