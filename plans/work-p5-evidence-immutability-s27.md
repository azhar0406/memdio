# P5-EVIDENCE-IMMUTABILITY-S27 — `phase5-results/*.txt` immutability check

**Capture: 2026-12-18T09:12:24Z.** Read-only: only this report written; no evidence, source, index or
Git edit; no test/build/benchmark/network call. Repo `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). `memdio search` succeeded.

**Scope note.** `plans/phase5-exit-criteria.md` defines criteria 1–16 by commands, not literal `.txt`
paths; the corresponding gate evidence is the 28 top-level `phase5-results/*.txt` files catalogued in
`phase5-results/INDEX.md` (criterion rows 1–26, stale rows 30–35). All 28 are audited below. Session 27
is 2026-12-18; "not modified in s27" means mtime < 2026-12-18T00:00:00Z and content unchanged.

## 0. Bottom line

* **No immutability mismatch.** All 28 evidence files have mtimes in 2026-12-16/17 (newest
  `2026-12-17T07:52:14Z`), all are **tracked with an empty `git diff HEAD`**, and all sha256 values
  match both (i) the hashes recorded for them earlier in session 27 and (ii) the frozen final-s24
  snapshot manifest wherever a manifest entry exists.
* **One explainable manifest difference, not a modification:** `c12-rust-verification-loop.txt` is
  `743c2444ed…` in the final snapshot manifest (and its snapshot-tree copy) but `656002ca1a…` in the
  **older** s24 snapshot manifest — the older generation of the same file, already documented in
  `work-p5-evidence-staleness-s27.md`. Not drift.
* INDEX.md's recorded byte sizes for the six `c12-raw-*` files all match live bytes exactly.
* INDEX's c12 note ("clippy/machete/deny BLOCKED") is stale text; the live file records
  `C12-VERDICT=PASS` with all five tools exit 0. That is an index-text staleness, not an evidence edit
  (the file's git diff is empty and its hash unchanged).

## 1. Full audit table (sha = first 12 hex of live sha256; all values match recorded baselines)

| Criterion | File | Bytes | sha256 (12) | mtime (UTC) | Tracked / git diff vs HEAD | Manifest / verdict check |
|---|---|---:|---|---|---|---|
| 1 | `c1-goldens-check-final-s24.txt` | 5,093 | `0b8f76d477c1` | 2026-12-17T07:52:11Z | tracked / clean | no manifest entry (written post-capture); header pins final snapshot |
| 1 | `c1-goldens-check-s24.txt` | 1,264 | `17d6f8244275` | 2026-12-17T07:45:18Z | tracked / clean | final-s24 manifest match |
| 1 | `c1-goldens-check.txt` | 3,003 | `68f5344e85b7` | 2026-12-17T03:27:59Z | tracked / clean | final + s24 manifest match |
| 2 | `c2-byte-parity-final-s24.txt` | 7,551 | `b3edf050087c` | 2026-12-17T07:52:13Z | tracked / clean | no manifest entry (post-capture) |
| 2 | `c2-byte-parity-s24.txt` | 4,249 | `4d16dd2fdad8` | 2026-12-17T06:51:53Z | tracked / clean | final-s24 manifest match |
| 2 | `c2-byte_parity-ubuntu.txt` | 4,538 | `f93049874d5d` | 2026-12-17T03:28:32Z | tracked / clean | final + s24 manifest match |
| 3 | `c3-native-python-byte-parity-final-s24.txt` | 5,516 | `7dbc44e7dc1d` | 2026-12-17T07:52:14Z | tracked / clean | no manifest entry (post-capture) |
| 3 | `c3-native-python-byte-parity-s24.txt` | 2,919 | `30b2458797a0` | 2026-12-17T06:52:39Z | tracked / clean | final-s24 manifest match |
| 3 | `c3-native-python-byte-parity.txt` | 4,562 | `e4b223e60651` | 2026-12-17T03:46:03Z | tracked / clean | final + s24 manifest match |
| 4 | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 | `8787971e9884` | 2026-12-17T04:35:42Z | tracked / clean | final-s24 manifest match |
| 4 | `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 | `8d94c63ba0a6` | 2026-12-17T04:35:51Z | tracked / clean | final-s24 manifest match |
| 5 | `c5-codec-determinism-s24.txt` | 858 | `9e2b13531429` | 2026-12-17T06:50:58Z | tracked / clean | final-s24 manifest match |
| 6 | `c6-loader-pipeline-parity-s24.txt` | 1,895 | `f157e6541ede` | 2026-12-17T07:15:00Z | tracked / clean | final-s24 manifest match |
| 7 | `c7-optout-leg-s24.txt` | 1,256 | `7cf065056d82` | 2026-12-17T06:51:55Z | tracked / clean | final-s24 manifest match |
| 8 | `c8-native-green-run.txt` | 1,212 | `49e12730d1c8` | 2026-12-17T03:35:21Z | tracked / clean | final + s24 manifest match |
| 8 | `c8-red-leg-scratch-venv.txt` | 35,134 | `c2c29cfbe7b8` | 2026-12-17T03:45:28Z | tracked / clean | final + s24 manifest match |
| 9 | `c9-no-tolerance-grep.txt` | 720 | `a3e5cb748619` | 2026-12-16T18:45:20Z | tracked / clean | final + s24 manifest match |
| 10 | `c10-no-pymc-grep.txt` | 447 | `311b2b005cb5` | 2026-12-16T18:45:20Z | tracked / clean | final + s24 manifest match |
| 11 | `c11-no-conditional-ecc-grep.txt` | 399 | `8c002f6e9789` | 2026-12-16T18:45:20Z | tracked / clean | final + s24 manifest match |
| 12 | `c12-rust-verification-loop.txt` | 6,875 | `743c2444edc7` | 2026-12-17T07:46:33Z | tracked / clean | final manifest + snapshot-tree copy match; **s24 manifest = `656002ca1a…` (older generation, see §2)**; file verdict `C12-VERDICT=PASS` |
| 12 | `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 | `d32760b87a10` | 2026-12-17T07:44:35Z | tracked / clean | final-s24 manifest match |
| 12 | `c12-raw-clippy.txt` | 299 | `2a77cbdc5a00` | 2026-12-16T18:16:41Z | tracked / clean | final + s24 manifest match; INDEX size 299 MATCH |
| 12 | `c12-raw-extra.txt` | 740 | `6c20a80e5541` | 2026-12-16T18:20:18Z | tracked / clean | final + s24 manifest match; INDEX size 740 MATCH |
| 12 | `c12-raw-fmt.txt` | 3,601 | `486f7f6c99f5` | 2026-12-16T18:16:42Z | tracked / clean | final + s24 manifest match; INDEX size 3601 MATCH |
| 12 | `c12-raw-machete-deny.txt` | 442 | `515b1d942360` | 2026-12-16T18:16:41Z | tracked / clean | final + s24 manifest match; INDEX size 442 MATCH |
| 12 | `c12-raw-test.txt` | 25,155 | `26d539178fb5` | 2026-12-16T18:20:01Z | tracked / clean | final + s24 manifest match; INDEX size 25155 MATCH |
| 12 | `c12-raw-versions.txt` | 835 | `797ff188bf78` | 2026-12-16T18:16:37Z | tracked / clean | final + s24 manifest match; INDEX size 835 MATCH |
| 15 | `c15-parity-doc-set-equality.txt` | 2,342 | `5d62a9689d47` | 2026-12-16T18:45:20Z | tracked / clean | final + s24 manifest match |
| 13/14/16 | *(no `.txt`: `c13-parity-ci-run.json`, `c14-phase4-schema-fixture.json`, `c16-divergence-review.md`)* | — | — | — | — | out of `.txt` scope; C13 absent, C14/C16 present as before |

## 2. Checks performed and mismatches

1. **mtime (session-27 modification test):** all 28 mtimes are 2026-12-16T18:16:37Z …
   2026-12-17T07:52:14Z. **Zero** files have a 2026-12-18 (session-27) mtime.
2. **sha256 vs earlier session-27 record:** all 28 prefixes match the values recorded in
   `plans/work-p5-evidence-staleness-s27.md` (written 08:34Z this session) — no in-session change.
3. **sha256 vs frozen manifests:** of the 22 files with a `source-snapshot-final-s24/manifest.json`
   entry, all match; of the 15 with a `source-snapshot-s24/manifest.json` entry, all match except c12
   (below). Live snapshot-tree copies (final tree) match for every file that has one.
4. **`git diff HEAD` per file:** empty for all 28; all are tracked. No evidence file is part of the
   session-27 working-tree modifications (those are `decisions.md`, `memdio-issues.md`,
   `memdio-rs/README.md`, `memdio_rs/__init__.py`, `plans/phase5-exception-ledger.md`, `status.md`).
5. **INDEX.md expected values:** the six `c12-raw-*` byte sizes match exactly; presence verdicts are
   consistent with the files on disk. INDEX's stale c12 "BLOCKED" note is text in INDEX only.

**Mismatches found:** none of immutability. The single hash divergence is
`c12-rust-verification-loop.txt`: final-s24 manifest/tree `743c2444ed…` = live, versus old-s24
manifest `656002ca1a…` (10,917 B older generation). Pre-existing and documented; not a session-27
edit.

## 3. Conclusion

All `phase5-results/*.txt` evidence named for criteria 1–16 is **immutable** through session 27:
unchanged mtimes, unchanged bytes, empty git diffs, and hashes consistent with the recorded baselines
and the frozen snapshot. No evidence needs restoration. Gate readiness is unchanged by this check
(C13/C16/C12 remain the open items per `work-p5-exit-gate-state-s26.md`); this audit addresses only
evidence integrity, not acceptance.
