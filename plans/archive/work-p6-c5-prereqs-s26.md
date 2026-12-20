# P6 C5 — exact prerequisites and blockers for execution (s26)

**Task:** P6-C5-PREREQS-S26 — compile, from approved plans, the exact prerequisites and blockers that
must clear before Phase 6 chunk **C5** (audit-trail scribe) may execute.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence or fixture
edit; no Git mutation; no benchmark, test or network call. Commands used: `ls`, `stat`, `grep`, `sed`,
`git status/log/ls-files`, `wc`.
**Capture:** 2026-12-17T13:26–13:40Z. **Worktree:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), working tree `M status.md` plus untracked
plan files from concurrent workers.
**Status of C5: BLOCKED.** Nothing below authorizes a move, write, rewrite, summary creation or gate
change.

---

## 0. Approved-source ledger (only these confer authority)

| Artifact | Verdict | Review file |
|---|---|---|
| `plans/phase6-c5-execution-checklist-fix3-s24.md` (337 lines) — the operative checklist | **APPROVED** | `plans/review-phase6-c5-execution-checklist-fix3-s24.md` (`**Verdict: APPROVED**`) |
| `plans/work-phase6-c5-contingency-audit-fix2-s24.md` (221 lines) — blocker audit, rev 2 | **APPROVED** | `plans/review-phase6-c5-contingency-audit-fix2-s24.md` (`APPROVED`) |
| `plans/work-p6-c5-contingency-final-note-s24.md` (104 lines) — blocker register B1–B7 | **APPROVED** | `plans/review-p6-c5-contingency-final-note-s24.md` (`APPROVED`) |
| `plans/phase6-execution-plan.md` — C5 scope/owner/file-set (L140, L175–176, L179–181, L191) | governing plan (not itself a review) | — |
| `plans/work-p6-c5-status-s25.md` — status refresh | status record only (not an approval) | — |

**Not authority** (must not be used as if approved):
`plans/phase6-c5-prep-s23.md` — CHANGES_REQUESTED (`review-phase6-c5-prep-s23`), 76,002 B;
`plans/phase6-c5-execution-checklist-fix2-s24.md` — superseded by fix3, and approved only in the parts
fix3 §0 explicitly retains; `plans/phase6-c5-prep-fix-s24` — CHANGES_REQUESTED; the S23 audit's
"safe to execute" conclusion, which the approved final note **withdraws**.

---

## 1. What C5 is authorized to do once unblocked

From `plans/phase6-execution-plan.md` §2 row 12–13 and §4 chunk C5 (L140, L175–176):

- **Owner role:** Audit-trail scribe (Dev E).
- **Declared file set (disjoint):** `plans/reference-manifest.txt` and
  `plans/archive/CONSOLIDATION-SUMMARY.md` (execution plan wording), while plan §2 row 13 and §8
  check 5 name `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`. This conflict is blocker B2 and is
  unresolved; the approved note forbids C5 writing **either** path until a signed amendment names one.
- **Work products:** a `current → target` manifest covering every C1/C2/C3 move row, and a summary
  that records decisions + the move log.
- **Verification command (plan text):** `grep -c "^" plans/reference-manifest.txt` lists every
  `current→target` move; `ls plans/archive/CONSOLIDATION-SUMMARY.md` present;
  `python3 scripts/check_relative_links.py` → `missing=0`.
- **Dependencies:** C1, C2, C3, C4 — i.e. C5 is the last writer, after all moves and rewrites.

The check as written in the plan is weaker than the approved checklist: C5's acceptance is the
**absolute** strict gate `FAIL=0 WARN=0` exit 0, not `missing=0`, and the manifest is not accepted on a
line count.

---

## 2. Prerequisites (P-series) — each is a durable, reviewed artifact

