# P5 C16 truncation status note — verification (s24)

**Task:** read `plans/work-p5-c16-truncation-status-note-s24.md` and its approved review
`plans/review-work-p5-c16-truncation-status-note-s24.md` (Verdict: **APPROVED**); independently
spot-check the artifact hash/size/line count and the note's status claims; list drift.
**Mode:** READ-ONLY. This file is the only write. No source, evidence, plan, review, ledger,
`decisions.md` or Git change; no test, build, benchmark or network call.
**Capture:** 2026-12-17T10:19–10:23Z · branch `phase5-parity` · HEAD `97c5c8c` (moved during the
reads) · all times UTC.

**Inputs as read at capture**

| File | Size | Lines | mtime | Git |
|---|---|---|---|---|
| `plans/work-p5-c16-truncation-status-note-s24.md` (the note) | 11,929 B | 217 (216 newlines + unterminated final line ending `changed.`) | 10:05:38Z | tracked, commit `e2e7ea6` (10:06:20Z), clean |
| `plans/review-work-p5-c16-truncation-status-note-s24.md` (the review) | 2,063 B | 19 | 10:11:56Z | tracked, clean |

---

## 0. Result in one table

| Check | Result |
|---|---|
| Artifact sha256 | ✅ exact — `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Artifact size | ✅ exact — **15,496 B** |
| Artifact line structure | ✅ exact — 243 newline-terminated lines + **unterminated L244** (`wc -l` 243, record count 244) |
| Artifact end state and bytes | ✅ exact — L242 D5 heading, L243 blank, L244 tail; last 40 bytes end `` (`#[ `` and the last byte is `[` |
| Preservation | ✅ single commit `dfdef82`, working tree clean, no recoverable prior version |
| `phase5-results/INDEX.md` / C16 | ✅ row 16 **PENDING**, unchanged (INDEX mtime 04:36:25Z) |
| Companion completion | ✅ **absent** — no `phase5-results/*completion*` file |
| Note §2 status table (8 rows) | ✅ accurate **at the note's capture time** (verdicts, mtimes and RC counts all reproduce) |
| Drift after capture | ⚠ 3 post-capture documentary events; none changes C16 or the artifact (§3) |
| Review-of-note precision | ⚠ one numeric error — it says "(218 lines)"; the note is 217 lines (§4) |

Bottom line: the note's pinned artifact facts and its document-status table reproduce exactly; the
note must not be read as current, because one status it records as "no review yet" has since been
reviewed.

---

## 1. Artifact pin — independent reproduction

| Field | Note's claim (`plans/work-p5-c16-truncation-status-note-s24.md:19–35`) | Independent value at 10:20Z | Match |
|---|---|---|---|
| Path | `phase5-results/c16-divergence-review.md` | present, same path | ✅ |
| Size | 15,496 bytes | `wc -c` → 15496 | ✅ |
| Lines | "243 newline-terminated lines + **unterminated L244** (`wc -l` = 243)" | `wc -l` → 243; `awk 'END{print NR}'` → 244; last byte `[` (no newline) | ✅ |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | `sha256sum` → identical | ✅ |
| End state | "L242 = D5 heading; L243 blank; L244 = raw tail ending `#[`" | `sed -n '240,244p'` shows exactly that: `### D5 … (`, blank line, then the tail ending `#[` | ✅ |
| Last 40 bytes | §5 comment "…(`#[ (no newline)" | `tail -c 40` = `)**\n\n`memdia-rs/src/lib.rs:641-735` (`#[` — exact | ✅ |
| Git | committed in this truncated state (`dfdef82`); tree clean | `git status --short <file>` empty; `git log --oneline -- <file>` → single `dfdef82` | ✅ |
| `INDEX.md` | row 16 = **PENDING** ("Needs rerun after source fixes land") | `sed -n '26p'` → row 16 **PENDING**, same sentence | ✅ |
| Companion | absent — no `phase5-results/*completion*` | `ls phase5-results/` piped to `grep -i completion` → no match (rc 1) | ✅ |
| Prior version | no recoverable prior complete version (audit, APPROVED) | `git log` shows one commit; the approved audit claims the same | ✅ |

Commands run (all read-only):

```bash
sha256sum phase5-results/c16-divergence-review.md
wc -c -l phase5-results/c16-divergence-review.md
awk 'END{print NR}' phase5-results/c16-divergence-review.md
tail -c 40 phase5-results/c16-divergence-review.md | od -c
sed -n '240,244p' phase5-results/c16-divergence-review.md
git status --short phase5-results/c16-divergence-review.md
git log --oneline -- phase5-results/c16-divergence-review.md
ls phase5-results/ | grep -i completion
sed -n '26p' phase5-results/INDEX.md
```

