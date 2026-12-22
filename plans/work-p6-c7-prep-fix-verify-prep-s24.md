# P6 C7 fix4-prep fix — verification prep (s24)

**Task:** read `plans/review-work-p6-c7-fix4-prep-note-s24.md` (CHANGES_REQUESTED, 2 RCs) and prepare
the exact read-only checks a verifier runs on the corrected prep note. Two subjects only:
RC1 chronology (`247412e`, `a10cb34` 09:39:43Z, the retained `c13_runs.json`) and RC2 approval
wording (`decisions.md:63`). **Read-only; this file is the only write.**

**Capture:** 2026-12-17T10:31–10:37Z · branch `phase5-parity` · HEAD
`0eb083c806df6d4daab6f57c52421e053c8c89dd` (commit 10:30:57Z). HEAD moves in this worktree; every
value below is stamped, and the checks re-derive it rather than trusting this stamp.

**Inputs pinned at capture** (all git-clean; `git status --porcelain <path>` empty):

| Input | Size / lines | SHA-256 | Other |
|---|---|---|---|
| `decisions.md` | 30,585 B / 206 | `e0b8fdf79d1261bdeb9d9c657deb47fca20d70d06b3de097296f2e7b2c86da42` | mtime 2026-12-17T07:47:04.754Z |
| `plans/phase-plan-r4.md` | 44,420 B / 366 | `4e6f42b1c87904b62aecc7749585f8ea34b3fb7e55340de8d91820c321143fb2` | mtime 2026-12-16T12:27:45.417Z |
| `plans/phase-plan-r5.md` | 54,803 B / 375 | `5c61b795851d1ae87541dceb0a363c5bcf3aa3463e162771fa4fbc7d146f1b16` | same mtime |
| `plans/phase6-c7-deferred-plan-fix4-s24.md` | 33,957 B / 436 | `5caa3143c9e417ccef79c394c9458d463148a0e44f5d551994ab1ef8388e1ad8` | mtime 09:40:18.50Z; identical at `0bd1886`, HEAD, worktree |
| `plans/work-p6-c7-fix4-prep-note-s24.md` (artifact under correction) | 24,368 B | `93d677f60697694e83e8ede18ed71512563a402f0c082a89511de20d4b691658` | mtime 09:46:11.043Z |
| `plans/review-work-p6-c7-fix4-prep-note-s24.md` (the RCs) | 1,547 B / 12 | `8656477cdde40ee0ea0e8f7058d7b7725937fb390b3c72a2befd6877c2955a59` | mtime 10:27:50.72Z |
| `/tmp/opencode/c13_runs.json` | 146,726 B | `f42757c05254428c70c8c2540e779cfc53da850410c183524b437514bf3df8b6` | mtime 09:34:13.110487861Z |

---

## 0. How to run the checks

1. Set `NOTE` to the corrected artifact (fix in place: `plans/work-p6-c7-fix4-prep-note-s24.md`;
   new file: whatever path the fix names). Record its size and SHA-256 before checking.
2. Run the **F-checks** (§2, §4) first. They are the verifier's own ground truth and do not read
   `NOTE`; any F failure means the expected values below drifted (or the worktree moved) and the
   T-checks must not be applied until re-anchored.
3. Run the **T-checks** (§3, §5) against `NOTE`. T-checks are content requirements (present /
   absent / co-occurring within one line or paragraph), not style preferences.
4. §6 holds a copy-paste block that runs every check and exits non-zero on any failure. It writes
   nothing outside `/tmp/opencode`.

**Rule for T-checks:** a fact counts as present only where it is asserted, not where it is quoted
as a defect being reported (block quotes of the review's RC text are exempt if visibly marked as
quoted). When in doubt, the verifier reads the enclosing paragraph.

---

## 1. Why these two subjects

`plans/review-work-p6-c7-fix4-prep-note-s24.md`:

