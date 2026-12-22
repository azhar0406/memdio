# Review — Phase 6 C3 classifier rules audit + 50-file sample (stage 1, s34)

**Mode:** read-only independent review. Sole write: this file (+ `plans/review-p6-c3-sample-50-s34.txt`).
**Capture:** root `/home/node/work/memdio`, branch `phase5-parity`, HEAD `ef144c1a474c4feeef9eb176a3a04ad9555e45e9`.
Selection was made from the live census only; the developer's manifest/script were not read.

## 1. Acceptance checklist (classifier + manifest) derived from the ruling + prep

**Census block (same-timestamp capture):** root, branch, HEAD, `git status --porcelain -- plans` count,
sorted path-set SHA-256 of the classified scope, timestamp, and the explicit **scope predicate**
(immediate children of `plans/`; Git membership is recursive). Current capture: 5,999 file entries
(5,984 `.md` + 15 non-`.md`) + `archive/` dir; 16 untracked; status count = 16.

**Per-file row fields:** path · tracked/untracked · exactly one of `KEEP LIVE` / `ARCHIVE CANDIDATE` /
`DEFER-USER-GATED` · flat destination `plans/archive/<name>` (filename preserved) + collision check ·
scope tag · rationale · owner · reference impact (in/out) · **approval status `HOLD-PENDING-USER-SIGN-OFF`**.

**Rule-prompts:**
- Cited-evidence predicate deterministic and defined over an **explicit live-doc set**. Live controls to
  keep in place (prep §1): `phase6-docs-merge-map.md`, `phase6-chunk-precheck.md`,
  `phase6-user-gated-items.md`, `phase6-c2-rulings-brief.md`, the Phase 6 execution/ops/dry-run/readiness,
  C3 inventory/prep, and C4/C5/C6 preparation records; unresolved Q2/Q5 user-gate evidence + live rulings
  stay discoverable; cited evidence stays in place.
- Rest archived with `git mv` into flat `plans/archive/` (name preserved); untracked rows flagged for
  pre-move handling (backup first; `.txt`/`.py`/odd-name `work-p5-c6-exit-claims-s26.md`,content:`) and
  included in census.
- Acceptance: `FAIL=0` on live docs, `WARN` allowed into archive; pre-move baseline capture + post-move
  reconciliation (introduced/repaired/unchanged/changed, not just a green run).
- Planned `plans/README.md` creation (lean index, Q6=A) recorded as a planned action; absent now.
- Signature pending; **no move before user signs**; `plans/` backup incl. untracked verified first.
- Script deterministic, read-only, root-parameterized; manifest self-consistency + census-drift rule
  (new/changed file voids approval).

## 2. Independent 50-file stratified sample

Full list: **`plans/review-p6-c3-sample-50-s34.txt`** (idx, stratum, path). Deterministic method:
build the sorted census; per stratum take items in sorted order (controls: fixed §1/doc status list;
untracked: `git status` order; nested: archive summary first; archive candidates: every k=331st of the
remaining sorted `.md` pool of 5,965), no re-selection, no developer input. Strata counts (sum 50):
`a-cited-live`=12 · `b-archive-candidate`=18 · `c-untracked`=12 · `d-user-gated-control`=5 ·
`e-nested-nonmd`=3. Covers (a) cited evidence kept live, (b) archive candidates incl. historical
phase docs, (c) untracked, (d) user-gated/DEFER controls (C7/release, e6, active phase-6), (e) nested/non-md.

## 3. Current no-move check (baseline for stage 2)

`git status --porcelain -- plans` = **16 lines, all `??` untracked; 0 renames, 0 deletions**.
`plans/README.md` = **absent**. `plans/archive/` holds only `CONSOLIDATION-SUMMARY.md`.

## 4. Open questions / risks

- Cited-evidence predicate is underspecified: which exact docs count as "live" for citation extraction is not enumerated; needs a signed live-doc set or the sample is not reproducible.
- Census scope: 5,999 entries vs `git ls-files` recursion and the `plans/archive/` subdir; the scope predicate must be pinned so drift is measurable.
- Untracked handling: 16 untracked files (incl. `.py`, `.txt`, and a filename with a backtick/comma) have no git history; `git mv` semantics and backup must be defined before any move.
- Drift: this review + sample file + the developer's files were themselves just added to `plans/`, so the census moves while we work; approval must bind to an exact path-set hash.
- Sample uses sorted-file-category strata, not content-classified strata (content classification is the developer's output), so coverage of the cited/archived split is provisional until stage 2.