---

## 2. Status claims — checked against disk

### 2.1 The eight rows of the note's §2 table

| Document | Note's stamp (`:40–48`) | Live verdict | mtime | Note accurate |
|---|---|---|---|---|
| `work-p5-c16-truncation-audit-s24.md` | APPROVED (09:05) | **APPROVED** (`review-p5-c16-truncation-audit-s24.md`) | 09:05:46Z | ✅ |
| `work-p5-c16-completion-plan-s24.md` | APPROVED (09:14) | **APPROVED** (`review-p5-c16-completion-plan-s24.md`) | 09:14:00Z | ✅ |
| `review-p5-c16-truncation-repair-plan-s24.md` | CHANGES_REQUESTED (3 RCs) | **CHANGES_REQUESTED**, exactly 3 numbered required changes | 09:51:39Z | ✅ |
| `work-p5-c16-truncation-repair-plan-s24.md` | 09:41, superseded by the fix | present, superseded | 09:41:24Z | ✅ |
| `work-p5-c16-truncation-repair-plan-fix-s24.md` | **No review yet**, 425 lines | 425 lines; **review now exists** — `review-work-p5-c16-truncation-repair-plan-fix-s24.md`, CHANGES_REQUESTED, 10:12:33Z | 09:55:14Z | ⚠ true at capture, stale now (§3 D1) |
| `review-work-p5-c16-truncation-context-s24.md` | CHANGES_REQUESTED (2 RCs) | **CHANGES_REQUESTED**, exactly 2 numbered required changes | 09:53:03Z | ✅ |
| `work-p5-c16-truncation-context-s24.md` | 09:48, superseded by the fix | present, superseded | 09:48:21Z | ✅ |
| `work-p5-c16-truncation-context-fix-s24.md` | **No review yet** | 138 lines; still **no review on disk** (no `review*truncation-context-fix` file; `ls` rc 1) | 09:54:51Z | ✅ |

The note's sentence "No later reviews of either fix exist on disk at capture" (`:38–39`) was true at
10:03–10:06Z.

### 2.2 The note's open items O1–O5

- **O1** ("Repair-plan fix has no verdict", `:100`) — true at capture; **superseded** by the
  10:12:33Z review (drift D1).
- **O2** ("Context fix has no verdict", `:115`) — still true: no review of
  `work-p5-c16-truncation-context-fix-s24.md` exists.
- **O3** (cross-track E2 tension) — verified verbatim: the repair-plan fix at `:232` records the
  corrected status as "a **recommendation** (E2 should be CLOSED, no exception) … editing the ledger
  requires its own authorization"; the context fix requires parity evidence and forbids the ledger
  edit. Live source contradicts the stale ledger: `sincos_poly` at `memdio-rs/src/dsp.rs:109`,
  `_sincos_poly` at `memdio_rs/__init__.py:220`. ✅
- **O4** — `plans/review-p5-c16-crosscheck-s24.md` exists, **CHANGES_REQUESTED**, 4 numbered RCs,
  mtime 08:11:40Z; all as the note says (08:11, four RCs). ✅
- **O5** (authorization state) — no authorization artifact exists and no companion has been
  written; consistent with the note. ✅

---

## 3. Drift since the note (and its review)

