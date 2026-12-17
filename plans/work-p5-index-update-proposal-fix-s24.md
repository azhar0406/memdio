# Phase 5 INDEX.md update proposal — FIX (session 24)

**Date:** 2026-12-17 UTC · **Capture instant:** `2026-12-17T08:10:42Z` · **Branch/HEAD:**
`phase5-parity` / `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** READ-ONLY. This file is the only artifact written. `phase5-results/INDEX.md` was **not**
edited. No source, evidence, Git ref, or index byte was changed; no benchmark was run.

**Inputs read:**

| Input | Status |
|---|---|
| `plans/work-p5-index-update-proposal-s24.md` | **ABSENT at 08:07Z** — `ls`, `find`, and filename globs returned nothing. This fix therefore reconstructs the proposal from the available audit, its review, and the live directory; it does not cite the missing file as evidence. |
| `plans/work-p5-index-audit-fix-s24.md` | present, 458 lines — the audit being fixed |
| `plans/review-p5-index-audit-fix-s24.md` | present — **CHANGES_REQUESTED**, 4 required changes |
| `phase5-results/INDEX.md` | present, 8,095 B, mtime `2026-12-17T04:36:25Z`, untracked (`git status`), unmodified by this task |
| `phase5-results/` | live top-level inventory, 45 entries |

This revision answers the review's four required changes: reconciled script counts (§1), complete
top-level unlisted set including the directories and audit scripts (§3), concrete stale-status list
(§4), explicit "INDEX does not index the snapshot `tree/` contents" finding (§3.4), and corrected
internal arithmetic (§5). Every proposed entry is checked against the live filesystem (§6); no
entry is invented.

---

## 1. Count reconciliation — script vs. top-level sets

### 1.1 Live counts at `2026-12-17T08:10:42Z`

`phase5-results/` top level contains **45 entries = 37 files + 8 directories**.

Running the existing helper `python3 phase5-results/audit_index_fix.py` (exit 0) printed:

```text
Files listed in INDEX.md: 28
Files on disk: 45
Missing files: 9
Unlisted files: 26
Stale files still present: 6
New files since audit: 24
```

Those six numbers are **token-set** results, not top-level entry counts. They reconcile as follows.

### 1.2 Why the helper reports 28 listed / 9 missing / 26 unlisted

The helper's `read_index()` extracts backticked `*.txt`, `*.json`, `*.md`, and `dir/` tokens. It does
not expand brace patterns and does not resolve prose cross-references. At the capture instant:

| Helper bucket | Count | Composition |
|---|---:|---|
| Listed tokens | 28 | 19 present literal top-level files + 1 expected-absent literal (`c13-parity-ci-run.json`, CI-only) + 3 prose cross-references (`decisions.md`, `work-p5-c13-access-s23.md`, `work-p5-rerun-checklist-s23.md`) + 5 unresolved pattern tokens (`c12-raw-*.txt`, `c2-byte_parity-{ubuntu,macos}.txt`, the c5/c6/c7 brace patterns) |
| Missing tokens | 9 | 1 glob artifact (`c12-raw-*.txt`; all six matching files exist) + 4 brace patterns (`c2`, `c5`, `c6`, `c7`; the c2 Ubuntu file exists) + 3 cross-directory prose references + 1 expected CI-only name (`c13-parity-ci-run.json`) |
| Unlisted entries | 26 | `INDEX.md` itself (uppercase name missed by the helper's lowercase regex) + the **25 literal top-level unlisted entries** in §3 |
| Stale entries | 6 | the six `c12-raw-*.txt` files, all present |
| New entries | 24 | all unlisted except `INDEX.md` and `audit_index.py` (the helper's exclusion list) |

### 1.3 Reconciled, authoritative sets used in this proposal

| Set | Count | Definition |
|---|---:|---|
| Top-level entries | **45** (37 files + 8 dirs) | `os.listdir('phase5-results')` |
| Effectively covered by INDEX | **21** | 19 literal top-level files + 1 pattern-covered file (`c2-byte_parity-ubuntu.txt` under `c2-byte_parity-{ubuntu,macos}.txt`) + `INDEX.md` (self-reference) |
| Literal-unlisted | **25** | 17 files + 8 dirs not named literally anywhere in INDEX.md |
| Uncovered by any INDEX reference | **24** | 25 minus `c2-byte_parity-ubuntu.txt` (pattern-covered) |
| Stale-marked files present | **6** | `c12-raw-clippy/extra/fmt/machete-deny/test/versions.txt` |
| Stale status rows | **9** | c5, c6, c7, c9, c10, c11, c12, c15, c16 — see §4.2 |
| Additional plan/criterion mismatch | **1** | c2 row expects a macOS cell although criterion 2 is Local-only — see §4.3 |
| Unexpected listed-missing | **0** | Every row marked PRESENT has its file on disk |

The 21 covered and 25 literal-unlisted sets overlap only on `c2-byte_parity-ubuntu.txt`
(21 + 25 − 1 = 45). The `INDEX.md` self-reference is excluded from the unlisted *evidence* count by
rule: the index is the inventory itself, not an evidence artifact. `local-evidence.md` is referenced
in the presence line and counted as covered, but it is not a criterion row.

---

## 2. Set L — the listed set (current INDEX.md)

INDEX.md has **16 criterion rows**. Their live state is:

| # | INDEX presence now | Live check | Classification |
|---:|---|---|---|
| 1 | PRESENT | `c1-goldens-check.txt` exists | current; s24/final variants unlisted |
| 2 | PRESENT (ubuntu) | `c2-byte_parity-ubuntu.txt` exists (pattern-covered); macOS file absent | current; s24/final variants unlisted; macOS expectation is not required by criterion 2 |
| 3 | PRESENT | `c3-native-python-byte-parity.txt` exists | current; s24/final/green variants unlisted |
| 4 | PRESENT (local Debian) | both `c4-codec-matrix-local-debian-py3.11-USE_RUST0/1.txt` exist | current |
| 5 | PENDING | `c5-codec-determinism-s24.txt` exists; no 16-cell matrix | **stale row** (§4.2) |
| 6 | PENDING | `c6-loader-pipeline-parity-s24.txt` exists; no 16-cell matrix | **stale row** |
| 7 | PENDING | `c7-optout-leg-s24.txt` exists; no 8-cell matrix | **stale row** |
| 8 | PRESENT | `c8-red-leg-scratch-venv.txt` exists | current |
| 9 | PRESENT, NOT ACCEPTANCE-GRADE | header + inverted `!` command now present; exit 0 | **stale row** |
| 10 | PRESENT, INCOMPLETE HEADER | tool/host/UTC header now present; exit 0 | **stale row** |
| 11 | PRESENT | header present; exit 0 | **stale "missing header" note** |
| 12 | PRESENT (BLOCKED steps) | file records all five steps and `# C12-VERDICT=PASS` | **stale row** |
| 13 | CI-ONLY | absent locally, as labeled | correct; outside this directory |
| 14 | PRESENT | `c14-phase4-schema-fixture.json` exists | current |
| 15 | PRESENT, INCOMPLETE HEADER | tool/host/UTC header now present; PASS | **stale row** |
| 16 | PENDING | `c16-divergence-review.md` exists, 243 lines, D1–D5 at older HEAD `c1ec536` | **stale row** |

