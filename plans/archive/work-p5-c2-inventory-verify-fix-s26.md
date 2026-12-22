# WORK — P5 C2 parity inventory verification, REVISED (s26)

**Task:** fix `plans/work-p5-c2-inventory-verify-s26.md` per the CHANGES_REQUESTED review
`plans/review-work-p5-c2-inventory-verify-s26.md`: correct the file-history claim, the inventory
scope, and the historical-metadata inferences. This file is the revised report and supersedes the
original where they differ.

**Mode:** READ-ONLY. Only this report file was written. No source, test, `PARITY.md`, decision,
plan or Git file was edited, moved or deleted; no Git-mutating command; no benchmark; no test run.
All live figures are point-in-time captures of the shared worktree at this session and are not a
baseline for earlier sessions.

**Capture:** 2026-12-17 (session 26) · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, commit timestamp
`2026-12-17 10:41:26 +0000`).

## Verdict (revised)

The original report's blanket conclusions — "the parity files are unchanged since `df4d6f9`" and
"all substantive file claims reproduce" — are **withdrawn**. Existence and git-tracked status of
the 14 enumerated paths do reproduce, and the few recorded sizes reproduce, but **8 of the 14
paths have different content at HEAD than at `df4d6f9`**. The inventory is **13 core paths plus one
separately listed benchmark**, not "14 PARITY.md test files". There are **five** numbered
discrepancies, of which only one is a directly disproven historical claim about a fixed commit;
the others are either current observations that cannot establish what was true when s25 was written,
or claims for which no baseline was preserved.

## 1. Corrected inventory scope — explicit path set and roles

The s25 categories (`plans/work-p5-c2-inventory-s25.md:26–91`) sum to **13 core paths**; the 14th is
the separately listed benchmark file `memdio-rs/bench/test_compose_parity.py`. All 14 exist and are
git-tracked at HEAD (verified with `test -e` and `git ls-files --error-unmatch`).

| # | Path | Role | In `PARITY.md` §4? |
|---|---|---|---|
| 1 | `PARITY.md` | specification (204 lines, 14,688 B) | n/a (the spec itself) |
| 2 | `tests/test_native_python_byte_parity.py` | Python test module | yes (L149) |
| 3 | `tests/test_codec_determinism.py` | Python test module | yes (L150) |
| 4 | `tests/test_codec_parity_matrix.py` | Python test module | yes (L151) |
| 5 | `tests/test_loader_pipeline_parity.py` | Python test module | yes (L152) |
| 6 | `tests/test_parity_native_locator.py` | Python test module | yes (L153) |
| 7 | `tests/_parity_native.py` | Python **helper**, not a test module | no |
| 8 | `memdio-rs/tests/byte_parity.rs` | Rust test file | no (Rust tests are not in §4) |
| 9 | `memdio-rs/tests/dsp_parity_and_ecc.rs` | Rust test file | no |
| 10 | `memdio-rs/tests/parity_goldens.rs` | generated Rust golden constants | no |
| 11 | `memdio-rs/tests/gen_parity_goldens.py` | **Python** generator script, not a Rust test file | no |
| 12 | `tests/parity_vectors/codec_vectors.json` | golden artifact (2,272,381 B; 46 vector IDs) | no (§2.1) |
| 13 | `tests/parity_vectors/signals.bin` | golden artifact (829,440 B) | no (§2.1) |
| 14 | `memdio-rs/bench/test_compose_parity.py` | **benchmark**, listed separately by s25 | **no** |

Corrections to s25's scope wording:

- `PARITY.md:145–153` lists **five** Python test modules (paths 2–6) — not the helper `_parity_native.py`
  and not the benchmark. s25's "All 6 Python test files … matching the list in `PARITY.md` §4"
  (`work-p5-c2-inventory-s25.md:47`) is therefore wrong in its §4 attribution.
- s25's note that `test_compose_parity.py` is "referenced in `PARITY.md` §4"
  (`work-p5-c2-inventory-s25.md:89–91`) is **false**: `grep` for `test_compose_parity` in
  `PARITY.md` returns no match at all. The benchmark is a separate file, not a PARITY.md test target.
- The s25 "Rust parity test files (4)" category (`work-p5-c2-inventory-s25.md:51–62`) contains
  **three** `.rs` files plus one **Python** generator (`gen_parity_goldens.py`); they are not four
  Rust test files.

## 2. Corrected file history: tracked/present ≠ unchanged

`git diff --name-only df4d6f9 HEAD -- <the 14 paths>` returns **eight** changed paths. The
`--numstat` (lines added / deleted) shows these are real content changes, not merely metadata:

| Path | +/− lines |
|---|---:|
| `memdio-rs/tests/byte_parity.rs` | 7 / 1 |
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | 2 / 2 |
| `memdio-rs/tests/gen_parity_goldens.py` | 128 / 5 |
| `tests/_parity_native.py` | 94 / 37 |
| `tests/test_codec_determinism.py` | 0 / 1 |
| `tests/test_loader_pipeline_parity.py` | 111 / 0 |
| `tests/test_native_python_byte_parity.py` | 0 / 3 |
| `tests/test_parity_native_locator.py` | 85 / 0 |

The other six paths (`PARITY.md`, `parity_goldens.rs`, both golden artifacts, and
`test_compose_parity.py`) are byte-identical between `df4d6f9` and HEAD. `PARITY.md`'s last
commit is `df4d6f9` itself, so its current size/content is also its content at that commit.

