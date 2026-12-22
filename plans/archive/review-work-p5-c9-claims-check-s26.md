# Review — P5 C9 claims check (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c9-claims-check-s26.md` (7,006 B; SHA-256
`67cd90e0279fa8b5b45fe07e5bbd154b398b75756530733d737dccdf79731773`) against the live criterion,
evidence, source files, historical blobs, INDEX, and supervisor decision.

## Required changes

1. **Correct the six-file expansion and out-of-scope wording.** Section 1 row 12 (`:24`) places
   “already in the 4” after `test_codec_determinism.py`; that file does **not** match
   `tests/test_*parity*.py`. The correct calculation is four glob matches, with
   `test_codec_parity_matrix.py` repeated explicitly (one duplicate), plus the two new paths
   `test_codec_determinism.py` and `memdio-rs/tests/byte_parity.rs`: **4 + 2 = 6 unique files**.
   Section 2 item 3 (`:41`) also calls `test_rust_dsp_cross_language.py` “1-of-6” while saying it is
   outside the scan set. It is not one of the six; call it the separate out-of-scope file.

2. **Replace the unsupported “content unchanged”/byte-stability inference in row 14 (`:26`).** Five
   later mtimes do not show unchanged content, and a live grep returning no matches proves only
   pattern absence, not byte identity. Identify `test_codec_parity_matrix.py` as the sole file whose
   mtime precedes the evidence run, and describe the supported property as **zero-match stability
   across the examined states**. To reproduce the cited source claim fully, include the historical
   scans: both `git show dfdef82^:<file>` and `git show 64fae9b:<file>` yield zero criterion-pattern
   hits in every one of the six files. Do not equate that result with unchanged bytes.

## Independently verified

- The evidence is 720 B / 13 newline-terminated lines, SHA-256 `a3e5cb74…09e1d`, Git blob
  `b191395581c1384684454a8bb4db1d6709346e85`, mode 0644, tracked and clean, with the quoted header,
  exit marker, and empty-match record. All four copies have the same hash and are tracked.
- The criterion and evidence commands are byte-identical at 169 characters. Live inner grep exits 1
  with no output; the negated command exits 0 with no output. The out-of-scope DSP file has its one
  `1e-10` guard at line 237.
- The five later mtimes listed by the report are accurate. `decisions.md:161–162` and the stale
  INDEX statements at `:5`, `:19`, and `:40` match the report's characterization.

The underlying C9 evidence and zero-tolerance result are sound; the required fixes concern the
check report's file-set explanation and unsupported byte-identity wording. No test bodies,
benchmarks, network calls, source edits, or Git mutations were performed. Only this review file was
written.
