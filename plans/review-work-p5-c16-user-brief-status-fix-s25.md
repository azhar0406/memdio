# REVIEW — work-p5-c16-user-brief-status-fix-s25.md

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark. The file responds to `plans/review-work-p5-c16-user-brief-status-s25.md` (CHANGES_REQUESTED, RC1–RC5) and I checked each of its factual claims against the live tree.

## Claims re-verified independently (all hold)

- **RC1 Rust caller (`memdio-rs/src/lib.rs:541–556`):** header parse `None` (`:542–545`), short buffer `None` (`:546–548`), CRC mismatch `None` (`:549–552`), then `ReedSolomonECC::new().decode(payload)` with `ecc.unwrap_or_else(|_| payload.to_vec())` (`:553–554`), then `zlib_decompress(...).ok()?` (`:555`) and `String::from_utf8(...).ok()` (`:556`). The report's five-step description, including "ECC Err is not itself an immediate None", is exact.
- **Trailing-partial `Err` arm (`lib.rs:186–197`):** keeps `block[..len-nsym]` and returns `Ok(out)`; correctly described.
- **RC2 / version-scoped approval:** `plans/review-p5-c16-decision-options-s24.md:3–4` approves a **134-line** version; the live `work-p5-c16-decision-options-s24.md` is 9,079 B, 206 content lines, 205 newline-terminated. The report's figures are exact. The live options draft's `:130–133` does contain the erroneous "caller rejects via None" statement, and the approved scope fix `:208–223` does restore the no-divergence path. Correct.
- **RC3 brief authority:** only `review-work-p5-c16-user-brief-s24.md` and `review-work-p5-c16-user-brief-status-s25.md` exist as user-brief reviews; there is no independent review of `work-p5-c16-user-brief-fix-s24.md`, so the report's qualification is accurate.
- **RC4 bounded decisions search:** case-insensitive search of `decisions.md` for C16 / D3-ECC / D3 ECC / Reed-Solomon / partial codeword / strip-only / E8 / N2 finds nothing; `ECC` matches only line 127 and `e7c6946a` is at line 139 inside the `v1797096405` section (127–139) that the report names. The report states this as a bounded search, not a global absence claim. Correct.
- **Installed-pair observation:** live probe `.venv/bin/python` gives `37 37 5 b'hello'`; `work-p5-c16-deviation-disposition-fix-s24.md:31–61` records the installed pair, the 9,188,200 B `.so` sha `d70bd1e9…`, and explicitly the "no hermetic build record ties that .so to dfdef82e" limitation. The report preserves that distinction.
- **D4:** `memdio/core/multichannel.py:150–152` is `except ImportError: raise` (fail-loud), as the report says; the historical claim stays unverified.
- **D5:** `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` are `pub` Rust helpers (not the `lib.rs:712–718` PyO3 registrations, which are MC3M encode/decode and the signal pipeline); `_bytes_to_slots`/`_slots_to_bytes` are at `multichannel.py:161/180`. The report's citation split and its "definitions, not executed output" limitation are correct.
- **Phase 6 gate:** `plans/phase-plan-r5.md:259,289` states both conditions; `plans/phase6-execution-plan.md:173–191` shows C5 depending on C1–C4 and `C4→C5→C6` with no C16 edge. The report's "indirect prerequisite, no direct edge" framing is correct.
- **Index / evidence:** `phase5-results/INDEX.md:26` marks C16 PENDING; `c16-divergence-review.md` is truncated (15,496 B, sha `f8c77bdc…`, exactly the hash the scope fix `:333` cites as clean) and is preserved byte-exact by the requirement. Correct.

## Required changes

None. Every checkable claim reproduces, the version-scoped approval figures are exact, and the report keeps absence claims bounded and evidence-scoped as the review demanded.

## Note (not a defect)

- The report correctly stays a *proposed correction*: it does not claim to close the review comments by author assertion, and C16 remains PENDING/BLOCKED.
