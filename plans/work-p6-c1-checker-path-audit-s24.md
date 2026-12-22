# P6 C1 — checker path-drift audit (session 24)

**Date:** 2026-12-17 UTC · **Capture:** `2026-12-17T08:26:04Z` (run), `08:27:32Z` (re-checks) ·
**Branch/HEAD:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** READ-ONLY. Only this file was written in the repository. The checker was executed with its
JSON report redirected to `/tmp/opencode/c1audit/`; no source, document, index, or Git state was
modified. No test, build, or benchmark was run.

**Inputs read**

| Input | Size / lines | Role |
|---|---:|---|
| `plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` | 36,640 B / 625 lines | document under audit; §5 `:290–353`, limitations `:603–621` |
| `scripts/check_relative_links.py` | 9,593 B / 280 lines, tracked | checker implementation |
| `README.md` | 13,663 B / 353 lines, tracked | C1 file; verified for link contribution |
| `plans/phase6-link-baseline-s23.md` | 46,269 B, untracked | cited baseline (A=64 / B=21 / C=1) |

---

## 1. Claim under audit

`plans/work-phase6-c1-readme-ref-inventory-fix2-s24.md` §5 states (capture `08:07:25Z`):

> `Scanned 1974 Markdown files, 872 relative link(s). OK=528 WARN=0 FAIL=344`, **exit 2**, all 344
> `kind=link`.

and the corrected split:

> | live `plans/` (7 tracked files) | **86** |
> | `phase5-results/source-snapshot-s24/tree/plans/` | 86 |
> | `phase5-results/source-snapshot-final-s24/tree/…` (incl. nested `source-snapshot-s24` copy) | 172 |
> | **total** | **344** |

with the per-file live breakdown `e6-verify-completion.md 29, release-cut-workflow.md 25,
phase3-wheel-matrix.md 14, e6-acceptance-checklist.md 9, phase3-linux-targets.md 4,
phase3-abi3-decision.md 3, phase3-remote-runbook-mac.md 2`, and the two "essential corrections":
JSON `path` values are **absolute**, and **all** `phase5-results/source-snapshot*` roots must be
excluded (not just `source-snapshot-s24`).

The absolute gate is described as **blocked at 86 live failures**.

---

## 2. Live run (exact command and output)

From `/home/node/work/memdio`:

```bash
mkdir -p /tmp/opencode/c1audit
python3 scripts/check_relative_links.py --root . --strict \
  --json /tmp/opencode/c1audit/links.json > /tmp/opencode/c1audit/links.out 2>&1; echo rc=$?
```

Observed at `2026-12-17T08:26:04Z`:

```text
rc=2
Scanned 2032 Markdown files, 890 relative link(s).
OK=531  WARN=0  FAIL=359
```

The human output is 362 lines (`BROKEN:` + 359 rows). JSON: `root=/home/node/work/memdio`,
`scanned_files=2032`, `total_targets=890`, `ok=531`, `warn=0`, `fail=359`; every broken entry has
`kind=link`; every `path` is absolute; `warnings=[]`.

Code citations that fix the mechanics (`scripts/check_relative_links.py`):

| Behaviour | Lines |
|---|---|
| skip set `.git`, `.venv*`, `node_modules`, `target`, `.cao-tasks`, `dist` | `:29`, `:31`, `:138` |
| fenced blocks and inline code stripped before matching | `:114–130`, `:147` |
| `path=` is `str(md)` from `<resolved root>.rglob`, i.e. **absolute** | `:133–140`, `:150`, `:155`, `:161` |
| targets resolve against the containing file's directory (`(md.parent / target).resolve()`) | `:167–170` |
| absolute (`/…`) targets resolve against the root | `:168–169` |
| `docs/history/legacy-plans/` is WARN, everything else missing is FAIL | `:173–178`, `:190–195` |
| JSON `broken`/`warnings` carry `path,line,target,kind` (no status field) | `:257–270` |
| exit `2` when any broken (or `--strict` + warnings), else `0`; usage errors `3` | `:208–213`, `:274–276` |

