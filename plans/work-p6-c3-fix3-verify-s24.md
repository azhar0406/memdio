# P6 C3 fix3 — independent verification (s24)

**Task:** read `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` and
`plans/review-p6-c3-prep-final-recheck-fix2-s24.md`, then verify read-only: the self-contained
census script, the regular-file/directory definitions, and the protections / no-move claims;
list drift.
**Mode:** READ-ONLY. This file is the only write. No move, `git mv`, deletion, rename, source,
evidence, plan or config edit; no Git mutation; no benchmark. The script was extracted to
`/tmp/opencode/c3_fix3_census.py` (outside the repo) and executed; it writes nothing.
**Capture:** 2026-12-17T10:07–10:14Z, branch `phase5-parity`, HEAD `e2e7ea6` → `fe6fb6f` →
`46c4375` (shared worktree, drifting). All times UTC.

**Inputs**
- fix3: 425 lines, 27,550 B, sha256 `354f786d…0dedf36`
- review (fix2): 11 lines, 2,240 B, sha256 `25bf056c…e79a912`
- baseline census: sha256 `0654a407…17baf`

**Verdict:** the three RCs are **met**, with one disclosed deviation (RC1's "reclassify the
current per-file inventory" is not performed — fix3 states reclassification has not happened and
0 candidates are approved), and with four residual issues (§6): the script hardcodes the live
repo path, the baseline's "approved" provenance is overstated by one sentence, the census scope
contains protected controls without saying so, and every absolute count has drifted since
capture.

---

## 1. Self-contained read-only script — verified

### 1.1 Extraction and run

The §3 fenced block (doc L174–319) extracts to **144 lines** with **no placeholder or ellipsis**
(searched for `...`, `TODO`, `placeholder`, `Script logic` — none in the code). The doc's
"no placeholder or ellipsis" claim is true.

```bash
cd /home/node/work/memdio
python3 - <<'PY'
lines=open('plans/work-p6-c3-prep-final-recheck-fix3-s24.md').read().splitlines()
s=lines.index('```python')+1; e=lines.index('```', s)
open('/tmp/opencode/c3_fix3_census.py','w').write('\n'.join(lines[s:e])+'\n')
PY
python3 /tmp/opencode/c3_fix3_census.py; echo "rc=$?"     # rc=0
```

Run 1 (10:11:23Z): `rc=0`, head `fe6fb6f…`, 812 entries / 811 regular files / 810 md, both
scopes and the baseline block printed, no traceback. The extracted copy's sha256 is
`7117a75a…d2280`; fix3 does not claim a script hash, and the doc never claims byte-identical
republication, so no identity conflict exists.

### 1.2 Read-only evidence

- The extracted script contains **no write-capable call**: the only match for
  `open(|write|remove|unlink|rename|mkdir|rmtree|chmod|shutil|Popen|run(` is the comment
  `# Writes nothing; prints one point-in-time snapshot.`
- All subprocess use is one helper: `subprocess.check_output(['git','-C',root,*args])`, called
  with `rev-parse HEAD`, `branch --show-current`, `ls-files -z -- plans`,
  `ls-files --others --exclude-standard -z -- plans`, `ls-files --others --ignored
  --exclude-standard -z -- plans`. All are read-only Git queries.
