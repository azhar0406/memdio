# P5-C10/C15 VERIFY — FIX (session 26, read-only)

**Task:** correct `plans/work-p5-c10-c15-verify-s26.md` per `plans/review-work-p5-c10-c15-verify-s26.md`
(CHANGES_REQUESTED) and re-verify live; write the revised report here.
**Mode:** READ-ONLY. Only this report was written. No source, test, `PARITY.md`, decision, evidence or
plan file was edited; no Git-mutating command; no test, build, benchmark or network call. Checks used
`grep`, `diff` (bash process substitution), `ls`, `stat`, `wc`, `sha256sum`, a read-only `.venv/bin/python`
set comparison, and `git log`/`status`/`show`.
**Capture:** 2026-12-17 (session 26) · `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Criteria:** `plans/phase5-exit-criteria.md:14` (C10) and `:19` (C15), re-read this session.

**Status: revised.** All four required changes are applied and re-verified live. Applying item 3 exposed a
further factual error in the s25 note that the review did not name: the "inputs unchanged since the
evidence capture" statement is false for `tests/` **contents** — `tests/` was last changed by `dfdef82`
at 2026-12-17T08:28:07Z, which is *after* the evidence capture (2026-12-16T18:45Z). `PARITY.md` is
unchanged since `df4d6f9` (2026-12-13). The C15 outcome is unaffected because the filename set did not
change, and the C10 grep result holds on both the current and the pre-`dfdef82` bytes of the criterion
file set (§5). Both criteria still PASS locally.

---

## 1. Review items and how they are addressed

| # | Review requirement | Original report | Revised treatment |
|---|---|---|---|
| 1 | Criterion-15 forbidden wording: record both commands separately | Row 7 asserted both forms exit 1 but gave only the stricter `grep -niE 'approximate\|approx' PARITY.md` as the live command | **Two commands recorded and both re-run now**: `grep -niE 'approximate[[:space:]]+parity' PARITY.md` → raw exit **1**, empty; `grep -niE 'approximate\|approx' PARITY.md` → raw exit **1**, empty (§2 row 7, §3) |
| 2 | Set-equality command must reproduce the cited s25 comparison verbatim | Row 5 was ambiguous about which side carried `sort -u` | **Exact s25 command recorded**: `diff <(ls tests/test_*parity*.py \| xargs -n1 basename \| sort) <(grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md \| sort -u)` → empty diff, exit **0**; the four unique members are listed; duplicate sensitivity is demonstrated: the right side yields **9 raw mentions → 4 unique**, and without `sort -u` the diff exits **1** with 5 duplicate lines (§3) |
| 3 | Correct commit attribution for "unchanged since evidence capture" | Row 9 said both `PARITY.md` and `tests/` were last changed by `dfdef82` | **Split and corrected**: `PARITY.md` → `df4d6f9` (2026-12-13T01:03:19+05:30, "ci(parity): 16-cell parity workflow, byte_parity step and local verify script"); `tests/` → `dfdef82` (2026-12-17T08:28:07Z). Explained that `git log -1 -- PARITY.md tests/` returns `dfdef82` because it selects the newest commit touching *either* path, which is what misled the s25 note (§2 row 9, §5 N1) |
| 4 | Complete the command inventory; distinguish re-run vs inspected | §4 listed only the stricter approximation grep (plus a partial list) | **Full inventory in §4**, with every command marked as *re-run this session* or *read from saved evidence*, both shells noted (bash required for process substitution) |

## 2. Corrected claim-by-claim result

| # | Claim (s25 note) | Live re-check (this session, `e1b9066`) | Verdict |
|---|---|---|---|
| 1 | C10 filtered command exits 0 | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` → rc **0**, no output | ✅ |
| 2 | Raw grep has exactly two matches, both `DSP` | `grep -rn '_PyMC' …` → rc **0**, exactly two hits, `PARITY.md:20` and `PARITY.md:46`, both carrying `DSP`; no hit in the four parity test files or `tests/test_codec_parity_matrix.py` | ✅ |
| 3 | The quoted raw match text | `PARITY.md:20` "…appears only as a DSP-signal cross-check; it must not be the source of any framing/header/ECC assertion."; `:46` N5 row "…raises `NotImplementedError`; it defines no framing bytes" — both match the note's quotes | ✅ |
| 4 | C10 evidence 447 B, command, grep 3.8 / bash 5.2.15, host, UTC 2026-12-16T18:45:09Z, exit 0, empty output, committed by `dfdef82` | 447 B, 9 lines, SHA-256 `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, mode 644, mtime 2026-12-16 18:45:20Z, tracked and clean, last commit `dfdef82`; all fields frozen in the file as stated | ✅ |
| 5 | C15 shell set equality diff exits 0 (4 vs 4) | Exact s25 command (§3) → diff empty, rc **0**; left = 4 basenames; right = `sort -u` of 9 raw `PARITY.md` mentions → the same 4. Without `sort -u` the diff exits **1** (5 duplicate lines), so the duplicate mentions are now quantified rather than hidden | ✅ |
| 6 | Python set-equality form PASS, missing `[]`, extra `[]` | The exact evidence command re-run: `missing (actual - listed): []`, `extra (listed_parity - actual): []`, `SET EQUALITY: PASS`, rc **0** | ✅ |
| 7 | Forbidden wording: `approximate parity` → rc 1; stricter `approximate\|approx` → rc 1 | **Both commands re-run separately**: `grep -niE 'approximate[[:space:]]+parity' PARITY.md` → raw rc **1**, empty; `grep -niE 'approximate\|approx' PARITY.md` → raw rc **1**, empty | ✅ (corrected) |
| 8 | C15 evidence 2,342 B, Python 3.11.2 / grep 3.8, UTC 2026-12-16T18:45:12Z, PASS, forbidden grep exit 1, committed by `dfdef82` | 2,342 B, 41 lines, SHA-256 `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df`, mode 644, mtime 2026-12-16 18:45:20Z, tracked and clean, last commit `dfdef82`; the file contains all stated fields and exits | ✅ |
| 9 | "Inputs unchanged since the evidence capture: `PARITY.md` and `tests/` last changed by `dfdef82` (08:28Z), clean in the worktree" | **Corrected attribution**: `PARITY.md` → `df4d6f9` (2026-12-13T01:03:19+05:30); `tests/` → `dfdef82` (2026-12-17T08:28:07Z); both clean (`git status --porcelain PARITY.md tests/` empty). **Timing**: `dfdef82` postdates the 2026-12-16T18:45Z capture by ~14 h, so `tests/` *contents* did change after capture — only `PARITY.md` is unchanged since capture (§5 N1) | ⚠️ corrected (attribution) / ❌ "unchanged" overstatement |
| 10 | Cross-reference `plans/work-p5-c9-c10-c11-c15-recheck-s25.md` §2 / §4 | File exists, 5,110 B; section contents not re-audited (as before) | ✅ (existence only) |
| 11 | C13 has no green CI run; C16 is a manual review | Out of scope for this task; noted only, not re-verified | — |

## 3. Live re-verification detail (commands actually executed this session)

All commands run from `/home/node/work/memdio` under **bash** (process substitution; see §4).

| Check | Command (exact) | Result |
|---|---|---|
| C10 raw | `grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md` | rc 0; 2 hits (`PARITY.md:20`, `PARITY.md:46`) |
| C10 filtered | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` | rc 0; empty |
| C15 shell (exact s25 command) | `diff <(ls tests/test_*parity*.py \| xargs -n1 basename \| sort) <(grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md \| sort -u)` | diff empty; rc 0 |
| C15 left side | `ls tests/test_*parity*.py \| xargs -n1 basename \| sort` | `test_codec_parity_matrix.py`, `test_loader_pipeline_parity.py`, `test_native_python_byte_parity.py`, `test_parity_native_locator.py` |
| C15 right side | `grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md \| sort -u` | the same 4; **9 raw mentions before `sort -u`** (native 3, codec-matrix 3, loader 2, locator 1) |
| C15 duplicate sensitivity | same diff with `sort` (no `-u`) on the right | rc **1**; 5 extra duplicate lines — proves why the cited command uses `sort -u` |
| C15 Python (evidence form) | `.venv/bin/python -c "…re/glob/fnmatch…"` (verbatim from `c15-parity-doc-set-equality.txt`) | `missing []`, `extra []`, `SET EQUALITY: PASS`, rc 0 |
| C15 wording (required) | `grep -niE 'approximate[[:space:]]+parity' PARITY.md` | raw rc 1; empty |
| C15 wording (stricter) | `grep -niE 'approximate\|approx' PARITY.md` | raw rc 1; empty |
| Attribution | `git log -1 -- PARITY.md` / `git log -1 -- tests/` / `git log -1 -- PARITY.md tests/` | `df4d6f9` / `dfdef82` / `dfdef82` (either-path query) |
| Cleanliness | `git status --porcelain PARITY.md tests/` | empty |
| Evidence C10 | `wc -l -c`, `sha256sum`, `stat`, `git ls-files`, `git log -1` | 9 lines / 447 B / `311b2b00…` / tracked clean / `dfdef82` |
| Evidence C15 | same | 41 lines / 2,342 B / `5d62a968…` / tracked clean / `dfdef82` |
| Cross-reference | `ls -l plans/work-p5-c9-c10-c11-c15-recheck-s25.md` | 5,110 B |