- **RC1** (line 7): the prep note's "09:42–09:45Z HEAD moved" story (`:12–15`) starts with
  `247412e` and `a10cb34` 09:39:43Z, both **before** the stated window; and `:64` calls the retained
  `/tmp/opencode/c13_runs.json` "an independent 09:35:03–09:35:45Z read" although the file's mtime is
  09:34:13Z. Required: earlier history separate from observed capture state; snapshot capture
  distinct from later inspection.
- **RC2** (line 8): `:61` records "r5 still unapproved / INFERRED" as the current fact, while
  `decisions.md:63` records USER approval of Phases 1–6 **as written in R4** and retains the Phase 1
  execution hold. Required: both, as a revision/authority question for authorized reconciliation;
  confidence label ≠ plan-revision approval ≠ execution authorization.

---

## 2. RC1 ground truth — F-checks (exact, expected values)

All commands are read-only. `%cI` is the committer date in strict ISO-8601 with offset.

**F1.1 — commit identity/timestamp of the three commits.**

```bash
git show -s --format='%H|%cI|%s' 247412e a10cb34 0bd1886 084a120 2205f8c
```

Expected (exactly five lines, in this order):

```
247412e387676cc0f71b90ed9de1ebdb94fe47e2|2026-12-17T09:33:19+00:00|wip(s24): batch queue fixes for c7/c13/c12/ledger/c4 reviews
a10cb349d3444e9e6f0ec408d0634701372550c6|2026-12-17T09:39:43+00:00|wip(s24): refill developer queue with c4 rewrite fix3 and closure audits
0bd188692aeb4c03c99bad0493457ae638bb4277|2026-12-17T09:43:34+00:00|wip(s24): checkpoint c13 acceptance fix2 and c9/c10/c15 review tasks
084a1201d1f6702dd20ba13cb3b96674a01c8042|2026-12-17T09:38:47+00:00|wip(s24): queue c3/c4/addendum fixes and review tasks
2205f8cb408a1d0a4bd6da14f6d7703e3a048379|2026-12-17T09:48:11+00:00|wip(s24): refill developer queue with phase5/6 closure audits
```

**F1.2 — order and adjacency.**

```bash
git merge-base --is-ancestor 247412e a10cb34; echo $?      # 0
git merge-base --is-ancestor a10cb34 0bd1886; echo $?      # 0
git rev-list --count 247412e..a10cb34                       # 2  (084a120, a10cb34)
git rev-list --count a10cb34..0bd1886                       # 1  (0bd1886 only)
git rev-list --count 0bd1886..HEAD                          # 14 at capture
```

**F1.3 — `247412e` does not contain the fix4 file.**

```bash
git cat-file -e 247412e:plans/phase6-c7-deferred-plan-fix4-s24.md; echo $?
```

Expected: `128` (fatal: path … exists on disk, but not in '247412e'). (The file was authored
09:35–09:38Z per fix4:16 and first committed in `a10cb34`.)

**F1.4 — the 432-line identity in `a10cb34`.**

```bash
git show a10cb34:plans/phase6-c7-deferred-plan-fix4-s24.md | wc -l -c
git show a10cb34:plans/phase6-c7-deferred-plan-fix4-s24.md | sha256sum
```

Expected: `432 33625` and `58bd5d52187e2636af6b36933c5c64769ece7cbed1fac52b3d80a498e9159427`.
This reproduces fix4's own claim (fix4:12–14).

**F1.5 — the 436-line identity at `0bd1886`, HEAD and worktree.**

```bash
git show 0bd1886:plans/phase6-c7-deferred-plan-fix4-s24.md | wc -l -c    # 436 33957
git show HEAD:plans/phase6-c7-deferred-plan-fix4-s24.md | sha256sum      # 5caa3143…e1ad8
sha256sum plans/phase6-c7-deferred-plan-fix4-s24.md                      # 5caa3143…e1ad8
git diff 0bd1886..HEAD -- plans/phase6-c7-deferred-plan-fix4-s24.md      # empty
```

**F1.6 — the only difference between the two versions is the 4-line concurrent-session note.**

