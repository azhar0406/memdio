# P6-C3 Archive Pairing Refresh — FIX2 (s25)

**Task:** revise `plans/work-p6-c3-archive-pairing-fix-s25.md` to satisfy the three
`CHANGES_REQUESTED` items in `plans/review-work-p6-c3-archive-pairing-fix-s25.md` (14:20Z):
(1) reproducible, time-bounded census with path-set identity and tracked/untracked/ignored
classification; (2) revalidated nine historical leads at one capture, including the absent
`phase6-c2-q2-execution-plan-draft-s25.md`; (3) full protected-control and execution gates.
**Mode:** READ-ONLY census and rule statement. Only this report was written. **No moves, renames,
deletions, content edits, link rewrites, git mutation, remote access, benchmark or execution.**
This file grants no execution authority and is not a move list.
**Capture:** 2026-12-17T14:24:23Z UTC · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Shared worktree; counts drift.

**Revision status:** item 1 resolved by §1–§2 (dated capture, method, path-set hashes, four-class
classification, prior snapshots labelled historical, drift stated as net drift only). Item 2
resolved by §3 (eight present / one absent, collision check at the same capture, C7 hold retained,
explicitly not an execution list). Item 3 resolved by §4 (full protected-control enumeration and
all execution gates restored). No finding in the original report was an authorized move.

---

## 1. Census method and provenance (reproducible definition)

**Scope:** immediate children of `plans/` that are **regular files** (`stat.S_ISREG`,
`follow_symlinks=False`) whose name ends in `.md` (case-sensitive). Directories/symlinks are
excluded even if their names end in `.md`. `plans/archive/` is a separate list, not part of the
pairing scope.

**Pairing rule (exact, from `work-p6-c3-prep-final-recheck-fix3-s24.md:45–58`):**
`review-<stem>.md` ↔ `work-<stem>.md`, where `<stem>` is the byte-exact, case-sensitive text
between the prefix and `.md` — no trimming, lowercasing, substring or suffix matching. A pair
requires both files in the same scope. A pair is an inventory relation only: it is **not**
archive status, not a joint move unit, and not an approved candidate.

**Classification (git, exit-checked):**
`tracked` = `git ls-files -z -- plans`; `untracked` = `git ls-files --others --exclude-standard -z
-- plans`; `ignored` = `git ls-files --others --ignored --exclude-standard -z -- plans`;
`unexplained` = in no set. A non-zero git exit aborts the census rather than yielding false classes.

**Enumeration (stdlib Python + git, read-only):** `os.scandir('plans')` → regular `.md` basenames;
sets of `review-*`/`work-*`; stems intersected; orphans = set difference. Archive:
`os.listdir('plans/archive')` (all entries). Path-set identity = SHA-256 over the sorted,
newline-joined basename list of each set.

**Path-set identity at this capture (2026-12-17T14:24:23Z, HEAD `e1b9066`):**

| Set | Count | SHA-256 of sorted newline-joined set |
|---|---:|---|
| All regular `.md` in `plans/` | 1,430 | `2d1d4d6f2cf12b82b6d512da31a6c1576e3b87c91d0a9379b4a6aa651c52e1c6` |
| `review-*.md` set | 465 | `3d991b7b105a47c6edcbc503733a6ed2eb6ca132d87460e38d7e1c13a0151cbc` |
| `work-*.md` set | 805 | `d5b179361add2f34a5cd3ea57b494fbb44574524539c6c1f653052c861c5fbf6` |
| Paired stem set | 132 | `3a9b7c071912e93ea5c1113b03665666b757ab7035e9a51466eb80392b83dc2e` |

The capture is **non-atomic**: concurrent sessions write to `plans/`, so these hashes identify the
path set only at this instant. A later run may differ, and a difference is not evidence of any
particular author or event. `plans/archive/` holds **1** entry: `CONSOLIDATION-SUMMARY.md`.

## 2. Current census (this capture) versus retained historical observations

### 2.1 Dated current counts

