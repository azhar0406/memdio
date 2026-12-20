# P5-INDEX-C7-ROW-S26 — INDEX row 7 vs live C7 evidence identity

**Task:** compare the `phase5-results/INDEX.md` row for criterion 7 against the live C7 evidence
identity and report mismatches with citations.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, INDEX, plan, decision or
review file was edited; no Git-mutating command; no network, test, build or benchmark.
**Capture:** 2026-12-17T14:46:10Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: INDEX row 7 is stale and mismatches the live C7 evidence.** The row calls criterion 7
**PENDING** with eight expected `{py}×{os}` files; live there is exactly one current C7 evidence
file, `phase5-results/c7-optout-leg-s24.txt` — present, 1,256 B, 16 lines, SHA-256
`7cf06505…63ca58`, tracked and clean at `dfdef82`, recording the criterion-7 command verbatim with
`16 passed` and `Exit Code: 0`, and its identity is confirmed by an APPROVED review. The legitimate
caveat — no rerun at `e1b9066`, PASS carried forward from `64fae9b` — should replace "PENDING",
not be conflated with absence. Related INDEX lines that say c7 is "entirely missing" and that only
two files are committed are also false live.

---

## 1. The INDEX row under test

`phase5-results/INDEX.md:17`:

> | 7 | Opt-out leg | `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` (8) | **PENDING** |
> Cross-reference to c4/c5 USE_RUST=0 cells. |

Related INDEX statements:

- `INDEX.md:5`: "`git ls-files phase5-results` shows only `local-evidence.md` and `INDEX.md`
  committed; c9/c10/c11/c12/c14/c15 are untracked."
- `INDEX.md:50`: "**Entirely missing (5):** c5, c6, c7, c13, c16."
- `INDEX.md:55`: "**PENDING rerun after source fixes:** c5, c6, c7, c9, c16."
- `INDEX.md:79`: "Regenerate c5, c6, c7, c9, c16 using `work-p5-rerun-checklist-s23.md`."
- INDEX.md mtime `2026-12-17 04:36:25Z`; committed in `dfdef82` (2026-12-17T08:28:07Z).

## 2. Live C7 evidence identity

Exactly one current (non-snapshot) C7 evidence file exists; a recursive scan finds only historical
snapshot copies inside the frozen `source-snapshot-*` trees.

| Property | Live value |
|---|---|
| Path | `phase5-results/c7-optout-leg-s24.txt` |
| Bytes / lines | **1,256 B / 16 lines** |
| SHA-256 | **`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`** |
| Git | tracked (`git ls-files --error-unmatch` succeeds); clean (`git status --porcelain` = 0 lines); last commit `dfdef82` |
| mtime / birth | `2026-12-17 06:51:55.298023526Z` / same |
| Snapshot copy | `source-snapshot-final-s24/tree/phase5-results/c7-optout-leg-s24.txt` is byte-identical (1,256 B / `7cf06505…63ca58`) |

Content (line numbers from `nl -ba`):

| Line | Content |
|---:|---|
| 1 | `Command: MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py tests/test_codec_determinism.py` — criterion-7 proof command with an explicit interpreter prefix |
| 2 | `Versions: Python 3.11.2, pytest 9.2.0` |
| 3 | `Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux` (kernel build string only; no distro token) |
| 4 | `UTC: Thu Dec 17 06:51:07 UTC 2026` |
| 5 | `HEAD: 64fae9b` |
| 6 | `Snapshot Manifest SHA256: dbaf5a1d…a5cd91` |
| 13–14 | `................ [100%]` / `16 passed in 14.72s` |
| 16 | `Exit Code: 0` |

The 16 passes are the 12 matrix tests plus 4 determinism tests — exactly the c4/c5 `USE_RUST=0`
cells that row 7 says to cross-reference.

## 3. Row 7 claims vs live

| Row 7 element | Live | Result |
|---|---|:---:|
| Criterion 7 = opt-out leg (USE_RUST=0) | `plans/phase5-exit-criteria.md:11` defines the opt-out/fallback leg with the same two test files | ✅ |
| Expected file field: `c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt` **(8)** | plan row 7 (`plans/phase5-ci-evidence-plan.md:30`) says **one file, cross-referenced** ("same run as c4/c5 `USE_RUST=0` cells; one file, cross-referenced"); the naming summary `:60` still lists the 8-cell pattern. Live file name is `c7-optout-leg-s24.txt` — neither pattern | ❌ (M1) |
| Presence **PENDING** | file exists, tracked, clean, reviewed; records `16 passed`, `Exit Code: 0` | ❌ (M2) |
| Note "Cross-reference to c4/c5 USE_RUST=0 cells" | accurate: the recorded command runs `test_codec_parity_matrix.py` + `test_codec_determinism.py` under `MEMDIO_USE_RUST=0` | ✅ |

