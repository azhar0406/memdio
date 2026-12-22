# Review — work-p5-c16-probe-verify-s27 (session 29)

**Date:** 2026-12-18 · **Reviewer:** session 29 · **HEAD:** `e1b9066` · **Verdict: APPROVED**

## 1. Five probe sha256 prefixes — all match live

| File | Reported prefix | Live `sha256sum` | Match |
|---|---|---|---|
| `work-p5-c16-probe.py` | `52e91923…` | `52e919230d6481fd…` | ✅ |
| `work-p5-c16-probe2.py` | `97ae6d50…` | `97ae6d50298854e6…` | ✅ |
| `work-p5-c16-probe-prefix.txt` | `3dfde52c…` | `3dfde52c74dd2262…` | ✅ |
| `work-p5-c16-probe-postfix.txt` | `e781e814…` | `e781e814f167fffc…` | ✅ |
| `work-p5-c16-probe2-postfix.txt` | `95026bc4…` | `95026bc4bcd71b46…` | ✅ |

## 2. Tables match the cited txt files

- **§3.1 PLAIN table** (15 rows): `probe-prefix.txt` has 12 DIVERGE + 3 MATCH (L=0/223/446);
  `probe-postfix.txt` has 0 DIVERGE + 15 MATCH. Report's "12/15 DIVERGE" pre-fix and
  "15/15 byte-identical" post-fix confirmed. ✅
- **§3.2 full-block corruption** (`:69-78`): all six rows match `probe-prefix.txt:25-31`
  (pre-fix: 17 errors → native ValueError, py `ok afb2e77b…`; 40 errors → native `3df09b3c…`,
  py `3a4a63ef…`) and `probe-postfix.txt:25-31` (post-fix: 17 errors → both ValueError;
  40 errors → both `3df09b3c…`). ✅
- **§3.3 trailing partial block** (`:82-87`): 1 data byte → `d417263d…`; 20 errors →
  `b0b5409d…` (verbatim strip). Matches `probe-postfix.txt:33-37`. ✅
- **§3.4 frame-level + fuzz** (`:89-97`): 7/7 `PARITY=OK` and `FUZZ: 400/400 identical` +
  `CORRECTABLE: 200/200` match `probe2-postfix.txt:2-8,11,13` exactly. ✅

## 3. Post-fix re-run reproducibility

- `work-p5-c16-probe2.py` re-executed live → sha256 `95026bc4…` (identical to saved
  `probe2-postfix.txt`). ✅
- `work-p5-c16-probe.py` re-executed live → sha256 `e781e814…` (the postfix hash), which is
  correct: with the fix applied the live tree produces the post-fix (MATCH) output. The
  pre-fix `3dfde52c…` was captured before the ECC rewrite and is not reproducible on the
  fixed tree — consistent with the report's framing (prefix = pre-fix, postfix = post-fix). ✅

## 4. The 405→387 mismatch finding

- `work-p5-c16-ecc-fix-s27.md:91` says "405-byte text → multi-block".
- `work-p5-c16-probe2.py:23` builds `"the quick brown fox jumps over the lazy dog" * 9`.
- Live: `len("the quick brown fox jumps over the lazy dog" * 9)` = **387** = 43 × 9.
- The probe2 inline comment at `:23` also says "# 405 bytes" — the error originated there.
- The report correctly identifies this as a text/comment error only; the behaviour claim
  (387 bytes still spans more than one 255-byte block at the text level; the ECC payload
  is 87 bytes = one partial chunk) is unaffected. ✅
- Evidence-handling guidance is correct: fix the report text only; do not edit the protected
  probe `.py`/`.txt` evidence files (or regenerate with a new hash if the comment must be
  fixed). ✅

## 5. Does work-p5-c16-ecc-fix2-s27.md already supersede the text correction?

**Yes.** `work-p5-c16-ecc-fix2-s27.md:91` reads "387-byte text" (corrected from "405-byte"),
and its addendum (`:150-175`) explicitly documents the single-line correction, cites the
verify report's finding 1 as authority, and confirms probe evidence files were not edited.
The `probe2.py:23` comment still reads "405 bytes" — this is expected and acceptable per the
evidence-protection instruction. The text correction is fully superseded by fix2.

## 6. Non-blocking notes

- The report's §2.1 presentation note (PRE hash printed in only 2 of 15 rows vs every row in
  `probe-prefix.txt`) is accurate — the table is less complete than its source but nothing it
  prints is wrong.
- Items 2–4 in §3 (dead `X if False else X` in probe.py:32/37; empty final probe section;
  no pre-fix probe2-prefix.txt) are correctly characterized as non-claims or asymmetries that
  do not affect any cited result.

## Required changes

None.
