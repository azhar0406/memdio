# Phase 6 C2 Q5 — Performance-Table Banner Execution Plan (draft-fix, s26, READ-ONLY)

**Task:** revise `plans/phase6-c2-q5-execution-plan-draft-s25.md` (245 lines, 14,163 B) to resolve
all critical, major and minor defects recorded in `plans/work-p6-c2-q5-verify-s26.md`
(CHANGES REQUESTED), keeping the live facts that verification confirmed. This file is the revised
draft; it is still a **read-only plan**, not an authorization and not an edit of `README.md`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no git mutation; no benchmark; no network.
**Capture:** 2026-12-17T13:09-13:12Z. **Worktree/HEAD:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (shared/dirty: `M status.md` plus
untracked drafts from concurrent sessions).
**Document under fix:** `plans/phase6-c2-q5-execution-plan-draft-s25.md`.
**Verification of record:** `plans/work-p6-c2-q5-verify-s26.md`.
**Governing approved document:** `plans/phase6-c2-q5-perf-table-options-fix-s24.md` (APPROVED by
`plans/review-p6-c2-q5-perf-table-fix-s24.md`), §3.1 placement/text, §3.3 gates.

---

## 0. Defect-closure map (D1–D16)

| Defect | Correction now in this draft |
|---|---|
| **D1** placement contradicts approved docs | Single insertion point restored to approved §3.1: **after original L19, before original L20**, inside L18–26. After-table/L27 placement is explicitly blocked (§2.1, §4 P6). |
| **D2** invented/misattributed banner text | Banner is the **verbatim approved 4-line block** from §3.1 (L229–232); no added directory pointers; §2.1 and §2.3 use identical text. |
| **D3** arithmetic/diff inconsistent; deletions | **4 blockquote lines + 1 trailing blank = +5 lines → 353 → 358**; pure insertion, 0 deletions, `git diff --numstat` = `5 0 README.md` (§2.1, §8). |
| **D4** multiple insertion points / line counts | One insertion point and one block size stated throughout; the block is "four blockquote lines + one trailing blank (5 added lines)" (§2.1, §2.2). |
| **D5** unsatisfiable/wrong checklist | `grep -c UNVERIFIED` expects **1** (approved text); link gate is **delta = 0 new failures** (not `missing=0`); adds `git diff --numstat` = `5 0`, `uv pip install -e . --dry-run`, and `pytest tests/test_check_relative_links.py` (§8). |
| **D6** UNVERIFIED grep misreported | §1 records **0 matches, `grep` rc=1** in current README; no "L28 footnote contains UNVERIFIED" claim. |
| **D7** `status.md` misreported | §1 lists the **14 live Q5-mentioning lines**, flags `status.md:1013` ("Q5=B (banner)") as not a ruling, and labels the list **capture-dependent** because `status.md` is dirty. No "unchanged count" claim. |
| **D8** false Q2/README interaction | §9 rewritten: README has **0** `memdio-issues` occurrences; `README.md:7` is `## Architecture`; Q2 options are keep-at-root or move-to-`docs/history`; the approved Q2 draft is **Option A = no edit**; therefore no README ordering conflict. |
| **D9** "L27 is in-window end" | §1/§2 state L27 is a blank line **outside** L18–26; the in-window end is L26; the banner does not go there. |
| **D10** wrong self path | Self-path corrected to `plans/phase6-c2-q5-execution-plan-draft-fix-s26.md` here; the s25 path is cited only as the superseded document. |
| **D11** B-list/B5 owner | B1–**B6** restored; B5 owner = plans librarian (C3) / merge-map owner / supervisor; B6 = publication, user-authorized. |
| **D12** contradictory "supersedes" | §0.1 states precisely what this draft supersedes (the s25 draft) and that it reverts the s25 after-table placement to approved §3.1. |
| **D13** "relative Markdown links" | §3 states the two directory paths are **inline code, not links**; the banner adds no relative links; the link gate is a delta check. |
| **D14** wording drift | One banner text only (§2.1), reused verbatim in §2.2/§7; approved wording uses `(host, n, date, IQR or raw artifact)`. |
| **D15** malformed table row | §1 table rows are single-line; no split row. |
| **D16** "UNVERIFIED appears once" | True only for the approved text: with it, `grep -c UNVERIFIED README.md` = 1 (§2.2, §8). Not claimed for the withdrawn s25 wording. |