**Withdrawn:** "The parity files are unchanged since `df4d6f9` … the substantive inventory is
accurate and reproducible" (original report L46–L47) and "Every substantive file claim … reproduces
correctly" (L18–20). Those claims confused *existence + tracked status + a few recorded sizes* with
*byte identity*. Only the narrowed statements above survive.

**Historical vs current, kept separate:**

- `df4d6f9` is an ancestor of HEAD, **33 commits behind** (`git merge-base --is-ancestor` = yes;
  `git rev-list --count df4d6f9..HEAD` = 33). Its author and committer dates are both
  `2026-12-13 01:03:19 +0530`; its subject matches s25's quote. These are current Git reads about a
  fixed historical commit.
- s25 asserts "current HEAD (commit `df4d6f9`)" and "Working tree status: Clean"
  (`work-p5-c2-inventory-s25.md:12,153–155`) but preserves **no capture** proving either at the time
  it was authored (no timestamp, no `git status` transcript, no commit proof).
- The s25 report file's live mtime is `2026-12-17 11:42:14 +0000`, which is **later** than the
  current HEAD commit's timestamp `2026-12-17 10:41:26 +0000`. There is therefore no evidence that
  s25 was written at or around `df4d6f9` (2026-12-13), nor that worktree advancement explains its
  errors. The original report's root-cause narrative (L60–62) is **withdrawn**; these are recorded
  as allegations/observations at different times, not a proven causal chain.

## 3. Original claims — reproduce / do not reproduce

**Reproduce at HEAD (existence, tracking, sizes):** all 14 paths exist and are tracked; `PARITY.md`
is 204 lines / 14,688 B; `parity_goldens.rs` 324,897 B (≈317.5 KiB); `codec_vectors.json` 2,272,381 B
with **46** distinct vector IDs; `signals.bin` 829,440 B (810 KiB exactly); `test_compose_parity.py`
tracked; §4's five named test targets and §2.1's four golden/generator paths exist and are tracked.

**Do not reproduce as stated:** "14 PARITY.md byte-parity test files" (scope, §1); "4 Rust test
files" (one is Python); "6 Python test files matching §4" (helper is not in §4); "referenced in
`PARITY.md` §4" for the benchmark (false); "unchanged since `df4d6f9`" (8 paths changed, §2); and
the metadata items in §4.

**Collection-count claim:** s25's title and scope say "Collection Count"
(`work-p5-c2-inventory-s25.md:1,4`) and it has a "Collection Count Summary" (L95–113), but that
section tabulates **file counts by category** (1+6+4+2+1 = 14). It supplies **no pytest collected-test
count and no collection transcript**. The "collection count" is therefore unverified, not confirmed;
no collection was run for this revision (read-only, no test run).

## 4. Five discrepancies — separated by evidentiary status

| # | s25 claim | Current observation | Classification |
|---|---|---|---|
| 1 | "At current HEAD (commit `df4d6f9`)" (L12, L177) | HEAD is `e1b9066`; `df4d6f9` is an ancestor 33 commits behind. | **Disproven as a current-HEAD statement**; whether it was true when s25 was written is unverified (no capture). |
| 2 | "Working tree status: Clean (no uncommitted changes)" (L155) | Dirty now: `M status.md` and **304** untracked entries (`git status --porcelain`). | **Current observation only**; does not establish s25-time status. The untracked count is transient and not durable. |
| 3 | "Commit date: 2026-12-16 (per git log)" for `df4d6f9` (L151) | Author and committer date are both `2026-12-13 01:03:19 +0530`. | **Directly disproven** — a fixed historical fact readable from Git now. |
| 4 | PARITY.md "~8 KB" (L28, L163) | 14,688 B ≈ 14.3 KiB; last commit touching it is `df4d6f9`. | **Inaccurate historical claim** — the content at `df4d6f9` is the current content. |
| 5 | "Python bytecode cache files: 6 (`tests/__pycache__/`)" (L111) | `tests/__pycache__` currently holds **42** `.pyc`; `memdio-rs/tests/__pycache__` holds 3 generator `.pyc`. Parity-named caches currently include 6 under `tests/__pycache__` and 3 generator entries. | **Current totals, not a disproof.** The historical "6" may have counted a different filename set; no original filename list or time was retained, so the counting scope is unverifiable. |

The original report called these "four metadata claims" / "stale on four metadata points … plus the
Python `__pycache__` count" (L18, L73–76); the correct count is **five numbered discrepancies**
(#1–#5 above). Items #1, #3 and #4 are falsifiable claims about fixed history or content; #2 and #5
are point-in-time observations that cannot be projected backwards.

## 5. Method and limits

Read-only commands used: `test -e`, `git ls-files --error-unmatch`, `git diff --name-only` /
`--numstat df4d6f9 HEAD -- <14 paths>`, `git merge-base --is-ancestor`, `git rev-list --count`,
`git show -s --format=%ai/%ci`, `git log -1 -- PARITY.md`, `git status --porcelain`, `wc`, `stat`,
`grep`, `find … -name '*.pyc'`, `json` parsing of the vectors map, and reads of
`plans/work-p5-c2-inventory-s25.md`, `PARITY.md` and the review. No command was re-executed from the
parity toolchain, no test/collection was performed, and no file other than this report was written.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c2-inventory-verify-fix-s26.md` | created (this revised report) |

The original `plans/work-p5-c2-inventory-verify-s26.md`, the review, and all evidence files were
left untouched. No Git state changed; the only tracked modification observed is the pre-existing
`M status.md`.