- Imports are stdlib only: `datetime, fnmatch, hashlib, os, subprocess, pathlib`.
- Failure is **fail-closed**: `check_output` raises on a nonzero git exit (unlike the earlier
  census extract's `subprocess.run` without `check`, which the 10:00 review flagged), and a
  missing `plans/` or `plans/archive/` raises `FileNotFoundError` rather than reporting zero.
- No repo file was created or modified by the extraction or the runs. The only write was
  `/tmp/opencode/c3_fix3_census.py`.

### 1.3 Correctness of the census logic (code inspection + live run)

| Check | Code | Result |
|---|---|---|
| Top-level only, not recursive | `git_top()` keeps `plans/<rest>` only when `'/' not in rest` | fixes the recursive `git ls-files plans/` defect flagged in the earlier census extract review |
| No shell globs | `md` is derived from `regfiles`, not `plans/*.md` | a `*.md` directory cannot enter any Markdown scope |
| lstat predicates | `is_file(follow_symlinks=False)`, `is_dir(follow_symlinks=False)`, `is_symlink()` | symlinks are counted, never followed |
| Exact pairing | `'work-' + f[len('review-'):] in s` (and inverse) | reproduces 132 pairs, not the substring heuristic's 148 |
| Tracked / untracked / ignored | three `git ls-files` sets, `-z`-safe | matches fix3's definitions |
| Deterministic path-set hash | `sha256('\n'.join(sorted_list) + '\n')` | deterministic for the same set |
| Both scopes + baseline | `scope_stats` on `md`, `live_scope`, `old_scope`; `BASELINE` net-drift print | present |

Internal reconciliation at the 10:11:23Z run (same identities fix3 reports):
`805 tracked + 6 untracked + 0 ignored = 811` regular files; `804 + 6 = 810` md;
`792 + 6 = 798` live scope; `796 + 6 = 802` old scope; `327 + 1 = 328` reviews;
`329 + 5 = 334` works; `132 + 196 = 328` reviews; `132 + 202 = 334` works. All hold.

### 1.4 Script defect found

**R1 — hard-coded absolute root.** `root = Path('/home/node/work/memdio')` (doc L181) means the
script ignores the caller's working directory. Demonstrated: run from `cd /tmp` it still printed
`head 46c4375…` and censused the live repo (821 entries at 10:13:26Z), not the caller's tree.
The doc's instruction "run from `/home/node/work/memdio`" is therefore unnecessary but also
misleading: a reviewer who copies the repo (or a snapshot) elsewhere cannot census that copy, and
silently reads the live tree instead. Fix: `root = Path(os.environ.get('MEMDIO_ROOT',
Path.cwd())).resolve()` plus an assertion that `root/'plans'` exists, or state the absolute-path
dependency explicitly as a limitation. This does not invalidate the reported numbers — it limits
reuse.

---

## 2. Regular-file / directory definitions — verified

§1's predicate table (doc L42–58) matches the code one-for-one:

| Term | Doc | Code |
|---|---|---|
| Regular file | `is_file(follow_symlinks=False)` / `S_ISREG` | L197 `e.is_file(follow_symlinks=False)` |
| Directory | `is_dir(follow_symlinks=False)` | L196 |
| Symlink / other | `is_symlink()` or neither | L198–200 |
| Markdown regular file | regular file ending `.md` | L203 `[n for n in regfiles if n.endswith('.md')]` |
| Markdown directory | directory ending `.md`, excluded from every scope | L204 lists them; `md` never includes them |
| Tracked / untracked / ignored | three `git ls-files` sets, top-level only | L220–222 with `git_top` |
| Unexplained | in none of the three sets | L227–228 |
| Pairing core | byte-exact, case-sensitive, same scope | L261–266 |

Capture arithmetic in §1.1 is internally consistent: `758 = 757 files + 1 dir + 0 symlinks +
0 other`; `757 = 756 md + 1 non-md` (`.tmp-d10-plans-state.json`); `742 + 15 + 0 = 757`;
`741 + 15 = 756`; `729 + 15 = 744`; `733 + 15 = 748`.

**Independently checked invariant facts (still true at 10:12–10:13Z):** exactly one hidden entry
(`.tmp-d10-plans-state.json`), one directory (`archive`), zero symlinks, zero `.md`
directories, one archive entry (`CONSOLIDATION-SUMMARY.md`, tracked), zero collisions.

---

## 3. Baseline and scope arithmetic — verified, with one provenance overstatement

The baseline (`work-p6-c3-live-inventory-final-fix-s24.md`, 08:17:40Z, HEAD `64fae9b`) records
`521 = 520 files + 1 dir`, `520 = 519 md + 1 non-md`, `519 = 189/330`, live 507 = 181/326,
reviews 224 = 99/125, works 156 = 0/156, pairs 69, orphans 155/87, archive 1, collisions 0
(baseline §1). All quoted constants in fix3 §2.2 match those lines.

Fix3's baseline derivations check out:
- 507 is the baseline script's `is_candidate` complement: its `live_exclusions` set (9 names) plus
  the two case-sensitive patterns (`stale-claims-*.md`, `readme-link-check-*.md`) exclude exactly
  the same 12 `LIVE_SET` names fix3 lists (verified against baseline §4 L120–135).
- 511 = 519 − 8 is coherent only if all 8 old-filter files are tracked, and the recorded split
  supports that: live 181 = 189 − 8, live untracked 326 = 330 − 4 (the four live-set-only files
  untracked), old 181/330 = 511. Fix3 discloses that 511 is derived, not observed.
- Net-drift deltas all recompute: +237 entries/md/live; tracked +552; untracked −315;
  reviews +94; works +134; pairs +63; orphans +31/+71.

**R2 — "the census the review of that file verified" is imprecise.** The CHANGES_REQUESTED
review (`review-p6-c3-live-inventory-final-s24.md`) examined the **pre-fix** file, found the census
accurate ("the script runs clean…", "All §1 arithmetic checks out", "everything else verifies")
and required one fix: three `§6` → `§4` references. The `-fix` file differs from that file in **only
those three lines** (verified with `diff`; sha256 `1845c3f2…` → `0654a407…`), and **no review of
the `-fix` file exists on disk**. So "the approved baseline" is defensible in substance
(the review verified the content and the fix is exactly the requested one-liner), but the approval
is inferred, not recorded. Fix3 should say "the census whose content the 08:52 review verified,
plus the three-line §6→§4 correction" rather than attributing the review to the fix file.

---

## 4. Protections and no-move claims — verified

### 4.1 RC3 mapping

| RC3 requirement | Where | Status |
|---|---|---|
| Remove "safe-move candidates" / "approved move sequence" | §5.1 L355–356 explicitly withdraws both as erroneous | **met** (only quotations remain) |
| State this task performed no C3 operation | §5.1 L357–358: "no `git mv`, no move, no deletion, no rename, no edit to any checked document" | **met** (attested; see 4.2) |
| All unsafe original recommendations remain superseded | §5.1 L359–361 | **met** |
| D-003 and content-edit holds still apply | §5.2 L363–380 | **met** (`decisions.md:26` D-003 exists) |
| Per-file disposition, 0 approved candidates | §2.1 L102–104, §2.3, §5.2 | **met** |
| Two control-file prerequisites | §4 L335–339 (reviewed replacement + approved reference-update plan) | **met** |
| Strict zero-FAIL/WARN post-move gate | §5.3 third bullet | **met** |
| Independent occurrence-aware baseline/diff | §5.3 second bullet (`check_root`/`Finding`, identity = post-mapping path + occurrence/kind + target) | **met** |
| "Not executed" ≠ "passed" | §5.3 closing sentence | **met** |

Residual wording: the script comment `# Literal 12-file LIVE_SET (candidate exclusions)` (doc
L230) still uses "candidate", the word the review required removed from the move sense. It is
labelled "exclusions", and §2.1 says the sets are "scope" not "candidates", so the risk is low —
but renaming it to "live-set exclusions" would remove the last ambiguity (**R4**, cosmetic).

### 4.2 Observable tree

- `git log --diff-filter=RD --name-status 6a8e587..HEAD -- plans` → **no renames, no deletions**
  (8 commits since capture).
- `git status --porcelain -- plans` filtered for `R`/`D`/` -> ` → **0** (2 unrelated ` M` files
  and 5 `??` new plans exist, none a deletion/move; fix3 itself is tracked, committed at
  `868db9a`).
- This is consistent with "no C3 operation" but cannot attribute actions to this task; the claim
  remains an author attestation backed by the absence of observable moves.

### 4.3 Cited facts re-checked (no drift)

- `plans/README.md` absent; `plans/memdio-issues.md` absent while root `memdio-issues.md` exists
  (376 B).
- `plans/phase6-docs-consolidation-plan.md:300` `[phase-plan-r4.md](./phase-plan-r4.md)` and the
  target exist → must not be labelled broken.
- `plans/archive/CONSOLIDATION-SUMMARY.md` tracked.
- `plans/phase-plan.md` C4-owned (`phase6-execution-plan.md:88` ownership row, `:169` edit set).
- `release-cut-workflow.md` as a C7 sibling is consistent with C7 = ops-docs owner
  (`phase6-execution-plan.md:185,191`).
- **57 resolving `../` links across 9 files** — recomputed with the repo checker's own
  `scan_file`/`resolve` at 10:12Z: **57 resolving** out of 157 `..` targets, across exactly the
  nine files fix3 names (17/14/14/5/3/1/1/1/1). The historical figure still holds.

---

## 5. Drift (capture 09:55:21Z / `6a8e587` vs verification)

| Measure | fix3 capture | Verify run 1 (10:11:23Z, `fe6fb6f`) | Δ |
|---|---:|---:|---:|
| Top-level entries | 758 | **812** | +54 |
| Regular files / dirs / symlinks | 757 / 1 / 0 | **811 / 1 / 0** | +54 |
| Markdown regular files | 756 | **810** | +54 |
| Hidden entries | 1 | **1** | 0 |
| Markdown directories | 0 | **0** | 0 |
| Tracked / untracked / ignored (top-level) | 742 / 15 / 0 | **805 / 6 / 0** | +63 / −9 |
| … among Markdown files | 741 / 15 | **804 / 6** | +63 / −9 |
| Live-exclusion scope | 744 (729/15) | **798 (792/6)** | +54 |
| Old-filter scope | 748 (733/15) | **802 (796/6)** | +54 |
| `review-*` | 318 (315/3) | **328 (327/1)** | +10 |
| `work-*` | 290 (278/12) | **334 (329/5)** | +44 |
| Exact pairs / orphan reviews / orphan works | 132 / 186 / 158 | **132 / 196 / 202** | 0 / +10 / +44 |
| Archive entries / collisions | 1 / 0 | **1 / 0** | 0 |
| Path-set sha256 (all / live / old) | `99a8f937…` / `e514d6e1…` / `380fe89d…` | `a84ce3ea…` / `6cba6ebd…` / `833bc549…` | changed |

- **Growth rate:** 812 entries at 10:11:23Z → **821** at 10:13:26Z (the `cd /tmp` run): +9 in
  123 s, ~4 files/minute. Every absolute number in fix3 is therefore already historical.
- **Concurrent artifact:** the parallel `plans/work-p6-c3-prep-claims-check-s24.md` (10:10:46Z)
  measured 808 entries / 806 md / 805–2 tracked–untracked / 794 / 798 / works 330 — consistent
  with the ordering 808 → 812 → 821, not a conflict.
- **Invariants stable:** 1 hidden, 1 dir, 0 symlinks, 0 `.md` dirs, 0 ignored, 0 unexplained,
  1 archive entry, 0 collisions, all 12 `LIVE_SET` files present.
- **Drift vs the 08:17:40Z baseline:** Markdown +291 now, versus the +237 fix3 reports for its
  own capture.
- **Net drift is ordering, not per-file:** fix3's net-drift-only label is correct; no baseline
  path set exists (baseline has no sha256/path-set line — verified), so exact before/after
  comparison is impossible.

---

## 6. Residual issues

| # | Issue | Severity | Recommendation |
|---|---|---|---|
| **R1** | Script hardcodes `/home/node/work/memdio`; ignores caller cwd, so a copy/snapshot cannot be censused (demonstrated). | Medium (reuse) | Parameterize root or declare the absolute-path limitation. |
| **R2** | §2.2 calls the fix file "the census the review of that file verified"; the review reviewed the predecessor and issued CHANGES; the fix is the un-reviewed three-line §6→§4 correction. | Low (provenance) | Reword as in §3. |
| **R3** | RC1's clause "the current per-file inventory still needs reclassification" is **not** fulfilled: fix3 states reclassification was not performed and 0 candidates are approved. | Medium (compliance call) | Fix3's stance is consistent with D-003 and the no-approval rule, but the reviewer must rule whether disclosure satisfies the RC or a per-file dispositioned list is required now. |
| **R4** | Script comment still says "(candidate exclusions)". | Cosmetic | Rename to "live-set exclusions". |
| **R5** | The live-exclusion scope (744 at capture) includes protected control documents and in-flight work files, e.g. `phase6-c3-prep-fix-s24.md`; fix3 does not say so in §2.1. | Low (clarity) | Add one sentence: the scope is a census superset containing protected controls, not a candidate list. |
| **R6** | `sha_set` joins names with `\n`, so the path-set hash is not injective for filenames containing a newline (Git permits them). | Cosmetic | Note the assumption or hash a length-prefixed encoding. |
| **R7** | All absolute counts drift (~4 files/min); fix3 documents this, but any re-use must re-run and re-stamp. | Expected | Cite capture UTC/HEAD every time. |

No residual issue contradicts a load-bearing claim; R1–R3 are the ones worth a reviewer sentence.

---

## 7. RC closure assessment

| RC (from the fix2 review) | Assessment |
|---|---|
| **RC1** complete comparable reproduction, literal LIVE_SET, tracked/untracked/ignored, pairing, collisions, both scopes, baseline, net-drift label, capture stamp | **Met**, except the final "reclassify the current per-file inventory" clause, which fix3 discloses as not done (R3). Script verified runnable and reproducible at capture. |
| **RC2** regular-file/directory definitions applied consistently | **Met**; doc table, code and outputs agree; no shell glob; `.md` directories excluded by construction. |
| **RC3** remove execution-approval implication; restore protections | **Met**; both phrases withdrawn, no-move attestation present, D-003/content-edit/control holds and both future gates retained; only the cosmetic "candidate exclusions" comment remains (R4). |

---

## 8. Commands used

```bash
cd /home/node/work/memdio
# extraction + run (read-only script, temp copy outside the repo)
python3 - <<'PY'   # extract fenced block 174-319 to /tmp/opencode/c3_fix3_census.py
PY
python3 /tmp/opencode/c3_fix3_census.py            # rc=0 at 10:11:23Z
cd /tmp && python3 /tmp/opencode/c3_fix3_census.py # proves the hardcoded root (R1)

grep -nE 'open\(|write|remove|unlink|rename|mkdir|rmtree|chmod|shutil|Popen|run\(' /tmp/opencode/c3_fix3_census.py
grep -n '^import\|^from' /tmp/opencode/c3_fix3_census.py

git log --diff-filter=RD --name-status --format='%h %ci %s' 6a8e587..HEAD -- plans
git status --porcelain -- plans | awk '$1 ~ /D/ || $2 ~ /D/ || $1 ~ /R/ || / -> /'
git status --porcelain
diff plans/work-p6-c3-live-inventory-final-s24.md plans/work-p6-c3-live-inventory-final-fix-s24.md

ls plans/README.md plans/memdio-issues.md memdio-issues.md
sed -n '298,302p' plans/phase6-docs-consolidation-plan.md
git ls-files plans/archive
grep -n 'D-003' decisions.md
grep -n 'is_candidate\|live_exclusions' plans/work-p6-c3-live-inventory-final-fix-s24.md

.venv/bin/python - <<'PY'   # same checker semantics: count resolving ../ links
import sys; sys.path.insert(0,'scripts'); import check_relative_links as c
from pathlib import Path
root=Path('.').resolve()
for md in c.iter_markdown(root/'plans'):
    for f in c.scan_file(md, root):
        if '..' in f.target and c.resolve(f.target, md, root).exists():
            print(md.relative_to(root), f.line)
PY   # 57 resolving across the nine files
```

Environment: Debian GNU/Linux 12 (bookworm); Python 3.11.2; git 2.39.5; coreutils 9.1.

---

## 9. What this verification does not establish

- It cannot re-create the 09:55:21Z tree, so it verifies the script's logic and the invariants,
  not the historical absolute counts (they are arithmetically consistent and the growth is
  monotonic with the parallel claim check).
- It cannot attribute the absence of moves to the fix3 task; the claim is an attestation backed
  by no observable rename/deletion since capture.
- It does not decide R3 (reclassification) — that is a reviewer/acceptance ruling.
- It does not audit the census script extract (`work-p6-c3-census-script-s24.md`), which is a
  different, already-reviewed artifact.

**Read-only confirmation:** only this verification file was written; the script copy lives in
`/tmp/opencode`; no plans/ file was moved, deleted or edited; no Git state changed; no test,
build or benchmark was run.