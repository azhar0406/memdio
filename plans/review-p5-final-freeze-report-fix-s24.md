# Review — P5 final-freeze report fix (developer a7cccead), s24

**Verdict: APPROVED.** The corrected report closes all three review items from
`review-p5-final-freeze-s24.md`, and every corrected claim I re-checked reproduces — including the
v2 verifier's integrity-only run, the fail-open/malformed-manifest behaviours, the 8-path
build-input cross-check, and the evidence-file post-snapshot facts.

## RC1 — test-to-snapshot attribution: closed

- §1.1 now states the citation "identifies the intended snapshot reference; it does not prove the
  commands ran against the snapshot's exact bytes, authenticate the results, or prove test
  outcome" — exactly the review's requested limitation, plus the required contemporaneous-comparison
  caveat ("not established here").
- The three evidence files' header timestamps (07:52:11Z / 07:52:13Z / 07:52:14Z vs snapshot
  07:51:12Z) verify; none is among the 1,542 manifest entries (`grep -c` = 0) and none is under
  `tree/` — the "separate, independently preservable evidence" framing is correct.

## RC2 — verifier availability and snapshot scope: closed

- §2.2 reproduces: `source-snapshot-s24-verify-v2.py` accepts `--snapshot` +
  `--expected-manifest-sha256 b3944c7e…` (CLI args verified), and my live run returns
  **`PASS`, `files_checked == files_expected == 1542`, identity `faa149c6…`**, with the five
  support-file hashes **reported** in the JSON (matching "reported, not authenticated").
- `SNAP_DEFAULT` = `source-snapshot-s24` (earlier snapshot) ✓; `SKIP_DIRS` is hardcoded (the
  strict-live exclusions target the earlier snapshot) ✓; external-trust and selected-content
  qualifications are stated (§2.3).
- §2.3's exclusions list and the restore-recipe limitation verify: the README's recipe runs
  `git archive HEAD` (live HEAD, now `e7c2381`, moved since capture), and "not established
  irrelevant" is the honest disposition.

## RC3 — bounded build provenance: closed

- The "eight recorded files" = the 8 keys of `manifest.native.build_provenance.build_inputs_sha256`
  (verified: exactly those 8 paths); all 16 hash comparisons (8 live + 8 snapshot copies) match;
  `input-hashes-pre.txt` vs `input-hashes-post.txt` diff clean; the 8 files' mtimes (latest
  Cargo.toml 07:45:53Z) precede the 07:47:29Z–07:47:33Z build window ✓.
- The raw-log correction verifies: `maturin-build.log` appears only as a `raw_build_log` pointer
  field (0 tree files), while `input-hashes-pre/post.txt`, `results.tsv`, `maturin-build.rc`,
  `native-provenance.txt`, and the five small summary records **are** in the snapshot — so
  "not *only* the summary is preserved" is now correct.
- The bounded statement ("matching endpoints for the eight recorded files … not uninterrupted
  stability, not proof of compiler/source provenance") is exactly the review's requested
  qualification.

## Verification log spot-checks (all reproduce)

- In-snapshot `verify_snapshot.py` default: `RESULT: PASS`, exit 0, 1542/1542 ✓.
- F1 fail-open (removed `manifest.sha256` on a temp copy): `WARN …` + `RESULT: PASS`, exit 0 ✓.
- F6 malformed manifest: traceback + exit 1 ✓.
- Origins: 527 tracked + 1,014 untracked + 1 venv-binary = 1,542 ✓; tree has 1,541 files ✓.
- §4 evidence table: C1 two exit-0 runs (21 output bytes), C2 72 passed, C3 11 passed in 1.29s
  with the `pytest_asyncio` warning only ✓.
- The review-change map's three rows all resolve to existing sections (§1.1/§4/§5.1,
  §2.1–2.3/§5.2/§5.4, §3/§5.3) ✓.

## Minor notes (non-blocking)

1. §1's "Entries" row still prints "**1542** = 527 tracked … + 1014 … + 1 venv-binary" in bold —
   the counts are manifest-scope and §2.3 says so; no change needed, just noting the scoping is
   carried in prose only.
2. The eight-vs-fifteen nuance (the manifest records 8 build inputs; `input-hashes-pre.txt` lists
   15 files) is handled correctly by the fix — the bounded statement is about the eight named
   files — but a one-line note that the pre/post records contain a superset would make the
   "eight" figure self-evident to a future reader.

*Read-only review: verifier runs (default, fail-open, malformed, v2 integrity), hash/mtime
recomputations, greps; no source/plan edits, no benchmarks, no git mutations.*
