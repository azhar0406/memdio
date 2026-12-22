# Phase 6 C2 Q5 — Performance-Table Banner Execution Plan (draft, s25, READ-ONLY)

**Task:** draft a read-only execution plan for the recommended Option B (UNVERIFIED banner) from
the approved `plans/phase6-c2-q5-perf-table-options-fix-s24.md`, refreshing every cited line,
hash, and ruling against the live tree and `decisions.md` / `status.md` at the current HEAD, **without
editing `README.md`** (Q5 is a user decision; the plan names exactly what each action would change).

**Supersedes:** nothing yet. This is a *fresh draft* (the first execution-plan document for Q5,
mirroring the Q2 execution-plan draft pattern at `plans/phase6-c2-q2-execution-plan-draft-s24.md`).
It supersedes no baseline because the Q5 "options" chain has no prior execution-plan draft; the
baseline it replaces is the *applied-fact framing* in the s24 final-note, which this draft supersedes
by promoting the disposition to an execution plan with explicit live-verification steps.

**Sources (exact):**
- `plans/phase6-execution-plan.md:155–158` (C2 edit window: L18–26 only — **still in force**)
- `plans/phase6-execution-plan.md:201` (Q5 is a user decision — **still in force**)
- `plans/phase6-c2-q5-perf-table-options-fix-s24.md` (APPROVED document with the Option B spec)
- `plans/review-p6-c2-q5-perf-table-fix-s24.md` (APPROVED — confirms live-verification still valid)
- `plans/work-p6-c2-q5-perf-live-check-s24.md` (the last live check, at HEAD 348427a)
- `plans/phase6-c2-rulings-brief.md` (no Q5 ruling logged — **confirmed**)
- `decisions.md` (206 lines, **confirmed: no Q5 / UNVERIFIED / perf-table entry**)
- `status.md:842,907` (developer task summary lines — **NOT** user rulings)

---

## 1. Baseline (verified live at current HEAD `e1b9066`)

All of the following facts were re-verified in this s25 read-only pass and match the s24
approved documents byte-for-byte:

| Live fact | Value |
|---|---|
| `README.md` line count | **353** |
| `README.md` byte count | **13,663** |
| `README.md` SHA-256 | `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742` |
| `README.md:18` | `## Performance` |
| `README.md:20` | `\| Operation \| Time \|` (table header) |
| `README.md:21` | `\|-----------\|------\|` (separator) |
| `README.md:22` | `\| Store memory \| 67ms¹ \|` |
| `README.md:23` | `\| Retrieve memory \| 15ms¹ \|` |
| `README.md:24` | `\| Word search (FTS5) \| <1ms¹ \|` |
| `README.md:25` | `\| Semantic search \| 150ms¹ \|` |
| `README.md:26` | `\| MCP server cold start \| 127ms¹ \|` |
| `README.md:27` | *(blank line — the in-window end of the table)* |
| `README.md:28` | `¹ These are single-run measurements from development. Provenance (host, n, date) not found in the repo. For verified timing results with median+n statistics, see Phase 4 results (\`phase4-results/mac2/results/\`). For the four-cell cross-host composition (Mac Mini short/long + Agent37 short/long, with Agent37 non-decision grade), see \`phase4-results/composed2/\`.` |
| **UNVERIFIED banner present?** | **No.** Grep for `UNVERIFIED` in `README.md` returns only the L28
footnote text — no banner line exists. |
| `plans/phase6-execution-plan.md:155–158` C2 edit window | **unchanged**: "perf-table edit at **L18–26 only**" |
| `plans/phase6-execution-plan.md:201` | **unchanged**: Q5 is still written as a user decision |
| `decisions.md` | **unchanged**: 206 lines, no Q5 / UNVERIFIED / perf-table entry |
| `status.md` lines mentioning Q5 | **unchanged in count**: L842 / L907 are developer task-summary lines, not user rulings |
| `phase4-results/mac2/results/` | **present**: `short/` and `long/` |
| `phase4-results/composed2/` | **present**: `results/` |

**Conclusion: zero drift measured since the s24 live check at HEAD 348427a. Every number, line
anchor, and cited ruling is still exactly the value the approved plan documents reference.**

---

## 2. What Option B changes (exactly)

### 2.1 In-window insertion (the only README.md edit)

Insert a four-line UNVERIFIED banner block in `README.md` at **end of line 27** (after the
final table row L26, before the blank line L27). Recommended placement per §3.1 of the
approved `phase6-c2-q5-perf-table-options-fix-s24.md`: **immediately after the table (after
line 26), before the footnote (now line 28)**. The banner does **not** displace or modify
the footnote — the footnote stays as-is; the banner is the new content that makes the
reader stop and look.

