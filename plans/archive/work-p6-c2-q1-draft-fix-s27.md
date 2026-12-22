# work-p6-c2-q1-draft-fix-s27 — P6 C2 Q1 execution-plan draft fix (planning only)

**Date:** 2026-12-18 (captures time-bounded below) · **Tree:** `phase5-parity` @
`e1b9066` + uncommitted sibling changes. **Mode:** planning only — one new file
(this one); no source/doc edits, no git mutation, no benchmark.
**Fixes:** `plans/review-phase6-c2-q1-status-s27.md` (CHANGES_REQUESTED, items 1–2)
against `plans/phase6-c2-q1-execution-plan-draft-s25.md` (2,996 B / 45 lines /
sha256 `032f27433ed461dd68e897270012b431d9260eae6430b116e135a5559921f4d4`,
re-verified, untracked), resolving defects **D1–D7**
(`plans/work-p6-c2-q1-draft-check-b-s26.md:58-64`), independently endorsed by
`plans/review-work-p6-c2-q1-draft-check-b-s26.md:10-18` (that review's APPROVED
verdict and "Required changes: None" apply to the **audit report**, not to the
draft — its `:10-18` confirm seven draft defects).

## 1. Review item 1 — status correction (mandatory)

`plans/phase6-c2-q1-status-s27.md:7-8,15` marks the draft **APPROVED** and
declares "no corrective fix document is required". Wrong provenance: the cited
`review-work-p6-c2-q1-draft-check-b-s26.md:1-5` reviews and approves
`work-p6-c2-q1-draft-check-b-s26.md` (the read-only audit), and `:21-22`
("Required changes: None") is the audit's disposition. **Corrected status: the
draft is CHANGES_REQUESTED → BLOCKED; this document is the required fix.**
The draft's own `:4` (`BLOCKED — pending explicit user ruling`) stays.

## 2. Fresh time-bounded inventory/checks (this session)

Captured **2026-12-18T09:22:49Z**, working tree at `e1b9066` + uncommitted docs:

| Probe | Command (verbatim) | Result |
|---|---|---|
| Strict link check | `python3 scripts/check_relative_links.py --root . --strict --json <out.json>` | `Scanned 7321 Markdown files, 891 relative link(s). OK=531 WARN=0 FAIL=360`, **exit 2**; stdout 106,394 B, JSON 88,393 B (`"fail": 360`) |
| Q1's own contribution | `grep -c "phase6-c2-q1" <out.json>` | **0** — Q1 documents add no FAILs (still true) |
| GEMINI tracked inventory | `git grep -n 'GEMINI' -- ':!phase5-results/**'` | **703 lines / 91 paths**, exit 0; **0** lines contain a Markdown link `](` |
| `GEMINI.md` state | `git ls-files GEMINI.md` → empty; `test -e GEMINI.md` → absent | absent AND ignored (`.gitignore:200` is literally `GEMINI.md`); `AGENTS.md` likewise absent |
| Ruling search | `grep -cE 'GEMINI\|Q1' decisions.md` | **0** — still no user ruling on record |

Drift chain for the inventory figure: 64/15 (2026-12-17T07:55:30Z, `fix :28,:74`)
→ 695/91 (s26 14:55Z audit re-run) → **703/91 now**; the 64-line classification
(1 config + 27 active + 36 history) was internally consistent **at its capture**
but is not a current count. FAIL likewise drifted 344 (07:52Z, `note :84`) →
359 (s26) → **360** now, as new plan documents are added.

## 3. Defect-by-defect resolution (revised draft text)

| # | Draft defect | Resolution in the revised draft (§4) |
|---|---|---|
| D1 | `draft :9` presents 07:52Z `FAIL=344` as current | §1 states time-bounded captures only (07:52Z → 344, s26 → 359, this session → **360**), each with its timestamp |
| D2 | `draft :10` "64 lines / 15 paths" as current | §1 uses the fresh **703/91 @ 09:22:49Z** figure, labeled time-bounded, with the drift chain |
| D3 | `draft :8` "16 planned references … as tracked in the Q1 options plan" | §1 reattributes: **16 is a proposal-time planned edit count** from `plans/phase6-docs-consolidation-plan.md` (`map :47`; `plan :197`; `fix :85`), and the options docs track it as TBD (`phase6-c2-q1-gemini-options-s24.md:35-43`); the live measured figure is the inventory row |
| D4 | `draft :15-16` inverts the options (A "soft", B "hard" + `.gitignore` policy) | §2 restores approved semantics (`note :19-20`, `fix :18,:21,:48,:143`): **A = strict single-pointer/absent** (no pointer op needed — the file is absent+ignored); **B = banner pointer**; **neither option requires a `.gitignore` edit** |
| D5 | `draft :45` "ready for deployment once a ruling is obtained" | §4 conclusion: three independent gates — (i) user ruling, (ii) C2 verification `check_relative_links.py` → **`missing=0`** (`plan :158`; red today, FAIL=360), (iii) **D-003** release (`decisions.md:26-30`: while E is held — no source changes, no commits); any one missing → no execution |
| D6 | `draft :13` cites the **review** as the final note | §3 cites the note itself: `plans/work-p6-c2-q1-final-note-s24.md` (13,105 B, 2026-12-17T08:36:32Z, sha `ad36a475…`); `plans/review-p6-c2-q1-final-note-s24.md` (1,452 B, 09:09:39Z) merely approves it |
| D7 | `draft :25` Phase-1 step "verify working tree matches the **64-line** inventory" is unexecutable | §3 replaces it with "regenerate the inventory at execution time and diff against a fresh, time-bounded capture; drift expected, never pin to a historical line count" |