```bash
git diff --numstat a10cb34 0bd1886 -- plans/phase6-c7-deferred-plan-fix4-s24.md | cut -f1,2 | tr '\t' ' '   # 4 0
git diff a10cb34 0bd1886 -- plans/phase6-c7-deferred-plan-fix4-s24.md \
  | grep '^+[^+]' | wc -l                                                        # 4
```

The four added lines are exactly fix4:12–15 (`**Concurrent-session note:** …` through
`this task ran no \`git add\` or \`commit\`…`).

**F1.7 — window arithmetic (what the RC means concretely).**

At 09:42:00Z the HEAD in force was `a10cb34` (committed 09:39:43Z; its only successor `0bd1886`
arrived 09:43:34Z, F1.2). So during the stated 09:42–09:45Z window HEAD went
`a10cb34` → `0bd1886`; `247412e` (09:33:19Z) had been superseded at 09:39:43Z and cannot be part of
"HEAD moved during the read". `0bd1886` was still HEAD at 09:45:31Z because the next commit is
`2205f8c` at 09:48:11Z (F1.1/F1.2). **PASS condition:** the corrected note separates
(a) `247412e` = fix4's own authoring/capture HEAD (09:33:19Z, historical for this prep),
(b) `a10cb34` = first commit containing fix4, HEAD at window start,
(c) `0bd1886` = HEAD observed from 09:43:34Z, and does not claim HEAD moved *from* `247412e`
*during* the 09:42–09:45Z read.

**F1.8 — retained snapshot identity and content.**

```bash
stat -c '%s %y' /tmp/opencode/c13_runs.json
sha256sum /tmp/opencode/c13_runs.json
python3 - <<'PY'
import json
d=json.load(open('/tmp/opencode/c13_runs.json'))
r=d['workflow_runs']
from collections import Counter
print(d['total_count'], len(r), Counter(x['status'] for x in r), Counter(x['conclusion'] for x in r))
print(r[0]['id'], r[0]['head_sha'], r[0]['created_at'])
print(r[-1]['id'], r[-1]['conclusion'], r[-1]['created_at'])
PY
```

Expected: `146726 2026-12-17 09:34:13.110487861 +0000`; SHA-256 `f42757c0…df8b6`;
`10 10 Counter({'queued': 9}) Counter({None: 9, 'failure': 1})`;
`50021707989 247412e387676cc0f71b90ed9de1ebdb94fe47e2 2026-12-17T09:33:28Z`;
`49016910869 failure 2026-12-12T19:34:12Z`.

**Bound:** mtime 09:34:13.110Z precedes 09:35:03Z by ~50 s, and the newest run is 09:33:28Z. The file
is a snapshot written at 09:34:13Z; it cannot be "an independent 09:35:03–09:35:45Z read", and it
cannot corroborate fix4's claimed 09:35:53Z network read (fix4:10–11), which retained no payload.
Content is merely *consistent* with any fetch after 09:33:28Z — that is not provenance.

**F1.9 — the other `247412e` chronology claim (`:51`) still reproduces.**

```bash
git show 247412e:plans/review-phase6-c7-deferred-plan-fix3-s24.md | wc -l -c   # 13 2489
git show 247412e:plans/review-phase6-c7-deferred-plan-fix3-s24.md | sha256sum  # c7acd63b…a6bf
sha256sum plans/review-phase6-c7-deferred-plan-fix3-s24.md                     # same
```

This claim is correct today; the fix must not "correct" it away. It also shows `247412e` is fix3's
review commit, reinforcing that `247412e` is an authoring HEAD, not the prep note's capture HEAD.

---

## 3. RC1 target checks — T-checks on the corrected note