Suggested banner text (verbatim; from the approved document §3.1 / §3.2):

    > **⚠ Unverified performance figures.**
    >
    > The times listed above are single-run development measurements.
    > Host, repeat count (*n*), and capture date are not recorded in this repository.
    > For verified timing results, see `phase4-results/mac2/results/` and `phase4-results/composed2/`.

*Placement decision — re-stated for the record:* the review of this draft (when it happens)
confirm placement/wording; the default is "immediately after L26, before L28 (the footnote),
keeping the footnote text unchanged." No other README line changes.

### 2.2 Execution scope and edge cases

| Edge case | Resolution (carried forward from approved doc) |
|---|---|
| The table spans L20–L26 (header + separator + 5 data rows). End-of-table = L26. | The banner goes after L26. |
| L27 is a blank line. | Insert the banner **after L27**, not in the middle of whitespace. The banner is a new contiguous block, so it starts at the line that becomes the new L28. |
| L28 is the footnote, which starts with the marker `¹`. | The footnote is left in place. The banner does **not** remove or change the `¹` marker or the L28 text. |
| The banner text is five lines (heading + warning + 3 info lines). | Total README line count: 353 + 5 = **358** (matching the approved doc's "353→358" arithmetic). |
| Footnote reference `¹` appears on **every** data row. | The `¹` marker still points to the footnote; no footnote edit needed. |
| A reader searches `UNVERIFIED` in the README after the change. | Exact-string `UNVERIFIED` now appears **once** (in the banner). This makes the banner findable. |
| A reader expects the footnote to carry the disclaimer. | It still does. The banner is additive, not a replacement. |

### 2.3 Verbatim diff (preview, not applied)

```diff
- | MCP server cold start | 127ms¹ |
-
- ¹ These are single-run measurements from development. ...
+ | MCP server cold start | 127ms¹ |
+
+ > **⚠ Unverified performance figures.**
+ >
+ > The times listed above are single-run development measurements.
+ > Host, repeat count (n), and capture date are not recorded in this repository.
+ > For verified timing results, see `phase4-results/mac2/results/` and `phase4-results/composed2/`.
+
+ ¹ These are single-run measurements from development. ...
```

*(This is preview only. The actual edit is never applied by this draft.)*

---

## 3. Not done by this draft

- **No `README.md` edit.** The banner is not applied.
- **No user ruling recorded.** Q5 is still user-gated at `phase6-execution-plan.md:201`.
- **No benchmark task scheduled.** Option A (separately authorized benchmark task) is not
triggered by this draft.
- **No `decisions.md` / `status.md` entry.** These are user-gated and outside the draft's scope.
- **No link-check gate is run over the banner.** The banner contains two relative Markdown
links pointing to `phase4-results/mac2/results/` and `phase4-results/composed2/` — both
directories exist live (verified §1). A link-check over the banner would pass, but it is
not executed by this draft.

---

## 4. Precondition gate (read before applying the banner)

The banner is applied **only if all of** the following are satisfied at the time of the
application (checked at that time, not at this draft's capture time):

| # | Precondition | Owner check | How to verify (read-only at run time) |
|---|---|---|---|
| P1 | The user's ruling on Q5 is **Option B** (banner) | User / supervisor | `decisions.md` has a new entry; `status.md` records the ruling (do not cite a developer line) |
| P2 | `README.md` has not drifted from the L18–28 anchors recorded in this draft's §1 | Dev (applier) | `sed -n '18,28p' README.md` matches the §1 table |
| P3 | `phase4-results/mac2/results/` is a non-empty directory | Dev (applier) | `ls phase4-results/mac2/results/` lists `short/` and `long/` |
| P4 | `phase4-results/composed2/` is a non-empty directory | Dev (applier) | `ls phase4-results/composed2/` lists `results/` |
| P5 | The exact banner text has been agreed by the same actor who ruled Q5=B | User / supervisor | Banner text matches the §2.1 block (or the updated text from the user) |
| P6 | The C2 window is still "L18–26 only" | Dev (applier) | `sed -n '155,158p' plans/phase6-execution-plan.md` still says L18–26 (banner is outside this window — it is additive on L27/L28, so P6 must be explicit) |

If **any** precondition fails or the user rules **Option A** (benchmark) instead of B,
**no edit is made.** Option A would require a separate ≥5-repeat median+IQR + cold-start
evidence task (separately authorized) that this draft does not schedule.

---

## 5. Decisions already made (not to be re-litigated by this draft)

- **Placement:** banner after L26 (end of table), before L28 (footnote).
- **Word count / line count:** banner is 5 lines → README 353 → 358.
- **Per-row provenance vs. banner-vs-benchmark:** Option B (banner) recommended now by the
  approved document. The user has not yet ruled (B4 blocker remains open).
- **Benchmark for Option A:** blocked and out of scope (O2 in the approved doc — "Optional
now; required if Q5=A").
- **Footnote L28:** unchanged in Option B.

---

## 6. Open blockers (unchanged from the approved s24 chain)

| ID | Blocker | Owner | Status |
|---|---|---|---|
| **B4** | **Q5 user ruling** — banner vs. source-every-number. `phase6-execution-plan.md:201` makes Q5 a user decision; C2 must not choose it. | **User** (via supervisor) | **BLOCKED — pending user ruling** |
| **B1–B3** | Other C2 blockers (Q1/Q2 rulings & plan supersession). Separate from Q5, but C2 as a chunk cannot execute/complete while they remain. | Supervisor / decision-record owner | **BLOCKED pending assignment** (see `work-p6-c2-disposition-final-table-s24.md` §2) |
| **B5** | Repo-wide `missing=0` link gate — **separate open blocker**, does not block Q5 itself but is in the C1 verification command. | Docs-archivist owner (C1) | **Open** |

---

## 7. Files this plan prescribes are edited (if P1–P6 satisfied)

| # | Path | Change | Owner |
|---|---|---|---|
| 1 | `README.md` (single file) | +5 lines (the banner) after L26, before L28. L28 (footnote) unchanged. Byte/line arithmetic: 353 → 358. | Dev B (root-docs maintainer) |
| 2 | `plans/work-p6-c2-q5-execution-plan-draft-s25.md` | This document. Read-only artifact; the planned **change** at this path is "exists." | This author |
| 3 | `decisions.md`, `status.md` | **Not** touched by this plan. The user ruling P1 would be recorded there by the user / supervisor, not by this plan. | User / supervisor |
| 4 | `phase4-results/mac2/results/`, `phase4-results/composed2/` | **Not** touched. Read-only references from the banner. | — |

---

## 8. Re-verification checklist (run at application time, not at this draft's capture time)

```bash
# At the time of the Q5-B application (NOT at this draft's capture):
README_SHA_BEFORE=$(sha256sum README.md | awk '{print $1}')
LINE_COUNT_BEFORE=$(wc -l < README.md)

sed -n '18,28p' README.md        # must match §1 table
ls phase4-results/mac2/results/   # must list short/ and long/
ls phase4-results/composed2/      # must list results/

# Apply banner (with the agreed text, P5)

LINE_COUNT_AFTER=$(wc -l < README.md)
README_SHA_AFTER=$(sha256sum README.md | awk '{print $1}')
echo "lines: $LINE_COUNT_BEFORE → $LINE_COUNT_AFTER (expected 353→358 if no other edits)"
echo "sha before=$README_SHA_BEFORE after=$README_SHA_AFTER"
python3 scripts/check_relative_links.py    # expect exit 0, missing=0 (if P5 banner text links are resolvable)
grep -c UNVERIFIED README.md               # expect exactly 1
```

*All of §8 is **to be executed**, not executed by this draft.* The outputs above will be
recorded in a `plans/work-p6-c2-q5-execution-verify-sNN.md` (future session) document.

---

## 9. Interaction with the "Q2 also touches `README.md`" scenario

Q2 (memdio-issues move) is a separate user decision. Q2's Option B (move to `docs/history/`
+ in-place banner) **also** edits `README.md` — but **only** at the `README.md:7` line
(`memdio-issues.md`). That edit is **disjoint** from Q5's L26–L28 banner. Both can apply
without conflict: the Q5 banner inserts after L26 (before the footnote), whereas Q2's
Option B edits L7 (the architecture line) and L7-adjacent. If both Q5=B and Q2=B are
applied in the same session, apply Q5 first (smaller, in-window-ish), then Q2 (larger,
root-adjacent). *(If the user rules Q2=A, the README edit for Q2 is "none," so no conflict.)*

---

## 10. Not done by this draft (restated)

- No `README.md` edit (no byte written).
- No user ruling recorded.
- No benchmark task scheduled (Option A).
- No `decisions.md` / `status.md` entry.
- No `GEMINI.md` or `memdio-issues.md` edit (that's Q1 / Q2).
- No `git` mutation, no push, no tag.

---

## 11. C2 live-footnote status (one-word)

**UNVERIFIED — no user ruling on Q5; the banner (Option B) is specified and awaiting
`B4`.** The performance table still shows the five single-run dev measurements with a
footnote citing `phase4-results/mac2/results/` and `phase4-results/composed2/` — both
directories are present live. The footnote's quality ("median+n statistics ... four-cell
cross-host composition") has not been re-verified in this s25 pass beyond confirming the
paths exist; the actual statistical claims are the subject of a separate (Option A)
benchmark task if the user chooses that route.

---

*Read-only: no README edit, no user ruling, no benchmark, no git mutation, no network, no
new directory, no file write other than `plans/work-p6-c2-q5-execution-plan-draft-s25.md`
(this file).*