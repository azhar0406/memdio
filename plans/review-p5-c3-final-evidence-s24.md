# Review — P5 C3 final evidence audit (s24)

**Verdict: APPROVED.** The audit's central claims were all re-verified live and read-only: the C3
evidence file's identity, the snapshot verifier results, the native-hash pairing across four
locations, the build-input hash sets, and the recorded run result. Its five self-declared gaps are
honest, and one minor enrichment is noted below.

## Inputs and identity (§1, verified)

- `c3-native-python-byte-parity-final-s24.txt`: sha256 `7dbc44e7…`, 5,516 B, mtime 07:52:14Z —
  matches the report's table exactly.
- Manifest `b3944c7e…` / `manifest.sha256` / identity `faa149c6…`: all match; verifier self-check →
  **RESULT: PASS, 1542/1542 files, 30,602,759 bytes**.
- `--repo` mode → RESULT: PASS; tracked-file set 527 matches; native `.so` sha `d70bd1e9…` matches;
  live-drift WARN lists the post-capture files.

## Native binding provenance (§3, verified)

- The `d70bd1e9…` hash is identical in the live venv, snapshot `native/`, C3 header (line 17), and
  the C12 record §5 — all four locations confirmed; size 9,188,200 B and mtime 07:47:33Z confirmed.
- ELF Build ID `142fc95a…` present in the C12 record (L178); **undefined CPython symbol count 81**
  independently confirmed via `nm -D`/`readelf --dyn-syms` (both = 81).
- Build command / toolchain / rustup override / build window (07:47:29–33Z) / build task
  `P5-C12-TOOLCHAIN-FIX` all match the C3 header and manifest provenance.
- Raw build log: live file exists, 559 B, mtime 07:47:33Z, contains `Installed memdio-rs-0.1.0`;
  `native-provenance.txt` records the same `.so` facts.

## Build-input hash sets (§3.3, verified)

- `input-hashes-pre.txt` / `input-hashes-post.txt`: identical 15-entry lists, identical content;
  all 15 hashes match the final-snapshot `tree/` copies (15/15 MATCH, 0 DIFF, 0 MISSING).
- Manifest `build_inputs_sha256` (8 files) matches the tree 8/8.
- The report's 15-item "including" list matches the actual file list exactly (incl.
  `tests/gen_parity_goldens.py`, `rust-ai-tooling.md`, `decisions.md`).

## Run result and exit code (§4–5, verified)

- Evidence file carries `RUN 1` with the exact command, cwd, `MEMDIO_PARITY_REQUIRE=1`, UTC
  07:52:13→14Z, **exit code 0**, verbatim merged output ending `11 passed in 1.29s`, and
  `VERIFY SUMMARY: run 1: exit code 0; output_bytes=793; C3-VERDICT=PASS`.
- Test-file hash pair (`1b7c3a75…` live == snapshot tree) confirmed.

## Gaps (§6) — all five honest

1. C3 evidence written 07:52:14Z, after the 07:51:12Z capture — correct, and correctly framed as
   expected for a post-freeze run.
2. Raw build log absent from the snapshot — correct and well-evidenced (durable provenance +
   input-hash files ARE in the snapshot and match). See the enrichment note below.
3. Single recorded run — correct (grep `^RUN ` = 1); local-only per the evidence plan, so no CI
   artifact is required.
4. Local-only scope — correct.
5. Live drift — honest at report-write time (2 files); see the time-bound note below.

## Notes (non-blocking)

- **Gap 2 could name the root cause.** `maturin-build.log` is absent from the snapshot because
  `.gitignore:66` is `*.log`, and the snapshot's stated exclusion rule is "git-ignored files … are
  not part of the relevant source/evidence set". The eleven non-`.log` siblings
  (`native-provenance.txt`, `input-hashes-*.txt`, `build_*_utc.txt`, `lock-versions.txt`,
  `versions.txt`, `results.tsv`, `maturin-build.rc`) are untracked-but-not-ignored and ARE in the
  snapshot. Adding one clause ("excluded by the `*.log` gitignore rule") would make the gap
  self-explanatory; the claim as written is still true.
- **Drift count is time-bound.** At report write (07:58:35Z) the `--repo` WARN listed 2 files; the
  current run lists 3, because `plans/phase5-ci-capture-recipe-fix-s24.md` (08:00:01Z) and
  `status.md` (08:04:51Z) changed after the report was written. The report's "two post-capture
  changed files" was accurate when written; neither file is a C3 input, and the `.so` still matches.
- The report's cross-check that `work-p5-c12-toolchain-fix-s24.md` §5 carries the same hash, Build
  ID and toolchain is confirmed (the C12 record's own hash table matches `input-hashes-pre.txt`
  for `decisions.md`/`rust-ai-tooling.md` too).

*Read-only review; no cargo/maturin run, no source edits, no Git mutations; the audit's own
commands were re-run once each.*
