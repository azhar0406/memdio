# Work — Phase 6 link-baseline review fix (session 23)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b` · **Mode:** READ-ONLY verification + one owned doc edit.
**Task:** PHASE6-LINK-BASELINE-FIX — address **both** required changes in
`plans/review-phase6-link-baseline-s23.md` by editing `plans/phase6-link-baseline-s23.md` **only**;
write this work file. No source doc other than the baseline was edited; no file was moved or deleted;
no git mutating command was run.

---

## 1. Verification re-run (strict checker)

```
$ python3 scripts/check_relative_links.py --root . --strict
Scanned 392 Markdown files, 218 relative link(s).
OK=132  WARN=0  FAIL=86
exit 2
```

- The scanned-file count has drifted upward as peers add `*.md` files:
  `306 → 317 → 319 → 322 → 336 (review run) → 392 (this fix)`. `218` links, `OK=132`, `WARN=0` and
  `FAIL=86` are unchanged throughout. The baseline header now records the full sequence and both
  independent runs.
- Re-parsed all 86 `path:line kind target -> resolved` findings and compared them against the §2–§4
  tables **row for row** (source path, line, target, category): `doc rows = live rows = 86`,
  zero missing and zero extra rows, exact multiset equality.
- Classification confirmed: **A=64, B=21, C=1**. Per-file rollup confirmed:
  `e6-verify-completion 29`, `release-cut-workflow 25`, `phase3-wheel-matrix 14`,
  `e6-acceptance-checklist 9`, `phase3-linux-targets 4`, `phase3-abi3-decision 3`,
  `phase3-remote-runbook-mac 2`. No other file contributes a FAIL.
- Frozen repoint target `docs/releases/phase0/postfix-gate-a37-short.json` exists; the C typo's
  real target `plans/phase3-wheel-matrix.md` exists; the typo source line remains verbatim at
  `plans/phase3-linux-targets.md:320`.

**No recount or reclassification was needed** — the review's assessment is confirmed.

---

## 2. Required change 1 — narrow checker exclusion, unambiguous strict gate

**Problem addressed:** §1 row A and §7's C6 row proposed excluding (or WARN-downgrading) **every**
resolved missing target under `.cao-tasks/`. That is broader than the 85 classified links: it would
also hide breakage into surviving `.cao-tasks/verification/` records and future task artifacts, and
a WARN downgrade cannot yield exit 0 because `--strict` returns 2 on any warning.

**Edits made to `plans/phase6-link-baseline-s23.md`:**

1. §1 row A disposition → "apply the **narrow** C6 exclusion to the vanished
   `.cao-tasks/20261205-phase0-resume/` tree only — never to `.cao-tasks/` as a whole".