### 0.1 Supersession (corrected)

This draft-fix **supersedes `plans/phase6-c2-q5-execution-plan-draft-s25.md` where they differ**.
It supersedes **no approved document**: the approved Q5 spec remains
`plans/phase6-c2-q5-perf-table-options-fix-s24.md`. It explicitly **reverts** the s25 draft's
after-table (around L27) placement to the approved §3.1 in-window insertion (between L19 and L20),
and it does not treat the s24 final-note's applied-fact framing as an execution baseline.

---

## 1. Baseline (verified live at `e1b9066`; shared worktree)

| Live fact | Value |
|---|---|
| `README.md` lines / bytes | **353 / 13,663** |
| `README.md` SHA-256 | `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742` |
| `README.md:18` | `## Performance` |
| `README.md:19` | *(blank line — the insertion point is after this line)* |
| `README.md:20` | `\| Operation \| Time \|` (table header) |
| `README.md:21` | `\|-----------\|------\|` (separator) |
| `README.md:22` | `\| Store memory \| 67ms¹ \|` |
| `README.md:23` | `\| Retrieve memory \| 15ms¹ \|` |
| `README.md:24` | `\| Word search (FTS5) \| <1ms¹ \|` |
| `README.md:25` | `\| Semantic search \| 150ms¹ \|` |
| `README.md:26` | `\| MCP server cold start \| 127ms¹ \|` |
| `README.md:27` | *(blank line — **outside L18–26**; the in-window end is L26)* |
| `README.md:28` | `¹ These are single-run measurements from development. …` (footnote; **outside C2**) |
| `UNVERIFIED` in `README.md` | **0 matches** (`grep -c` → 0, rc=1); no banner exists |
| `plans/phase6-execution-plan.md:157` C2 window | "`README.md` (perf-table edit at **L18–26 only** — …)" |
| `plans/phase6-execution-plan.md:201` | Q5 remains a user decision (item 5) |
| `decisions.md` | 206 lines; **no** Q5 / UNVERIFIED / performance-table entry |
| `status.md` Q5-mentioning lines | **14** at this capture: 842, 847, 850, 869, 904, 907, 935, 938, 974, 1011, 1013, 1033, 1068, 1077 |
| `status.md:1013` | contains "Final table: rulings Q1=A …, Q2=A …, **Q5=B (banner)**" — a status summary, **not** a decision record |
| `phase4-results/mac2/results/` | present: `short/`, `long/` |
| `phase4-results/composed2/` | present: `results/` |
| `scripts/check_relative_links.py` | present |

**README has not drifted** from the approved s24 capture (same 353 lines / 13,663 B / SHA-256
`0ecf3e35…7742`). The `status.md` anchors above are **point-in-time**: that file is modified in the
shared worktree and the count/line numbers can move. No user ruling is recorded anywhere: the
`status.md:1013` line is a developer/summary line, not a ruling, and `decisions.md` has no Q5 entry.

---

## 2. What Option B changes (exactly)

### 2.1 The single README.md edit — in-window insertion (approved §3.1)

Insert the following **four-line blockquote plus one trailing blank line** (5 added lines) in
`README.md` **after original L19 (the blank line under `## Performance`) and before original L20
(`| Operation | Time |`)** — inside C2's L18–26 window. Add **0 deletions**: L18–19, L20–28 and
every table row and the L28 footnote stay byte-identical (they shift down by 5 lines).

Exact block (verbatim from `plans/phase6-c2-q5-perf-table-options-fix-s24.md:229–232`):

```markdown
> UNVERIFIED — these are single-run development figures; no qualifying
> provenance (host, n, date, IQR or raw artifact) was identified in the repo
> for any row. Phase 4 results report median+n measurements for different
> operations (codec/semantic micro-benchmarks) and do not source these figures.
```

…followed by one blank line before `| Operation | Time |`.

- **Placement is not negotiable in this draft:** the after-table placement (between original L26
  and L28, around L27) is **outside L18–26 and blocked** unless the supervisor records a written
  scope expansion (`…options-fix-s24.md:254–259`; `review-p6-c2-q5-perf-table-fix-s24.md:13–15`).
  Do not silently edit L27/L28.