**Listed files present:** 13 criterion evidence files (`c1`, `c2-ubuntu`, `c3`, `c4`×2, `c8`, `c9`,
`c10`, `c11`, `c12`, `c14`, `c15`, `c16`) + the 6 stale files + 2 meta references (`INDEX.md`,
`local-evidence.md`) = **21 covered entries** (19 literal + 1 pattern + the index itself).

**Listed but absent:** only the explicitly non-local names (macOS c2 cell, c5/c6/c7 matrix cells,
c13 CI files). After applying the Local-only criterion text, **0 top-level files are required and
missing**; c13 remains CI-ONLY outside this directory.

---

## 3. Set U — present but not listed (25 literal entries, all dispositioned)

### 3.1 Unlisted files (17) with live size and sha256

| # | File | Bytes | sha256 | Proposed disposition |
|---:|---|---:|---|---|
| U1 | `audit_index.py` | 4,472 | `9ae47b0ba61cb2c40840bf2d39cb779d2a2ff6231954765d836d7bf7e6a3d716` | §5.3 audit tooling; not evidence |
| U2 | `audit_index_fix.py` | 5,080 | `261cfe01fd216c0f83db420d018f619d40c0921b410e58a2d25b31b27c64335c` | §5.3 audit tooling; not evidence |
| U3 | `c1-goldens-check-final-s24.txt` | 5,093 | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | row 1 (final-freeze) |
| U4 | `c1-goldens-check-s24.txt` | 1,264 | `17d6f8244275c4c85101901940d52e2abc624187a1add01657ccfbe6bec4ecbe` | row 1 (historical s24 live-tree) |
| U5 | `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 | `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0` | row 12 (historical pre-fix) |
| U6 | `c2-byte-parity-final-s24.txt` | 7,551 | `b3edf050087cbc7a17c130e1af072778b5e8fd8fad78cc0ff368a7ff2a47d757` | row 2 (final-freeze) |
| U7 | `c2-byte-parity-s24.txt` | 4,249 | `4d16dd2fdad8599e3864bf003888d60b9ae303c9b61edfab4eab34c4e2f75b12` | row 2 (s24) |
| U8 | `c2-byte_parity-ubuntu.txt` | 4,538 | `f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd` | row 2 (pattern-covered; name it literally) |
| U9 | `c3-native-python-byte-parity-final-s24.txt` | 5,516 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` | row 3 (final-freeze) |
| U10 | `c3-native-python-byte-parity-s24.txt` | 2,919 | `30b2458797a0b1273d0fa9257989698c20172d88d80b47bf2de4c9b8cdfb5da8` | row 3 (s24) |
| U11 | `c5-codec-determinism-s24.txt` | 858 | `9e2b13531429723564581716e62b7a05dfb27bb4e201167c90a7294582c17a41` | row 5 (local-only) |
| U12 | `c6-loader-pipeline-parity-s24.txt` | 1,895 | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | row 6 (local-only) |
| U13 | `c7-optout-leg-s24.txt` | 1,256 | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | row 7 (local-only) |
| U14 | `c8-native-green-run.txt` | 1,212 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | row 3 green control |
| U15 | `source-snapshot-s24-provenance-amendment-01.json` | 4,762 | `a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5` | §5.2 supporting S2 |
| U16 | `source-snapshot-s24-provenance-amendment-01.sha256` | 115 | `c609f2429d2c6b9edafdc8191934cdef6b3edb5611584a2d841039bb8dc4a3bd` | §5.2 supporting S3 |
| U17 | `source-snapshot-s24-verify-v2.py` | 9,933 | `b092ede6f97d9f06983e81587a96baa636071a0faf7b4aa9b03823b89c4d97ba` | §5.2 supporting S4 |

