# P6 C4 rewrite fix3-prep fix — verification prep (s24)

**Task:** read `plans/review-work-p6-c4-rewrite-fix3-prep-note-s24.md` (CHANGES_REQUESTED, 1 RC) and
prepare the exact read-only checks a verifier runs on the corrected prep note. Subject: the snapshot
classification (three layers × 86, 172 recursive, 258 total) and the historical count (2,111 at the
08:56 capture vs 2,224 at 09:50). **Read-only; this file is the only write.**

**Capture:** 2026-12-17T10:38–10:44Z · branch `phase5-parity` · HEAD moves in this worktree; the
checks re-derive every value. Inputs pinned at capture (all git-clean):

| Input | Size / lines | SHA-256 | Other |
|---|---|---|---|
| `/tmp/opencode/c4link-prep2.json` (09:50 scan) | 88,215 B | `a71e88719b5d8bd091aa8c5e820adfc64ed6539f0c742e56f962ac2fdeb169f1` | mtime 2026-12-17T09:50:48.298Z |
| `/tmp/opencode/c4link.json` (08:56 scan) | 88,215 B | `57b90193b82562027f997e8bd12406ccc0cc91c1d3b8c1990f1ca6f952e9f102` | mtime 2026-12-17T08:56:08.776Z |
| `plans/work-p6-c4-rewrite-fix3-prep-note-s24.md` (artifact under correction) | 17,028 B / 171 | `8b382e58513cba4b36f89b57a485b5a129fa919a960f9b7a18d383cf48518d0d` | mtime 09:52:39.069Z |
| `plans/review-work-p6-c4-rewrite-fix3-prep-note-s24.md` (the RC) | 1,404 B / 11 | `86f82d8d34d740983700dc5e0e40c4490073a2be7578909bf426a4fbbccade4b` | mtime 10:27Z |
| `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` (fix3, the plan under prep) | 15,250 B / 234 | `b16ce472a8cb5332114b757b921028d39a757ea07cb6969cf0738289af9e2fac` | mtime 09:42:02.540Z |

---

## 0. What the RC actually requires

`plans/review-work-p6-c4-rewrite-fix3-prep-note-s24.md:7`:

> The retained 09:50 JSON has three distinct scanned tree layers with 86 failures each: the
> standalone s24 tree, the final snapshot's own plans, and the s24 tree nested within the final
> snapshot. Counting 172 recursively under the final snapshot *includes* its nested layer; it is not
> evidence of only two layers or a contradiction of 3×86. Also, fix3 explicitly dates its 2,111-file
> count to the 08:56 capture and calls counts time-bound.

So the corrected note must (i) keep 258 = 3 × 86 with the three layers named, (ii) explain 172 as a
recursive subtree total **including** the nested layer, (iii) date 2,111 to 08:56 and 2,224 to 09:50,
both time-bound, and (iv) **not** say fix3 restates 2,111 as current or that the 3×86 split is wrong.
It must still ask the reviewer to re-run for current totals.

---

## 1. F-checks — ground truth (run before touching `NOTE`)

**F1.1 — 09:50 snapshot totals and identity.**

```bash
stat -c '%s %y' /tmp/opencode/c4link-prep2.json
sha256sum /tmp/opencode/c4link-prep2.json
python3 -c "import json;d=json.load(open('/tmp/opencode/c4link-prep2.json'));print(d['scanned_files'],d['total_targets'],d['ok'],d['warn'],d['fail'],len(d['broken']),len(d['warnings']))"
```

Expected: `88215 2026-12-17 09:50:48.298521379 +0000`; sha `a71e8871…69f1`;
`2224 890 531 0 359 359 0`.

**F1.2 — 08:56 snapshot totals and identity (the 2,111 capture).**

```bash
stat -c '%s %y' /tmp/opencode/c4link.json
sha256sum /tmp/opencode/c4link.json
python3 -c "import json;d=json.load(open('/tmp/opencode/c4link.json'));print(d['scanned_files'],d['total_targets'],d['ok'],d['warn'],d['fail'],len(d['broken']))"
```