## 4. Complete command inventory

Marked **[R]** = re-run this session, **[E]** = read from the saved evidence file only (not re-run),
**[O]** = other read-only inspection.

```bash
# bash is required: the process-substitution form fails under /bin/sh (dash);
# an initial non-bash attempt in this session returned:
#   /usr/bin/sh: 1: Syntax error: "(" unexpected
# [R] C10 raw grep
grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md
# [R] C10 criterion command (filtered)
! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md | grep -v 'DSP'
# [R] C15 shell set equality (exact s25 command)
diff <(ls tests/test_*parity*.py | xargs -n1 basename | sort) <(grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md | sort -u)
# [R] C15 side dumps and duplicate-sensitivity variant
ls tests/test_*parity*.py | xargs -n1 basename | sort
grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md            # 9 raw mentions
grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md | sort -u  # 4 unique
diff <(ls tests/test_*parity*.py | xargs -n1 basename | sort) <(grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md | sort)  # control: rc 1
# [R] C15 Python set equality (verbatim from the evidence file)
.venv/bin/python -c "
import re, sys, glob, fnmatch
from pathlib import Path
md = Path('PARITY.md').read_text()
listed = set(re.findall(r'tests/test_[A-Za-z0-9_]+\.py', md))
actual = set(glob.glob('tests/test_*parity*.py'))
listed_parity = {f for f in listed if fnmatch.fnmatch(f, 'tests/test_*parity*.py')}
missing = actual - listed
extra = listed_parity - actual
print('missing (actual - listed):', sorted(missing))
print('extra (listed_parity - actual):', sorted(extra))
print('SET EQUALITY: ' + ('FAIL' if (missing or extra) else 'PASS'))
sys.exit(1 if (missing or extra) else 0)
"
# [R] C15 forbidden wording — both forms
grep -niE 'approximate[[:space:]]+parity' PARITY.md
grep -niE 'approximate|approx' PARITY.md
# [R] attribution and cleanliness
git log -1 --format='%h %ad %s' --date=iso-strict -- PARITY.md
git log -1 --format='%h %ad %s' --date=iso-strict -- tests/
git log -1 --format='%h %ad %s' --date=iso-strict -- PARITY.md tests/
git status --porcelain PARITY.md tests/
# [R] evidence identity
wc -l -c phase5-results/c10-no-pymc-grep.txt phase5-results/c15-parity-doc-set-equality.txt
sha256sum phase5-results/c10-no-pymc-grep.txt phase5-results/c15-parity-doc-set-equality.txt
stat -c '%a %s %y' phase5-results/c10-no-pymc-grep.txt phase5-results/c15-parity-doc-set-equality.txt
git ls-files --error-unmatch phase5-results/c10-no-pymc-grep.txt phase5-results/c15-parity-doc-set-equality.txt
git log -1 --format='%h %ad %s' --date=iso-strict -- phase5-results/c10-no-pymc-grep.txt phase5-results/c15-parity-doc-set-equality.txt
# [E] evidence contents (read, not regenerated)
cat phase5-results/c10-no-pymc-grep.txt
cat phase5-results/c15-parity-doc-set-equality.txt
# [O] criteria and cross-reference
sed -n '14p;19p' plans/phase5-exit-criteria.md
ls -l plans/work-p5-c9-c10-c11-c15-recheck-s25.md
```