| Measure | Count | Classification (tracked / untracked / ignored / unexplained) |
|---|---:|---|
| Review files `review-*.md` | **465** | 354 / 111 / 0 / 0 |
| Work files `work-*.md` | **805** | 394 / 411 / 0 / 0 |
| Exact pairs (stems in both sets) | **132** | pairs are files already counted above |
| Orphan reviews (no exact `work-` partner) | **333** | — |
| Orphan works (no exact `review-` partner) | **673** | — |
| **Total orphans (reviews + works)** | **1,006** | — |
| All regular `.md` (scope) | **1,430** | 901 / 529 / 0 / 0 |

Arithmetic check: reviews + works = 465 + 805 = 1,270 = 2 × 132 + 333 + 673. The remaining 160 of
the 1,430 regular `.md` files are neither `review-*` nor `work-*` and are outside the pairing
inventory. No ignored or unexplained regular `.md` exists at this capture; ignored-count is 0, not
"untracked".

### 2.2 Prior observations — historical only, not current

| Observation | Time | Reviews | Works | Pairs | Orph. reviews | Orph. works | Total orphans |
|---|---|---:|---:|---:|---:|---:|---:|
| Original fix report (no path-set hash, no timestamp) | ~13:22Z | 407 | 546 | 132 | — | — | 689 |
| Review's independent count | 14:20:03.993150Z | 460 | 788 | 132 | 328 | 656 | 984 |
| **This capture** | **14:24:23Z** | **465** | **805** | **132** | **333** | **673** | **1,006** |

Interpretation: the pair count (132) is stable across all three observations; review and work sets
grew by 58 and 259 files respectively against the original snapshot, and by 5 and 17 against the
review's 14:20Z count. Because the original snapshot preserved **no full path set and no hash**, the
difference is **net drift only** — it does not prove which files were added or by whom. The 13:22Z
and 14:20Z figures are therefore retained as explicitly historical observations and must not be
quoted as the current census.

## 3. Nine historical leads — revalidated at this capture

Checked with `os.path.isfile` and `os.path.lexists` against `plans/` and `plans/archive/` at
2026-12-17T14:24:23Z; collision means an entry of the same basename in `plans/archive/`
(all entries, not only Markdown).

| Lead | Exists | Type / classification | Archive collision |
|---|---|---|---|
| `review-phase3-ci-matrix-analysis-20261212.md` | yes | orphan **review** (no exact `work-` partner) | none |
| `release-cut-workflow.md` | yes | historical lead; **C7 sibling input / separate C7 owner hold** | none |
| `phase6-execution-plan.md` | yes | historical lead (protected control, §4) | none |
| `phase6-c1-execution-plan-draft-s24.md` | yes | historical lead | none |
| `phase6-c2-q1-execution-plan-draft-s25.md` | yes | historical lead | none |
| `phase6-c2-q2-execution-plan-draft-s25.md` | **ABSENT** | historical lead — **not present**; nearest live files are `phase6-c2-q2-execution-plan-draft-s24.md`, `phase6-c2-q2-execution-plan-draft-fix-s24.md`, `review-phase6-c2-q2-execution-plan-draft-s24.md` | n/a (no source) |
| `phase6-c2-q5-execution-plan-draft-s25.md` | yes | historical lead | none |
| `phase6-c3-execution-plan-draft-s24.md` | yes | historical lead (protected, §4) | none |
| `phase6-c3-prep-s23.md` | yes | historical lead (protected C3 prep record, §4) | none |

Corrections to the original report: it claimed "all nine leads exist" — **false at every capture
after 13:22Z; eight exist and `phase6-c2-q2-execution-plan-draft-s25.md` is absent**. The other
eight and the zero-collision result reproduce. Only `review-phase3-ci-matrix-analysis-20261212.md`
is an orphan review; the other eight are neither orphan reviews nor works and are outside the
exact pairing inventory. The C7 owner hold on `release-cut-workflow.md` is retained and is **not**
resolved by a zero collision. Each lead remains an individual owner/reviewer disposition item;
this list is **not an execution or move list** and carries no archive presumption.

## 4. Protected-control and execution gates (restored in full)

### 4.1 Protected records (verified present, tracked, at this capture)

Four named controls:
`phase6-docs-merge-map.md` (16,853 B), `phase6-chunk-precheck.md` (8,081 B),
`phase6-user-gated-items.md` (4,446 B), `phase6-c2-rulings-brief.md` (11,316 B).