## 4. Revised draft (replacement sections)

> ### 1. Current State Audit (time-bounded — re-verify at execution time)
> - `GEMINI.md`: **absent and ignored** (`.gitignore:200`); no-op removal applies to both options.
> - Prose references: live tracked query `git grep -n 'GEMINI' -- ':!phase5-results/**'` = **703 lines / 91 paths** (2026-12-18T09:22:49Z; prose only — 0 Markdown links). Historical: 64/15 @ 2026-12-17T07:55:30Z; 695/91 @ s26 14:55Z.
> - The consolidation-plan figure "16 references" (`plan :197`, `map :47`) is a **proposal-time planned edit count**, not a current measurement; the options docs record it TBD (`gemini-options-s24.md:35-43`).
> - Strict link check @ 2026-12-18T09:22:49Z: `Scanned 7321 files, 891 links; OK=531 WARN=0 FAIL=360`, exit 2. **Q1 contributes 0** of the FAILs. The repo-wide gate (`plan :158` `missing=0`) is red.
>
> ### 2. Options (approved semantics — `work-p6-c2-q1-final-note-s24.md:19-20`, fix `:18,:21,:48,:143`)
> - **Option A:** strict single-pointer/absent disposition; requires no pointer op (file absent+ignored) and **no `.gitignore` change**.
> - **Option B:** banner pointer; requires a tracked banner and **no `.gitignore` change**.
> - No user ruling exists (`decisions.md` 0 matches for GEMINI/Q1). A remains a recommendation, not a ruling.
>
> ### 3. Execution sequence (conditional)
> Phase 1: capture SHAs/byte-counts of the 91 tracked referencing paths; fresh time-bounded link baseline (JSON outside the repo); regenerate the GEMINI inventory and diff vs the fresh capture (**not** vs a historical 64-line count).
> Phase 2 (only after all three gates in §4): A → record-only; B → add banner, update refs, track banner.
> Phase 3: byte-diff snapshot/history files; re-run link check (no new FAIL/WARN in `docs/`, `plans/`); final state capture.
>
> ### 4. Conclusion (replaces "ready for deployment")
> Execution is **not** ready on a ruling alone. Required together:
> (i) explicit user ruling A-or-B recorded in `decisions.md`;
> (ii) C2 verification gate green — `scripts/check_relative_links.py` with `missing=0` (`plan :158`; today FAIL=360/exit 2);
> (iii) D-003 released (`decisions.md:26-30` currently forbids source changes and commits while E is held).
> Until then: **BLOCKED**, no execution, no commits.

## 5. Corrections owed to the two earlier documents

- `plans/phase6-c2-q1-status-s27.md` — replace its §1 "APPROVED" and §3
  "no fix document required" with this document's §1 (draft
  CHANGES_REQUESTED/BLOCKED; fix = this file).
- `plans/phase6-c2-q1-execution-plan-draft-s25.md` — superseded sections
  `:8,:9,:10,:13,:15-16,:25,:45` by §4 above (draft left on disk unmodified,
  per planning-only mode).

## 6. Live-fact appendix (all re-verified this task)

- Draft identity: sha `032f2743…`, 45 lines / 2,996 B, untracked, 0 commits.
- Audit/review pair: `work-p6-c2-q1-draft-check-b-s26.md` (defects :58-64),
  reviewed APPROVED with the ten claim verdicts re-verified
  (`review-work-p6-c2-q1-draft-check-b-s26.md:7-19`).
- Final note `work-p6-c2-q1-final-note-s24.md` 13,105 B / sha `ad36a475…`;
  its review 1,452 B, APPROVED.
- Capture artifacts (this task): `/home/node/tmp/opencode/links-q1-s27.txt`
  (+ `.json`), `/home/node/tmp/opencode/gemini-inv-s27.txt`.