Expected: `88215 2026-12-17 08:56:08.776313067 +0000`; sha `57b90193…9f102`;
`2111 890 531 0 359 359`. The only delta between captures is 2,111 → 2,224 (+113 files); targets,
OK/WARN/FAIL and the 359 failures are identical.

**F1.3 — three layers, 86 each, exact source directories (09:50 JSON).**

```bash
python3 - <<'PY'
import json,os,collections
d=json.load(open('/tmp/opencode/c4link-prep2.json'))
r=lambda p:p.replace('/home/node/work/memdio/','')
c=collections.Counter(os.path.dirname(r(x['path'])) for x in d['broken'])
for k,v in sorted(c.items()): print(v,k)
PY
```

Expected (exactly four groups, sorted):

```
86 phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans
86 phase5-results/source-snapshot-final-s24/tree/plans
86 phase5-results/source-snapshot-s24/tree/plans
101 plans
```

So: standalone s24 tree **86**; final snapshot's own plans **86**; s24 tree nested inside the final
snapshot **86**; live `plans/` **101**; 101 + 258 = 359.

**F1.4 — 172 is recursive, not a layer.**

```bash
python3 -c "import json;d=json.load(open('/tmp/opencode/c4link-prep2.json'));print(sum('source-snapshot-final-s24' in x['path'] for x in d['broken']))"   # 172
```

172 = 86 (own plans) + 86 (nested s24 tree). It is the subtree total of
`phase5-results/source-snapshot-final-s24/`, and it *contains* the nested layer.

**F1.5 — the 258/100/1 partition (live `plans/` only).**

```bash
python3 - <<'PY'
import json,os
d=json.load(open('/tmp/opencode/c4link-prep2.json'))
b=[x for x in d['broken'] if os.path.dirname(x['path'])=='/home/node/work/memdio/plans']
cao=[x for x in b if '.cao-tasks/20261205-phase0-resume' in x['target']]
print(len(b), len(cao), len({x['path'] for x in cao}), len({x['target'] for x in cao}),
      [ (os.path.basename(x['path']),x['line'],x['target']) for x in b if '.cao-tasks' not in x['target']])
PY
```

Expected: `101 100 8 21 [('phase3-linux-targets.md', 320, 'phase3-wheel极matrix.md')]`.

**F1.6 — fix3's own dating and time-bound wording still says what the RC assumes.**

```bash
sed -n '37,43p;51p;55,57p' plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md
```

Expected: the 08:56Z capture line, `Scanned 2111 Markdown files`; `86 in each of three scanned
snapshot-tree layers`; and `These facts are **time-bound**: a later scan had more Markdown files
while retaining the same target/failure totals`.

---

## 2. T-checks — corrected note content (`NOTE`)

| ID | Requirement (pass condition) | How to check | Fail signal |
|---|---|---|---|
| **T1** | Three snapshot layers are named and each carries **86**: standalone s24 tree, final snapshot's own plans, s24 tree nested in the final snapshot. | `grep -n 'source-snapshot' "$NOTE"`; the corrected V4-4 row names all three roles/dirs and "86" three times (or "3 × 86"). | Only two entries (final 172 + s24 86). |
| **T2** | 258 total preserved (`3 × 86`, or 86+86+86) and reconciled with 101 live failures to 359. | `near '258' '86'`; `near '359' '101|258'`. | 258 recomputed as 172+86 with the nested 86 omitted. |
| **T3** | 172 is described as the **recursive** total under `source-snapshot-final-s24` that includes the nested layer — not as "a layer" and not as a contradiction of 3×86. | `near '172' 'recursi|includes|nested'`. | "two layers", "172 + 86", "only two layers". |
| **T4** | `2,111` is dated to the **08:56Z** capture (`/tmp/opencode/c4link.json`) and `2,224` to the **09:50Z** capture (`/tmp/opencode/c4link-prep2.json`); both are labelled time-bound. | `near '2,111|2111' '08:56'`; `near '2,224|2224' '09:50'`; `match 'time-bound|time bound'`. | 2,111 labelled "drift"/"stale" against 2,224, or dated to 09:50. |
| **T5** | The note does **not** claim fix3 presents 2,111 as current, and does not call the 3×86 split "wrong now". | `nomatch 'Wrong now'`; `nomatch 'presents? 2,111 as current'`; `nomatch 'two layers'`. | Either claim retained. |
| **T6** | A request to re-run for **current** totals survives, explicitly without retroactively invalidating the 08:56 capture. | `near 're-?run|rerun' 'current|fresh'`; `near '2,111|08:56' 'time-bound|historical|not invalidat|do not (invalidate|rewrite)'`. | Re-run request dropped, or phrased as "fix the stale count". |
| **T7** | The 258/100/1 partition is retained: 100 `.cao-tasks` links over **8** tracked plans and **21** distinct targets; 1 typo at `plans/phase3-linux-targets.md:320` (`phase3-wheel极matrix.md`). | `near '100' '.cao-tasks'`; `near '.cao-tasks' '8'`; `near '21' 'targets'`; `match 'phase3-linux-targets.md:320'`. | Partition restated with different file/target counts, or typo dropped. |
| **T8** | Totals are still presented as a capture measurement, never a fixed expectation (`531/0/359`, exit 2 at that capture). | `match '531'`; `match 'capture|captured|time-bound'`. | Counts presented as current/stable gate values. |

