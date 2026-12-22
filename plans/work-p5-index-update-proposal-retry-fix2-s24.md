# P5 INDEX update proposal — retry fix2 (s24): approval reconciliation

**Task:** read `plans/review-p5-index-update-proposal-retry-fix-s24.md` and address every
CHANGES_REQUESTED item by writing `plans/work-p5-index-update-proposal-retry-fix2-s24.md`.

**Outcome:** the review is **APPROVED** and contains **no CHANGES_REQUESTED items**, so there is
nothing to change. This file records that reconciliation, re-verifies the reviewed fix's single
corrected line and the live `phase5-results/INDEX.md` pin, and confirms that the proposal stands
unchanged as the approved basis for the (separately authorized) INDEX edit.

**Mode:** READ-ONLY. `phase5-results/INDEX.md` was **not** edited, appended to, re-flowed, staged or
committed; no other source or evidence file was touched. This file is the only write.

**Capture:** 2026-12-17T11:40Z · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` · `git status --porcelain -- phase5-results/INDEX.md`
empty.

---

## 1. Review verdict and item count

| Field | Value |
|---|---|
| Review file | `plans/review-p5-index-update-proposal-retry-fix-s24.md` |
| Size / lines | 1,495 B / 14 lines |
| SHA-256 | `a94a42da0e3fd1ef90c890f3a4aed1c7d19cef739dc8a4d088f67a126af92d58` |
| Verdict | **APPROVED** |
| Required changes (CHANGES_REQUESTED items) | **0** |
| Reviewed artifact | `plans/work-p5-index-update-proposal-retry-fix-s24.md`, 332 lines, 23,123 B, sha256 `a4337848d55553c0b103ff51446b21f170872f6280ae73d03af9e5a8c1a0fa41` |
| Predecessor review (the source of the one defect) | `plans/review-p5-index-update-proposal-retry-s24.md`, sha256 `3f3f9707a9a6cf53180c01f82c1ba800255845b806c3731c7099ae0c09274d7b` |

The review's whole "required change" section is a **MET** finding for the E3 range: the fix heading
now reads "delete two obsolete summary sections (**lines 37–47**)" at `:174`, matching the body's
"Delete **lines 37–47**" at `:176`. There is no open request anywhere in the review.

## 2. Independent re-verification of the one fixed defect

### 2.1 The reviewed fix contains exactly one changed line

```bash
diff plans/work-p5-index-update-proposal-s24.md plans/work-p5-index-update-proposal-retry-fix-s24.md
```

```
174c174
< ### 4.3 E3 — delete two obsolete summary sections (lines 37–46)
---
> ### 4.3 E3 — delete two obsolete summary sections (lines 37–47)
```

Result: `rc=1`, **one** changed line (`:174`); the two files are otherwise byte-identical (both 332
lines / 23,123 B; the digit swap preserves length, which is why the sizes match). This confirms the
review's scope statement — no collateral edits among the 65 checks, tables or the §6 script.

### 2.2 Live `phase5-results/INDEX.md` pin

| Field | Value |
|---|---|
| Path | `phase5-results/INDEX.md` |
| Size | **8,095 B** |
| Lines | **83** (`wc -l` 83; final line newline-terminated) |
| SHA-256 | `d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb` |
| mtime | 2026-12-17T04:36:25Z |
| Git state | tracked; `git status --porcelain -- phase5-results/INDEX.md` empty (unmodified) |

### 2.3 The operative deletion range against the live file

Live lines 34–48, quoted (`awk 'NR>=34 && NR<=48'`):

```
34: - `c12-raw-test.txt` (25155 bytes) - old raw test output, not to be used
35: - `c12-raw-versions.txt` (835 bytes) - old raw versions output, not to be used
36:
37: ## Present but needs redo/header
38:
39: - **c2:** macOS file missing (needs macOS run or skip in rerun checklist)
40: - **c9:** Wrong command (no inverted `!`, wrong file set). Needs rerun after source fixes land.
41: - **c10:** Missing evidence header (needs tool version, host OS, UTC timestamp).
42: - **c15:** Missing evidence header (needs tool version, host OS, UTC timestamp).
43:
44: ## Present but not green / incomplete
45:
46: - **c12:** fmt PASS, test PASS (115 tests); clippy, machete, deny BLOCKED (tools not installed). Criterion requires all five exit 0. May need to add clippy/machete/deny tools or relax criterion for local-only verification.
47:
48: ## Missing / not acceptable (summary)
```

**Deleting 37–47 removes exactly the two obsolete sections and their separators**, leaving line 48
as the next heading: block 1 = heading 37 + blank 38 + four bullets 39–42; separator 43; block 2 =
heading 44 + blank 45 + bullet 46; separator 47. The fix's heading range (`:174`) and body
decomposition (`:176–178`, "block 37–42" and "block 44–46, including the blank separators") are
consistent with the live file.

**Recording note (no change required).** The APPROVED review's *descriptive* mapping says "line 37
is blank, 38 is the `## Present but needs redo/header` heading". In the live file it is the reverse:
37 is that heading and 38 is blank. Its operative conclusion — delete **37–47** and keep 48 — is
correct, and the reviewed fix already uses that range; only the prose parenthetical is off by one.
The authorized editor should apply the deletion by **line range on the pinned file** (37–47 of the
`d4801f33…` bytes), not by matching the review's parenthetical line descriptions.

## 3. Everything else in the reviewed fix stands

The APPROVED review and its predecessor both state that the remaining content was already verified:
counts 45/37/8 and 20/25, all 25 paths, 17 file hashes, 8 directory counts, 16 row claims, §5
arithmetic, §7 reconciliation, provenance, and the §6 self-check script. Neither review requests a
change to any of it, and `INDEX.md` remains at the same hash, so those verifications stand unchanged.
No re-derivation of those numbers was performed in this fix2 task (they are outside the requested
scope and cannot be improved by repetition); the two reviews are cited as the authority.

## 4. What this fix2 does not do

- It does **not** apply the E3/E4/E7/E8 edits or any other INDEX change: the edit requires its own
  authorization, and this task is read-only.
- It does **not** edit `phase5-results/INDEX.md`, the reviewed proposal, either review, source,
  tests, `decisions.md`, the ledger or `PARITY.md`.
- It does **not** perform Git mutation, tests, builds, benchmarks or network access.
- It does **not** claim any change was needed: the review is APPROVED with zero CHANGES_REQUESTED
  items, and that is the recorded finding.

## 5. Read-only confirmation

Only this file was written. `phase5-results/INDEX.md` is unchanged at
`d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb`, 8,095 B, 83 lines, mtime
2026-12-17T04:36:25Z, with an empty `git status` entry for that path. No other file was modified; no
Git mutation, test, build, benchmark or network call was performed.
