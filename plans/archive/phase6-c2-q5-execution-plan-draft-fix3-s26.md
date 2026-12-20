# Phase 6 C2 Q5 — Performance-Table Banner Execution Plan (draft-fix3, s26, READ-ONLY)

**Task:** revise `plans/phase6-c2-q5-execution-plan-draft-s25.md` to resolve the nine required
changes in `plans/review-phase6-c2-q5-execution-plan-draft-s25.md` (CHANGES_REQUESTED, 13:26Z):
reconcile placement and banner text with the approved document, and correct the verification,
Q2-interaction, identity and open-blocker claims. This fix3 is a revised **read-only plan**; it
authorizes nothing and does not edit `README.md`.

**Mode:** READ-ONLY. Only this file (`plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md`) was
written. No source, plan, decision or evidence file was edited; no Git-mutating command; no
benchmark, test, build or network access. One read-only link-checker capture was made and kept
outside the repository under `/home/node/tmp/opencode/p6-c2-q5-fix3-s26/`.
**Capture:** `2026-12-17T13:34–13:36Z` UTC · repo `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Shared worktree:
`M status.md` plus concurrent untracked drafts.

**Documents of record:**
- **Approved spec:** `plans/phase6-c2-q5-perf-table-options-fix-s24.md` (367 L / 22,973 B /
  `dda8788f1649d213926c7517f28efb3f1bdff7b0017efb8d76671a68543a0071`), APPROVED by
  `plans/review-p6-c2-q5-perf-table-fix-s24.md` (44 L / 3,317 B / `2d0406c4…`), §§3.1 and 3.3.
- **Governing review:** `plans/review-phase6-c2-q5-execution-plan-draft-s25.md` (33 L / 6,232 B /
  `96ecb0984599a8e134d56e664f156bf385d1ea50f1fcbebfb9796a5f664c8ad3`), **CHANGES_REQUESTED**.
- **Draft under fix:** `plans/phase6-c2-q5-execution-plan-draft-s25.md` (245 L / 14,163 B /
  `cfe8a05deb5fff40c138fa9c4681d49774715ecc93a7bea0d5a3871745e45434`), untracked.
- **Prior revision:** `plans/phase6-c2-q5-execution-plan-draft-fix-s26.md` (265 L / 16,581 B /
  `805ff0b7…`), untracked and unreviewed; retained corrections from
  `plans/work-p6-c2-q5-verify-s26.md` are carried into this fix3.

**Supersession (unambiguous):** this fix3 supersedes the s25 draft and the earlier fix-s26 draft
where they differ. It supersedes **no approved document**: `phase6-c2-q5-perf-table-options-fix-s24.md`
remains the approved Q5 specification. Q5 remains a **user decision**
(`plans/phase6-execution-plan.md:201`); no user ruling exists in `decisions.md`.

---

## 0. Review-change closure map (RC1–RC9)

| Review RC | Correction in this fix3 | Where |
|---|---|---|
| **1 — approved insertion point** | Single insertion point restored to approved §3.1: **after original L19 and before original L20**, inside L18–26. After-table/around-L27 placement is outside the window and explicitly **blocked** absent a written scope expansion; the s25 after-L26 instructions are withdrawn. | §2.1, §4 P6, §5, §7, §9 |
| **2 — approved banner text** | Verbatim four-line blockquote from the approved spec (`options-fix-s24.md:229–232`), with exact attribution; no invented "⚠ Unverified" wording. Uppercase `UNVERIFIED` drives the string-search expectation. | §2.1, §2.2, §8 |
| **3 — line count and diff** | Four quoted lines + one trailing blank line = **5 added lines, 0 deletions**; `353 + 5 = 358`; pure-insertion diff shown in §2.2 (no removed/re-added rows or footnote); `git diff --numstat` expected `5 0 README.md`. | §2.1, §2.2, §8 |
| **4 — contradictory placement/anchors** | L27 is a blank line **outside** L18–26; the in-window end is L26; the table spans L20–26; inserting 5 lines shifts the table to L25–31, L27 to L32 and the L28 footnote to **L33**. | §1, §2.1, §2.3 |
| **5 — verification expectations** | Current live baseline recorded (`890` links, `OK=531 WARN=0 FAIL=359`, exit 2, non-strict and strict at capture); checks require **0 new findings and unchanged FAIL/WARN/exit**, not `missing=0`/exit 0. `grep -c 'UNVERIFIED' README.md` expects 1 only for the approved uppercase text; it proves banner presence only, not a ruling or exact wording. README has 0 relative links and the approved block adds none. | §8 |
| **6 — live-state claims** | Current README has **0** `UNVERIFIED` matches (`grep` exit 1); no L28 claim. `status.md` Q5 matches reported with exact capture-scoped values/lines (16 lines at 1,364 L; drifting, modified file), all developer/reviewer log entries, none a user ruling; no "unchanged count" claim. | §1 |
| **7 — Q2 interaction** | Q2 interaction removed and replaced by cited facts: README has 0 `memdio-issues` mentions; L7 is `## Architecture`; Q2 options are keep-at-root or move (`execution-plan.md:198`); the separate Q2 execution draft takes Option A with no README byte edit. No README ordering conflict. | §1, §9 |
| **8 — identity/self-reference** | This document is `plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md`; source draft is the real path `plans/phase6-c2-q5-execution-plan-draft-s25.md`; supersession text is precise. | header, §0, §7, footer |
| **9 — blockers and command alignment** | Blocker inventory restored to B1–B6 from `work-p6-c2-disposition-final-table-s24.md` §2 (includes publication); each precondition has its matching check; README edit is never framed as authorized; Q5 remains user-gated. | §4, §6, §8 |