---

## 3. Claim-by-claim verdict

| # | Claim | Verdict | Evidence |
|---:|---|---|---|
| 1 | JSON `path` values are absolute; a `startswith('phase5-results/…')` test on them matches nothing | **CONFIRMED** | 359/359 paths are absolute; `0` of them start with `phase5-results/source-snapshot`; that naive test leaves **all 359** classified live — exactly the fix1 misclassification mode |
| 2 | There are multiple snapshot roots; all `phase5-results/source-snapshot*` must be excluded | **CONFIRMED** | `86` under `source-snapshot-s24/tree/` + `172` under `source-snapshot-final-s24/tree/` = `258`; the 172 includes the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` copy |
| 3 | Correct `os.path.relpath` normalization yields 86 live / 258 snapshot / 344 total | **PARTLY CONFIRMED — count corrected** | The 344/86/86/172 split reproduces exactly for the **seven tracked files**, but the live total today is **101 / 359** because a new untracked file adds 15 live failures (§4) |
| 4 | The seven live files are tracked and break down 29 / 25 / 14 / 9 / 4 / 3 / 2 | **CONFIRMED exactly** | `git ls-files --error-unmatch` succeeds for all seven; the current checker reports exactly those seven counts, summing to 86 |
| 5 | All failures are `kind=link`; warnings 0; image/definition failures 0 | **CONFIRMED** | `kinds={'link': 359}`, `warn=0` |
| 6 | Baseline decomposition A=64 `.cao-tasks` missing, B=21 generated/unavailable, C=1 typo | **Consistent, not re-derived row-by-row** | The 86-row subset splits 85 `.cao-tasks` targets + 1 `phase3-wheel极matrix.md` typo (`plans/phase3-linux-targets.md:320`) = 64+21+1 arithmetic |
| 7 | Absolute gate blocked at 86 live failures | **CORRECTED** | Blocked, but at **101 live failures today** (359 incl. snapshots); 86 is the tracked-file subset, still exact |

---

## 4. Decomposition at `08:26:04Z`

| Bucket | Findings |
|---|---:|
| live `plans/` — 8 files (7 tracked + 1 untracked) | **101** |
| `phase5-results/source-snapshot-s24/tree/…` | 86 |
| `phase5-results/source-snapshot-final-s24/tree/…` (incl. nested s24 copy) | 172 |
| **total** | **359** |

Live by file (all under `plans/`; no other top-level directory has a failure; `README.md` and
`docs/` have none):

| File | Findings | Tracked |
|---|---:|---|
| `plans/e6-verify-completion.md` | 29 | yes |
| `plans/release-cut-workflow.md` | 25 | yes |
| `plans/work-p5-master-evidence-index-s24.md` | **15** | **no — new since the 08:07 capture** |
| `plans/phase3-wheel-matrix.md` | 14 | yes |
| `plans/e6-acceptance-checklist.md` | 9 | yes |
| `plans/phase3-linux-targets.md` | 4 | yes |
| `plans/phase3-abi3-decision.md` | 3 | yes |
| `plans/phase3-remote-runbook-mac.md` | 2 | yes |

The seven tracked files sum to **86**; the untracked `plans/work-p5-master-evidence-index-s24.md`
(659,810 B, first line `| Path | Size | MTime | Header | Exit | ID/Hash |`) contributes **15** links,
all to `../.cao-tasks/20261205-phase0-resume/…` (e.g. `:769` → `e6-execution-runbook.md`). It was
created by a concurrent task after the fix2 capture, so the fix2 figure is a point-in-time value,
not a stable live total.

Target split of the 86 subset: **85 missing `.cao-tasks` targets + 1 typo**
(`plans/phase3-linux-targets.md:320` → `phase3-wheel极matrix.md`), which is consistent with the
baseline's A=64 + B=21 + C=1.

Snapshot identity: 258 = 3 × 86. The `final-s24` tree contains one copy of the s24 tree plus its own
copy, so excluding only `source-snapshot-s24` leaves 273 live (359 − 86) — a second way to inflate
the live number.

---

## 5. `README.md` check

- `README.md` is tracked, 353 lines / 13,663 B, unmodified (`git status --porcelain` empty).
- It contains exactly **one** Markdown link: `:129` → `https://github.com/xiaowu0162/LongMemEval`
  (external, skipped by the checker). It has **no relative link, image, or reference definition**,
  so it contributes **0 OK / 0 FAIL** and is not part of the 86.
