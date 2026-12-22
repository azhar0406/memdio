# P6 release checklist — claim verification B (s26)

**Task:** verify the claims in `plans/phase6-release-checklist.md` against live files.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision, fixture or review file was edited, created, moved or deleted; no Git mutation; no test,
build or benchmark; no network. Commands wrote their output to `/tmp`; the link checker was also run
on a read-only export of commit `c1ec536` extracted under `/tmp` (outside the repo) to test the
checklist's own baseline.
**Capture:** 2026-12-17T15:04–15:06Z (UTC from `date -u`). **Repo:** `/home/node/work/memdio`, branch
`phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs
from HEAD only by ` M status.md`.

**Citations.** `chk :N` = `plans/phase6-release-checklist.md`; `dec :N` = `decisions.md`; `r5 :N` =
`plans/phase-plan-r5.md`; `plan :N` = `plans/phase6-execution-plan.md`; `prep :N` =
`plans/phase6-c3-prep-s23.md`; `c3 :N` = `plans/phase6-c3-execution-checklist-s24.md`; `wf :N` =
`plans/release-cut-workflow.md`; `ops :N` = `plans/phase6-ops-docs.md`; `st :N` = `status.md`.

---

## 0. Bottom line

**The checklist's release machinery — user gates, tag shape, release shape, PyPI default — matches the
record, but four operative blocks are wrong as written: the C7 deferral reason, the link-check
baseline, the archive move, and the release-asset example.** Of 25 checkable claims, 10 hold, 6 are
partial, 7 are wrong and 2 are absent or locally unverifiable.

| Claim | Verdict | Live fact |
|---|---|---|
| Identity: tracked, clean, 6,346 B / 124 L | **VERIFIED** | sha256 `71394b7b…6e499e9`; blob `c6c81909…` at `c1ec536` equals the worktree; commit `c1ec536` 2026-12-13 01:03:25 +0530 (19:33:25Z 12-12); no review of it (two reviews cite `:77` only) |
| Sources: `plan` chunks C1–C6 and "§6 blocked-on-user list" (`chk :5`) | **WRONG** | The blocked-on-user list is **§5** (`plan :195`); §6 is "Execution order & parallelism summary" (`plan :209`). The checklist itself says "§5" at `:116` |
| Cited rulings exist: D-006/007/009/010/011/012/014 + release cut | **VERIFIED** | `dec :44, :50, :73, :64, :87, :92, :98, :78` |
| D-007 two-level acceptance description (`chk :14`) | **VERIFIED** | `dec :60`: "acceptance only on exit 1 with a written report, all correctness checks true, `semantic.python.proxy == false`, and failures limited to the two deferred Rust-semantic items" |
| Release-cut approval scope (`chk :13`) | **VERIFIED** | `dec :79–85`: evidence commit, both phase0 pushes, annotated unsigned tag `v0.2.0` at `b2467ac`, no `main` promotion, GitHub Release |
| "`main` untouched at `c1c4848`" (`chk :17`) | **VERIFIED** (historical) | `dec :85`; current `main` is `a4712d0` (Phase 4 stop-point), which does not contradict the quoted 2026-12-11 record |
| D-012/D-014 each their own user "go"; D-012 quote (`chk :21–22, :38–39`) | **VERIFIED** | `dec :92` "merge phase2-python-ci to main" (`c1c4848..ceced5f`); `dec :98` Phase 3 merge (`ceced5f..a10e43e`) |
| Tag `v0.2.0` annotated, unsigned, at `b2467ac` (`chk :52–60`) | **VERIFIED** | `git rev-parse v0.2.0` = `2e64101f8aee52457fc71c81962aa1258fa443c4`; `cat-file -t` = `tag`; target `b2467acacb42…`; `git tag -v` exit 1 (no signature) |
| Version from `pyproject.toml` = 0.2.0 (`chk :64`) | **VERIFIED** | `pyproject.toml:7` `version = "0.2.0"` |
| Fresh approval must name operation + exact SHA; quoted as `wf` (`chk :54–56`) | **PARTIAL** | `wf :57` says the approval record **should state** the operation, exact candidate SHA, tag name, refs; it does not contain the quoted phrase "one written approval … names each operation … exact candidate SHA" |
| Step 4 precedent: published (not draft/pre), asset shape, no PyPI (`chk :69–72`) | **VERIFIED** | `dec :84` 12 assets: 3 wheels + 4 JSON + 4 MD gate reports + `provenance.md`, "published (not draft/prerelease)"; `:86` "No PyPI publish" |
| Step 4 example assets exist (`chk :75–79`) | **WRONG** | `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` absent (the tracked summary is `plans/archive/CONSOLIDATION-SUMMARY.md`, blob `70ac472b…`); `phase5-results/c13-parity-ci-run.json` absent from the tree and all history — C13 is BLOCKED/NOT GREEN (`plans/work-p5-c13-status-fix-s24.md:18`). Only `docs/releases/phase0/provenance.md` exists |
| `gh release create --verify` (`chk :75`) | **UNVERIFIED** | `gh` is not installed here; the documented option is `--verify-tag`, not `--verify` |
| Step 5: 2026-12-11 approval said "no PyPI publish" (`chk :88–89`) | **VERIFIED** | `dec :86` |
| Step 6: D-016 covers remote scratch cleanup and remote hosts out of scope (`chk :99–101`) | **WRONG** | `dec :104–105` (D-016) is the Phase 4 Mac run record; it mentions no scratch cleanup and no Phase 6 scope exclusion |
| Step 6: `git mv plans/phase6-execution-plan.md plans/archive/phase0/` "per C3's manifest" (`chk :105`) | **WRONG** | C3's LIVE set keeps `phase6-execution-plan.md` at the `plans/` root (`prep :39,:60`; `c3 :49`); `plans/archive/phase0/` has never existed (HEAD tree holds only `plans/archive/CONSOLIDATION-SUMMARY.md`; `git log --all -- plans/archive/phase0` empty) |
| Step 6: `.cao-tasks/20261212-phase5` (`chk :106`) | **ABSENT** | The path does not exist; `.cao-tasks` is ignored, so historical presence is not recoverable from Git |
| Step 6: link check "must stay FAIL=0 WARN=0 (exit 0)" (`chk :107`) | **WRONG** | At its own commit `c1ec536` (exported to `/tmp`): Scanned 281 files, 218 links, `OK=132 WARN=0 FAIL=86`, exit 2. Live: Scanned 3,084 files, 890 links, `OK=531 WARN=0 FAIL=359`, exit 2 |
| Blocked item 7: C7 "deferred until E6 re-runs under the D-007 contract" (`chk :124`) | **WRONG** | E6 already ran 4/4 and was ACCEPTED under D-007 (`r5 :123`, `dec :60`, `st :397–398`); C7's gate is Phase 1 release + D-001 + plan approval + sibling inputs + hold lift (`plan :189`) |
| Branch example `phase0-ci-verify` or "a phase6 branch" (`chk :27`) | **PARTIAL** | `origin/phase0-ci-verify` exists (remote only, tip `b2467ac`); no `phase6*` branch exists locally or on `origin` |
| Step 2 blocked without approval naming `main` and the exact SHA (`chk :48`) | **PARTIAL** | Stricter than the cited precedent: D-012 named the branch, D-014 said "go"; the exact-SHA requirement comes from `wf :57`, not from D-012/D-014 |
| Post-release `git tag -l` "shows the tag at the approved SHA" (`chk :113`) | **WRONG** | `git tag -l` lists names only; the SHA needs `git rev-list -n1 <tag>` or `git show <tag>` |
| D-006 as the move-not-delete ruling (`chk :15`) | **PARTIAL** | `dec :44–48` records a session action ("9 superseded root artifacts moved (not deleted)"), not a standing rule; "deletions are user-gated" is not in D-006 |
| D-010 as "release docs must not recreate" (`chk :16`) | **PARTIAL** | `dec :64–72` records the user instruction and the deletion, keeps the README Claude-integration docs and the 24 `Co-Authored-By` trailers; the forward-looking rule is an inference |
| D-011 as "push of a named branch authorized per-instance" (`chk :13`) | **PARTIAL** | `dec :87–91` records one authorization (push `phase2-python-ci`); the standing "Push / tag / release — NOT AUTHORIZED" is `dec :62` |

**Defect count:** 4 major (D1–D4) and 9 minor (D5–D13) — §2.

## 1. The document under test

| Property | Value |
|---|---|
| Path | `plans/phase6-release-checklist.md` |
| Size / lines | 6,346 B / 124 lines |
| SHA-256 | `71394b7b73bc2f5a84c29c9f616528958f627515341be30e10003b33e6e499e9` |
| Git | tracked, clean; blob `c6c81909b3c97e0d3299bbe237d1a574d8eadd19` at `c1ec536` (2026-12-13 01:03:25 +0530) equals the worktree |
| Reviews | **none** — `review-p5-c13-evidence-presence-audit-s24.md:38` and `review-phase5-ci-capture-recipe-s24.md:12` cite `:77` for the C13 evidence filename only |
| Stated scope | ordered Phase 6 release steps with the `decisions.md` ruling that gates each step (`chk :3–7`) |

## 2. Defects

| # | Severity | Defect | Evidence |
|---|---|---|---|
| D1 | **Major** | Step 6 orders `git mv plans/phase6-execution-plan.md plans/archive/phase0/` and labels it "per C3's manifest". C3's manifest keeps that file at the `plans/` root and archives only the leaf set; the destination directory does not exist, so the command fails and the trailing `\|\| true` hides it. Moving the governing execution plan during release cleanup is the opposite of C3's LIVE-set rule | `chk :105`; `prep :39,:60`; `c3 :49`; HEAD tree and `git log --all -- plans/archive/phase0` |
| D2 | **Major** | The C7 gate is stated as "deferred until E6 is re-run under this contract" in the standing-gate table and again as blocked item 7. E6 already ran 4/4 and was ACCEPTED under the ratified D-007 rule, so no re-run is pending; the real C7 gate is the Phase 1 release evidence, D-001, plan approval, sibling inputs and the D-003 hold | `chk :14,:124`; `r5 :123`; `dec :60`; `st :397–398`; `plan :189` |
| D3 | **Major** | Cleanup verification asserts the link checker "must stay FAIL=0 WARN=0 (exit 0)". It was never green at the checklist's own commit — the exported `c1ec536` run reports `FAIL=86`, exit 2 — and live it is `FAIL=359`, exit 2. "Stay" is false at both captures | `chk :107`; `c1ec536` export run; live checker at 15:05Z |
| D4 | **Major** | The `gh release create` example names two assets that do not exist: `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (the tracked summary is at `plans/archive/CONSOLIDATION-SUMMARY.md`) and `phase5-results/c13-parity-ci-run.json` (absent from tree and all history; C13 is BLOCKED/NOT GREEN). Run as written, the command fails | `chk :75–79`; `git ls-files -s plans/archive/CONSOLIDATION-SUMMARY.md`; `git log --all -- phase5-results/c13-parity-ci-run.json`; `plans/work-p5-c13-status-fix-s24.md:18` |
| D5 | **Minor** | The source line calls the blocked-on-user list "§6"; it is §5 in the execution plan, and `:116` cites §5 correctly | `chk :5,:116`; `plan :195,:209` |
| D6 | **Minor** | D-016 is cited for remote-scratch cleanup and a Phase 6 scope exclusion it does not contain; D-016 is the 2026-12-12 Phase 4 Mac run record | `chk :99–101`; `dec :104–105` |
| D7 | **Minor** | The `release-cut-workflow.md` quotation is not verbatim: the file says the approval record "should state the operation …, exact candidate SHA, tag name …", not "one written approval … names each operation … exact candidate SHA" | `chk :54–56`; `wf :57` |
| D8 | **Minor** | Three rulings are stretched beyond their text: D-006 records a move action, not a move-not-delete rule; D-010 records a deletion and keeps some Claude references; D-011 records one push, while the actual standing default is `dec :62` | `chk :13,:15,:16`; `dec :44–48,:64–72,:87–91,:62` |
| D9 | **Minor** | `git tag -l` cannot show a tag's SHA; the stated verification is not achievable with the given command | `chk :113` |
| D10 | **Minor** | Branch examples are stale or nonexistent: `phase0-ci-verify` is remote-only at `b2467ac`, and no `phase6*` branch exists | `chk :27`; `git branch -a` |
| D11 | **Minor** | `gh release create --verify` uses an undocumented option (the CLI option is `--verify-tag`); `gh` is not installed here, so this is a documentation-level observation | `chk :75`; `command -v gh` |
| D12 | **Minor** | The cleanup target `.cao-tasks/20261212-phase5` does not exist; the step depends on an ignored path with no durable record | `chk :106` |
| D13 | **Minor** | Step 2 requires a written approval naming `main` **and the exact SHA**, stricter than the D-012/D-014 precedents it cites (branch name / "go"); the exact-SHA rule comes from the workflow's approval-record shape | `chk :48`; `dec :92,:98`; `wf :57` |