A pass on T1–T3 with a fail on T4/T5 is the likely residue: the layer explanation is easy to fix,
while the "2,111 is stale" framing is the substantive misreading.

---

## 3. Copy-paste block (read-only; exits non-zero on failure)

```bash
set -u
cd "$(git rev-parse --show-toplevel)" || exit 2
NOTE="${NOTE:-plans/work-p6-c4-rewrite-fix3-prep-note-s24.md}"
fail=0
ok(){ printf 'PASS %s\n' "$1"; }
no(){ printf 'FAIL %s :: %s\n' "$1" "${2:-}"; fail=$((fail+1)); }
eq(){ [ "$2" = "$3" ] && ok "$1" || no "$1" "expected[$2] actual[$3]"; }
match(){ grep -qE -- "$2" "$NOTE" && ok "$1" || no "$1" "missing: $2"; }
nomatch(){ grep -qE -- "$2" "$NOTE" && no "$1" "forbidden: $2" || ok "$1"; }
near(){ python3 - "$NOTE" "$2" "$3" <<'PY'
import sys,re
p,a,b=sys.argv[1],re.compile(sys.argv[2]),re.compile(sys.argv[3])
t=open(p,encoding='utf-8').read()
for m in a.finditer(t):
    if b.search(t[max(0,m.start()-400):m.end()+400]): raise SystemExit(0)
raise SystemExit(1)
PY
[ $? -eq 0 ] && ok "$1" || no "$1" "not within 400 chars: $2 / $3"; }

# pins
eq P1 "$(sha256sum /tmp/opencode/c4link-prep2.json | cut -d' ' -f1)" a71e88719b5d8bd091aa8c5e820adfc64ed6539f0c742e56f962ac2fdeb169f1
eq P2 "$(sha256sum /tmp/opencode/c4link.json | cut -d' ' -f1)" 57b90193b82562027f997e8bd12406ccc0cc91c1d3b8c1990f1ca6f952e9f102
eq P3 "$(sha256sum plans/review-work-p6-c4-rewrite-fix3-prep-note-s24.md | cut -d' ' -f1)" 86f82d8d34d740983700dc5e0e40c4490073a2be7578909bf426a4fbbccade4b
eq P4 "$(sha256sum plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md | cut -d' ' -f1)" b16ce472a8cb5332114b757b921028d39a757ea07cb6969cf0738289af9e2fac
eq P5 "$(stat -c '%s' /tmp/opencode/c4link-prep2.json)" 88215
eq P6 "$(stat -c '%s' /tmp/opencode/c4link.json)" 88215

# F-checks
eq F1.1 "$(python3 -c "import json;d=json.load(open('/tmp/opencode/c4link-prep2.json'));print(d['scanned_files'],d['total_targets'],d['ok'],d['warn'],d['fail'],len(d['broken']))")" '2224 890 531 0 359 359'
eq F1.2 "$(python3 -c "import json;d=json.load(open('/tmp/opencode/c4link.json'));print(d['scanned_files'],d['total_targets'],d['ok'],d['warn'],d['fail'],len(d['broken']))")" '2111 890 531 0 359 359'
eq F1.3 "$(python3 -c "
import json,os,collections
d=json.load(open('/tmp/opencode/c4link-prep2.json'))
r=lambda p:p.replace('/home/node/work/memdio/','')
c=collections.Counter(os.path.dirname(r(x['path'])) for x in d['broken'])
print('|'.join(f'{v} {k}' for k,v in sorted(c.items())))")" '86 phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/plans|86 phase5-results/source-snapshot-final-s24/tree/plans|86 phase5-results/source-snapshot-s24/tree/plans|101 plans'
eq F1.4 "$(python3 -c "import json;d=json.load(open('/tmp/opencode/c4link-prep2.json'));print(sum('source-snapshot-final-s24' in x['path'] for x in d['broken']))")" 172
eq F1.5 "$(python3 -c "
import json,os
d=json.load(open('/tmp/opencode/c4link-prep2.json'))
b=[x for x in d['broken'] if os.path.dirname(x['path'])=='/home/node/work/memdio/plans']
cao=[x for x in b if '.cao-tasks/20261205-phase0-resume' in x['target']]
typo=[x for x in b if '.cao-tasks' not in x['target']]
print(len(b),len(cao),len({x['path'] for x in cao}),len({x['target'] for x in cao}),len(typo),typo[0]['target'] if typo else '')")" '101 100 8 21 1 phase3-wheel极matrix.md'

# T-checks
[ -f "$NOTE" ] || { echo "NOTE missing: $NOTE"; exit 2; }
near T1 'source-snapshot' '86.{0,80}86.{0,80}86|86 \+ 86 \+ 86|3 × 86|3 × 86|three (scanned )?(tree )?layers'
near T2 '258' '86'
near T2b '359' '101|258'
near T3 '172' 'recursi|includes|nested'
near T4a '2,111|2111' '08:56'
near T4b '2,224|2224' '09:50'
match T4c 'time-bound|time bound'
nomatch T5a 'Wrong now'
nomatch T5b 'two layers'
near T6a 're-?run|rerun' 'current|fresh'
near T7a '100' '\.cao-tasks'
near T7b '21' 'targets'
match T7c 'phase3-linux-targets\.md:320'
match T8 '531'

printf '\nfailures=%d\n' "$fail"
[ "$fail" -eq 0 ] || exit 1
```

