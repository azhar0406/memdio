# Review — P5 C8 ready-check fix 4 (s24)

**Verdict: APPROVED.** `plans/work-p5-c8-ready-check-fix4-s24.md` addresses both required changes
of `plans/review-p5-c8-ready-check-fix3-s24.md`: the snapshot identity is now described as a
snapshot/historical identity only (§1), and the historical C8 red run is separated from the current
helper script in the row-B split (§2). All earlier corrections (retained §§3–5) are intact.

## Required change 1 — snapshot identity is historical (verified live)

- Verifier default mode: **PASS** — `dbaf5a1d…cd91` manifest, `07a76158…15a55` identity, 691/691
  files, 18,850,739 bytes — matches §1 exactly.
- `--repo` mode: **15 drift paths** confirmed (`grep -c "(content changed)"` = 15). Fix4 names 14
  tracked paths, all present in the live drift list; the 15th entry is the `.venv` native `.so`
  itself, which §1 covers separately ("a changed native extension: expected `9db3e059…`, got
  `d70bd1e9…`" — both hashes re-verified live). The count is consistent.
- The "identities do not identify the current tree / do not establish C3 execution inputs"
  conclusion is correct: `c3-native-python-byte-parity-s24.txt` L14–15 cites only the snapshot
  path + manifest hash (verified), and its recorded `.so` `9db3e059…` (L13) differs from the live
  `d70bd1e9…` — the extension changed after 06:51Z, as §1 states.
- Final-acceptance hold (contemporaneous source + build/binary provenance for both legs) preserved.

## Required change 2 — row B split (verified live)

- **B1 (historical):** `c8-red-leg-scratch-venv.txt` confirms the recorded commands (single-test
  red leg L4, full-file red leg L5, negative control L6), scratch paths `p5-c8-rerun-{repo,venv,home}`
  (L9–12), and the `03:39:13Z`–`03:44:23Z` window matching fix4's "03:39–03:44Z". All three scratch
  paths are now absent from disk — fix4's "transcript is the only record, not a reproduction
  specification" is accurate.
- **B2 (current helper):** `scripts/phase5_verify.sh:127` `run_criterion8_red` verified —
  `.venv-scratch-crit8` from `$PY`, installs only `pytest numpy` (L136; no reedsolo, no repo copy),
  runs the complete native test file, and `rm -rf`s the venv afterwards (no leftover on disk). The
  open concern (any nonzero exit accepted; no `NativeExtensionRequired` diagnostic assertion) is
  correctly carried over. No recorded run is tied to B2 — correct.
- **Row A:** `parity.yml:120+` red leg verified — single `::test_zlib_stream_c0_c5` in an isolated
  copy/venv, asserts rc=1 + diagnostic greps + controls. Fix4's "only `::test_zlib_stream_c0_c5`"
  and "neither" 1 MiB case are accurate.
- **Row C:** `parity.yml:105–119` verified — 4 test files with `-k "not test_c6_1mib"`.
  Collect-only check: **both** 1 MiB IDs (`test_zlib_stream_c6_1mib`, `test_p_c08_c6_1mib`) survive
  the selector (neither id contains the substring `test_c6_1mib`), matching fix4's "both (selector
  matches neither ID)".

## Retained sections

§3 (mktemp-based reproduction requirements), §4 (stable paired snapshot requirement), §5
(qualifications) are carried over from fix3 unchanged in substance; the fix3 §1 row-B attribution
(`phase5_verify.sh:127–154` credited with the historical run) is the one claim explicitly withdrawn,
as the review required.

## Minor observations (non-blocking)

- Row C's "Test set: both files" under-describes the CI parity step, which invokes **four** files
  (native, matrix, determinism, loader); the 1 MiB cell ("both") is still correct because both
  1 MiB-bearing files are among them.
- `scripts/phase5_verify.sh:127–154` is an approximation — `run_criterion8_red` spans ~127–158;
  the cited range covers the substance (venv setup + pytest invocation).

*Read-only review; no source edits, no Git mutations, no benchmarks (one pytest collect-only query).*
