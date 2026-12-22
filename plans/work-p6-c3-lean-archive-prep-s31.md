# Work — Phase 6 C3 lean-index archive prep (s31)

**Mode:** planning only. Under **ruling Q6-A** (lean index README + leaf-move archive preserving filenames). Read-only verification; **no file moved, renamed, deleted or edited; no `git mv`, stage, commit or other Git mutation**; no build/test/benchmark. C3 is **not executed** and remains **BLOCKED**; this file is the only write. **Capture:** 2026-12-18T17:46:23Z · root `/home/node/work/memdio` · branch `phase5-parity` · HEAD `fa1316ef4412` (grew since s27's `e1b9066…`; tree is actively written).

## 0. Live census (this capture; not authoritative)
`find plans -maxdepth 1 -type f -name '*.md'` → **5,948**; `git ls-files -- plans` top-level `*.md` → **5,944 tracked**; `plans/archive/` → only `CONSOLIDATION-SUMMARY.md`; `plans/README.md` → **absent**. All nine §2 leads **exist and are tracked**; none collides with the archive. Count grew from the s27 capture (5,771) and the prep's 2026-12-16 snapshot (344) — re-run from the signed artifact's own timestamp before any move (prep 2.5).

## 1. Blocking conditions — why no move is authorized (a)
Per `prep-fix-s24.md` + its APPROVED review and the s27 fix's RC1–RC4:
1. **No signed artifact.** No checked-in, versioned, hash/revision-signed candidate artifact exists (prep 2.5: full current inventory + per-file classification of every row, incl. the 203 historical rows + §2.4 additions; exact-revision approval with hash, census timestamp, reviewer, date).
2. **Scale drift.** "Full inventory + per-file classification" is now ~5.9k rows, not the ~750/203-row one in the prep; the artifact must state how inventory is generated/reviewed at that scale or the gate is not executable.
3. **Strict/non-strict conflict.** Approved prep keeps absolute strict `FAIL=0/WARN=0` acceptance **blocked** until every failure is classified and the Phase 6 acceptance criterion is settled (prep 500–504). Non-strict `missing=0` (Phase-6 exec plan :136) vs strict fix3 wording disagree; a recorded authorized resolution is required before C5.
4. **No authorization.** No candidate approved, no manifest revision signed, no `git mv`/Git mutation authorized. Generated/historical lists are *not* authoritative (prep 2.5); `decisions.md` holds no C3 authority decision.
5. **Pre-conditions unmet.** `plans/README.md` (C1/C3 ownership reconciliation) is absent; the C7 dependency on `release-cut-workflow.md` is open — both must be resolved before reclassification (prep 2.2, §5).

## 2. Bounded candidate batch — the 9 historical link-audit leads (§2.2), each dispositioned (b)
Leads-only (fix §5, draft §2.2); no item approved by this work. Destination is a **flat** `plans/archive/<name>` with filename preserved; inbound refs must be rewritten per the signed artifact (prep 2.1, fix RC2). Live controls/HOLDs (e.g. `phase6-c2-rulings-brief.md`) are **out of scope**.

| # | Source | Dest (flat, name preserved) | Collision | Refs | Disposition |
|---|---|---|---:|---|---|
| 1 | `plans/phase3-abi3-decision.md` | `plans/archive/` | none | outbound, phase-3 complete | **ARCHIVE CANDIDATE** |
| 2 | `plans/phase3-linux-targets.md` | `plans/archive/` | none | inbound phase-3 docs | **ARCHIVE CANDIDATE** |
| 3 | `plans/phase3-wheel-matrix.md` | `plans/archive/` | none | inbound phase-3 docs | **ARCHIVE CANDIDATE** |
| 4 | `plans/phase4-orchestration-spec.md` | `plans/archive/` | none | outbound phase-4 spec | **ARCHIVE CANDIDATE** |
| 5 | `plans/phase4-runbook-mac.md` | `plans/archive/` | none | inbound phase-4 runbook | **ARCHIVE CANDIDATE** |
| 6 | `plans/review-phase3-ci-matrix-analysis-20261212.md` | `plans/archive/` | none | inbound review/work pair | **ARCHIVE CANDIDATE** |
| 7 | `plans/e6-acceptance-checklist.md` | — | none | active phase-6 tracking; owner? | **DEFER** (phase-6/C7 owner) |
| 8 | `plans/e6-verify-completion.md` | — | none | active phase-6 verification | **DEFER** (phase-6/C7 owner) |
| 9 | `plans/release-cut-workflow.md` | — | none | **C7 release-gating sibling** | **DEFER** (C7 hold) |

6 ARCHIVE CANDIDATE (phase-complete historical artifacts), 3 DEFER (active-phase or C7-gated). KEEP LIVE reserved for live controls; none of the nine qualifies.

## 3. Fresh census + signed candidate artifact format needed before any `git mv` (c)
One checked-in document, versioned under Git, at an approved path, containing: (1) **Census block (same-timestamp capture):** root, branch, HEAD, `git status --porcelain` count, and sorted path-set SHA-256 of the classified scope (immediate children of `plans/`; Git membership is recursive but the scope predicate must be recorded) — reproduce both properties (fix RC4). (2) **Full inventory + per-file classification** of every row — the 203 historical rows (prep §2.3, *not authoritative*, refresh) **plus** every §2.4 addition and later one — each exactly one of `KEEP LIVE` / `ARCHIVE CANDIDATE` / `DEFER/USER-GATED`, with owner, rationale, source/destination, paired artifact, inbound/outbound refs, C7/other holds, and content hash. (3) **Exact-revision approval:** reviewer name(s), approval date, artifact content hash, and the Git commit checking it in. A candidate-only subset, uncommitted copy, or hash outside the repo does not satisfy this (fix RC1); the check-in commit is a **separate** D-003-authorized mutation, and approving content does **not** authorize the commit or any move. Any change to artifact bytes, census path set, or any row's classification voids approval (fix RC1).

## 4. Verification plan (d)
- **Pre-move (before signing):** re-run census at the artifact's timestamp; confirm all nine still exist + tracked + no basename collision; record raw link text (raw spelling is not recoverable from `Finding`; fix RC2).
- **Baseline (prep 3.1):** `python3 scripts/check_relative_links.py --root .` from the **verified** root (`git rev-parse --show-toplevel` == expected; correct HEAD/branch/worktree); capture counts, not just exit. Anchor-only breakage is invisible (`normalize` strips `#fragment`; fix RC2).
- **Scoped inbound grep (prep 3.3/fix RC2):** for each ARCHIVE CANDIDATE, grep the corpus for its relative path forms; list referencing files + lines. Cross-check, not a complete audit.
- **Execute only post-signing, per signed rows:** `git mv` one leaf at a time into flat `plans/archive/` (filename preserved); rewrite **only** approved paths (`plans/<n>` → `plans/archive/<n>`; fix RC2 identity keyed by `(source, occurrence, kind, target)`).
- **Post-move gate (prep 3.4):** re-run the checker; require **zero newly introduced failures and no unexplained changed resolutions** vs baseline (per-record introduced/repaired/unchanged/changed), not merely a fresh green run. C5 emits `plans/reference-manifest.txt` and appends `plans/archive/CONSOLIDATION-SUMMARY.md` **only from the executed move log** (prep 2.5).

## 5. Disposition
C3 remains **NOT READY / BLOCKED**. This work proposes only a bounded candidate batch and the prerequisite artifact format; it executes nothing. Dispositions above are provisional pending the signed artifact and its exact-revision approval. *Read-only verification; the only write is this file.*
