# Revision note (P5-C7-OPT-OUT-CLAIMS-CHECK, s26)

**This is the revised version** of `plans/work-p5-c7-optout-claims-check-s26.md`, produced to address
`plans/review-work-p5-c7-optout-claims-check-s26.md` (verdict **CHANGES_REQUESTED**).

- **Change 1 — Remove the garbled SHA-256 placeholder (check report `:12`).** The original "Claimed
  Value" column for the SHA-256 row read `` `7cf06505... la la` ``. This is not the source claim. The
  source (`work-p5-c7-optout-claims-s26.md:18`) states the full 64-hex hash. It is now replaced with
  the actual claimed value: `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`, which
  matches the live-recomputed SHA-256 exactly.
- **Change 2 — Flag the source report's wrong command-length claim (source `:21`, `:34`).** The source
  report asserts the command string is **107 characters**. The exact command (line 1 of
  `phase5-results/c7-optout-leg-s24.txt` with the nine-character `Command: ` prefix removed) is
  **137 characters / 137 bytes** (the string is ASCII, so char count equals byte count; the complete
  artifact line 1 is 146 characters including the `Command: ` prefix). This check now notes that
  discrepancy instead of endorsing every claim without qualification. The verified facts (command
  byte-exactness, versions, UTC, HEAD, manifest, progress dots, pass count, exit code, git ancestry,
  test counts) are unchanged.

**Mode:** READ-ONLY. Only this revised report file was written. No source, plan, decision, review, or
evidence file was edited; no Git mutation; no network; no cargo/pytest/benchmark run (the artifact file
is a static record; no test body was executed). Live verification used `sha256sum`, `stat`,
`git ls-files/--error-unmatch/status`, and a Python UTF-8 measurement of the command length.

---

# P5-C7-OPT-OUT-CLAIMS-CHECK-S26 Verification Report

**Task:** Verify `plans/work-p5-c7-optout-claims-s26.md` claims against live files.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

> **Revision (see banner above):** the SHA-256 placeholder was corrected and the source report's
> incorrect command-length claim (107 vs actual 137 characters) is now flagged rather than endorsed.

## 1. Artifact Identity Verification
I have verified the identity of the C7 opt-out leg evidence file.

| Property | Claimed Value | Live Value | Verdict |
| :--- | :--- | :--- | :---: |
| **Path** | `phase5-results/c7-optout-leg-s24.txt` | `phase5-results/c7-optout-leg-s24.txt` | ✅ |
| **SHA-256** | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | `7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58` | ✅ |
| **Size** | 1,256 bytes | 1,256 bytes | ✅ |
| **Lines** | 16 lines | 16 lines | ✅ |
| **Git State** | Tracked, Clean | Tracked, Clean | ✅ |

Live re-measurement: `sha256sum phase5-results/c7-optout-leg-s24.txt` ⇒
`7cf065056d82972051a74ef7e7b9e06408243acdaf5569621960e4f71f63ca58`; `stat` ⇒ 1,256 bytes, mode `644`,
mtime `2026-12-17T06:51:55Z`; `git ls-files --error-unmatch` ⇒ tracked; `git status --porcelain --` ⇒
empty (clean). All match the source report's claim 1 (`:18`).

## 2. Header and Content Verification
I have verified the metadata and results recorded in the evidence file.

| Field | Claim | Live Evidence | Verdict |
| :--- | :--- | :--- | :---: |
| **Command** | `MEMDIO_PARITY_REQUIRE=1...` | `Command: MEMDIO_PARITY_REQUIRE=1...` | ✅ |
| **Versions** | `Python 3.11.2, pytest 9.2.0` | `Versions: Python 3.11.2, pytest 9.2.0` | ✅ |
| **UTC** | `Thu Dec 17 06:51:07 UTC 2026` | `UTC: Thu Dec 17 06:51:07 UTC 2026` | ✅ |
| **HEAD** | `64fae9b` | `HEAD: 64fae9b` | ✅ |
| **Manifest** | `dbaf5a1d...` | `Snapshot Manifest SHA256: dbaf5a1d...` | ✅ |
| **Progress** | 16 dots + `[100%]` | `................ [100%]` | ✅ |
| **Pass Count** | `16 passed in 14.72s` | `16 passed in 14.72s` | ✅ |
| **Exit Code** | `0` | `Exit Code: 0` | ✅ |

## 2a. Command-length caveat (source report self-reference)

The source report's claim 5 (row 5) describes the L1 command and asserts it is a **107-character**
string (`work-p5-c7-optout-claims-s26.md:21`, restated at `:34`). This length is **incorrect**:

- The exact command — line 1 of `phase5-results/c7-optout-leg-s24.txt` with the nine-character
  `Command: ` label removed — is **137 characters / 137 bytes** (ASCII, so character count == byte
  count).
- The complete artifact line 1, including the `Command: ` prefix, is **146 characters**.

The **command text itself is byte-exact** against the claim; only the parenthetical character-length
assertion (107) is wrong. This discrepancy is a defect in the source report's self-description and is
**excluded** from this check's verification of the evidence file's fields.

## 3. Context and Ancestry Verification
- **Git Ancestry**: Verified that `64fae9b` is an ancestor of the current HEAD (`e1b9066`) and is exactly **30 commits behind**.
- **Test Count**: Verified that `tests/test_codec_parity_matrix.py` contains 12 test functions and `tests/test_codec_determinism.py` contains 4, totaling **16**, which matches the recorded pass count.

## Conclusion
All 15 claims in `plans/work-p5-c7-optout-claims-s26.md` are **verified against the live filesystem and
git history** — artifact identity (1,256 B / 16 lines / full SHA-256 `7cf06505…` / tracked / clean),
header fields (command byte-exact, versions, UTC, HEAD `64fae9b`, manifest `dbaf5a1d…`), 16 progress
dots + `[100%]`, `16 passed in 14.72s`, `Exit Code: 0`, git ancestry (`64fae9b` ⇒ `e1b9066`, 30
commits), and test-function counts (12 + 4 = 16). The **only** imperfection is the source report's own
command-length assertion at `:21`/`:34`, which states **107** characters while the actual command is
**137** characters; the command text is byte-exact, so this is a length-labeling defect in the source
report, not a mismatch in any verified fact. This check does **not** endorse the source's 107-char
length claim. *Read-only; no test body executed, no toolchain rerun, no criterion acceptance.*
