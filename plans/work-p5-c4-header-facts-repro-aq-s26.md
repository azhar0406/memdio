# P5-C4-HEADER-FACTS-REPRO-AQ-S26 — both C4 evidence files re-measured; header-field map audited

**Capture cutoff: 2026-12-17 17:28:16Z–17:36:36Z.** Read-only: only this file written. No source, plan, decision or
evidence edit, no Git mutation, no benchmark, no test re-run. Repo `phase5-parity` @ `e1b9066412d4…`; dirty tracked
files only `memdio-issues.md`, `status.md`.

## 1. Target and chain

| Item | Value (live) |
|---|---|
| Operative document | `plans/work-p5-c4-header-lines-fix-s26.md` — 17,024 B, 281 L, mtime 16:41:00Z |
| Parent it corrects | `plans/work-p5-c4-header-lines-s26.md` — 12,612 B, 267 L, mtime 14:06:09Z |
| Review driving the fix | `plans/review-work-p5-c4-header-lines-s26.md` — 1,844 B, 15 L, mtime 16:33:32Z, **CHANGES_REQUESTED**, 3 required changes |
| Review of the fix itself | **none exists** (`plans/` has no `review-*c4-header-lines-fix*`) → the corrected document is **UNREVIEWED**; its only verdict string (`:7`) is a citation of the parent review |
| Evidence under test | `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`, `…USE_RUST1.txt` |

## 2. Sizes / hashes / lines — every claimed number reproduces exactly

| Metric | Doc claim | Live `stat`/`wc`/`sha256sum` (17:28:16Z, 17:30:52Z) | Verdict |
|---|---|---|---|
| RUST0 size | **2,818 bytes** (`stat`/`wc -c`) | 2,818 B | **VERIFIED** |
| RUST1 size | **2,817 bytes** | 2,817 B | **VERIFIED** |
| Combined | **5,635 bytes** | 2,818 + 2,817 = 5,635 B | **VERIFIED** |
| Lines each | 34 / 34 (68 combined) | 34 / 34 (`wc -l`, both newline-terminated) | **VERIFIED** |
| Tracked + clean | "both tracked, clean" | `git ls-files` → 1 each; `git status --porcelain` empty; not gitignored | **VERIFIED** |
| mtimes | (not stated) | 04:35:42Z / 04:35:51Z | recorded here |
| Commits | (not stated) | both last touched by `dfdef82` (08:28:07Z, "wip(s24) …") — blobs unchanged since | recorded here |
| SHA-256 | **the doc records no hash for either file** | RUST0 `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`; RUST1 `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | gap: the size claims are checkable, the identity is not pinned |
| "manifest entry matches live? yes" | cross-ref | `phase5-results/INDEX.md:14` row 4 names exactly these two files | **VERIFIED** |
| Criterion quote at `plans/phase5-exit-criteria.md:8` | "**4.** Codec matrix, including exact signal normalization and MC3M framing, passes. Proof: `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py` exits 0. **Local-only.**" | live line 8 reproduces it verbatim | **VERIFIED** |

The correction is genuine: the parent said 2,835 B each / 5,670 B combined (review item 1) — 17 B and 35 B too high;
the fix's 2,818 / 2,817 / 5,635 are the live values.

## 3. Header-field → line-number map (the document's actual deliverable): 12 of 19 rows correct

Checked line-by-line against both files (identical layout). ✓ = anchor and quoted text both reproduce.

| # | Doc field | Doc line | Live content at that line | Verdict |
|---|---|---|---|---|
| 1 | File Header | 1 | `# Phase 5 criterion 4 — codec matrix … (USE_RUST=0)` | ✓ |
| 2 | Evidence File Path | 2 | `# Evidence file: phase5-results/c4-…USE_RUST0.txt` | ✓ |
| 3 | Criterion Reference | 3–4 | `# Criterion: plans/phase5-exit-criteria.md criterion 4 …` | ✓ |
| 4 | Recorded Timestamp | 5 | `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` | ✓ verbatim |
| 5 | Working Directory | 6 | `# Working directory: /home/node/work/memdio` | ✓ |
| 6 | Command header label | 7 | `# Exact command (env-assignment prefix included, verbatim as run):` | ✓ |
| 7 | Exact Command | 8 | `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | ✓ verbatim (RUST1 = `USE_RUST=1`) |
| 8 | Python Interpreter | 9 | `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` | ✓ verbatim |
| 9 | pytest Version | 10 | `# pytest: pytest 9.2.0` | ✓ verbatim |
| 10 | Host OS | 11 | `# Host OS (true distro): Debian GNU/Linux 12 (bookworm) — …` | ✓ |
| 11 | uname -a | 12 | `Linux a7yr9xquq7 7.0.0-38-generic …` (doc elides with `…`) | ✓ full line matches |
| 12 | "Test Result Header, `# --- output ---` / blank / `#` dots line" | **13–15** | 13 = `#   (note: "Ubuntu SMP" …)`, 14 = `# Gate: MEMDIO_PARITY_REQUIRE=1 …`, 15 = `--- BEGIN FULL OUTPUT ---` (no `#`) | **FALSE** — the frame is L15; quoted text does not exist |
| 13 | "Test-count `12 passed` (dots + summary)" | **16–19** | 16–19 = pytest-asyncio `PytestDeprecationWarning` block; the `12 passed in …s` summary is **L21 only** | **WRONG anchor** |
| 14 | Result Summary, quoted `` `# 12 passed` `` | **20–21** | 20 = `……… [100%]` (no `#`), 21 = `12 passed in 14.66s` (no `#`) | range partly right, **quote FALSE** (`#` prefix invented) |
| 15 | Exit Code | 23 | `Exit code: 0` | ✓ |
| 16 | Result/Verdict, quoted `` `# CRITERION 4 RESULT: PASS (local: Debian bookworm)` `` | **25** | 25 = `# Result: PASS. 12 passed / 0 failed / 0 skipped / 0 errored — see the summary line above;` | **FALSE** — no `CRITERION 4 RESULT` string exists in either file |
| 17 | Required-test-set header, quoted `` `# --- required test set (criterion 4) ---` `` | 27 | 27 = `# Required-test set (12 collected via --collect-only -q, all executed and passed):` | line ✓, **quote FALSE** |
| 18 | "Required Test Set (list, **6 lines**, 28–32)" | **28–32** | 28–32 = **5** lines carrying all 12 names | **off by one** (6 only if the L27 header is counted, which is field 17) |
| 19 | Skip Policy Verdict | 33 | 33–34 = `# Skip-policy verdict: …` / `# skipped" rule …stands as PASS.` | ✓ (sentence spans 33–34) |