---

## 1. Baseline (verified live at capture 13:34–13:36Z, HEAD `e1b9066`)

| Live fact | Value at capture |
|---|---|
| `README.md` lines / bytes | **353 / 13,663** |
| `README.md` SHA-256 | `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742` |
| `README.md:7` | `## Architecture` (not `memdio-issues`) |
| `README.md:18` | `## Performance` |
| `README.md:19` | *(blank line — the approved insertion point is **after this line**)* |
| `README.md:20` | `\| Operation \| Time \|` (table header) |
| `README.md:21` | `\|-----------\|------\|` (separator) |
| `README.md:22` | `\| Store memory \| 67ms¹ \|` |
| `README.md:23` | `\| Retrieve memory \| 15ms¹ \|` |
| `README.md:24` | `\| Word search (FTS5) \| <1ms¹ \|` |
| `README.md:25` | `\| Semantic search \| 150ms¹ \|` |
| `README.md:26` | `\| MCP server cold start \| 127ms¹ \|` |
| `README.md:27` | *(blank line — **outside L18–26**; the in-window end is L26)* |
| `README.md:28` | `¹ These are single-run measurements from development. …` (footnote; outside C2) |
| `UNVERIFIED` in `README.md` | **0 matches**: `grep -n 'UNVERIFIED' README.md` → exit 1; case-insensitive `grep -ci 'unverified'` → 0, exit 1; no banner exists |
| `memdio-issues` in `README.md` | **0 matches** (`grep -n 'memdio-issues' README.md` → exit 1) |
| `README.md` relative links | **0**; the only Markdown link is the pre-existing external HTTPS link at L129 (`LongMemEval`) |
| `plans/phase6-execution-plan.md:157` | C2 edit window: `README.md` **(perf-table edit at L18–26 only** — the single `README.md` this chunk may touch) |
| `plans/phase6-execution-plan.md:201` | Q5 is a **user decision** (item 5: verify each number against ≥5-repeat median+IQR, or mark the table "UNVERIFIED — needs Phase 4 benchmark data") |
| `decisions.md` | 206 L / 30,585 B / `e0b8fdf79d1261bdeb9d9c657deb47fca20d70d06b3de097296f2e7b2c86da42`; `grep -n -E 'Q5\|UNVERIFIED\|perf-table\|performance-table' decisions.md` → no matches, exit 1; no Q5 ruling (`work-p6-rulings-check-s26.md` likewise finds no Q1/Q2/Q5/D5 rulings) |
| `status.md` | **modified, capture-dependent**: 1,364 L / 309,349 B / `844ce265f3a98f6a8897256cb0e30176cfa866aff9b1e4b908a42f808f7b6a8f` at 13:36:56Z (the review observed 1,344 L at 13:26Z; the file grew 1,344 → 1,364 L in ~11 minutes). `grep -n 'Q5' status.md` → **16 matching lines** at 13:36:56Z: 842, 847, 850, 869, 904, 907, 935, 938, 974, 1011, 1013, 1033, 1068, 1077, 1350, 1353. These are developer/reviewer log entries (e.g. `:842`, `:907` and `:1350` are developer entries); **none is a user ruling record**. No unchanged-count claim is made. |
| `phase4-results/mac2/results/` | present: `short/`, `long/` |
| `phase4-results/composed2/` | present: `results/` |