U16 is the checksum file for U15; its single line is
`a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5  source-snapshot-s24-provenance-amendment-01.json`,
which matches U15's hash — the pairing is verified, not asserted.

### 3.2 Unlisted directories (8) with live content identity

| # | Directory | Files | Bytes | Directory digest (sha256 of sorted `sha256  relpath`) | Proposed disposition |
|---:|---|---:|---:|---|---|
| U18 | `c12-raw-final-s23/` | 6 | 22,753 | `bd127570f743913f666b2e3d33d065288dda9187b325a359cb9f7e1206961e01` | §5.3 raw run |
| U19 | `c12-raw-final-s23-retry2/` | 6 | 35,141 | `5f02d14755a9a8ce6ea086f68daa5593c45dc354d9eee450c4efe4f229b8cf3c` | §5.3 raw run |
| U20 | `c12-raw-final-s24/` | 11 | 21,569 | `975daa4c8716b0a6a0a4144a72d17fc9b7fdef0499dc88f29aa775e0c9008ece` | §5.3 raw run |
| U21 | `c12-raw-final-s24-fix/` | 12 | 12,322 | `01039a23530d7ae2ae27504676218e4d45cdcf31d20a61330c0d6abf99193c95` | §5.3 raw run |
| U22 | `c12-raw-final-s24-fix2/` | 13 | 10,771 | `179f04aa256f5ed2874c9e3c417bc3f0cf7a3f1a96a9665dee30e674febac8fc` | §5.3 raw run |
| U23 | `c12-raw-final-s24-toolchain-fix/` | 19 | 14,676 | `c4513a52214532454bdf874f585f2bc17cb2221c4cbdb74aeba76f8fdb6bdbaf` | §5.3 raw run |
| U24 | `source-snapshot-s24/` | 697 | 19,085,455 | `aa3b83d8cf769a7fb173a340774842c26180dcee3bac7d8801a4fe39e23a152a` | §5.2 snapshot archive |
| U25 | `source-snapshot-final-s24/` | 1,548 | 31,154,409 | `7bc215bb46cb35cce3b010c0b9819c3a3e725256e594cd091eb3b2fb2737a3e2` | §5.2 snapshot archive |