D2 and D4 would make an operator expect an E6 re-run that is already complete and run a release
command that fails; D1 would move a LIVE governing plan into a nonexistent directory; D3 would gate
the release on a green state the repository has never had.

## 3. Detail on the load-bearing claims

### 3.1 Tag, version and release record

- Tag object `2e64101f8aee52457fc71c81962aa1258fa443c4`, type `tag`, target
  `b2467acacb42c05c4db637a75cd5ad9ef7b521b9`, tagger `Azhar … 1797002703 +0530`, message
  "memdio 0.2.0 — Phase 0 release". `git tag -v v0.2.0` exits 1 (no signature), so "annotated,
  unsigned" holds.
- `pyproject.toml:7` pins `0.2.0`; the checklist's "bump before tagging if this release carries code
  changes" is a correct conditional.
- `docs/releases/phase0/` holds 9 files (8 gate JSON/MD reports + `provenance.md`); the 3 wheels live
  outside the repo. The release record's "12 assets" (`dec :84`, `st :407`) is consistent with 9 repo
  files + 3 wheels.

### 3.2 The link-check claim

The checklist's own commit `c1ec536` was exported read-only with `git archive` to `/tmp` and the
checker run there:

> Scanned 281 Markdown files, 218 relative link(s).
> OK=132  WARN=0  FAIL=86 — exit 2