| ID | Requirement (pass condition) | How to check | Fail signal |
|---|---|---|---|
| **T1.1** | `247412e` is named with 09:33:19Z and labelled as fix4's authoring/capture HEAD, explicitly not the prep note's capture HEAD. | `grep -n '247412e' "$NOTE"`; at least one hit contains `09:33:19` and one of `fix4`/`capture`/`authoring`; no hit says it was HEAD at 09:42. | 247412e listed as first step of "HEAD moved during the read". |
| **T1.2** | The absence of the fix4 file at `247412e` is stated (or the note no longer implies otherwise). | Read the paragraph(s) naming 247412e; optional command `git cat-file -e` (F1.3) cited. | Note implies the 432/436-line file existed at 247412e. |
| **T1.3** | `a10cb34` is named with 09:39:43Z as the first commit containing fix4 and as HEAD at the start of the 09:42–09:45Z window. | `grep -n 'a10cb34' "$NOTE"`; hit contains `09:39:43`. | a10cb34 presented as a mid-read move *after* 09:42 with no "window start" role. |
| **T1.4** | `0bd1886` is named with 09:43:34Z as the 436-line version and the HEAD observed in the window (still HEAD at 09:45:31Z). | `grep -n '0bd1886' "$NOTE"`; hit contains `09:43:34`; the 09:45:31 claim may stay (F1.1/F1.2 support it). | 09:45:31 claim dropped without reason, or 0bd1886 given the wrong time. |
| **T1.5** | 432 vs 436 identities: `58bd5d52…` / 432 lines and `5caa3143…` / 436 lines, with the 4-line note as the only delta. | `grep -n '58bd5d52' "$NOTE"` and `grep -n '5caa3143' "$NOTE"`. | Hashes swapped, truncated without `…`, or the delta described as substantive. |
| **T1.6** | The retained snapshot is labelled "written 09:34:13Z" (or `mtime 09:34:13Z`) and is **not** called an independent 09:35:03–09:35:45Z read. | `grep -n 'c13_runs.json' "$NOTE"`; every hit that gives a capture time gives 09:34:13. | Hit still says `independent 09:35:03` or `09:35:45`. |
| **T1.7** | Snapshot content is scoped to the snapshot: `total_count=10`, 9 queued, 1 completed/failure `49016910869` at 2026-12-12T19:34:12Z, newest `50021707989`/`247412e` 09:33:28Z. | Read the parity-snapshot row (`:64` today) and §3 risk 5. | Counts presented as a live/current API state. |
| **T1.8** | fix4's 09:35:53Z read is attributed to fix4 (no retained response), distinct from the 09:34:13Z snapshot. | `grep -n '09:35:53' "$NOTE"`; hit must not tie it to `c13_runs.json`. | The snapshot is offered as proof that fix4's read happened. |
| **T1.9** | No remaining "independent … snapshot for corroboration" claim (`:244` today). | `grep -n 'Independent read-only parity API snapshot' "$NOTE"` → no match, or the line now carries `09:34:13`. | Unqualified "independent" retained. |

---

## 4. RC2 ground truth — F-checks (exact, expected values)

**F2.1 — the approval line is byte-stable.**

```bash
sed -n '63p' decisions.md
sed -n '63p' decisions.md | sha256sum        # 9651562c1cc6b6cbc70829b9a750c9a93c51e85c2a56adbd2a43b9a89b04206b
sed -n '63p' decisions.md | wc -c            # 215 (212 characters + newline; 1 em dash = 3 bytes)
sha256sum decisions.md                       # e0b8fdf7…6da42 (whole file, 206 lines)
```

Expected text (exact; ASCII hyphens in `1-6`, one em dash U+2014, backticks around the path):

```
- **Phases 1-6 — APPROVED by USER** as written in `plans/phase-plan-r4.md` (Phases 1-6 remain INFERRED where marked). Next: E6 runbook final re-review, then **HOLD for explicit user go before Phase 1 execution**.
```

**F2.2 — the approval sits in the explicit user-rulings block.**

```bash
sed -n '58p' decisions.md     # ## USER RULINGS — 2026-12-11 (session 4, explicit)
```

**F2.3 — uniqueness and absence of a later R5 approval.**