`README.md` is byte-identical to the s24 approved capture (same 353 lines / 13,663 B / SHA-256).
Its content has **not** drifted; `status.md` and the untracked planning tree are drifting under
concurrent writers. No Q5 user ruling is recorded anywhere at capture.

---

## 2. What Option B changes (exactly)

### 2.1 The single `README.md` edit — approved in-window insertion (§3.1)

Insert the following **four-line blockquote plus one trailing blank line** (5 added lines) in
`README.md` **after original L19 (the blank line under `## Performance`) and before original L20
(`| Operation | Time |`)** — inside C2's L18–26 window. Add **0 deletions**: L18–19, L20–28 and
every table row and the L28 footnote remain byte-identical (they shift down by 5 lines).

Exact block (verbatim from `plans/phase6-c2-q5-perf-table-options-fix-s24.md:229–232`):

```markdown
> UNVERIFIED — these are single-run development figures; no qualifying
> provenance (host, n, date, IQR or raw artifact) was identified in the repo
> for any row. Phase 4 results report median+n measurements for different
> operations (codec/semantic micro-benchmarks) and do not source these figures.
```

…followed by one blank line before `| Operation | Time |` (five added lines total).

- **Placement is fixed by the approved document:** after original L19, before original L20.
  The after-table placement (between original L26 and L28, around blank L27) is **outside L18–26
  and blocked** unless the supervisor records a written scope expansion
  (`options-fix-s24.md:254–259`; `review-p6-c2-q5-perf-table-fix-s24.md`). Do not silently edit
  L27/L28. The s25 draft's "after L26 / after L27 / end of L27" instructions are withdrawn.
- **Block size and arithmetic:** 4 blockquote content lines + 1 trailing blank = **5 added lines**
  (not six); **0 deletions**; line count **353 → 358**.
- **Effect on anchors:** original L20–26 table rows become L25–31; original L27 blank becomes
  L32; the original L28 footnote becomes **L33** with its bytes unchanged.
- **No links added:** the approved §3.1 block contains no path references, no Markdown links and
  no relative links. The only `phase4-results/...` references in the vicinity are in the unchanged
  L28 footnote and are backticked inline code, not Markdown links. README's relative-link count
  stays 0.
- **No numbers changed:** the five table values and the footnote are untouched; no speedup claim
  is added.