The live tree at 15:05Z:

> Scanned 3084 Markdown files, 890 relative link(s).
> OK=531  WARN=0  FAIL=359 — exit 2

The "must stay FAIL=0 WARN=0 (exit 0)" line therefore states neither the authoring-time nor the
current state. The 2026-12-16 C3 prep records the same red baseline (`prep :313`: 306 files,
218 links, `OK=132 WARN=0 FAIL=86`), so the checker was red before, at and after the checklist's own
commit; no capture in the record shows `FAIL=0`.

### 3.3 C7's gate

The checklist says C7 waits for E6 re-runs. The record says the opposite: E6 was executed 4/4 and
independently ACCEPTED under D-007 (`r5 :123` "E6 4/4 executed and independently ACCEPTED under the
ratified E3=B contract (D-007)"; `dec :60`; `st :397–398`). The execution plan's C7 cell gates C7 on
"Phase 1 release + D-001 resolved + plan approval + sibling inputs landed/reviewed + planning-only
hold lifted" (`plan :189`), and the current C7 plan repeats that gate set (`plans/phase6-c7-deferred-plan-fix4-s24.md:257–266`).
No source requires or schedules an E6 re-run.

### 3.4 Step 6 cleanup

`plans/phase6-execution-plan.md` is the Phase 6 governing plan; C3's LIVE set names it explicitly as
"stays at `plans/` root" (`prep :60`) and excludes it from the move command (`prep :39`). The C3
checklist's Step 2 table repeats the row (`c3 :49`). `plans/archive/` contains a single tracked file,
`CONSOLIDATION-SUMMARY.md`; `plans/archive/phase0/` has no commit and is absent from the HEAD tree.
The `.cao-tasks/20261212-phase5` path is absent; `.cao-tasks` is in the ignore set, so its history is
not in Git.

## 4. What the checklist gets right

- Every user gate is represented: merge/push (Step 1), `main` (Step 2), tag (Step 3), release
  (Step 4), PyPI (Step 5), deletions (Step 6).
- The tag/release precedent is accurate: one tag `v0.2.0` at `b2467ac`, annotated and unsigned,
  published (not draft/prerelease), wheels + gate reports + provenance, no PyPI.
- D-007's two-level acceptance is quoted accurately from `dec :60`.
- The release-cut approval's scope, including "`main` untouched at `c1c4848`", is quoted faithfully
  as a historical record.
- D-012 and D-014 are correctly described as separate user "go" events, with D-012's exact wording.
- The `pyproject.toml`-derived tag name and the "no Claude docs" intent are consistent with the
  recorded decisions, even where the ruling attribution is loose.

## 5. Read-only statement

No file other than this report was written inside the repo; no Git mutation, no network call, no
test, build or benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git hash-object`, `git
rev-parse`, `git cat-file`, `git tag -v`, `git ls-files`, `git ls-tree`, `git log`, `git status`,
`git archive`, `find`, `grep`, `sed`, `nl` and `date -u`; the historical tree export and the link
checker output were written under `/tmp`, outside the repository. Caveats: (a) `gh` is not installed,
so the `--verify` flag could not be executed; (b) `.cao-tasks` is ignored, so its past contents are
not recoverable; (c) the worktree is shared and its link-check count grows continuously, so the live
figures are capture-bound at 15:05Z.
