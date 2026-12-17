# P6 C3 prep claims check (s24)

**Task:** read `plans/work-p6-c3-prep-final-recheck-fix3-s24.md` and check its census counts/claims
against the live repo, read-only, with commands, exits and drift.
**Mode:** READ-ONLY. This file is the only write.
**Checks run:** 2026-12-17T10:10–10:11Z · branch `phase5-parity` · HEAD `fe6fb6f` (fix3 captured at
`6a8e587`, 09:55:21Z).

## 1. Claims in fix3 §1.1/§2.1 (capture 09:55:21Z, HEAD `6a8e587`)

Top-level `plans/`: 758 entries = 757 regular files + 1 dir (`archive`) + 0 symlinks; 1 hidden
(`.tmp-d10-plans-state.json`); 756 Markdown regular files, 0 Markdown dirs; tracked/untracked/
ignored 742/15/0; `archive/` = 1 file (`CONSOLIDATION-SUMMARY.md`). Scopes: all 756, live 744,
old-filter 748; `review-*` 318, `work-*` 290; paired 132, orphan reviews 186, orphan works 158;
archive collisions 0; path-set SHA-256 `99a8f937…` / `e514d6e1…` / `380fe89d…`.

## 2. Live re-run (same predicates: `os.scandir` + `lstat`, `git ls-files -z`)

```bash
python3 - <<'PY'   # exact counts; same definitions as fix3 §1
# entries/regular/dirs/links; md = regular file ending .md; tracked/untracked/ignored via git ls-files
PY
# exit 0
```

| Measure | fix3 (09:55:21Z) | Live (10:10:46Z) | Verdict |
|---|---:|---:|---|
| Top-level entries | 758 | **808** | drifted (+50) |
| Regular files / dirs / links | 757/1/0 | **807/1/0** | dirs/links match |
| Hidden entries | 1 | **1** | ✅ |
| Markdown regular files | 756 | **806** | drifted (+50) |
| Markdown directories | 0 | **0** | ✅ (no `.md` dir exists, so a shell glob is safe *now*) |
| Tracked/untracked/ignored (regular files) | 742/15/0 | **805/2/0** | drifted; ignored still 0 |
| Unexplained | 0 | **0** | ✅ |
| `archive/` entries | 1 | **1** | ✅ |
| Live scope | 744 | **794** | drifted |
| Old-filter scope | 748 | **798** | drifted |
| `review-*` / `work-*` | 318 / 290 | **328 / 330** | drifted |
| 12 `LIVE_SET` files present | all | **all** | ✅ |

Path-set SHA-256 at the second run (10:11Z): current `358f0d08…`, live `3a06f5d5…`, old `f7a00cb7…`
(these differ from fix3's `99a8f937…`/`e514d6e1…`/`380fe89d…` because the tree drifted).

## 3. Drift notes

- Concurrent s24 writers keep adding plans: the Markdown count moved 756 → 806 in ~15 min, and even
  between my two checks (10:10:46Z → 10:11Z) it went 806 → 809. Any census is a point-in-time
  snapshot; cite it with its UTC and HEAD and re-run before use.
- Invariant claims (hidden 1, dirs 1, symlinks 0, Markdown dirs 0, ignored 0, unexplained 0,
  `archive/` 1, LIVE_SET complete) hold; the absolute counts do not.
- Methodological claims hold: `plans/*.md` can match a directory named `*.md` in general, so the
  regular-file predicate is the correct one (fix3 §1), even though none exists now.
- Arithmetic identities still reconcile at capture: reviews 132+186=318, works 132+158=290; live
  re-run: 328 reviews and 330 works, pairing recomputation needed for exact numbers (not asserted).

*Read-only; no file outside this report was written; no git mutation.*