- The C1-relevant `:20–28` Performance table and the `:28` note referencing
  `phase4-results/mac2/results/` and `phase4-results/composed2/` use **backticked plain text**, not
  links; the checker does not validate them (consistent with fix2 `:60`).
- Consequence: the C1 README work cannot move the checker gate — neither toward a pass nor toward a
  new failure. Any `docs/README.md` links C1 creates are added later and are not in this baseline.

---

## 6. Drift since the fix2 capture

| Metric | fix2 @ 08:07:25Z | live @ 08:26:04Z | Delta |
|---|---:|---:|---:|
| Markdown files scanned | 1,974 | 2,032 | +58 |
| Relative targets | 872 | 890 | +18 |
| OK | 528 | 531 | +3 |
| WARN | 0 | 0 | 0 |
| FAIL | 344 | 359 | +15 |
| live failures | 86 | 101 | +15 |
| s24 snapshot failures | 86 | 86 | 0 |
| final-s24 snapshot failures | 172 | 172 | 0 |

The +15 FAIL equal the new untracked file's 15 links; the snapshot components are byte-stable. The
fix2 document itself warns that figures are capture-time and must be refreshed, so this is drift,
not a methodological error — except that "86 live failures" is now wrong as a *current* figure.

---

## 7. Corrections to record

1. **Live count:** replace "86 live failures" with **101 live failures at 2026-12-17T08:26:04Z
   (359 total)**; keep 86 only as "the seven tracked `plans/` files, still exactly reproducible".
2. **Add the eighth live contributor:** `plans/work-p5-master-evidence-index-s24.md` (untracked,
   +15), and state that untracked plan documents are inside the checker's scope, so the live number
   grows with concurrent writing.
3. **Gate text:** "blocked at 86" → "blocked at 101 live (359 including snapshots)" at this capture;
   the gate remains blocked either way.
4. **Keep unchanged:** absolute-JSON-path finding, multi-root exclusion requirement, per-file 86
   breakdown, all-`kind=link`, WARN=0, image/definition=0. These are confirmed.
5. **Method note:** quote the checker's own printed summary and exit code, never a piped subset; the
   JSON carries no `status` field, so status must be taken from membership in `broken`/`warnings`.

---

## 8. Gaps and limits

1. **Point-in-time.** Counts move as agents write `plans/*.md`; 2,032/359/101 is stamped
   `08:26:04Z` and should be regenerated immediately before any C1 execution.
2. **A/B split not re-derived.** The 64/21 split of the 85 `.cao-tasks` targets was taken from
   `plans/phase6-link-baseline-s23.md`; only the combined 85 + 1 and the per-file totals were
   independently recomputed here.
3. **Untracked baseline doc.** `plans/phase6-link-baseline-s23.md` is untracked, so it is not a
   durable Git artifact; its inventory can change without a commit.
4. **No policy judgement.** Nothing here approves a checker exclusion, a repoint, or a retirement;
   the §1.1 exception route and its omitted-findings inventory remain outside this audit.

---

## 9. What this task did not do

It did not edit `README.md`, the checker, any plan or evidence file, and did not modify Git state.
It did not run tests, builds, or benchmarks. The checker was run read-only with its reports under
`/tmp/opencode/c1audit/`; the only repository write is this audit file.