Also false: the closing note at `:65–66` — "L22 is a `# ---`-closing sub-marker and L34 is the trailing blank line".
Live L22 = `--- END FULL OUTPUT ---` (no `#`) and L34 = `# skipped" rule does not trigger; this evidence file stands
as PASS.`; nothing is blank. So the documented header range is **1–34, not 1–33**. The comparison table `:125–127`
repeats the same three wrong anchors (fields 12–14), and the review's own "Verified" bullet 1 ("their line-numbered
content matches the reported field locations and output/result lines") is therefore too generous.

## 4. Header *content* claims re-checked against the live environment (all hold)

`.venv/bin/python -V` → **Python 3.11.2** ✓ · `.venv/bin/python -m pytest --version` → **pytest 9.2.0** ✓ ·
`/etc/os-release` → `PRETTY_NAME="Debian GNU/Linux 12 (bookworm)"` ✓ · `uname -a` → `Linux a7yr9xquq7
7.0.0-38-generic #38-Ubuntu SMP …  x86_64` ✓ (same string as the header) · `tests/test_codec_parity_matrix.py`
(22,337 B, tracked) contains **exactly 12** `def test_` definitions, and **each of the 12 names** enumerated at
header L28–32 appears exactly once ✓, so "12 collected / 12 passed / 0 skipped / exit 0" is internally consistent.

Byte-level comparison of the two files: content differs on **4 lines only** — L1, L2, L8 (the `USE_RUST` 0↔1 token,
at byte offsets 87, 166, 560) and L21 (`12 passed in 14.66s` vs `12 passed in 9.34s`). `cmp -l` reports 762 differing
*positions*; that is a shift artifact of the 1-byte-shorter duration string at L21, not 762 content differences. This
matches the doc's comparison table (fields 1, 2, 7, 13 differ; all other fields byte-identical) and explains the
2,818 vs 2,817 asymmetry.

## 5. Verdict and caveats

**The numbers the task names are all live-true: 2,818 B / 2,817 B / 5,635 B combined, 34 lines each, both tracked and
clean, environment fields reproduce, and the 12-test set exists as claimed.** What does not hold is the document's
core deliverable — the 19-row line-number map — where 6 rows (12, 13, 14, 16, 17, 18) mis-anchor or mis-quote the
evidence, plus the false L22/L34 note. Because no review of the fix exists, the three original CR items (sizes,
field count 18→19, and dropping the unconditional "C4 fully satisfied" claim — all three are visibly addressed at
`:271–279` and `:204–229`) are answered in text but **not yet accepted**, and the newly found anchor defects are
unrecorded anywhere. The document's own qualified conclusion (`:228–229`, "cannot claim full C4 closure", G8 open,
no RUST1-binding review) is consistent with the live state; the C4 criterion itself was **not re-run** here, so this
report says nothing about the criterion at HEAD, only about the two evidence files and their documentation.
