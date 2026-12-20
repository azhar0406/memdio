# P5-C7-EVIDENCE-FACTS-RL-S26 — live verification of the C7 opt-out leg evidence

**Capture:** 2026-12-18T04:09:35Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of the recorded pytest command, no network call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; checks were performed
with read-only shell tools.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c7-optout-leg-s24.txt`**:

| Property | Requested | Live at 04:09:35Z | Verdict |
|---|---|---|---|
| bytes | 1,256 B | `stat -c %s` = **1256**; Python `len(bytes)` = **1256**; `git cat-file -s HEAD:<path>` = **1256** | **VERIFIED** |
| lines | 16 | `wc -l` = **16**; LF count = **16**; Python `splitlines()` = **16**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `7cf06505…` | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644**; `git diff --stat HEAD -- <path>` empty; last touching commit `dfdef82` | **VERIFIED** |
| mtime | frozen | **2026-12-17 06:51:55Z** (`298023526` ns) | frozen |
| snapshot copy | — | `source-snapshot-final-s24/tree/phase5-results/c7-optout-leg-s24.txt` exists, 1,256 B, sha `7cf06505…3ca58` (identical) | **VERIFIED** |
| manifest | — | final-s24 `manifest.json` L2839–2844: `size: 1256`, `sha256: 7cf06505…3ca58`, `mode: 0o644`, `origin: untracked` | consistent |

**Snapshot nuance:** only the final-s24 snapshot contains this artifact; the older
`source-snapshot-s24/` manifest has no c7-optout file entry (that snapshot predates the record).
The file's L6 references `snapshot_manifest_sha256 dbaf5a1d…a5cd91`, which matches the live
`source-snapshot-s24/manifest.json` digest.

## 2. Content — VERIFIED verbatim (all 16 lines, 0 CR)

```
 1  Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py
 2  Versions: Python 3.11.2, pytest 9.2.0
 3  Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux
 4  UTC: Thu Dec 17 06:51:07 UTC 2026
 5  HEAD: 64fae9b
 6  Snapshot Manifest SHA256: dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91
 7  (blank)
 8  ---
 9  /home/node/work/memdio/.venv/lib/python3.11/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
10  The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.
11  (blank)
12    warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
13  ................                                                         [100%]
14  16 passed in 14.72s
15  ---
16  Exit Code: 0
```

Verified markers: L1 command sets `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0` over both parity matrix
and determinism tests; L2–L5 Python 3.11.2 / pytest 9.2.0, host `a7yr9xquq7` (protected, data only)
Debian kernel string, UTC 2026-12-17T06:51:07Z, HEAD `64fae9b`; L9–L12 captured pytest-asyncio
deprecation warning (not a failure); L13 progress dots `................ [100%]`; L14
**`16 passed in 14.72s`**; L15 `---`; L16 **`Exit Code: 0`** terminal line (file ends LF). No
skipped/failed line is present.

## 3. Adjacent observation (read-only, not edited)

`phase5-results/INDEX.md` (mtime 2026-12-17 04:36Z) L17 lists criterion 7 as **PENDING** with the older
8-file pattern `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt`, and L50/L55/L79 say c7
is "Entirely missing"/pending rerun. Those lines predate the tracked `c7-optout-leg-s24.txt` (06:51Z)
and are stale relative to the live artifact. Flagged only; no file edited.

## 4. Limits

Verifies the stored artifact (identity, Git state, snapshot copy/manifest, verbatim content); does
not re-execute the pytest command and does not adjudicate criterion-7 acceptance.

## Verdict

**VERIFIED.** `phase5-results/c7-optout-leg-s24.txt` is live at **1,256 B / 16 LF lines** (0 CR, fully
terminated), sha256
**`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** (prefix `7cf06505`), identical
to its HEAD blob and final-s24 snapshot copy, tracked mode 100644 and clean, mtime 2026-12-17
06:51:55Z; content records `16 passed in 14.72s` and `Exit Code: 0`.
