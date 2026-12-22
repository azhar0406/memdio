# P12 label + stale-header fix (C7 gate 4, P12 only) — s46

USER RULING 2026-12-21 (C7 gate 4, P12 only): backing files unavailable; P12 labeled
historical/not verified, must not be cited as evidence anywhere.

## Edit scope
ONLY `plans/evidence-index.md` edited. No other repo file touched; no commit/push/tag/delete;
no U-items. Body (table rows, sections, counts, evidence) **untouched**.
`git diff --check` rc 0. `git diff -- plans/evidence-index.md` = header only (7 insertions, 1 deletion).

## 1. Label block — placed at TOP (after H1, before Status line)
Exact phrase present (grep-verified): `Historical index, backing files unavailable, not verified`.
```
> **Historical index, backing files unavailable, not verified.**
> Retained as a historical record only. Backing trees `.cao-tasks/20261205-phase0-resume/` and
> `docs/history/artifacts-2026-12-11/` are unavailable (USER RULING 2026-12-21, `decisions.md`).
> This index **must not be cited as evidence anywhere.**
```

## 2. Stale header — before → after
BEFORE:
```
**Repository state when generated:** HEAD = `phase0-ci-verify` @ `62096dd`; origin still `6f7ba48`; 0 tags.
```
AFTER:
```
**Repository state when generated (historical, 2026-12-11):** HEAD = `phase0-ci-verify` @ `62096dd`; origin still `6f7ba48`; 0 tags.
**Repository state (current, measured 2026-12-21T06:44:31Z):** HEAD = `27f04b5` @ `phase6-archive`; origin `phase6-archive` = `48c3ee3`; `v0.2.0` tag present (1 tag).
```
2026-12-11 generation state retained, now clearly marked historical.

## 3. Measured repo state (read-only) — UTC 2026-12-21T06:44:31Z
- `git rev-parse HEAD` → `27f04b542db2f4f19d0581036f00d34c14fad7a8` (rc 0)
- `git rev-parse --short HEAD` → `27f04b5`
- `git rev-parse origin/phase6-archive` → `48c3ee38047c5e2830c54e513fdf9f8ee098e176`
- `git tag -l 'v0.2.0'` → `v0.2.0` (present; 1 tag)
- `git symbolic-ref --short HEAD` → `phase6-archive`
- (All rc 0.)

## 4. Body untouched
Rows/sections/counts unchanged (843 → 849 lines; +6 from header only). `git diff --` confined
to new lines 1–12 (two hunks: @@ -2,0 +3,5 @@ five-line label block; @@ -5 +10,2 @@ one old header
line replaced by two). Evidence content not altered.

## 5. Change attribution (s46)
Mine: `plans/evidence-index.md` + this report.
Pre-existing / not mine (for transparency): `M memdio-issues.md` (Session-45 entry),
`M status.md` (Session-42), `?? plans/review-.../work-p6-c7-gate4-...-s45.md` (s45 review),
and earlier untracked entries (`work-p5-c15-rerun-s27.txt`, `work-p6-c7-release-cut-read-s34.md`,
`work-p6-c7-release-cut-task-s34.md`, `tmp/`).