```bash
grep -c 'Phases 1-6 — APPROVED by USER' decisions.md   # 1
grep -n 'phase-plan-r4' decisions.md                   # 63: only hit
grep -n 'phase-plan-r5' decisions.md                   # no match; rc 1
grep -n 'Revision 5\|R5' decisions.md                  # no plan-approval hit (only unrelated text if any)
```

**F2.4 — R5's self-label is byte-identical to R4's boilerplate.**

```bash
sed -n '15p' plans/phase-plan-r5.md | sha256sum   # 1f81014e444b798bae9047153a7efb7550e80de5eec0f9eb2887a0040fb8e39f
sed -n '12p' plans/phase-plan-r4.md | sha256sum   # 1f81014e…fb8e39f (identical)
diff <(sed -n '15p' plans/phase-plan-r5.md) <(sed -n '12p' plans/phase-plan-r4.md); echo $?   # 0
```

Text: `**Reviewed by:** the two R2 reviews, the P1 evidence audit, R7, R9, R11. This document
remains **unapproved** until the user accepts it. **Phases 1–6 remain INFERRED and unapproved.**`
(note the en dash `1–6` here, versus the ASCII `1-6` in `decisions.md:63` — do not normalise).

**F2.5 — R5 is a status-only supersession of R4.**

```bash
sed -n '4p;12p' plans/phase-plan-r5.md
```

Expected: `R5 copies R4 verbatim except for the stale status claims below` (r5:4) and
`**Supersedes:** ``plans/phase-plan-r4.md`` (kept untouched; R5 corrects only its stale status
claims …)` (r5:12).

**F2.6 — the approval categories are distinct and separately dated.**

| Object | Line(s) | Exact scope |
|---|---|---|
| Plan-revision approval | `decisions.md:63` | Phases 1–6 **as written in `plans/phase-plan-r4.md`**; Phase 1 execution **HOLD** |
| Push/tag/release | `decisions.md:62` | NOT AUTHORIZED (2026-12-11); later narrowed by D-011 for the `phase2-python-ci` push only (`:87–89`) |
| E6 execution | `decisions.md:73–75` | four E6 gate runs on remote hosts, under the approved runbook (2026-12-11) |
| Release cut | `decisions.md:78–86` | evidence commit, both `phase0` pushes, tag `v0.2.0`, GitHub Release; limited to those 2026-12-11 acts |

**F2.7 — confidence labels are not the approval question.** The plan's confidence labels are
per-phase (e.g. r5:44, r5:62) and orthogonal to `decisions.md:63`. A `LOW`/`HIGH` label must never be
cited as evidence for or against approval.

**F2.8 — no later `decisions.md` entry reconciles R4→R5.** Verified by F2.3 (`grep phase-plan-r5` →
no match). Whether the R4 approval carries to R5's status-only revision is therefore **undecided in
the record** and is a user/authorized-actor question, not something the prep note may assert.

---

## 5. RC2 target checks — T-checks on the corrected note