- **Line arithmetic:** 353 + 5 = **358** (4 quote lines + 1 blank). `git diff --numstat -- README.md`
  must be exactly `5	0	README.md`.
- **No relative links:** the block contains no Markdown links (the directory references in the
  footnote are unchanged inline code and are not part of the banner).
- **No number changes:** the five values and the footnote are untouched; no speedup claim is added.

### 2.2 Effect summary

| Aspect | Effect |
|---|---|
| Table rows (L20–26) | unchanged in content; shifted +5 lines after the edit |
| Footnote (currently L28) | unchanged text; becomes L33 |
| Line count | 353 → **358** |
| Deletions | **0** (pure insertion) |
| `grep -c UNVERIFIED README.md` after the edit | **1** (the banner's first line) — true only for this approved text |
| Relative links added | none |
| Parity tests/workflows | none read `README.md`; no parity re-run is implied by this edit |

---

## 3. Not done by this draft

- No `README.md` edit (no byte written).
- No user ruling recorded (Q5 remains user-gated at `phase6-execution-plan.md:201`).
- No benchmark task scheduled; Option A remains a separately authorized task.
- No `decisions.md` / `status.md` entry.
- No link-check gate run over a hypothetical banner. The two directory paths in the footnote are
  **inline code, not Markdown links**, so they are not a link-check surface; the repo-wide link gate
  is still checked as a **delta** at application time (§8).
- No `GEMINI.md` / `memdio-issues.md` edit (Q1/Q2).

---

## 4. Precondition gate (checked at application time)

| # | Precondition | Owner | How to verify (read-only) |
|---|---|---|---|
| P1 | The user's Q5 ruling is **Option B** (banner) | user / supervisor | a new `decisions.md` entry exists; a real ruling record — not a developer line in `status.md` |
| P2 | `README.md` still matches the §1 L18–28 anchors (hash/line count) | applier | `sha256sum README.md`; `sed -n '18,28p' README.md` |
| P3 | `phase4-results/mac2/results/` is a non-empty directory | applier | `ls phase4-results/mac2/results/` → `short/`, `long/` |
| P4 | `phase4-results/composed2/` is a non-empty directory | applier | `ls phase4-results/composed2/` → `results/` |
| P5 | The exact banner text is the approved §3.1 block (or an explicitly user-approved revision) | user / supervisor | compare against §2.1 byte-for-byte |
| P6 | The C2 window is still **L18–26 only** and the insertion is inside it | applier | `sed -n '155,158p' plans/phase6-execution-plan.md`; the §2.1 insertion is between L19 and L20 (**inside** the window), not at L27 |

If any precondition fails, or the user rules **Option A**, no edit is made. Option A requires a
separate ≥5-repeat median+IQR + cold-start evidence task (not scheduled here).

---

## 5. Decisions already fixed by the approved document (not re-litigated here)

- **Placement:** between original L19 and L20 (inside L18–26). *The s25 draft's after-table
  placement is withdrawn.*
- **Block size:** 4 blockquote lines + 1 trailing blank = 5 added lines → README 353 → 358.
- **Banner text:** verbatim §3.1 text (§2.1); no added pointers.
- **Option A:** deferred to a separately authorized benchmark task.
- **Footnote L28:** untouched.

---

## 6. Open blockers (corrected B1–B6)

Source: `plans/work-p6-c2-disposition-final-table-s24.md` §2.

| ID | Blocker | Candidate owner | Status |
|---|---|---|---|
| **B1** | Record the Q1 ruling ("retire `GEMINI.md`; pointer policy unresolved") in a decision record | supervisor / `decisions.md` owner | BLOCKED pending assignment |
| **B2** | Supersede stale operative Q1/Q2 text (execution plan §4 C2 + §5 items 1–2; consolidation plan; merge map; precheck; ops docs) | governing-plan owner (supervisor) + merge-map owner | BLOCKED pending assignment; after B1/B3 |
| **B3** | Record the Q2 ruling ("keep at root") and supersede the keep-or-move text | supervisor + merge-map/precheck owners | BLOCKED pending assignment |
| **B4** | **Q5 user ruling** (banner B vs source-every-number A) | user (via supervisor) | **OPEN — pending user ruling** |
| **B5** | Repo-wide link gate green **or** formally re-scoped | plans librarian (C3) / merge-map owner / supervisor | BLOCKED pending assignment; cannot be closed unilaterally (needs a reviewed authorized change with an independent omitted-finding inventory) |
| **B6** | Publication (`git push`/PR/tag/release) | user (via supervisor) | BLOCKED pending authorization |

Order per the disposition table: B1 → B2; B3 ∥ B1; **B4 before the C2 banner write**; B5 before the
final commit gate; B6 last.

---

## 7. Files this plan prescribes are edited (if P1–P6 are satisfied)

| # | Path | Change | Owner |
|---|---|---|---|
| 1 | `README.md` | +5 lines (4-line UNVERIFIED blockquote + 1 blank) **after L19, before L20**; 0 deletions; 353 → 358 | Dev B (root-docs maintainer) |
| 2 | `plans/phase6-c2-q5-execution-plan-draft-fix-s26.md` | this plan (read-only artifact) | this author |
| 3 | `decisions.md`, `status.md` | **not** touched by the plan; the P1 ruling is recorded by the user/supervisor | user / supervisor |
| 4 | `phase4-results/**`, `README.md` footnote | **not** touched | — |

---

## 8. Re-verification checklist (application time, not this draft's capture)

```bash
# BEFORE
README_SHA_BEFORE=$(sha256sum README.md | awk '{print $1}')
LINE_COUNT_BEFORE=$(wc -l < README.md)          # expect 353
sed -n '18,28p' README.md                        # must match §1 anchors
ls phase4-results/mac2/results/                  # short/ long/
ls phase4-results/composed2/                     # results/

# link-gate baseline (record; do NOT require missing=0)
python3 scripts/check_relative_links.py          # record OK/WARN/FAIL + exit

# APPLY the approved 4-line block + 1 blank after L19 (P1/P5 satisfied; never at L27)

# AFTER
LINE_COUNT_AFTER=$(wc -l < README.md)            # expect 358
README_SHA_AFTER=$(sha256sum README.md | awk '{print $1}')
git diff --numstat -- README.md                  # expect: 5	0	README.md
git diff --check                                 # no whitespace errors
git status --short                               # only the intended README edit

# verification of content and gates
grep -c UNVERIFIED README.md                     # expect exactly 1
python3 scripts/check_relative_links.py          # require: 0 NEW failures vs the BEFORE run;
                                                 # exit/FAIL count unchanged (repo-wide missing=0
                                                 # is unmet for unrelated pre-existing reasons)
uv pip install -e . --dry-run                    # expect exit 0 (execution plan L158)
python3 -m pytest tests/test_check_relative_links.py -q   # checker regression, expect green
```

All of §8 is **to be executed by the authorized applier**, not by this draft. Record the outputs in
a future `plans/work-p6-c2-q5-execution-verify-sNN.md`.

---

## 9. Interaction with Q2 (corrected)

- `README.md` contains **0** occurrences of `memdio-issues` (`grep -c` → 0).
- `README.md:7` is `## Architecture`, not a `memdio-issues.md` line.
- Q2's options (`plans/phase6-execution-plan.md:198`) are: keep `memdio-issues.md` at root **or**
  move it to `docs/history/`. There is **no** "in-place banner" option.
- The approved Q2 draft (`plans/phase6-c2-q2-execution-plan-draft-s24.md`) implements **Option A =
  no edit at all**; the Q2 move path also edits no README line because README never referenced the
  file.

**Therefore Q2 and Q5 do not interact in `README.md`**, and there is no ordering constraint between
them for this file. The s25 draft's `README.md:7` analysis and "Q5 first (in-window-ish)" ordering
are withdrawn.

---

## 10. Not done by this draft (restated)

- No `README.md` edit; no user ruling; no benchmark; no `decisions.md`/`status.md` entry; no
  Q1/Q2 file edit; no git mutation, push or tag.

---

## 11. Status (one word)

**UNVERIFIED — no user ruling on Q5 (B4 open); the approved Option B banner is specified above and
remains unapplied.** The live performance table still shows the five single-run development values
with the L28 footnote. This draft authorizes nothing.

---

*Read-only: no README edit, no user ruling, no benchmark, no git mutation, no network. The only file
written is `plans/phase6-c2-q5-execution-plan-draft-fix-s26.md`.*
