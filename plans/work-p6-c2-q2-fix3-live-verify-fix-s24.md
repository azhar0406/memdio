# P6 C2 Q2 fix3 live-verify — FIX (session 24)

**Task:** resolve the three required changes of
`plans/review-work-p6-c2-q2-fix3-live-verify-s24.md` (CHANGES_REQUESTED) against
`plans/work-p6-c2-q2-fix3-live-verify-s24.md`, plus the non-blocking terminology note. RC1 —
D-006 is absent from `memdio-issues.md`. RC2 — the file counts are wrong, internally repeated and
stale. RC3 — the "37 tracked lines / 15 files" sentence misstates the options document's content.
**Mode:** READ-ONLY. This file is the only write. No source, tracker, plan, decision or evidence file
was edited; no `git add`/`commit`/`push`/`tag`/move; no benchmark; no network. Scratch output went to
`/tmp/opencode/` only.
**Capture:** 2026-12-17T10:08:45–10:09:40Z · branch `phase5-parity` · HEAD `df57c105` (the shared
worktree adds Markdown files continuously — every count below is therefore quoted with its own
timestamp, and none is offered as a standing fact).
**Supersedes:** `plans/work-p6-c2-q2-fix3-live-verify-s24.md` §1 row 3, §2's two file counts, §3's
drift paragraph and its "no drift / factually accurate" conclusion. §1's size, CRC and link results
are re-verified and kept, with their timestamps; §4 is restated because it depended on the removed
"no drift" claim.

---

## 0. What the review required, and where it is fixed

| RC | Requirement | Fix |
|---|---|---|
| **RC1** | The doc claims `grep -i "D-006"` confirmed presence in `memdio-issues.md`; it returns 0 matches (exit 1). D-006 appears in `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md:214` (rationale), not in the issues file. Correct the claim or name the file actually searched. | §1 row 3: corrected to **ABSENT** from `memdio-issues.md` (0 matches, rc 1), with the file that does carry D-006 named (`decisions.md:44`, cited at fix3 `:214/:215/:221/:249`); the earlier ✅ is withdrawn. |
| **RC2** | "Tracked scope: 2,254 files" and "Working-tree scope: 2,254 files" are implausible as printed, stale, and untimestamped; a live parser run gives 2,275 in both scopes and `git ls-files '*.md'` gives 2,269; the options document records 281/2015 at 08:20Z. State the capture time and the actual counts, or label them historical. | §2: the identical-value premise is corrected (the two scopes are nested, so equality is normal), the count predicate is identified, the **live counts at 10:08:50Z and 10:09:33Z** are given, the 2,254 and 281/2,015 figures are labelled **historical with their times**, and the 281 → ~2,275 jump is explained by the 08:28:07Z commit that added the committed snapshot trees. |
| **RC3** | "37 tracked lines / 15 files … were not present in the fix3 version" misstates it: the options document carries 38/15 (working tree) and retains 37/15 explicitly as a historical capture. | §3 rows 1–3: corrected — fix3 carries **38/15 at 08:20:43Z** (`:36–37`, `:21`), **33/14 index & HEAD** (`:41–42`) and names **37/15 only as fix2's withdrawn figure** (`:21`, `:91`); the work file's "not present" sentence is withdrawn. |
| Note | "la-plan" (`:37,:40,:41`) is undefined; the document under review is an options document. | §4: term retired; the object is named by path and genre, and the ambiguity with the earlier options document is spelled out. |
| Note | Drift analysis too thin: it must compare 38/15, 33/14 and the 20-edit footprint. | §3: full drift table with every figure re-measured live, plus the reproduced/unchanged rows and the one expected append-only growth. |

---

## 1. Corrected fact audit (replaces §1 of the live-verify doc)

| Claim about `memdio-issues.md` | Live finding (10:08:45–10:09:40Z) | Verdict |
|---|---|---|
| Size = 376 B | `stat -c %s memdio-issues.md` → **376**; the file is 4 lines | ✅ (unchanged since 2026-12-16T12:27:45Z) |
| Open CRC item present | `grep -ci CRC memdio-issues.md` → **1** (line 3: `memdio decode 35087515` … "CRC mismatch", "Not a blocker; flagged for a future store-integrity check") | ✅ |
| **D-006 reference present** | `grep -c -i 'D-006' memdio-issues.md` → **0**, `grep` rc **1** | ❌ **wrong in the live-verify doc** → corrected below |
| Zero inbound Markdown links | parser run at 10:08:50Z: `scope=tracked files=2282 inbound_targets=0`, `scope=working-tree files=2284 inbound_targets=0`, `parser_rc=0` | ✅ (counts are capture-time, §2) |

**RC1, corrected.** D-006 is **not** in `memdio-issues.md`. What actually exists:

- `decisions.md:44–49` — `## D-006 — Session 4: pending-item round, root .md cleanup, fleet deploy`:
  "9 superseded root artifacts moved (not deleted) to `docs/history/artifacts-2026-12-11/`".
- `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md:214` (Option A row: "consistent with D-006,
  which archives **superseded** artifacts"), `:215` (Option B row: "invites D-006 misapplication"),
  `:221` ("It is not superseded or static, so D-006 gives no basis to archive it") and `:249`
  (rationale recital).

So the correct statement is: *the D-006 ruling lives in `decisions.md` and is cited by the options
document, and it is absent from the issues file* — which is consistent with the recommendation (the
file is a live tracker, D-006 only archives superseded artefacts). The live-verify doc's ✅ asserted
the opposite kind of fact (a match inside `memdio-issues.md`) and had no support. Nothing about the
options document's own claim changes: fix3 never says D-006 appears in `memdio-issues.md`.

**Positive control re-run** (proves the zero is not parser blindness): `LINK_TARGET=decisions.md`
returned **8** inbound links in both scopes (`parser_rc=1`), e.g.
`plans/release-cut-workflow.md:18 -> ../decisions.md#L6`. fix3 recorded 1 such link at 08:21Z; the
count is a capture-time value like every other, and the parser still detects real links.

---

## 2. Link-scope file counts (RC2)

### 2.1 The predicate, and why the two scopes can be equal

`/tmp/opencode/c2q2fix3/links.py:66` builds its tracked set with
`git ls-files -z -- '*.md'`; `git ls-files '*.md'` is **the same pathspec**, so the two commands must
return the same number at the same instant. The working-tree set is `ROOT.rglob('*.md')` minus
`.git`, `node_modules` and dot-directories (`:69–71`), and the tracked set is a **subset** of it.
Therefore:

- identical tracked/working-tree counts are **normal** when no Markdown file is untracked
  (the live-verify doc printed 2,254/2,254 in that situation, so the review's "implausible" premise
  is not itself a defect — the defect is that the number was stale and carried no timestamp or
  predicate);
- the review's own pair — parser 2,275 in both scopes vs `git ls-files '*.md'` 2,269 — **cannot be a
  scope difference**: same predicate, so the 6-file gap is elapsed time between the two runs. This
  fix measured both back to back at 10:09:33Z: `git ls-files '*.md'` = **2,282** and the parser's own
  predicate (`git ls-files -z -- '*.md'`) = **2,282**.

### 2.2 Measured counts, each with its own timestamp

| Source | Time (UTC) | Tracked `*.md` | Working-tree `*.md` | Note |
|---|---|---:|---:|---|
| options document (fix3) | 2026-12-17T08:20:43Z | **281** | **2,015** | before the 08:28:07Z commit; the 2,015 − 281 = 1,734 gap was untracked Markdown, the bulk of it the snapshot copies |
| live-verify doc (under review) | 2026-12-17T10:00:24Z (file mtime) | 2,254 (claim) | 2,254 (claim) | **no timestamp, no predicate, not reproducible now** — corrected to "historical, unverified capture" |
| review's independent run | ~2026-12-17T10:07Z | 2,275 | 2,275 | and `git ls-files '*.md'` 2,269 seconds later (timing) |
| **this fix** | **2026-12-17T10:08:50Z** | **2,282** | **2,284** (2 untracked `*.md`) | parser `parser_rc=0`, 0 inbound targets |
| **this fix** | **2026-12-17T10:09:33Z** | **2,282** | **2,286** (4 untracked `*.md`) | `find`-based working-tree count; +2 in 43 s |

The link result is unaffected: **0 inbound targets** in both scopes at every one of these captures.

### 2.3 Why 281 became ~2,275 — one commit, not a measurement error

The `wip(s24)` commit **`dfdef82` (2026-12-17 08:28:07 +0000)** — "preserve session 24 work, final
snapshot evidence and phase6 prep plans" — is the first commit touching
`phase5-results/source-snapshot-final-s24/tree/plans/phase-plan.md`, i.e. it committed the
`source-snapshot-s24` / `source-snapshot-final-s24` tree copies. **1,391** of the 2,282 tracked
`*.md` files now live under `phase5-results/source-snapshot*`. That single commit explains the
281 → >2,200 jump between the options document's 08:20Z capture and every later capture. It also
means the "tracked" scope is no longer a proxy for "live project Markdown" — a caveat the options
document should carry when it quotes 281/2,015.

---

## 3. Drift analysis (replaces §3 of the live-verify doc)

### 3.1 What the options document actually says (RC3)

| Location in `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` | Content |
|---|---|
| `:21` (closure map) | "**§1** (38/15 working tree at 08:20:43Z; 33/14 index & HEAD; **37/15 labelled historical**)" |
| `:36–37` | the working-tree rows: "**38 lines**" / "**15 files**", captured 08:20:43Z (re-checked 08:22:02Z: 38) |
| `:41–42` | the index and HEAD rows: "**33 lines / 14 files**", captured 08:22:02Z |
| `:49` | "The earlier '37' in fix2 was a genuine capture at 08:12Z, one entry before that line" |
| `:91` | "fix2 §1 said the 37/15 figure was 'the reproducible reference figure for Q2' … Both statements are withdrawn" |
| `:79–81` | the 15-file split: 5 active files / **20** lines, `status.md` / **5** lines, 9 historical files / **13** lines; total 15 files / 38 lines |

So: the options document carries **38/15 as its own working-tree capture**, labels it with its
timestamp, carries **33/14 for index and HEAD**, and keeps **37/15 only as fix2's withdrawn
historical figure**. The live-verify doc's sentence — "The '37 tracked lines / 15 files' … were not
present in the fix3 version, which instead focuses on the 376 B stat" — is **false on both counts**
(37/15 *is* mentioned, as history at `:21`/`:91`; and fix3's §1–§2 are about reference counts, not
"instead" only the stat). Withdrawn in §3.3 below.

### 3.2 Live re-measurement of every load-bearing figure

| Figure | Options doc (capture) | Live at 10:09:33Z | Verdict |
|---|---|---|---|
| `git grep -n memdio-issues` piped to `wc -l` (working tree, tracked) | 38 (08:20:43Z) | **1,050** | **moved** — 508 of the 1,050 are inside `phase5-results/source-snapshot*`; outside the snapshots it is **542 lines** in **102 files**, and new session-24 Q2 documents (not present at 08:20) supply most of the rest |
| `git grep -l memdio-issues` piped to `wc -l` | 15 | **240** | **moved** (same cause: 138 of the 240 are snapshot copies) |
| `git grep --cached` / `git grep HEAD` | 33 / 14 | **1,050 / 240** (both) | **moved** — the snapshot trees are committed, so index and HEAD now equal the working tree |
| The **15-file set** of fix3 `:79–81`, summed live | 38 = 20 + 5 + 13 | **41 = 20 + 8 + 13** | the three classes are reproduced exactly except `status.md` 5 → **8** (append-only growth, which fix3 `:54–56` predicts) |
| **20 active instruction lines in 5 planning files** | 20 | **20**: `phase6-execution-plan.md` 7, `phase6-docs-consolidation-plan.md` 5, `phase6-consolidation-dryrun.md` 3, `phase6-chunk-precheck.md` 3, `phase6-docs-merge-map.md` 2 | **unchanged — reproduced** |
| 13 historical/review lines in 9 files | 13 | **13**: phase-plan-r3 2, -r4 1, -r5 1, phase6-stale-claims 2, review-phase6-consolidation 2, review-phase-plan-r4-staleness 2, review-r11 1, review-r12 1, review-phase6-chunk-precheck 1 | **unchanged — reproduced** |
| `memdio-issues.md` size / CRC / inbound links | 376 B / 1 / 0 | 376 B / 1 / 0 | **unchanged — reproduced** |

Consequence for the recommendation: the **load-bearing** figures survive — 0 inbound links, 376 B,
one open CRC item, **20 active instruction lines across 5 planning files** under Option B, and 13
historical lines that need no edit. The raw grep totals (38/15, 33/14) are **capture-time values of a
scope that has since been inflated by committed evidence snapshots**, exactly as the options document
says they are (`:54–56`: "None of these is 'current' or indefinitely reproducible"). Any restatement
of the reference footprint should be scoped **excluding `phase5-results/**`** and re-timestamped.

### 3.3 Corrections to the live-verify doc, sentence by sentence

| Live-verify location | Defect | Correction |
|---|---|---|
| `:15` "D-006 reference present — `grep -i "D-006"` confirmed presence ✅" | false: 0 matches in `memdio-issues.md`, rc 1 | §1: ABSENT; D-006 lives in `decisions.md:44` and is cited by fix3 `:214/:215/:221/:249` |
| `:25–26` "Tracked scope: 2,254 … Working-tree scope: 2,254" | untimestamped, stale, no predicate; presented as live | §2: historical/unverified; live 2,282 tracked / 2,284 working-tree at 10:08:50Z, 2,286 at 10:09:33Z; predicate named |
| `:41` "'37 tracked lines / 15 files' … were not present in the fix3 version" | misstates fix3, conflates fix2's historical 37/15 with fix3's refreshed 38/15 | §3.1: fix3 carries 38/15 (08:20:43Z), 33/14 (index/HEAD) and names 37/15 only as fix2's withdrawn figure |
| `:37,40,41` "la-plan" | undefined, and wrong genre | §4: retired; named by path as the options document |
| `:40` "No drift detected" / `:47` "factually accurate … No drift found" | overbroad: three facts were checked, none of the counts | §3.2: drift table; verdict is "claims accurate as timestamped captures, counts now far out of date for the reasons given" |

---

## 4. Terminology note (non-blocking item)

"la-plan" is retired. In this fix and in any restatement:

- **the options document** = `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` (fix3). Its own
  title (`:1`) and verdict line (`:10`) call it an **options document** and a **recommendation, not a
  ruling**; it is not a plan, and Q2 remains an open user decision.
- **the earlier options document** = `plans/phase6-c2-q2-memdio-issues-options-fix2-s24.md` (fix2) and
  before it `…-options-s24.md`. The live-verify doc's "original (non-fix) la-plan" meant the
  pre-fix options document; that is the only reading under which its 37/15 remark is even
  intelligible, and even then the figure is fix2's, not the original's.

No plan is created or amended by this terminology change; it is a naming correction inside this
report only.

---

## 5. Verdict

The options document's substantive claims reproduce: **376 B, one open CRC item, zero inbound
Markdown links in both scopes, 20 active instruction lines in 5 planning files, 13 historical lines,
and D-006 correctly applied from `decisions.md`** — all with the capture-time qualifications it
already states. The live-verify document's three defects are corrected here: D-006 was wrongly
marked present (it is absent), the file counts were stale and untimestamped (now given live and as
history), and its "37/15 not present in fix3" sentence is withdrawn. Its "no drift" conclusion is
withdrawn and replaced by §3.2. Nothing in this fix changes the Q2 disposition: **Option A stays a
recommendation, not an authorization, and Q2 remains an open user decision.**

---

## 6. Exact read-only commands used

```bash
cd /home/node/work/memdio
# RC1
grep -c -i 'D-006' memdio-issues.md                    # 0, rc 1
grep -n 'D-006' plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md
sed -n '44,49p' decisions.md
# RC1 supporting facts
stat -c '%s %n' memdio-issues.md; grep -ci CRC memdio-issues.md; cat -n memdio-issues.md
# RC2 (same predicate measured twice; then the wider tree)
git ls-files '*.md' | wc -l
git ls-files -z -- '*.md' | tr -cd '\0' | wc -c
find . -name '*.md' -not -path './.git/*' -not -path './node_modules/*' -not -path './.*/*' | wc -l
git ls-files --others --exclude-standard -- '*.md' | wc -l
.venv/bin/python /tmp/opencode/c2q2fix3/links.py
LINK_TARGET=decisions.md .venv/bin/python /tmp/opencode/c2q2fix3/links.py
# RC3 (per-file reference counts)
git grep -c memdio-issues -- plans/phase6-execution-plan.md plans/phase6-docs-consolidation-plan.md \
  plans/phase6-consolidation-dryrun.md plans/phase6-chunk-precheck.md plans/phase6-docs-merge-map.md \
  status.md plans/phase-plan-r3.md plans/phase-plan-r4.md plans/phase-plan-r5.md \
  plans/phase6-stale-claims-20261212.md plans/review-phase6-consolidation-20261212.md \
  plans/review-phase-plan-r4-staleness-20261212.md plans/review-r11-phase-plan-r3.md \
  plans/review-r12-phase-plan-r4.md plans/review-phase6-chunk-precheck-20261212.md
git grep -n memdio-issues | wc -l; git grep -l memdio-issues | wc -l
git grep -n memdio-issues -- 'phase5-results/*' | wc -l
git grep -n memdio-issues -- ':!phase5-results/*' | wc -l
git log --format='%h %ad %s' --date=iso -1 -- phase5-results/source-snapshot-final-s24/tree/plans/phase-plan.md
git ls-files '*.md' | grep -c '^phase5-results/source-snapshot'
git status --porcelain -- memdio-issues.md
```

## 7. Limits

- Every count is a **capture-time measurement in a worktree that is still being written as this file
  is written** (2,284 → 2,286 working-tree Markdown files in 43 seconds). None is a standing fact;
  quotes must carry the timestamp and the predicate.
- Historical values (fix3's 08:20:43Z/08:22:02Z figures, the live-verify doc's 2,254, the review's
  2,275/2,269) were not re-runnable at their own times; they are reported as recorded, and only the
  figures stamped in §2.2 were measured by this fix.
- No test, checker, tracker or plan was run beyond the read-only link parser and `git grep`/`ls-files`
  reads; no status is promoted and no option is authorized.

*Read-only; only this file was written. No source, tracker, plan or decision edit, and no Git
mutation.*