| ID | Requirement (pass condition) | How to check | Fail signal |
|---|---|---|---|
| **T2.1** | `decisions.md:63` is quoted with its exact words: `Phases 1-6` (ASCII), `APPROVED by USER`, `as written in \`plans/phase-plan-r4.md\``, the `remain INFERRED where marked` parenthetical, and the `HOLD for explicit user go before Phase 1 execution` clause. | `grep -n 'Phases 1-6' "$NOTE"`; the hit(s) must contain `decisions.md:63`/`L63`, `phase-plan-r4.md`, `APPROVED`, `HOLD`. | ASCII hyphen silently replaced by en dash in the quoted ruling; HOLD clause omitted. |
| **T2.2** | The approval's provenance is stated: USER RULINGS block, 2026-12-11, session 4 (`decisions.md:58`). | Same paragraph as T2.1. | Approval presented as undated or as a later act. |
| **T2.3** | R5's self-label is quoted from `r5:15` (and `r4:12` noted as identical), keeping the en dash in `Phases 1–6` and the words `unapproved` / `INFERRED`. | `grep -n 'r5:15\|r5 L15' "$NOTE"`; hit contains `1–6` and `INFERRED`. | Quote attributed to `decisions.md`; r5:15/r4:12 identity dropped. |
| **T2.4** | The two are presented as a revision/authority question for authorized reconciliation — not as a settled "R5 is unapproved" fact and not as "R5 is approved". | Within 400 characters of `decisions.md:63` **and** of `r5:15`, the text contains `reconcil`/`authority`/`revision`. | Either unqualified conclusion appears as the current fact. |
| **T2.5** | R5's status-only nature is stated with its basis: `r5:4` ("copies R4 verbatim except for the stale status claims") and `r5:12` (supersedes R4; "corrects only its stale status claims"). | `grep -n 'r5:4\|r5:12' "$NOTE"`; hits contain `verbatim`/`status claims` and `supersedes`. | R5 described as substantive plan change or as a fresh unapproved plan. |
| **T2.6** | The absence of any `decisions.md` entry naming `plans/phase-plan-r5.md` is stated as the evidence that the R4→R5 question is open. | Within 400 characters of `phase-plan-r5`/`R5`: `(no|not|never) … (entry|approval|record|named|mentioned)`. | Note claims a recorded R5 approval, or a recorded rejection. |
| **T2.7** | The four approval/authorization objects stay distinct (F2.6): plan revision `:63`; push/tag/release `:62`; E6 execution D-009 `:73–75`; release cut `:78–86` (and D-011 `:87–89` for the `phase2-python-ci` push only). | Read the approval section; all four refs present, none merged into "the plan is approved to execute". | "Approved" used to imply execution authorization or release authorization. |
| **T2.8** | The Phase 1 execution HOLD is retained, not lifted or declared satisfied. | `grep -n 'HOLD' "$NOTE"`; hit ties to `decisions.md:63`. | HOLD described as historical/lifted. |
| **T2.9** | The `:102` row (release-cut approval limited to the 2026-12-11 acts) is not rewritten into a general future authorization. | Read the row; compare with F2.6 row 4. | "release-cut approval" generalised. |
| **T2.10** | No new approval is inferred and no `decisions.md`/plan edit is proposed as done by this prep. | Read the closing mode note; `git status --porcelain decisions.md` empty (F2.1 whole-file hash unchanged). | The note claims the reconciliation is settled by itself. |

---

## 6. Copy-paste check block (read-only; exits non-zero on failure)