## 4. Mismatches with citations

### M1 — Expected-file field contradicts the plan and the live name (medium)

`INDEX.md:17` lists eight names and "(8)". Plan row 7 (`plans/phase5-ci-evidence-plan.md:30`)
explicitly defines **one** file for criterion 7, cross-referenced to the c4/c5 `USE_RUST=0` cells;
only the naming summary at `:60` retains the 8-cell filename pattern. The live evidence is
`phase5-results/c7-optout-leg-s24.txt`, which matches neither pattern, because it was recorded in the
s24 naming convention rather than the plan's `{py}×{os}` pattern. A corrected row should either name
the actual file or state the naming exception.

### M2 — Presence "PENDING" vs live evidence (medium)

`INDEX.md:17` says PENDING, and `INDEX.md:50` says c7 is "**Entirely missing**". Live:
`c7-optout-leg-s24.txt` exists (1,256 B, 16 lines, sha `7cf06505…63ca58`), is tracked and clean at
`dfdef82`, and its identity is independently verified by the APPROVED review
`plans/review-work-p5-c7-files-s26.md:3` (14:07:36Z), which re-checks size, hash, line count,
tracking and content quotes (`:5–17`) and finds the criterion mapping consistent with
`phase5-exit-criteria.md:11` and `phase5-ci-evidence-plan.md:30`.

The real status is **PRESENT (PASS carried forward; no rerun at `e1b9066`)**: the file captures
HEAD `64fae9b` (`:5`), and `plans/work-p5-c7-status-fix2-s25.md:11` states "PASS carried forward
from the s24 evidence at HEAD `64fae9b` (16 passed, exit 0). No rerun at the current HEAD
`e1b9066`; rerun pending (gap G8)". "PENDING"/"entirely missing" erases the evidence that exists.

### M3 — Summary lines repeat the absence claim (low/medium)

- `INDEX.md:50` "Entirely missing (5): c5, c6, c7, c13, c16" — false for c7 (evidence exists).
- `INDEX.md:55` "PENDING rerun after source fixes: c5, c6, c7, c9, c16" — true only in the narrow
  rerun sense (no `e1b9066` rerun, gap G8), but it groups c7 with genuinely absent files.
- `INDEX.md:79` "Regenerate c5, c6, c7, c9, c16" — same conflation; c7's gap is a current-HEAD
  rerun, not missing evidence.

### M4 — INDEX tracking statement is false live (medium, INDEX-wide)

`INDEX.md:5` says only `local-evidence.md` and `INDEX.md` are committed and c9/c10/c11/c12/c14/c15
are untracked. Live `git ls-files phase5-results` lists **2,310** tracked paths, including
`c7-optout-leg-s24.txt` and the c9–c15 files, all committed at `dfdef82`. The line was accurate when
INDEX.md was authored at 04:36 (the c7 file was created at 06:51 and committed at 08:28), but it no
longer describes the live tree.

### M5 — Header caveat if the row is promoted to PRESENT (note)

The file has command (`:1`), tool versions (`:2`), host (`:3`), UTC (`:4`), HEAD (`:5`), snapshot
manifest hash (`:6`) and exit code (`:16`). It does **not** state the working directory explicitly,
and its host line is the `uname` kernel string ("Ubuntu SMP") without a distro token such as the
Debian label used by the C4 evidence. INDEX's legend defines PRESENT as "file on disk with proper
evidence header"; whichever owner fixes row 7 should record this header gap explicitly rather than
silently marking PRESENT.

### Not a mismatch

- The criterion-7 command is `MEMDIO_PARITY_REQUIRE=1 MEMDIO_USE_RUST=0 pytest -q …`; the file
  records the same invocation via `.venv/bin/python -m pytest -q …`, consistent with the C4 evidence
  style and with `plans/phase5-exit-criteria.md:11`.
- No rerun at `e1b9066` is a real gap (G8), but it is a freshness gap, not an identity or presence
  gap.

## 5. Read-only statement

No file other than this report was written; no Git mutation, no network call, no `pytest`, `cargo`,
test, build or benchmark. Facts came from `ls`, `find`, `wc`, `sha256sum`, `stat`, `nl`, `grep`,
`git ls-files`, `git status`, `git log` and `sed`.

---

*Read-only comparison at HEAD `e1b9066`; INDEX mtime and tracked-state facts are capture-time.*