| ID | Event | Evidence | Effect |
|---|---|---|---|
| **D1** | The repair-plan fix has been reviewed | `plans/review-work-p5-c16-truncation-repair-plan-fix-s24.md` (3,087 B, 15 lines, mtime **10:12:33Z**) — **CHANGES_REQUESTED**: "RC1 is closed and the A–H structure … substantially correct", 2 new RCs (carry forward the reviewed installed-pair ECC divergence; add exact usage/test-search commands before D5 classification/D3 coverage claims) | Note `:45` "No review yet", `:100` O1, `:193` "both await a verdict", `:212` "no review of either 09:54/09:55 fix" are accurate at capture and **stale now**. This is the only status that changed. |
| **D2** | A fix2 for that review is in progress | `plans/work-p5-c16-truncation-repair-plan-fix2-s24.md` (41,360 B, 676 lines, **untracked**, mtime 10:19:16Z; capture 10:16–10:17Z; "resolve the two required changes in `review-work-p5-c16-truncation-repair-plan-fix-s24.md`") | Not in the note; not a companion; C16 unaffected. |
| **D3** | Two later prep files exist | `work-p5-c16-truncation-status-review-prep-s24.md` (15,606 B, 196 lines, 10:09:43Z, tracked) and `work-p5-c16-truncation-companion-preflight-s24.md` (9,332 B, 148 lines, 10:09:25Z, tracked) | Post-note, pre-review; the preflight reconfirms **no companion** exists, so no status change. |
| **D4** | HEAD moved | Note stamps `0aee456` then `348427a`; now `97c5c8c` | Expected; the note already says "do not copy forward" (`:207`). |
| **D5** | Review-of-note line-count error | Review `:4` says "(218 lines)"; the note is **217** lines (216 newlines + unterminated final line ending `changed.`); the 10:09Z prep independently says 217 L | Review inaccuracy, not a note defect (§4). |
| **D6** | Artifact / INDEX / companion unchanged | hash `f8c77bdc…c1da`, 15,496 B, 243+unterminated 244, clean; `INDEX.md` mtime 04:36:25Z and row 16 PENDING; no completion file | **No drift.** |

Reading rule: the note deliberately stamps its capture (`10:03–10:06Z`) and states "recheck; do not
copy forward" (`:207–216`), so D1–D4 are expected consequences of a moving worktree rather than
defects. The one sentence a reader must not reuse is §6's "Are the repair fixes reviewed? **No** —
both await a verdict": one of the two now has a verdict.

---

## 4. Accuracy of the approved review of the note

Reproduced exactly (its "Verified live" and "Notes" sections):

- Artifact pin: 15,496 B, sha256 `f8c77bdc…c1da`, `wc -l` 243, unterminated L244, last byte `[`.
- Committed/preserved: clean tree, single commit `dfdef82`, no recoverable prior version.
- No companion: `ls phase5-results | grep -i completion` empty.
- C16 PENDING at `phase5-results/INDEX.md:26`.
- Document statuses: truncation audit APPROVED, completion plan APPROVED, repair-plan review
  CHANGES_REQUESTED, context review CHANGES_REQUESTED.
- O3 E2 tension: repair fix `:232` recommends "E2 should be CLOSED, no exception" against the
  context fix's parity-evidence requirement — and `sincos_poly` is still live at `dsp.rs:109`.
- O4: `review-p5-c16-crosscheck-s24.md` exists, CHANGES_REQUESTED, mtime 08:11.
- Its rendering of the last 40 bytes matches byte-for-byte.

Two caveats to record:

1. **Line count:** "(218 lines)" is wrong; the note is **217** lines (216 `\n` + an unterminated
   final line; the file ends `... Git state changed.` with no trailing newline). The prep's 217 L
   agrees with the independent count. This is a review precision error only; it does not affect the
   verified pin facts.
2. **Time-bounded clause:** the review's statement that the fixes are unreviewed was true at
   10:11:56Z; the repair-fix review landed at **10:12:33Z** (37 s later), so that clause is now
   stale by exactly one file.

---

## 5. Claims that remain fully current (10:20Z)

- The original evidence file is preserved byte-exact, still truncated, single commit, clean tree.
- **C16 = PENDING**; `INDEX.md` row 16 unchanged.
- **No companion completion** exists (preflight at 10:09Z also confirms this).
- D3 remains open; D5 unfinished; no exception and no route authorized.
- The context fix is still unreviewed.
- Only change vs the note: the repair-plan fix is now CHANGES_REQUESTED, with a fix2 in progress.

---

## 6. Adjacent observation (out of scope, recorded only)

`plans/work-p5-c16-truncation-status-review-prep-s24.md:15` describes the note's sections as
"§ 1/§ 2/§ 6/§ 9", but the note has §1–§7 only (no §8/§9). Minor citation error in the prep file;
it does not touch the note or the approved review. Its line count (217 L) is correct.

---

## 7. Read-only statement and limits

- Only reads were performed (`sed`, `grep`, `wc`, `sha256sum`, `od`, `awk`, `ls`, `git status`,
  `git log`, `git ls-files`, `git rev-parse`). No write other than this file; no Git mutation, no
  test, build, benchmark or network.
- Values were read at 10:19–10:23Z; the shared worktree drifts, so later reads can differ (HEAD
  moved from `348427a` at the note's capture to `97c5c8c` while the artifact stayed byte-identical).
- The verification judges the note against **its own stated capture time** and lists later changes
  separately; it promotes or resolves nothing.

*Read-only; only this file was written.*