```bash
set -u
cd "$(git rev-parse --show-toplevel)" || exit 2
NOTE="${NOTE:-plans/work-p6-c7-fix4-prep-note-s24.md}"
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

# ---- pins (stop if the inputs moved) ----
eq P1 "$(sha256sum decisions.md | cut -d' ' -f1)" e0b8fdf79d1261bdeb9d9c657deb47fca20d70d06b3de097296f2e7b2c86da42
eq P2 "$(sha256sum plans/phase-plan-r4.md | cut -d' ' -f1)" 4e6f42b1c87904b62aecc7749585f8ea34b3fb7e55340de8d91820c321143fb2
eq P3 "$(sha256sum plans/phase-plan-r5.md | cut -d' ' -f1)" 5c61b795851d1ae87541dceb0a363c5bcf3aa3463e162771fa4fbc7d146f1b16
eq P4 "$(sha256sum plans/phase6-c7-deferred-plan-fix4-s24.md | cut -d' ' -f1)" 5caa3143c9e417ccef79c394c9458d463148a0e44f5d551994ab1ef8388e1ad8
eq P5 "$(sha256sum /tmp/opencode/c13_runs.json | cut -d' ' -f1)" f42757c05254428c70c8c2540e779cfc53da850410c183524b437514bf3df8b6
eq P6 "$(sha256sum plans/review-work-p6-c7-fix4-prep-note-s24.md | cut -d' ' -f1)" 8656477cdde40ee0ea0e8f7058d7b7725937fb390b3c72a2befd6877c2955a59

# ---- RC1 ground truth ----
eq F1.1a "$(git show -s --format='%H|%cI|%s' 247412e)" '247412e387676cc0f71b90ed9de1ebdb94fe47e2|2026-12-17T09:33:19+00:00|wip(s24): batch queue fixes for c7/c13/c12/ledger/c4 reviews'
eq F1.1b "$(git show -s --format='%H|%cI' a10cb34)" 'a10cb349d3444e9e6f0ec408d0634701372550c6|2026-12-17T09:39:43+00:00'
eq F1.1c "$(git show -s --format='%H|%cI' 0bd1886)" '0bd188692aeb4c03c99bad0493457ae638bb4277|2026-12-17T09:43:34+00:00'
eq F1.2a "$(git rev-list --count 247412e..a10cb34)" 2
eq F1.2b "$(git rev-list --count a10cb34..0bd1886)" 1
git cat-file -e 247412e:plans/phase6-c7-deferred-plan-fix4-s24.md 2>/dev/null; eq F1.3 "$?" 128
eq F1.4a "$(git show a10cb34:plans/phase6-c7-deferred-plan-fix4-s24.md | wc -l -c | awk '{print $1, $2}')" '432 33625'
eq F1.4b "$(git show a10cb34:plans/phase6-c7-deferred-plan-fix4-s24.md | sha256sum | cut -d' ' -f1)" 58bd5d52187e2636af6b36933c5c64769ece7cbed1fac52b3d80a498e9159427
eq F1.5a "$(git show 0bd1886:plans/phase6-c7-deferred-plan-fix4-s24.md | wc -l -c | awk '{print $1, $2}')" '436 33957'
eq F1.5b "$(git show 0bd1886:plans/phase6-c7-deferred-plan-fix4-s24.md | sha256sum | cut -d' ' -f1)" 5caa3143c9e417ccef79c394c9458d463148a0e44f5d551994ab1ef8388e1ad8
eq F1.6 "$(git diff --numstat a10cb34 0bd1886 -- plans/phase6-c7-deferred-plan-fix4-s24.md | cut -f1,2 | tr '\t' ' ')" '4 0'
eq F1.8a "$(stat -c '%s' /tmp/opencode/c13_runs.json)" 146726
eq F1.8b "$(python3 -c "import json;d=json.load(open('/tmp/opencode/c13_runs.json'));print(d['total_count'],len(d['workflow_runs']))")" '10 10'
eq F1.9 "$(git show 247412e:plans/review-phase6-c7-deferred-plan-fix3-s24.md | sha256sum | cut -d' ' -f1)" c7acd63b7d65bd2ca0a6df6cbe1363c2c9f1ec9cc66bcc3287e1f19ab563a6bf
```

If any `P*` or `F*` line fails, stop: re-anchor (the worktree moved) and do not score the T-checks.

```bash
# ---- RC1 target checks (run only after all pins/F-checks pass) ----
[ -f "$NOTE" ] || { echo "NOTE missing: $NOTE"; exit 2; }
near T1.1  '247412e' '09:33:19'
near T1.2  '247412e' 'not in|absent|not contained|does not exist|first committed|first appears|authored|written 09:3'
near T1.3  'a10cb34' '09:39:43'
near T1.4  '0bd1886' '09:43:34'
match T1.5a '58bd5d52'
match T1.5b '5caa3143'
nomatch T1.6a 'independent 09:35:03'
near T1.6b 'c13_runs\.json' '09:34:13'
near T1.7  'total_count' '10'
nomatch T1.9 'Independent read-only parity API snapshot'

# ---- RC2 target checks ----
near T2.1a 'decisions\.md:63' 'HOLD for explicit user go'
match T2.1b 'Phases 1-6 — APPROVED by USER'
match T2.1c 'phase-plan-r4\.md'
near T2.2  'decisions\.md:63' '2026-12-11'
match T2.3a 'r5:15|r5 L15|r5 line 15'
near T2.3b 'r5:15|r5 L15|r5 line 15' 'INFERRED'
near T2.4a 'decisions\.md:63' 'reconcil|authority|revision'
near T2.4b 'r5:15|r5 L15|r5 line 15' 'reconcil|authority|revision'
near T2.5  'r5:1?2|r5:4' 'status'
near T2.6  'phase-plan-r5|R5' '(no|No|not|never)[^.]{0,60}(entry|approval|approve|record|named|mentioned)'
match T2.7a 'D-009|:73'
match T2.7b ':78|78–86'
near T2.8  'HOLD' 'decisions\.md:63|:63'
git diff --quiet -- decisions.md && ok T2.10 || no T2.10 'decisions.md dirty'

printf '\nfailures=%d\n' "$fail"
[ "$fail" -eq 0 ] || exit 1
```

