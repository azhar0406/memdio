# Review — Phase 5 evidence-file audit, fix 2 (developer 14e5352a), s24

**Verdict: APPROVED.** All three required changes are closed and every claim reproduces — 49
checks, zero defects. The document is honest about literal output vs inference and about what
provenance does and does not prove.

## RC1 — timestamped bounded inventory (§1) ✓

- The recapture instant `2026-12-17T08:52:27Z` is recorded with a reproduction script; I re-ran
  the script's enumeration at 09:17Z and the 13 top-level matches reproduce **exactly** (the same
  13 basenames, same `phase5-results/` scope) ✓.
- The classification is the right one: 6 C1/C2/C3 run records + 3 C5/C6/C7 run records + 1
  superseded C12 summary + 3 support artifacts (amendment JSON, sidecar, verifier script) = 13 ✓,
  and §6's "nine current run-evidence text records + one superseded C12 summary + three support
  files, not 13 equivalent test results" is stated consistently in both places ✓.
- The prior fix's scope section indeed carried no capture instant (verified empty grep of its
  L9–25) ✓; the fix2's own mtime (08:53) is consistent with the 08:52:27Z capture ✓.

## RC2 — literal output and the superseded C12 history (§3) ✓

- **C3 final:** the file literally prints `11 passed in 1.29s` with exit 0 and `C3-VERDICT=PASS`;
  there is no explicit `0 skipped`/`0 errors` anywhere in the summary (its verify block records
  only `run 1: exit code 0; output_bytes=793`) ✓. The prior audit row overstated those counters;
  fix2's table row now says exactly that ✓. And the claim that the *old* C3 output may carry more
  detail is true: `c3-native-python-byte-parity-s24.txt:29` does print `11 passed, 0 failed,
  0 skipped, 0 errors` ✓.
- **C12 superseded summary:** the header (L17–20) explicitly records the first `cargo deny check`
  from the repository root exiting **1** ("the directory /home/node/work/memdio doesn't contain a
  Cargo.toml file"), the rerun from `memdio-rs` exiting 0, the upward `deny.toml` discovery note,
  the chained five-step command exiting 0 (04:35:39–43Z), 115 tests, 1.100.1 tool versions, and
  license-not-encountered warnings despite deny's PASS ✓. Fix2's §3/§6 rows include the failed
  attempt distinctly ✓.

## RC3 — provenance and header gaps (§4–§5) ✓

- **Amendment JSON:** sidecar hash `a84a5cf7…` matches the JSON bytes (4,762 B) ✓; its content
  carries exactly the findings fix2 reports: old binary `9db3e059…`/8,983,984 B/BuildID
  `7dea2b59…`/mtime 03:38:16Z; `lib.rs`+`dsp.rs` modified 04:08Z (after the build, before the
  04:34Z snapshot); `build.rs` ~04:36Z; withdrawn `2de957b6…`/`d16308e2…` → verified
  `27b19b82…` (4,029 B)/`710a5bee…` (21,749 B); 691/691 files, 18,850,739 bytes; 1.79.0 reported
  vs 1.100.1 ambient; unresolved unknowns listed ✓.
- **C5:** records `snapshot_manifest=…source-snapshot-s24/manifest.json` + full digest `dbaf5a1d…`
  but no ID/identity digest ✓; `cwd=/home/node/work/memdio` recorded ✓; 4 passed, skip check
  PASS ✓.
- **C7:** relative command ✓, no explicit CWD ✓, single `UTC:` timestamp ✓, abbreviated HEAD
  `64fae9b` ✓, manifest digest but no path/ID/identity ✓, uname-only host ✓, exit 0 / 16 passed
  ✓. The "do not infer /home/node/work/memdio from other records" discipline is right.
- **Other older records:** C1-old/C6 digest-only (no path/ID/identity) ✓; C3-old rounded start
  `06:51Z` with no end ✓; C12 pre-toolchain has zero snapshot mentions ✓; the Debian-userland /
  Ubuntu-kernel non-contradiction note is accurate ✓.

## Snapshot pairing (retained findings) ✓

- Both manifests re-hashed live: earlier `dbaf5a1d…` (691 entries / 18,850,739 B), final
  `b3944c7e…` (1,542 / 30,602,759 B); sidecar contents match ✓; snapshot IDs and identity digests
  (`07a76158…`/`faa149c6…`) match the manifest fields ✓.
- Pre-freeze records cite the earlier snapshot; the three final records cite the final snapshot ✓;
  final C3's rebuilt binary metadata (`d70bd1e9…`, 9,188,200 B, BuildID `142fc95a…`, mtime
  07:47:33Z, PyO3 0.29.3) matches its header ✓; final headers (07:52:11/13/14Z) postdate the
  07:51:12Z snapshot capture ✓; the "hashes identify manifests, not live inputs" warning is
  retained ✓.

## Notes (non-blocking)

- §6's C1-old row "less environment detail than final record" is a fair qualitative judgement,
  consistent with the files.
- Read-only claim holds: the fix2 file, the prior fix/review, and all inspected evidence are
  git-clean; no edits, no git mutations, no benchmarks.

*Read-only review: the fix2 document fully read; its inventory script re-run (09:17Z, 13/13 exact
match); C3-final/C3-old/C12-pre-toolchain/C1/C2/C5/C6/C7 headers and result lines re-read; both
manifests and sidecars re-hashed and their entry counts re-parsed; amendment JSON re-read in full
against its sidecar; git status checked; no edits, no git mutations.*