Expected on a correct fix: all `PASS`, `failures=0`. Measured on the **unfixed** note at capture: pins
and F-checks pass; `T3`, `T4a`, `T5a`, `T5b` fail while `T2`, `T2b`, `T4b`, `T4c`, `T6a`,
`T7a–c`, `T8` pass — the pre-fix fingerprint is "two layers / 2,111 stale / 3×86 wrong". (`T1` can pass pre-fix
because the note quotes the 3×86 claim in its "Fact to verify" column and then contradicts it;
`T5a`/`T5b` are what catch the contradiction.) A fix that
keeps those claims cannot pass.

---

## 4. Limits and read-only statement

The checks read retained JSON and tracked text only. They do **not** re-run the link checker (that
would add a 2026-12-17T10:4xZ measurement and cannot validate either historical capture), do not
query GitHub, and do not decide the C4 gate. They test that the corrected prep note states the
recorded facts correctly; the gate remains BLOCKED and no route/owner is implied.

**Drift:** all values are stamped 10:38–10:44Z. A later verifier re-runs §1 before applying §2 and
records its own HEAD, UTC time and `NOTE` SHA-256.

Only this file was written. No plan, review, evidence, source or checker file was edited; no Git
mutation, no test, build, benchmark or network call. `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md`,
`plans/work-p6-c4-rewrite-fix3-prep-note-s24.md` and the review file are git-clean and hash-pinned
above. The read-only temp files used were the two already-retained `/tmp/opencode` JSON snapshots.