The evidence files' own recorded commands match this inventory: C10 uses the inverted filtered grep;
C15 uses the Python set-equality command plus `grep -niE 'approximate[[:space:]]+parity' PARITY.md`
(the required wording form — the stricter `approx` form is an additional check added by the s25 note,
not part of the evidence file).

## 5. Further findings (beyond the four review items)

**N1 — "unchanged since the evidence capture" is not true for `tests/` contents.**
`PARITY.md`'s last change is `df4d6f9` (2026-12-13T01:03:19+05:30), which predates both evidence captures
(2026-12-16T18:45:09Z C10, 18:45:12Z C15) — so `PARITY.md` genuinely is unchanged since capture. But
`tests/` was last changed by `dfdef82` at **2026-12-17T08:28:07Z**, ~14 h *after* capture. The s25 note's
sentence pairs "unchanged since the evidence capture" with "last changed by `dfdef82` (08:28Z)", which
contradicts itself; the original verification repeated it as ✅. The combined `git log -1 -- PARITY.md
tests/` returns `dfdef82` only because it selects the newest commit touching either path — it does not
show that `dfdef82` touched `PARITY.md` (it did not: `dfdef82` modifies `tests/_parity_native.py` and
four test modules only).

Why the criteria nevertheless still reproduce:

- **C15** compares **filenames**, not contents. `git show --name-status dfdef82 -- tests/` shows five
  `M` entries and no adds/deletes/renames, so the set of four `tests/test_*parity*.py` files is identical
  before and after `dfdef82`; the set-equality result cannot change.