### 3.3 Disposition arithmetic for Set U

| Disposition | Entries | Count |
|---|---|---:|
| Add to criterion rows | U3–U14 | 12 files |
| Supporting files | U15–U17 | 3 files |
| Snapshot archives | U24, U25 | 2 dirs |
| Raw C12 run directories | U18–U23 | 6 dirs |
| Audit tooling | U1, U2 | 2 files |
| **Total** | | **25** |

No unlisted entry is left without a destination. `c2-byte_parity-ubuntu.txt` is listed once in the
unlisted bucket because INDEX names only the brace pattern; the edit makes it a literal name.

### 3.4 The tree/ finding (previously unstated)

Neither snapshot tree is indexed, and **INDEX.md must not index their contents**: `source-snapshot-s24/`
contains a `tree/` copy of 690 files and `source-snapshot-final-s24/` contains a `tree/` copy of 1,541
files (verified by the directory digests above). INDEX is a top-level evidence inventory; the
archived source trees are searchable copies, not additional evidence rows. The proposal therefore
lists only the two top-level directories with their file count and digest, and explicitly says the
`tree/` contents are out of scope.

---

## 4. Set S — stale entries (6 files + 9 rows + 1 mismatch = 16 items)

### 4.1 Stale files still present (6, unchanged by this proposal)

| File | Bytes recorded in INDEX | Live bytes | Status |
|---|---:|---:|---|
| `c12-raw-clippy.txt` | 299 | 299 | STALE, present |
| `c12-raw-extra.txt` | 740 | 740 | STALE, present |
| `c12-raw-fmt.txt` | 3,601 | 3,601 | STALE, present |
| `c12-raw-machete-deny.txt` | 442 | 442 | STALE, present |
| `c12-raw-test.txt` | 25,155 | 25,155 | STALE, present |
| `c12-raw-versions.txt` | 835 | 835 | STALE, present |

The proposal keeps them in the "Stale / deprecated files" section until a separately authorized
deletion; they are **not** counted as evidence. No deletion is performed here (read-only).

### 4.2 Stale status rows (9) — quoted INDEX text vs. live evidence

| Row | INDEX currently says | Live evidence | Required edit |
|---:|---|---|---|
| 5 | `PENDING`; 16-cell `c5-determinism-…` matrix expected | `c5-codec-determinism-s24.txt`: `4 passed in 2.42s`, exit 0; criterion 5 is **Local-only** (`plans/phase5-exit-criteria.md` item 5) | mark PRESENT (local-only); matrix name is not required |
| 6 | `PENDING`; 16-cell `c6-loader-contract-…` matrix expected | `c6-loader-pipeline-parity-s24.txt`: `12 passed in 11.59s`, exit 0; criterion 6 Local-only | mark PRESENT (local-only) |
| 7 | `PENDING`; 8-cell `c7-optout-leg-…` matrix expected | `c7-optout-leg-s24.txt`: `16 passed in 14.72s`, exit 0; criterion 7 Local-only | mark PRESENT (local-only) |
| 9 | `PRESENT, NOT ACCEPTANCE-GRADE`; "no inverted `!`, wrong file set" | file line 2: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' …`; `Scope: verbatim criterion-9 file set`; header present; exit 0 | mark PRESENT; remove stale caveats |
| 10 | `PRESENT, INCOMPLETE HEADER`; "Missing tool version/host/UTC" | file lines 3–5 carry `Tool version: grep 3.8`, `Host OS: Debian GNU/Linux 12`, `UTC timestamp: 2026-12-16T18:45:09Z` | mark PRESENT; header is complete |
| 11 | main row PRESENT, but "Missing headers" list says "No header" | file carries the same tool/host/UTC header; exit 0 | delete the c11 missing-header bullet |
| 12 | `PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)`; "tools not installed" | file records all five steps on pinned 1.85.0 and ends `# C12-VERDICT=PASS`; clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3 | mark PRESENT; drop BLOCKED text |
| 15 | `PRESENT, INCOMPLETE HEADER`; "Missing tool version/host/UTC" | file lines carry `Tool version: Python 3.11.2; grep 3.8`, `Host OS: Debian GNU/Linux 12`, `UTC timestamp: 2026-12-16T18:45:12Z`; verdict PASS | mark PRESENT; header is complete |
| 16 | `PENDING`; "Manual review … needs rerun" | `c16-divergence-review.md` exists, 243 lines, D1–D5 with verdicts, recorded at HEAD `c1ec536` (older than current `64fae9b`) | mark PRESENT (older HEAD), require refresh before acceptance; do not leave PENDING |