- **String search:** with the approved uppercase text inserted, a case-sensitive
  `grep -c 'UNVERIFIED' README.md` returns **1** (the banner's first line). A lowercase
  "Unverified" search would not match; the s25 invented wording is not used.

### 2.2 Pure-insertion diff preview (not applied)

```diff
--- a/README.md
+++ b/README.md
@@ -17,6 +17,11 @@
 
 ## Performance
 
+> UNVERIFIED — these are single-run development figures; no qualifying
+> provenance (host, n, date, IQR or raw artifact) was identified in the repo
+> for any row. Phase 4 results report median+n measurements for different
+> operations (codec/semantic micro-benchmarks) and do not source these figures.
+
 | Operation | Time |
 |-----------|------|
 | Store memory | 67ms¹ |
```

This hunk has exactly **five `+` lines and zero `-` lines**; existing table and footnote bytes
are preserved. `git diff --numstat -- README.md` must read `5\t0\tREADME.md`.

### 2.3 Effect summary

| Aspect | Effect |
|---|---|
| Insertion point | after original L19, before original L20 (inside L18–26) |
| Table rows (original L20–26) | content unchanged; become L25–31 after the edit |
| Footnote (original L28) | content unchanged; becomes **L33** after the edit |
| Line count | 353 → **358** |
| Deletions | **0** (pure insertion) |
| `grep -c 'UNVERIFIED' README.md` after edit | **1** (approved uppercase text; presence check only) |
| Relative links added | **none** |
| Parity tests/workflows | none read `README.md` values; no parity re-run implied by this edit |

---

## 3. Not done by this draft

- No `README.md` edit (no byte written).
- No user ruling recorded; Q5 remains user-gated at `plans/phase6-execution-plan.md:201`.
- No benchmark task scheduled; Option A remains a separately authorized task.
- No `decisions.md` / `status.md` entry.
- No link-check gate run over an applied edit; a read-only baseline capture was made only to
  document current counts (§8).
- No `GEMINI.md` / `memdio-issues.md` edit (Q1/Q2).

---

## 4. Precondition gate (checked at application time)

| # | Precondition | Owner | Matching check (read-only at run time) |
|---|---|---|---|
| **P1** | The user's Q5 ruling is **Option B** (banner) | user / supervisor | Inspect `decisions.md` for a dated user/decision-owner ruling naming Q5 and Option B. A grep of `README.md` (`grep -c UNVERIFIED`) or a developer/reviewer line in `status.md` does **not** prove a ruling. Currently no Q5 entry exists in `decisions.md`. |
| **P2** | `README.md` has not drifted from the §1 anchors | applier | `sha256sum README.md` equals `0ecf3e35…37742`; `wc -l < README.md` = 353; `sed -n '18,28p' README.md` matches §1 and L27 is blank |
| **P3** | `phase4-results/mac2/results/` is a non-empty directory | applier | `ls phase4-results/mac2/results/` lists `short/` and `long/` |
| **P4** | `phase4-results/composed2/` is a non-empty directory | applier | `ls phase4-results/composed2/` lists `results/` |
| **P5** | The exact banner text is the approved §3.1 block (or an explicitly user-approved revision) | user / supervisor | Compare the 5 proposed lines (4 quotes + 1 blank) byte-for-byte against §2.1 with `diff`; a `grep -c UNVERIFIED` count is **not** a proof of exact text |
| **P6** | The C2 window is still **L18–26 only**, and the insertion is inside it | applier | `sed -n '157p;201p' plans/phase6-execution-plan.md` still shows the C2 edit set and Q5 as a user decision; the §2.1 insertion is between L19 and L20 (inside L18–26), not around L27 |

If any precondition fails or the user rules **Option A** (source every number), **no edit is
made.** Option A requires a separate ≥5-repeat median+IQR + cold-start evidence task (separately
authorized), which this draft does not schedule. The blocked after-table/L27 placement is not
authorized by this draft; it would require a written scope expansion.

---

## 5. Decisions fixed by the approved document (not re-litigated here)

- **Placement:** between original L19 and L20 (inside L18–26). The s25 draft's after-table
  placement is withdrawn.
- **Block size:** 4 blockquote lines + 1 trailing blank = 5 added lines → README 353 → 358.
- **Banner text:** verbatim §3.1 approved text (§2.1); no added pointers or paths.
- **Footnote (original L28):** untouched in content; it shifts to L33.
- **Option A:** deferred to a separately authorized benchmark task.
- **Decision status:** the approved document recommends Option B; it is **not** a user ruling.
  No Q5 ruling is recorded (`decisions.md`), so B4 remains open and C2's edit is not authorized.

---

## 6. Open blockers (corrected: B1–B6)

Source: `plans/work-p6-c2-disposition-final-table-s24.md` §2 (all six items, including
publication).

| ID | Blocker | Candidate owner | Status |
|---|---|---|---|
| **B1** | Record the Q1 ruling ("retire `GEMINI.md`; pointer policy unresolved") in a decision record | supervisor / `decisions.md` owner | BLOCKED pending assignment |
| **B2** | Supersede stale operative Q1/Q2 text (`phase6-execution-plan.md` §4 C2 + §5 items 1–2; consolidation plan; merge map; precheck; ops docs) | governing-plan owner (supervisor) + merge-map owner | BLOCKED pending assignment; after B1/B3 |
| **B3** | Record the Q2 ruling ("keep at root") and supersede the keep-or-move text | supervisor + merge-map/precheck owners | BLOCKED pending assignment |
| **B4** | **Q5 user ruling** (banner B vs source-every-number A) | user (via supervisor) | **BLOCKED pending user ruling** (Q5 open) |
| **B5** | Repo-wide link gate green **or** formally re-scoped | plans librarian (C3) / merge-map owner / supervisor | BLOCKED pending assignment; the absolute gate is red; re-scope requires a reviewed authorized change with an independent omitted-finding inventory |
| **B6** | Publication (`git push`/PR/tag/release) | user (via supervisor) | BLOCKED pending authorization |

Order per the disposition table: B1 → B2; B3 ∥ B1; **B4 before the C2 banner write**; B5 before
the final commit gate; B6 last. None of B1–B6 is assigned or satisfied at capture.

---

## 7. Files this plan prescribes are edited (if P1–P6 are satisfied)

| # | Path | Change | Owner |
|---|---|---|---|
| 1 | `README.md` | **+5 lines** (4-line UNVERIFIED blockquote + 1 blank) **after L19, before L20**; 0 deletions; 353 → 358 | Dev B (root-docs maintainer) |
| 2 | `plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md` | This plan (read-only artifact; the planned change at this path is "exists") | This author |
| 3 | `decisions.md`, `status.md` | **Not** touched by this plan; the P1 ruling is recorded by the user/supervisor, and any `status.md` append is outside C2 and only by its separately authorized owner | user / supervisor |
| 4 | `phase4-results/**`, the L28 footnote, the L27 blank line | **Not** touched | — |

The s25 draft's reference to `plans/work-p6-c2-q5-execution-plan-draft-s25.md` as "this
document" was a wrong self-path; the document under fix is
`plans/phase6-c2-q5-execution-plan-draft-s25.md`, and this revision is
`plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md`.

---

## 8. Re-verification checklist (application time, not this draft's capture)

### 8.1 Live baseline at this draft's capture (for delta comparison)

- `README.md`: 353 L / 13,663 B / SHA-256 `0ecf3e35…37742`; `UNVERIFIED` count **0** (`grep`
  exit 1); no banner. README has **0 relative links**.
- Link checker at `2026-12-17T13:34:46Z`, HEAD `e1b9066` (read-only; output kept at
  `/home/node/tmp/opencode/p6-c2-q5-fix3-s26/link_nonstrict.txt` and `link_strict.txt`):
  - `Scanned 2660 Markdown files, 890 relative link(s).`
  - `OK=531  WARN=0  FAIL=359`, **exit 2** (non-strict and strict).
  - Both modes reported the same counts and exit 2 at capture (`WARN=0`, `FAIL=359`); this is a
    **red** repo-wide baseline with pre-existing failures (unrelated `.cao-tasks`,
    snapshot/archive copies, typo). The approved C2 verification text `missing=0` is **not**
    satisfied and is not expected to be satisfied by this README edit (open B5).
- The banner adds no relative links. Therefore the expected README delta is **0 new findings**,
  with the global `FAIL` count, `WARN` count and exit code unchanged. Report the actual
  before/after values; do not report `missing=0` or exit 0 as expected.
- At capture, `decisions.md` has no Q5 ruling (`grep` exit 1); `status.md` is modified and
  growing (see §1), and no line in it is a user ruling.

### 8.2 Commands (run by the authorized applier; not run by this draft)

```bash
cd /home/node/work/memdio
TS=$(date -u +%Y%m%dT%H%M%SZ)
OUT="/home/node/tmp/opencode/p6-c2-q5-apply-$TS"
mkdir -p "$OUT"

# --- BEFORE (record all output outside the repo / in the future verify note) ---
README_SHA_BEFORE=$(sha256sum README.md | awk '{print $1}')
LINE_COUNT_BEFORE=$(wc -l < README.md)          # expect 353
sed -n '18,28p' README.md                        # must match §1 anchors
ls phase4-results/mac2/results/                  # short/ long/
ls phase4-results/composed2/                     # results/
grep -c 'UNVERIFIED' README.md || true           # expect 0 (grep exit 1)
python3 scripts/check_relative_links.py > "$OUT/link_before.txt" 2>&1
echo "link_exit_before=$?" >> "$OUT/link_before.txt"
# Record: Scanned count, OK/WARN/FAIL, exit. Do NOT require missing=0 / exit 0.
# P1: inspect decisions.md for a dated Q5 = Option B ruling (entry inspection, not a README grep)
grep -n -E 'Q5|perf-table|performance' decisions.md || true

# --- APPLY only after P1-P6 pass: the approved 4-line block + 1 blank after L19, before L20 ---

# --- AFTER ---
LINE_COUNT_AFTER=$(wc -l < README.md)            # expect 358
README_SHA_AFTER=$(sha256sum README.md | awk '{print $1}')
git diff --numstat -- README.md                  # expect exactly: 5	0	README.md
git diff -U0 -- README.md | grep -E '^[-+@]' | head -20   # only + lines; hunk after L19
git diff --check                                 # no whitespace errors
git status --short                               # only intended README edit (plus pre-existing shared-tree entries)
grep -c 'UNVERIFIED' README.md                   # expect 1 (approved uppercase text; presence only)
python3 scripts/check_relative_links.py > "$OUT/link_after.txt" 2>&1
echo "link_exit_after=$?" >> "$OUT/link_after.txt"
# Compare BEFORE/AFTER: 0 new findings; FAIL/WARN/exit unchanged; README adds 0 link targets.
# Do NOT report missing=0 or exit 0.

# Approved §3.3 additional C2 checks (unaffected by the banner; run by the authorized applier):
uv pip install -e . --dry-run                    # expect exit 0 (execution plan L158)
git grep -n "GEMINI\|memdio-issues"              # consistent with chosen dispositions
python3 -m pytest tests/test_check_relative_links.py -q   # checker regression, expect green
```

Each precondition is verified by its matching check: P1 by inspecting the ruling record (not
`grep -c UNVERIFIED`); P2 by hash/line count/anchors; P3/P4 by directory listings; P5 by a diff
against the exact §2.1 block; P6 by `plans/phase6-execution-plan.md:157,201`. `grep -c UNVERIFIED`
verifies only that the approved uppercase banner line is present.

---

## 9. Interaction with Q2 (corrected)

- `README.md` contains **0** occurrences of `memdio-issues` (`grep -n 'memdio-issues' README.md`
  → exit 1); `README.md:7` is `## Architecture`. There is no `memdio-issues` line/banner edit to
  make.
- Q2's current options (`plans/phase6-execution-plan.md:198`) are: keep `memdio-issues.md` at
  root as live tracker **or** move it to `docs/history/`. There is no "in-place README banner"
  option.
- `plans/work-p6-c2-disposition-final-table-s24.md` §1 recommends Q2 Option A = keep at root and
  notes it makes no C2 byte edit; Q2 itself remains an open user decision.
- The separate Q2 execution draft `plans/phase6-c2-q2-execution-plan-draft-fix-s24.md`
  (untracked, no located review at capture) is the Option A execution plan. Its action table
  (`:176–182`) contains no `README.md` edit and makes no byte edit or move of
  `memdio-issues.md` (`:24`, `:181`); `README.md` appears only as C2's separately governed
  L18–26 window (`:151`). It requires reviewed governance records/supersession outside C2
  before execution.
- **Therefore Q2 and Q5 do not interact in `README.md`**, and there is no ordering constraint
  between them for this file. The s25 draft's Q2 "Option B moves `memdio-issues.md` and adds an
  in-place README banner at L7" analysis and its "apply Q5 first, then Q2" ordering are
  withdrawn.

---

## 10. Not done by this draft (restated)

- No `README.md` edit; no user ruling; no benchmark; no `decisions.md`/`status.md` entry; no
  Q1/Q2 file edit; no Git mutation, push or tag; no source or evidence edit.

---

## 11. Status (one word)

**UNVERIFIED — no user ruling on Q5 (B4 open); the approved Option B banner is specified above
and remains unapplied.** The live performance table still shows the five single-run development
values with the unchanged L28 footnote. This draft authorizes nothing.

---

*Read-only: no README edit, no user ruling, no benchmark, no Git mutation, no network. The only
file written is `plans/phase6-c2-q5-execution-plan-draft-fix3-s26.md` (this file).*