These are the five gates of `phase6-c5-execution-checklist-fix2-s24.md` §1 as retained in force by
fix3 §0 ("§1 no-write gate order, §3 move/edit lifecycle, §4 Git-state verification …, §6 evidence
comparison, and §7 fail-closed abort rule are retained verbatim in force"), expanded with the
approved audit's §6 preconditions.

**P1 — Authority amendments (three separate signed amendments, each reviewed).**
1. **P1a Summary-path amendment** (B2): names the single governing summary path, its owner, the
   disposition of the existing flat draft (preserve byte-for-byte), and C5's exact writable file set.
2. **P1b C5/C6 remediation owner + order** (B3): prep sequences C6 checker remediation before C5; the
   execution plan calls C6 read-only and dependent on C5 (`C4 → C5 → C6`). Owners must choose and
   sequence one route (source-side repair vs an approved identity-scoped checker exception with an
   omitted-finding inventory). No broad `.cao-tasks` exclusion, no FAIL→WARN downgrade, no exit-2
   `--json` accepted as clean.
3. **P1c C1 source-contract amendment** (C1 held): reconcile the `mepio-complete-plan.md` (plan §1c,
   §2 row 3) vs `memdio-complete-plan.md` (actual file) spelling, name the C1 owner and writable set,
   and reconcile every governing copy. Live: `docs/history/memdio-complete-plan.md` exists (37,284 B);
   `docs/history/mepio-complete-plan.md` does not; `docs/history/legacy-plans/` does not exist yet.

**P2 — Real executable validators V1–V7 plus fixture output** (B1). The approved audit's finding is
that V1 calls undefined `parse_this_file_table()` / `parse_manifest()` placeholders, sequences preflight
before the manifest it reads, V2 equates unlike state sets, V3 checks raw text rather than parsed links,
and V6/V7 validate unsettled paths; none was ever run end to end. Required: runnable code plus fixture
results covering clean paths, tracked/untracked moves, missing source/dest, both present, collision,
hash/line/tracking drift, malformed/duplicate rows, space-containing names, missing log, missing C2
decision, extra move, and every rewrite class including R4. Prose "asserts" is not evidence.

**P3 — Complete refreshed typed inventory** (B5, B6). Every `plans/*.md` path classified into an
approved-move ∪ protected/live ∪ known-unclassified partition that is pairwise disjoint and exactly
equals the live set, with per-row sha256, line count, destination-collision flag and tracking state.
Two headline corrections: rows 54/67 (`plans/review-d13-lazy-imports-20261212 2.md`,
`plans/review-phase2-ci-fix-20261212 2.md`) are **tracked** despite the frozen label, and two filenames
contain literal spaces, so plain `mv` and space-unsafe parsing are forbidden. New rows need a new
durable manifest revision plus approval. The S23 314-file / prep 203-row partitions are historical; the
tree now holds 1,132 `plans/*.md` files (this count is drift evidence, not a partition).

**P4 — Fresh full checker baseline + identity set + authorized route** (B4). Capture the exact checker
version, root, UTC, command, stdout/stderr, exit and full JSON; classify root and snapshot-tree findings
separately, warnings included; then reach the absolute gate `FAIL=0 WARN=0` exit 0 before C5 acceptance.
The approved baseline on record is `OK=264 WARN=0 FAIL=172`, exit 2 (85 `.cao-tasks` + 1 typo per tree).
A read-only scan at 13:24Z on this concurrently edited tree produced `Scanned 2609 Markdown files, 890
relative link(s)` / `OK=531 WARN=0 FAIL=359`, exit 2 — drift that shows the gate is still red and must
not be substituted for a frozen baseline.

**P5 — Fail-closed preflight + execution-evidence plan.** The preflight compares exact filesystem, index
and worktree state against the reviewed baseline and inventory (§1 gate 5, §3, §4) and stops on any
unrelated staged work, changed affected path, unclassified path, destination collision or source
discrepancy. Execution must preserve `git status --porcelain=v2 -z`, `git diff --cached --name-status
-M -z`, `git diff --name-status -M -z`, `git ls-files --stage -z` bytes and per-path
`git ls-files --error-unmatch`, plus the §6 baseline/post identity sets keyed by
`(source path, line, kind, target, resolved path/status)`; the current checker JSON lacks
`resolved`, so the resolved state must be derived by the same resolution semantics.

**P6 — Recorded C2 user decisions** (B7). `GEMINI.md` (absent, gitignored at `.gitignore:200`),
`memdio-issues.md` (present, 376 B, tracked; 0 Markdown links) and the `README.md` L18–26 perf table are
all decision-gated; the tree is not a decision. Until the decision ids are recorded, no C2 row enters
the manifest and C5 sign-off is held. (`plans/phase6-c5-prep-s23.md` §5 lists the options, but that
document is CHANGES_REQUESTED and therefore describes, it does not authorize.)

**P7 — Fixture closure inside the checklist itself.** Before any real use, the 7 wrapper fixtures of
fix3 §1.3 must be executed and verified (clean → exit 0/PASS; nonzero checker with real `BROKEN:`/`WARN:`
finding lines → BLOCKED with findings preserved; missing JSON → BLOCKED; malformed/wrong-typed JSON →
BLOCKED; counter/identity mismatch → BLOCKED; evidence-path collision → abort before the checker;
evidence-write failure → fail closed), and the 7 inventory fixtures of fix3 §2.2 must pass (flat
decision; phase0 decision; both decisions over the existing flat draft; LIVE/ARCHIVE raw overlap;
present reserved manifest or pre-created run dir; move-destination collision; generated evidence
present and absent). `plans/work-p6-c5-status-s25.md` records both as still TBD.

---

## 3. Blocker register (approved numbering B1–B7) and live state today

| # | Blocker (approved note) | Live state at 13:26–13:40Z | Clears when |
|---|---|---|---|
| B1 | Validators are prose, not proven guards | no V1–V7 executable exists in `plans/` or `scripts/` for C5; checklist fix3 contains no validator code, only the acceptance wrapper | P2 |
| B2 | Summary-path conflict (flat vs `phase0/`) | flat `plans/archive/CONSOLIDATION-SUMMARY.md` present, 2,453 B, **tracked** (drift vs the audit's "untracked" wording); `plans/archive/phase0/` absent; `plans/reference-manifest.txt` absent | P1a |
| B3 | C5/C6 remediation ownership/order | still two incompatible sequences in plan vs prep, no amendment file anywhere in `plans/` | P1b |
| B4 | Absolute strict gate red | `FAIL=172` at the approved baseline; 13:24Z live scan `FAIL=359` exit 2 | P4 |
| B5 | Full inventory/partition not refreshed | S23 314 rows / prep 203 rows vs 1,132 `plans/*.md` today | P3 |
| B6 | Frozen tracking labels wrong | rows 54/67 tracked, two space-containing names still present | P3 |
| B7 | C2 contingent decisions unresolved | no recorded C2 decision rows in `decisions.md`; GEMINI absent, memdio-issues present | P6 |

Additionally held by the checklist itself: **C1 stays held** (P1c) — fix3 §0 and the fix3 review both
say the naming discrepancy is "kept held for amendment".

---

## 4. Gate order once all prerequisites exist (do not reorder)

Authority → Validators → Inventory → Baseline → Preflight. Then, and only then, the separately
authorized owners perform the scoped moves/rewrites (checklist §3), C5 writes the manifest and summary
into the amended file set, and the absolute gate is run with the fix3 §1.2 wrapper against an approved
durable evidence root (`EVIDENCE_ROOT`), with no-clobber semantics and `accepted.txt` = PASS/BLOCKED.
Any failure at any point is a fail-closed stop with preserved evidence; no cleanup, retry, staging,
reset or substitution is permitted (checklist §7). C5 **refuses** and reports blocked if a frozen hash is
stale, the executed set differs, a protected file changed unexpectedly, a rewrite row is missing/extra,
or the gate cannot reach exit 0.

---

## 5. Single-line prerequisite checklist

1. ☐ P1a summary-path amendment (signed, reviewed) — names one path, owner, flat-draft preservation, writable set.
2. ☐ P1b C5/C6 owner + ordering amendment.
3. ☐ P1c C1 source-contract amendment (`mepio-` vs `memdio-complete-plan.md`) + C1 owner/writable set.
4. ☐ P2 runnable V1–V7 + fixture matrix output.
5. ☐ P3 refreshed disjoint 1,132-path inventory with per-row hash/lines/tracking/collision.
6. ☐ P4 fresh full checker JSON + separate root/snapshot/warning identity baseline + authorized route.
7. ☐ P5 preflight/execution evidence plan (Git layers, identity keys incl. resolved, no unrelated staged work).
8. ☐ P6 recorded C2 decisions (`GEMINI.md`, `memdio-issues.md`, README perf table).
9. ☐ P7 the 7 wrapper fixtures + 7 inventory fixtures executed and verified.

All nine must be met in durable, reviewed records. As of this capture **none of P1a, P1b, P1c, P2, P3,
P4 is satisfied**; P7's fixtures are recorded as TBD; P6 has no recorded decision. C5 therefore remains
**BLOCKED**, consistent with `plans/work-p6-c5-status-s25.md`.

---

## 6. Read-only statement

Only `plans/work-p6-c5-prereqs-s26.md` was created. No other file was written or modified; no Git
mutation, no validator or checker execution, no test, no benchmark, no network. Every path, size,
tracking state and verdict line above was read directly at the capture time and is time-scoped to it.