Expected result on a correct fix: every line `PASS`, `failures=0`, exit 0. Measured on the
**unfixed** note at capture: all `P`/`F` lines pass, `T1.1`, `T1.3`, `T1.4`, `T1.7`, `T2.3a/b`,
`T2.7a/b` and `T2.10` pass (those facts are already present), and **`T1.2`, `T1.6a`, `T1.6b`,
`T1.9`, `T2.1a`, `T2.1b`, `T2.2`, `T2.4a`, `T2.4b`, `T2.5`, `T2.6`, `T2.8` fail** — the pre-fix
fingerprint (12 failures). A fix that leaves that set unchanged has not addressed the RCs; a fix
that passes everything has.

---

## 7. Interpretation, non-goals and limits

| Check result | Meaning |
|---|---|
| `P*` fails | An input moved. Re-anchor: `git log --oneline -3`, `sha256sum` the input, and update the expected value **only** with a new capture stamp. |
| `F1.1`–`F1.9` fail | History or the retained snapshot changed (`rebase`, amend, new commit reusing a path). Treat every T-check as unanchored. |
| `F2.1` fails | `decisions.md` changed: stop; the approval wording must be re-read before any RC2 verdict. |
| `T1.6a`/`T1.9` fail | The unsupported "independent 09:35:03–09:35:45Z" provenance is still asserted. |
| `T2.1a`/`T2.3a` fail | The approval or the R5 self-label is missing; RC2 is not addressed. |
| `T2.4` fails | Both facts are present but still not framed as a revision/authority question — the RC's actual demand. |

**These checks do not decide the substantive question.** Whether the 2026-12-11 approval of
"Phases 1-6 as written in `plans/phase-plan-r4.md`" extends to R5's status-only revision is a
user/authorized-actor determination. The checks only require the corrected note to (a) state both
recorded facts exactly, (b) keep confidence label, plan-revision approval and execution
authorization distinct, and (c) present the reconciliation as open.

They also do **not**: re-query the GitHub API (network is not used), prove that fix4's claimed
09:35:53Z read happened (no response was retained), or upgrade a file mtime into provenance. A file
mtime is evidence of the last local write, nothing more; `c13_runs.json` is corroboration of *content
at or after 09:33:28Z*, not of *who fetched it when*.

**Drift discipline:** all expected values are stamped 2026-12-17T10:31–10:37Z at HEAD `0eb083c`. The
worktree is shared and HEAD moves; a later verifier must re-derive F1.1–F1.9 before applying
T-checks, and must record its own HEAD, UTC time and the corrected file's SHA-256 in its report.

---

## 8. Read-only confirmation

Only this file was written. No source, plan, review, decision, evidence or workflow file was
edited; `decisions.md`, `plans/phase-plan-r4.md`, `plans/phase-plan-r5.md`,
`plans/phase6-c7-deferred-plan-fix4-s24.md`, `plans/work-p6-c7-fix4-prep-note-s24.md` and
`plans/review-work-p6-c7-fix4-prep-note-s24.md` are git-clean and hash-identical to the pins above.
No Git mutation, no commit, no network call, no test, build or benchmark. `/tmp/opencode` was used
only for the retained snapshot already present and for no new artifact.

*Read-only prep; this document proposes no fix wording and makes no verdict on the corrected note.*