Execution / operations / dry-run / readiness records:
`phase6-execution-plan.md` (22,875 B), `phase6-ops-docs.md` (32,963 B),
`phase6-docs-consolidation-plan.md` (22,873 B), `phase6-consolidation-dryrun.md` (6,627 B),
`phase6-dryrun-path-audit.md` (10,067 B), `phase6-readiness-s23.md` (25,712 B),
`phase6-c3-execution-plan-draft-s24.md` (15,049 B), `phase6-c3-execution-checklist-s24.md` (8,573 B).

C3–C6 preparation records:
`phase6-c3-prep-s23.md` (22,601 B), `phase6-c3-prep-fix-s24.md` (47,226 B),
`phase6-c4-prep-s23.md` (28,881 B), `phase6-c5-prep-s23.md` (76,002 B),
`phase6-c6-checker-fix-prep-s23.md` (11,553 B).

All 17 are regular files, tracked, and the enumeration did not change them. Other plan/index/
decision/README files remain protected unless their owner and governing review explicitly classify
them otherwise (`phase6-c3-execution-plan-draft-s24.md:§4`).

### 4.2 Gates that must all hold before any control is reclassified

1. **Reviewed replacement authored** — each protected record keeps its present path until a
   replacement has been authored and reviewed; approval of a plan alone is insufficient.
2. **Reference-update plan approved AND executed before reclassification** — a formal
   reference-update plan must be approved and **executed first** (per
   `phase6-c3-execution-plan-draft-s24.md:122–135`; `work-p6-c3-prep-final-recheck-fix3-s24.md:
   329–340`). Reclassification before execution is prohibited.
3. **Individual disposition per file, never automatic joint movement** — each pair member and each
   lead gets its own reviewer classification and sign-off; moving one member requires explicit
   reference handling for its partner and for every inbound/outbound reference. Surviving live
   references are re-checked by the reviewer when dispositions differ.
4. **Signed per-file dispositions** — a separately reviewed/signed, immutable artifact with one
   explicit mapping per path (`plans/<name>` → `plans/archive/<name>`); no globs, no inferred
   partners, no old-filter output.
5. **Formal execution authorization** — an explicit owner/reviewer authorization for the exact
   signed list; this read-only report and its predecessors are not that authorization.
6. **Collision stop** — immediately before execution, verify each source exists as the expected
   regular file with the approved hash and each destination is unoccupied. Any collision, missing
   source, hash/type change or additional candidate means **STOP**; no renaming, no partial
   execution, no improvised rollback.
7. **Strict before/after link gate** — capture a fresh strict checker run and occurrence-aware
   full per-link inventory before the first move and repeat them after (`python3
   scripts/check_relative_links.py --root . --strict --json <unique-run>/before.json`); require
   **zero newly introduced failures** and no unexplained changed resolutions; keep the absolute
   strict gate blocked until `FAIL=0` and `WARN=0` or the governing acceptance criteria explicitly
   authorize otherwise. "Not executed" is not "passed".
8. **D-003 hold** — no source-code change, remote access, benchmark, commit or execution action is
   authorized here.

No pick-up of the original's "protected from modification" shorthand is intended: the full rules
above (reviewed replacement, executed reference plan, per-file dispositions, signed artifact,
authorization, collision stop, strict link gates) are the operative constraints.

## 5. Scope boundary and verdict

This is a read-only census and rule statement. It does not move, rename, delete or edit anything; it
does not authorize execution; it does not adjudicate ownership of the nine leads or the protected
records; and it does not claim the shared worktree is stable. The census is dated and hashed so a
later run can be compared as a set difference rather than as an unexplained count delta.

**Verdict:** the exact pairing census is recorded at 2026-12-17T14:24:23Z, HEAD `e1b9066`:
**465 reviews / 805 works / 132 pairs / 333 orphan reviews / 673 orphan works (1,006 orphans)**;
eight of the nine historical leads exist and `phase6-c2-q2-execution-plan-draft-s25.md` is absent;
all protected-control and execution gates are restored. No mutation of the project tree occurred.