### 4.3 Additional plan/criterion mismatch (1)

Row 2 expects `c2-byte_parity-{ubuntu,macos}.txt` and labels macOS `PENDING`. Criterion 2 is
**Local-only** (`plans/phase5-exit-criteria.md` item 2), so a macOS file is not required; the
`{py}×{os}` matrix belongs to criterion 13. The edit replaces the matrix wording with the exact
Ubuntu file plus the two s24 runs, and states that macOS is covered only by c13's CI matrix.

### 4.4 Timestamps corrected (fixes the audit-fix's wrong "created" times)

The audit-fix said the `final-s24` files were created at 07:45 and the green run at 07:16. Live
mtimes are:

| File | Live mtime (UTC) | Correction |
|---|---|---|
| `c1-goldens-check-final-s24.txt` | `2026-12-17T07:52:11Z` | not 07:45 |
| `c2-byte-parity-final-s24.txt` | `2026-12-17T07:52:13Z` | not 07:45 |
| `c3-native-python-byte-parity-final-s24.txt` | `2026-12-17T07:52:14Z` | not 07:45 |
| `c8-native-green-run.txt` | `2026-12-17T03:35:21Z` | not 07:16; predates `INDEX.md` (04:36Z), so it is not "new since the audit" |

The other s24 files' times are `c1-s24 07:45:18Z`, `c2-s24 06:51:53Z`, `c3-s24 06:52:39Z`,
`c5 06:50:58Z`, `c6 07:15:00Z`, `c7 06:51:55Z`, `c12-pre-fix 07:44:35Z`, provenance amendment
`07:51:52Z`, verifier `07:51:14Z`.

### 4.5 Stale-set count

**16 items = 6 stale files + 9 stale status rows + 1 plan/criterion mismatch.** All 16 are addressed
by §5; none is silently dropped.

---

## 5. Proposed INDEX.md edits (self-contained; not applied)

### 5.1 Replace the 11 stale/under-specified criterion rows

Use these exact rows. Presence strings remain within the existing vocabulary; notes carry the
qualification.

```markdown
| 1 | Golden vectors stable | `c1-goldens-check.txt` (canonical); `c1-goldens-check-s24.txt` (s24 live-tree, historical); `c1-goldens-check-final-s24.txt` (final-freeze snapshot) | **PRESENT** | Canonical and final-freeze runs exit 0 with `--check OK: no drift`; the s24 file is historical live-tree evidence, not snapshot-attributed. |
| 2 | Rust byte parity | `c2-byte_parity-ubuntu.txt` (canonical); `c2-byte-parity-s24.txt` (s24, rustc 1.100.1); `c2-byte-parity-final-s24.txt` (final-freeze, rustc 1.85.0) | **PRESENT** | All three exit 0, 72 passed. Criterion 2 is Local-only; macOS is covered only by c13's CI matrix, not by this row. |
| 3 | Native/Python byte parity + guards | `c3-native-python-byte-parity.txt`; `c3-native-python-byte-parity-s24.txt`; `c3-native-python-byte-parity-final-s24.txt`; green control `c8-native-green-run.txt` | **PRESENT** | 11 passed / 0 skipped per criterion run; final-freeze `C3-VERDICT=PASS`; green control 81 passed, exit 0. |
| 5 | Determinism | `c5-codec-determinism-s24.txt` | **PRESENT (local-only)** | Criterion 5 is Local-only (`phase5-exit-criteria.md` item 5); 4 passed in 2.42s, exit 0. The 16-cell matrix name is not required. |
| 6 | Loader contract | `c6-loader-pipeline-parity-s24.txt` | **PRESENT (local-only)** | Criterion 6 is Local-only; 12 passed in 11.59s, exit 0. The 16-cell matrix name is not required. |
| 7 | Opt-out leg | `c7-optout-leg-s24.txt` | **PRESENT (local-only)** | Criterion 7 is Local-only; 16 passed in 14.72s, exit 0. The 8-cell matrix name is not required. |
| 9 | No numeric tolerance | `c9-no-tolerance-grep.txt` | **PRESENT** | Exact criterion-9 command with inverted `!`; tool/host/UTC header present; exit 0, empty match set. |
| 10 | No `_PyMC` authority | `c10-no-pymc-grep.txt` | **PRESENT** | Tool/host/UTC header present; exit 0, empty output. |
| 11 | No conditional ECC path | `c11-no-conditional-ecc-grep.txt` + pointer to c4 | **PRESENT** | Tool/host/UTC header present; exit 0, empty output. |
| 12 | Rust verification loop | `c12-rust-verification-loop.txt` (canonical); `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (historical, 1.100.1) | **PRESENT** | Refreshed 2026-12-17T07:46:29Z on pinned 1.85.0; fmt/clippy/test/machete/deny all recorded; `# C12-VERDICT=PASS`. |
| 15 | Docs/test filename set equality | `c15-parity-doc-set-equality.txt` | **PRESENT** | Tool/host/UTC header present; both-direction set equality PASS; forbidden-wording grep empty. |
| 16 | No divergent shipped path / exception | `c16-divergence-review.md` | **PRESENT (older HEAD)** | 243-line D1–D5 review with verdicts, recorded at HEAD `c1ec536` (older than `64fae9b`); refresh before acceptance. |
```

Rows 4, 8, 13, 14 stay byte-exact: row 4 already records the local Debian evidence, row 8 and row 14
are accurate, and row 13 is correctly CI-ONLY.

### 5.2 Add a Supporting files + snapshot archives section

```markdown
## Supporting files (not acceptance evidence)