2. New **Narrow-exclusion semantics** paragraph in §1:
   - all 85 A/B findings were verified to resolve to paths containing the adjacent segments
     `.cao-tasks` / `20261205-phase0-resume`;
   - required match is the **segment sequence** on the resolved path, e.g.
     `any(parts[i:i+2] == ('.cao-tasks', '20261205-phase0-resume') for i in range(len(parts)-1))`
     — move-safe (works before and after C3's `../` → `../../` leaf-move) and not a blanket prefix;
   - strict disposition: **exclusion only, no WARN downgrade**; `--strict` and `FAIL=0 WARN=0`
     exit-0 gate stay unchanged; other `.cao-tasks/` links remain visible.
3. §7 C6 row rewritten accordingly, including a negative-control verification gate.
4. §7 sequencing note qualified: the narrow exclusion must never mask `.cao-tasks/verification/`
   or future artifacts.
5. §8 verification commands: check for `20261205-phase0-resume` in the checker, assert no
   `SKIP_TARGET_DIRS` blanket constant, and run a scratch-dir negative control.
6. §10 records the before/after and flags that the C6 prep doc's drafted broad constant needs
   revision by its owner (not edited here).

**Read-only simulation of the narrow policy (no checker edit):**

```
NARROW simulation: total=133 OK=132 WARN=0 FAIL=1 SKIPPED=85
remaining: [('phase3-linux-targets.md', 320, 'phase3-wheel极matrix.md')]
scratch v.md  .cao-tasks/verification/missing.md            skipped=False exists=False
scratch s.md  .cao-tasks/20261205-phase0-resume/gone.md     skipped=True  exists=False
```

Interpretation: exactly 85 findings are excluded; the only remaining FAIL is the genuine typo;
with C3's one-line fix, `OK=133 WARN=0 FAIL=0`, exit 0 — the existing strict gate is met **without**
any gate change. A broken link into `verification/` still FAILs, so the skip is demonstrably narrow.

---

## 3. Required change 2 — preserve the C5 move-manifest schema

**Problem addressed:** §7's C5 row required `plans/reference-manifest.txt` to carry 86 link rows
with category + owner, conflicting with `plans/phase6-c3-prep-s23.md` §4, which defines that file as
one line per C3 move in a fixed format, and with the consolidation summary's requirement to carry
the same move rows.

**Edits made:**

- §7 C5 row rewritten: `plans/reference-manifest.txt` stays **move-only**, one line per move:
  ```
  plans/<file> -> plans/archive/<file>  chunk=C3  scope=<scope>  date=2026-12-16
  ```
- The **86-row link audit** (category + owner per row, with `file:line/target`) moves to
  `plans/archive/CONSOLIDATION-SUMMARY.md` — appended to the existing stub, which already lists the
  original migration rows; do not overwrite it.
- C5 verification gate updated: manifest contains **only** move rows (no link-audit rows, no
  category/owner columns); summary contains the 86-row link-baseline section alongside the move rows.
- §10 records the before/after explicitly.

No manifest or summary file was created or edited by this fix — ownership stays with C5.

---

## 4. Disjoint owner split (preserved, verified)

| owner | disjoint file set | scope |
|---|---|---|
| C3 | the 7 `plans/*.md` files from §5 | 1 typo (`phase3-linux-targets.md:320`), 2 optional repoints (`e6-verify-completion.md:43,52`), optional banner/retire of 83 links in the same leaf-move pass |
| C6 | `scripts/check_relative_links.py` only | **narrow** segment-sequence exclusion; no WARN downgrade; strict gate unchanged |
| C5 | `plans/reference-manifest.txt` + `plans/archive/CONSOLIDATION-SUMMARY.md` only | move manifest + 86-row link audit in summary |
| C1/C2/C4/C7 | none | deliberately excluded |

The three sets share no path. `plans/phase6-c6-checker-fix-prep-s23.md` proposes the checker change;
this fix narrows that proposal's policy in the baseline. C3/C6 remain parallel; C5 records afterwards.

---

## 5. Files and git state

- **Edited (owned):** `plans/phase6-link-baseline-s23.md` only — §1 header/count note, §1 row A +
  narrow-semantics paragraph, §7 C6 and C5 rows + sequencing, §8 commands, §9 grounding, new §10.
- **Created (owned):** this work file.
- **Not touched:** `scripts/check_relative_links.py`, any `plans/*.md` source, `README.md`,
  `.gitignore`, any manifest/summary, `docs/releases/phase0/` (frozen).
- **Git commands used:** only read-only `git status --short` / `git grep` in earlier phases; none in
  this fix. No `mv`, `add`, `commit`, `checkout`, `restore`, `push` or similar.
- The pre-existing uncommitted/modified state of other files (e.g. `plans/phase6-execution-plan.md`)
  belongs to other agents and was not touched.

---

## 6. Outcome

Both review required changes are resolved in the baseline document. Counts and classifications are
re-verified against a fresh strict run, exact `file:line/target` tables remain intact, and the owner
split remains disjoint. The document now specifies a narrow, move-safe exclusion consistent with
`FAIL=0 WARN=0` exit 0 and restores the move-only C5 manifest contract.
