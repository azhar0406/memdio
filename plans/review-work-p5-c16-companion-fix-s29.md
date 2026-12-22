# Review — C16 companion fix (developer d08f791e, s29)

**Date:** 2026-12-18 · **Reviewer:** session 29 · **Verdict: APPROVED**

Subject: `phase5-results/c16-divergence-review-completion-s24.md`
(169 lines, 12,205 B, sha `089670d8…`; untracked).
Checked against `plans/work-p5-c16-companion-citation-check-s27.md`.

## Findings applied

- **M1 (line cite):** companion now cites `lib.rs:553-554`. Live `memdio-rs/src/lib.rs`:
  `:553` = `let ecc = ReedSolomonECC::new().decode(payload);`, `:554` =
  `let compressed = ecc.unwrap_or_else(|_| payload.to_vec());` ✅
- **M2 (counting nuance):** companion states the `sincos_poly` pattern. Live
  `grep -c 'sincos_poly' memdio_rs/__init__.py` = 5, of which 4 are the `_sincos_poly`
  symbol (def `:397`, uses `:454,462,470`) and 1 is the comment `:364` ✅
- **M3 (dirty set):** companion §G now lists `PARITY.md` (one-line registration,
  `PARITY.md:154`; live `git diff --numstat PARITY.md` = 1/0) ✅
- **M4 (§F labels):** `work-p5-c16-ecc-tests-s27` is now labelled reviewed
  CHANGES_REQUESTED with fix APPROVED (`plans/review-work-p5-c16-ecc-tests-fix-s27.md`
  exists), and the postfix txt churn is recorded. Live
  `plans/work-p5-postfix-parity-run-s27.txt` = 2,938 B, mtime 09:09:03Z, matching the
  companion's "replaced at 09:09:03Z with a 2,938 B summary-style capture". The
  "cargo 115/0" claim lives at `plans/work-p5-postfix-parity-run-s27.md:14`
  ("29 + 72 + 5 + 8 + 1 = 115 passed, 0 failed") and is corroborated by the txt's
  §(3) cargo section (29+72+5+8+1=115, EXIT=0) ✅
- **D4 register annotation:** companion §H/§B records the grounded history: pre-fix
  silent fallback was a plain-zlib `except ImportError` in `memdio/core/multichannel.py`
  and `memdio/core/encoder.py`. Live git confirms: `45525e6` has 2 `except ImportError`
  in `encoder.py` and 2 in `multichannel.py`; `7d93cd8` (multichannel) reduces the
  codec-path one to a fail-loud `raise`; `7817d95` (encoder) has 0. All three commits
  exist ✅

## Preservation check

- Pinned primary `phase5-results/c16-divergence-review.md`: sha
  `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, 15,496 B, 243
  newline-terminated lines, tracked and clean ✅ (byte-identical)
- Only the companion (untracked) changed; no git mutation observed.

## Non-blocking note

- The companion is untracked; its hash `089670d8…` differs from the citation check's
  pre-fix `7695b397…` as expected after the edit, but the companion carries no
  self-recorded before/after hash of its own revision, so the exact delta cannot be
  audited from the file alone. A one-line revision note would help a future reviewer.

## Required changes

None.