| # | File | Purpose | Status |
|---|---|---|---|
| S1 | `source-snapshot-s24/manifest.json` | Determinism snapshot manifest | **PRESENT** — sha256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| S2 | `source-snapshot-s24-provenance-amendment-01.json` | Snapshot provenance amendment | **PRESENT** — sha256 `a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5` |
| S3 | `source-snapshot-s24-provenance-amendment-01.sha256` | Checksum for S2 | **PRESENT** — matches S2 |
| S4 | `source-snapshot-s24-verify-v2.py` | Snapshot verifier | **PRESENT** |

## Snapshot archives (top level only; contents are not indexed)

| Directory | Files | Bytes | Note |
|---|---:|---:|---|
| `source-snapshot-s24/` | 697 | 19,085,455 | stable snapshot; `tree/` copy is not an evidence row |
| `source-snapshot-final-s24/` | 1,548 | 31,154,409 | final freeze; `tree/` copy is not an evidence row |

INDEX.md does not index the `tree/` contents of either snapshot. Only these top-level directories and
the s24 manifest are referenced.
```

The manifest (`S1`) is inside `source-snapshot-s24/`; it is a supporting file, not a separate
top-level entry. That is why §3 counts 3 supporting files at top level and §5.2 lists 4 support rows.

### 5.3 Add a raw-run / tooling section (non-evidence)

```markdown
## Raw runs and audit tooling (not acceptance evidence)

- `c12-raw-final-s23/`, `c12-raw-final-s23-retry2/`, `c12-raw-final-s24/`, `c12-raw-final-s24-fix/`,
  `c12-raw-final-s24-fix2/`, `c12-raw-final-s24-toolchain-fix/` — raw C12 run logs; the canonical
  evidence is `c12-rust-verification-loop.txt`.
