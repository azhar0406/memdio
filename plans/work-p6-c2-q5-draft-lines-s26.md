# WORK — P6 C2 Q5 execution-plan draft: insert placement and line count (session 26, read-only)

**Task:** verify insert placement and line count in `plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md` live.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Draft:** `plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md` (348 lines, 23,744 B, untracked `??`).

## 1. Insert placement

| Claim (draft) | Live | Verdict |
|---|---|---|
| Insertion point: after original L19, before original L20 | `README.md` L18 = `## Performance`, **L19 = blank**, L20 = `\| Operation \| Time \|` | ✅ |
| Inside the C2 window L18–26 | table spans L20–26 (header L20–21, five rows L22–26) | ✅ |
| L27 is blank and **outside** the window | L27 blank, L28 = footnote `¹ These are single-run measurements…` | ✅ |
| After insertion: table L25–31, L27 → L32, L28 footnote → L33 | arithmetic: 5 lines added after L19 shifts every later line by 5 (20+5=25, 26+5=31, 27+5=32, 28+5=33) | ✅ |

## 2. Line count

| Claim | Live | Verdict |
|---|---|---|
| `README.md` = 353 lines / 13,663 B | `wc -l -c` → 353 / 13,663 | ✅ |
| SHA-256 of the s24 approved capture | `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742`, matching `plans/phase6-c2-q5-perf-table-options-fix-s24.md:28` | ✅ |
| 4 blockquote lines + 1 trailing blank = **5 added**, 0 deletions | §2.1 shows exactly 4 quoted lines plus a blank; §2.2 hunk has five `+` lines and no `-` lines | ✅ |
| `353 + 5 = 358` | 358 | ✅ |
| `git diff --numstat` expected `5 0 README.md` | current `git diff --numstat -- README.md` is empty (no edit has been applied) | consistent: the draft is a preview, not applied |
| 0 `UNVERIFIED` in README now | `grep -c UNVERIFIED README.md` → 0 (exit 1) | ✅ |

## 3. Drift caveat (not a defect in the placement claim)

The draft's `status.md` figures are capture-scoped and already drifted: the draft records 1,364 lines / 16 `Q5` matches at 13:36:56Z, while live `status.md` is 1,422 lines / 330,536 B with 18 `Q5` matches (and is a modified file, `M status.md`). The draft itself labels these capture-dependent and makes no unchanged-count claim, so the drift confirms rather than contradicts its caveat. `README.md`, the file the insertion targets, has not changed.

## 4. Result

Insert placement (after L19, before L20, inside L18–26) and line count (353 → 358, +5/−0) are verified live, as is the post-insertion line shift (table L25–31, footnote L33). No defect in the draft's placement or arithmetic claims.

## 5. Commands used (read-only)

```bash
wc -l -c README.md; sha256sum README.md
sed -n '17,29p' README.md | cat -n
grep -c UNVERIFIED README.md
git diff --numstat -- README.md
wc -l -c status.md; grep -c 'Q5' status.md; git status --porcelain status.md
grep -rn '0ecf3e35' plans/ phase5-results/
```

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p6-c2-q5-draft-lines-s26.md` | created (this report) |