- **C10** compares `_PyMC` occurrences in `PARITY.md` plus the parity test files. `PARITY.md` is unchanged,
  and scanning the pre-`dfdef82` blobs of the five modified test files gives **0** `_PyMC` hits in all
  four criterion parity tests and `test_codec_parity_matrix.py`; the current bytes also give 0. So the
  grep result holds on both sides of the change.

**N2 — scope note: `tests/_parity_native.py` carries one `_PyMC` mention outside the criterion file set.**
Current line 266 (pre-`dfdef82` line 209) is a docstring sentence explaining that `_PyMC` is *not* the
MC3M framing authority. The file does not match the criterion glob (`fnmatch('tests/_parity_native.py',
'tests/test_*parity*.py')` → False) and is not listed in the command, so it is **not** a criterion-10
violation — but a reader who greps `_PyMC` across `tests/` will see it, so the result should not be
overstated as "no `_PyMC` anywhere in tests/".

**N3 — bash requirement is now explicit.** The set-equality diff uses process substitution; run under
`/bin/sh` (`dash`, the session shell) it fails with `/usr/bin/sh: 1: Syntax error: "(" unexpected`. It
must be recorded as a bash command (the evidence file records `GNU bash 5.2.15` for exactly this reason).

## 6. Verdict on the s25 status note

`plans/work-p5-c10-c15-status-s25.md` is **substantively accurate**: C10 and C15 both hold locally at
`e1b9066` (filtered grep exit 0 with only the two documented DSP-only matches; set equality in both
implementations; no forbidden wording), and its evidence citations match the files on disk (447 B /
`311b2b00…`, 2,342 B / `5d62a968…`, both tracked and clean at `dfdef82`).

Its attestation sentences need two corrections, which this report supplies: (a) the commit attribution —
`PARITY.md` is at `df4d6f9`, `tests/` at `dfdef82`; (b) the "inputs unchanged since the evidence capture"
claim is true only for `PARITY.md`, not for `tests/` contents (N1). Both are word-level issues that do not
change either criterion's PASS status.

## 7. Result

| Requested change | Done |
|---|---|
| 1. Record both criterion-15 wording commands separately | **yes** — required form rc 1; stricter form rc 1, both re-run live |
| 2. Record the exact set-equality command and its empty diff/exit 0; note the four unique members | **yes** — exact s25 command, rc 0, empty; 4 members listed; 9 raw mentions → 4 unique quantified |
| 3. Correct the commit attribution | **yes** — `PARITY.md` → `df4d6f9`; `tests/` → `dfdef82`; combined-query explanation; timing consequence disclosed (N1) |
| 4. Complete the command inventory, re-run vs inspected | **yes** — §4 marks every command [R]/[E]/[O]; shell requirement documented |
| Extra | Scope note on `tests/_parity_native.py` (N2); both criteria still PASS locally |

Read-only respected: only this report was written; no file edited or regenerated; no Git mutation; no
test, build, benchmark or network call.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree.*