- `audit_index.py`, `audit_index_fix.py` — read-only audit helpers; not evidence.
```

### 5.4 Retain the stale section, then the post-edit arithmetic

The six `c12-raw-*.txt` entries stay in the stale section with their current sizes until a separate
authorized deletion. After the edits above, every top-level entry has exactly one classification:

| Class | Entries | Count |
|---|---|---:|
| Criterion evidence files (rows 1–16) | U3–U14 plus the 12 already-listed evidence files | **24** |
| Supporting files | U15–U17 | **3** |
| Snapshot archive directories | U24, U25 | **2** |
| Raw C12 run directories | U18–U23 | **6** |
| Audit tooling | U1, U2 | **2** |
| Stale files (retained) | six `c12-raw-*.txt` | **6** |
| Meta | `INDEX.md`, `local-evidence.md` | **2** |
| **Total** | | **45** |

Post-edit: **45/45 top-level entries classified, 0 unlisted, 0 unexpected missing.** The `tree/`
contents remain intentionally unindexed (§3.4).

---

## 6. No-hallucination verification (read-only, self-contained)

Run from `/home/node/work/memdio`. This script does not import `audit_index_fix.py` (which would
create `phase5-results/__pycache__`); it parses INDEX.md and the directory directly and asserts every
path named in this proposal exists.

```bash
cd /home/node/work/memdio
python3 - <<'PY'
import os, hashlib
R='phase5-results'
ENTRIES=sorted(os.listdir(R))
FILES=[e for e in ENTRIES if os.path.isfile(os.path.join(R,e))]
DIRS=[e for e in ENTRIES if os.path.isdir(os.path.join(R,e))]
idx=open(os.path.join(R,'INDEX.md')).read()
listed=[e for e in ENTRIES if e in idx]
unlisted=[e for e in ENTRIES if e not in idx]
assert len(ENTRIES)==45 and len(FILES)==37 and len(DIRS)==8, (len(ENTRIES),len(FILES),len(DIRS))
assert len(unlisted)==25 and len(listed)==20, (len(listed),len(unlisted))
proposed=[
 'audit_index.py','audit_index_fix.py','c1-goldens-check-final-s24.txt','c1-goldens-check-s24.txt',
 'c12-rust-verification-loop-pre-toolchain-fix-s24.txt','c2-byte-parity-final-s24.txt',
 'c2-byte-parity-s24.txt','c2-byte_parity-ubuntu.txt','c3-native-python-byte-parity-final-s24.txt',
 'c3-native-python-byte-parity-s24.txt','c5-codec-determinism-s24.txt','c6-loader-pipeline-parity-s24.txt',
 'c7-optout-leg-s24.txt','c8-native-green-run.txt','source-snapshot-s24-provenance-amendment-01.json',
 'source-snapshot-s24-provenance-amendment-01.sha256','source-snapshot-s24-verify-v2.py',
 'c12-raw-final-s23','c12-raw-final-s23-retry2','c12-raw-final-s24','c12-raw-final-s24-fix',
 'c12-raw-final-s24-fix2','c12-raw-final-s24-toolchain-fix','source-snapshot-s24','source-snapshot-final-s24']
missing=[p for p in proposed if not os.path.exists(os.path.join(R,p))]
assert not missing, missing
for p in proposed:
    q=os.path.join(R,p)
    if os.path.isfile(q):
        b=open(q,'rb').read()
        print('FILE', len(b), hashlib.sha256(b).hexdigest(), p)
    else:
        n=sum(len(fs) for _,_,fs in os.walk(q))
        print('DIR ', n, p)
print('PASS entries=45 files=37 dirs=8 literal_listed=20 literal_unlisted=25 proposed=25')
PY
```

Observed result at the capture instant: the two assertions pass, all 25 proposed paths exist, and
the printed file hashes match the values in §3.1. No `__pycache__` is created.

---

## 7. Gaps and limits

1. **The named input `plans/work-p5-index-update-proposal-s24.md` does not exist.** This proposal is
   reconstructed from `plans/work-p5-index-audit-fix-s24.md`, its review, and live state. If that
   file is produced later, its counts must be reconciled against §1 rather than merged blindly.
2. **c16 is recorded at an older HEAD** (`c1ec536` vs `64fae9b`). The row is marked PRESENT (older
   HEAD), not accepted; a refresh is required before exit.
3. **The six stale files are not deleted.** Deletion is outside a read-only proposal and needs an
   authorized owner; INDEX keeps them labeled STALE.
4. **The six `c12-raw-final-*` directories are retained.** They are classified as raw runs, not
   evidence; removing them is a separate retention decision.
5. **Counts drift.** The tree is shared; every number is stamped `2026-12-17T08:10:42Z`. Re-run §6
   before applying the edit; do not rewrite the capture counts.
6. **The snapshot `tree/` contents are intentionally unindexed.** INDEX cannot enumerate 2,231
   archived files without turning an evidence index into a copy inventory; the two top-level
   directories and digests are recorded instead.

---

## 8. What this task did not do

It did not edit `phase5-results/INDEX.md`, any evidence file, source, test, config, or Git ref. It
did not delete the stale files or the raw directories, did not rerun pytest/cargo/maturin, and did
not run a benchmark. The only write is this proposal file. A transient `phase5-results/__pycache__`
created by an inspection import of `audit_index_fix.py` was removed immediately; `phase5-results/`
has no `__pycache__` at report time.
