# Phase 6 — minimal ruling request (draft, s27)

**Task:** turn the Phase 6 user-decision backlog into a concise, answerable request: exact text,
options, defaults, effects, and the **minimum** set of rulings needed to unblock Phase 6 execution.
**Mode:** PLANNING-ONLY. This file is the only write. No user was contacted, no source/doc/plan/
`decisions.md` edit, no Git mutation, no commit, no benchmark.
**Capture:** 2026-12-18 · `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

| Artifact used | Identity |
|---|---|
| `plans/phase6-execution-plan.md` (governing plan) | 276 L · sha256 `6ee16d972a12d09082b8b4f1c2537227e298abb8f47f1eada70ecb5077fc3860` |
| `decisions.md` (durable ruling record) | 232 L · 35,536 B · sha256 `ca76a4978655ddadf755b136d87e41bac0729f363224365769ff85b3ec874164` |
| `plans/work-p6-readiness-s26.md` (chunk gate table) | sha256 `67da96bc717fac4a0b00005c3241b55f1b37097257c12dfb346b37f4c431f7a2` |
| `README.md` (Q5 target) | 353 L / 13,663 B · sha256 `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742` |
| `plans/work-p6-c2-decision-package-s26.md` (approved Q1/Q2/Q5 option text) | 19,796 B |
| Link-gate capture (this task) | `Scanned 7351 Markdown files, 891 relative link(s). OK=531 WARN=0 FAIL=360`, exit 2 · `/home/node/tmp/opencode/p6-ruling-s27/live.out` sha256 `65fccb2382be98e7490bd62a0f11de43e733f5321f4828fff15b27ba4526c076` |

---

## 0. Numbering used here (and why it must be stated)

The governing plan has **no Q1–Q7 enumeration**: `plans/phase6-execution-plan.md:195` is the §5
heading and `:197-205` list **nine unlabelled items**. Four different "Q" schemes exist live
(this is proven in `plans/work-p6-user-questions-verify-s27.md` §3). This draft therefore fixes one
canonical scheme — **§5 items 1–7 in order** — because it preserves the labels already reviewed on
the C2 line (`Q1`=GEMINI, `Q2`=memdio-issues, `Q5`=perf table: `work-p6-readiness-s26.md:51,108-113`).

| This draft | §5 item | Subject | Collision to avoid |
|---|---|---|---|
| Q1 | `:197` item 1 | `GEMINI.md` keep-or-move | none |
| Q2 | `:198` item 2 | `memdio-issues.md` keep-or-move | none |
| Q3 | `:199` item 3 | deleting files this project did not create | none |
| Q4 | `:200` item 4 | publishing (commit/push) | none |
| Q5 | `:201` item 5 | `README.md` perf table | none |
| Q6 | `:202` item 6 | `plans/` restructure depth | **`plans/phase6-execution-plan.md:67` calls this "§5 decision Q5"** — same question, different label |
| Q7 | `:203` item 7 | `phase6-ops-docs.md` fate | **`plans/phase6-chunk-precheck.md:17` uses "Q7" for the C7 "user go"** — a gate, not this question |

Items `:204` (licence, "no action required") and `:205` (Claude trailers, already ruled by D-010 —
`decisions.md:64-71`) are **not** requests and are excluded; §5 has nine items, seven are open.

---

## 1. The seven requests

Each block is written so the answer is a single token (`Q1=A`) — every option's exact action is
fixed and already checked live.

### Q1 — `GEMINI.md`: retire/keep-absent, or bannered stub?

**Asked** (`plans/phase6-execution-plan.md:197`): "**`GEMINI.md` keep-or-move:** delete (→
single-pointer convention, update **16** `GEMINI` refs) **or** banner as secondary pointer. *Affects C2.*"

**Live state.** `GEMINI.md` does **not exist** (`ls GEMINI.md` → No such file); it is untracked and
ignored at `.gitignore:200`; `git log --all -- GEMINI.md` returns nothing, so there is nothing to
delete. `AGENTS.md` — the canonical single pointer — is also absent and ignored
(`.gitignore:199`). A live scan excluding `plans/`, `phase5-results/` and `.git/` finds `GEMINI`
in **exactly one file, `status.md`** (25 hits, all historical log lines), and **zero** Markdown links
to `GEMINI.md` anywhere in that scope. So the plan's "update **16** `GEMINI` refs" (`:197`) has no
live referent outside historical records.

| Option | Exact action | Cost |
|---|---|---|
| **A — retire** | No file operation. Record that `GEMINI.md` stays absent/retired and that `.gitignore:200` stays. Do **not** run `git rm`. | one `decisions.md` entry |
| **B — banner stub** | Create `GEMINI.md` containing exactly `> **NOTE — legacy pointer.** Redirect: see AGENTS.md for the canonical single-agent convention.` and decide whether to untrack it from `.gitignore:200`. | one entry + one new file + ignore-line decision |

**Default if no ruling:** **A** de facto — the file stays absent, nothing changes. Not a ruling.
**Effect:** unblocks the Q1 third of C2 (`plans/phase6-execution-plan.md:157`). Q1=A leaves zero agent
pointers in the tree; creating `AGENTS.md` is a **separate** authorization, not part of C2.
**Record needed:** `decisions.md` entry naming A or B (`work-p6-c2-decision-package-s26.md:41-43`).

### Q2 — `memdio-issues.md`: keep at root, or move to `docs/history/`?

**Asked** (`:198`): "**`memdio-issues.md` keep-or-move:** keep at root as live tracker **or** move to
`docs/history/`. *Affects C2.*"

**Live state.** Present, tracked, **680 B / 6 lines**, last entry dated **2026-12-17 (session 26)** —
i.e. it is *still growing*, with two open CRC-mismatch follow-ups (`memdio-issues.md:3,6`).
`docs/history/` exists (4 legacy plans) but `docs/history/memdio-issues.md` does not. Zero Markdown
links point to it (`grep -rn 'memdio-issues' --include='*.md' --exclude-dir=plans --exclude-dir=phase5-results`
→ only `status.md`, log lines).

| Option | Exact action | Cost |
|---|---|---|
| **A — keep at root** | No file operation, no byte change. The CRC follow-up stays a live tracker. | one entry |
| **B — move to `docs/history/`** | `git mv memdio-issues.md docs/history/` and keep a discoverability pointer to the open CRC item. | one entry + move + pointer |

**Default if no ruling:** **A** de facto (file stays where it is); not a ruling.
**Effect:** unblocks the Q2 third of C2 (`:157`). Because the file gained a session-26 entry, A is now
better supported than when the s24 note recommended it.
**Record needed:** `decisions.md` entry naming A or B; the note's "Selected outcome: Option A" is
**not** a user ruling (`work-p6-c2-decision-package-s26.md:104-110`).

### Q3 — may anything be **deleted**?

**Asked** (`:199`): "**Deletion of files this project did not create:** `docs/history` legacy
roadmaps, `docs/releases/phase0` gate artifacts, and `.cao-tasks/*` session archives were authored by
earlier sessions. Per **D-006** the default is **move (archive), not delete**; any **deletion** is
user-gated. *Affects C1/C3.*"

**Live state.** `docs/history/` = 4 roadmaps; `docs/releases/phase0/` = 9 gate artifacts (44 KB);
`.cao-tasks/` currently holds **only** `verification/` (4 files) — the `20261205-phase0-resume/`
archive named in the plan is **gone**. D-006 (`decisions.md:47`) records the *move*, never a deletion.

| Option | Exact action |
|---|---|
| **A — no deletion (default)** | Nothing deleted anywhere; the existing `git mv` plan is already sanctioned. No action needed. |
| **B — authorize specific deletions** | Enumerate path-by-path and delete; requires an explicit written list. Only worth it if the goal is to shrink the repo, which no chunk currently requires. |

**Default if no ruling:** **A**. No chunk is blocked by Q3 — C1's plan is move-only
(`:151`) and C3's is move-only (`:163`).
**Effect:** none for current execution; B would add scope, not remove blockers.

### Q4 — commit and publish authorization

**Asked** (`:200`): "**Publishing:** per **D-010/D-011**, this round is **local-only** (docs-only
commit like `3a98779`, **not pushed**). No `git push`/PR until the user authorises. *Affects all
chunks' final commit step.*"

**Live state.** `decisions.md:62` — "**Push / tag / release — NOT AUTHORIZED.** Do not push, tag,
publish or release." `decisions.md:63` — "**Phases 1-6 — APPROVED by USER** as written in
`plans/phase-plan-r4.md` … then **HOLD for explicit user go before Phase 1 execution**." So a push
is banned, and the phase-plan approval still carries an explicit-go hold. The tree is also
**dirty at scale** (~4,900 untracked entries; `PARITY.md` modified), so a commit needs a named file
list, not `git add -A`.

| Option | Exact action |
|---|---|
| **A — hold (default)** | Local-only. Each chunk writes its files, no commit unless separately authorized, no push. |
| **B — local commit per chunk** | Authorize a docs-only local commit with an explicit path list per chunk; still no push. |
| **C — publish** | Contradicts `decisions.md:62`; would need that entry superseded first. |

**Default if no ruling:** **A** (nothing is committed or pushed).
**Effect:** does not block *file writes*; blocks only the "final commit step" of every chunk. This is
the one question every chunk inherits, and the cheapest useful answer is B.

### Q5 — `README.md` performance table: verify, or mark UNVERIFIED?

**Asked** (`:201`): "**`README.md` perf-table source (L18–26):** verify each number against a ≥5-repeat
median+IQR report, **or** mark the table "UNVERIFIED — needs Phase 4 benchmark data." *Affects C2.*"

**Live state.** `README.md:18-28` is unchanged (five single-run values, footnote `:28` says
"single-run measurements … Provenance (host, n, date) not found in the repo"); **0** `UNVERIFIED`
matches. No qualifying source exists: `phase4-results/` holds 153 files, but none carries a
store/retrieve/FTS5/cold-start median+IQR for these five rows
(`work-p6-c2-decision-package-s26.md:124-128`). Option A therefore means **running a new benchmark**
on remote hosts (this host never benchmarks), i.e. cost, not an edit.

| Option | Exact action |
|---|---|
| **A — verify/replace** | Authorize a ≥5-repeat median+IQR benchmark task, then rewrite values inside L18–26; editing the L28 footnote is **outside C2** and needs a written scope expansion. |
| **B — UNVERIFIED banner** | Insert the approved 4-line blockquote **plus one blank line** after original L19, before original L20 (`plans/phase6-c2-q5-perf-table-options-fix-s24.md:217-233`; spec **APPROVED** at `review-p6-c2-q5-perf-table-fix-s24.md:3`): `> UNVERIFIED — these are single-run development figures; no qualifying` / `> provenance (host, n, date, IQR or raw artifact) was identified in the repo` / `> for any row. Phase 4 results report median+n measurements for different` / `> operations (codec/semantic micro-benchmarks) and do not source these figures.` |

**Default if no ruling:** table unchanged (no text is inserted without a ruling) → C2's verification
"`git grep` consistent with the chosen disposition" (`:158`) cannot be met, so C2 stays **BLOCKED**.
**Effect:** unblocks the third of C2. The execution-plan draft for B is the approved line
(`plans/phase6-c2-q5-status-s27.md:10-14`), so B is a one-word answer and a 5-line diff.

### Q6 — `plans/` restructure depth: lean, or full 9-category?

**Asked** (`:202`): "**`plans/` restructure depth:** lean (index README + leaf-move archive) **or**
the full `active/`+`archive/phase0/{9 categories}` from the consolidation plan. Full restructure
touches the 49 `phase-plan` refs and risks archive-bloat (§6.4 of the consolidation plan). *Affects C3.*"

**Live state.** `plans/` holds **5,862 `*.md`** files (5,874 entries total) — not "~236"
(`plans/phase6-execution-plan.md:28`) and not "~90 leaf moves" (`phase6-chunk-precheck.md:13`).
`plans/README.md` does **not** exist; `plans/archive/` **does** exist (1 file,
`CONSOLIDATION-SUMMARY.md`). `phase-plan` appears in **334 files / 2,148 occurrences** under
`plans/`, not 49. Every count that sized this decision has drifted by 1–2 orders of magnitude.

| Option | Exact action | Scale |
|---|---|---|
| **A — lean (recommended)** | New `plans/README.md` index + leaf moves into `plans/archive/` preserving filenames; no renames of active files (`:163`). | index 1 file + a move batch |
| **B — full restructure** | `plans/active/` + `plans/archive/phase0/{review,evidence,analysis,verification,gates,workflows,phase-plans,phase-specific,addenda}` per `plans/phase6-docs-consolidation-plan.md:173,267-282`. | thousands of paths, 334 files of `phase-plan` refs to re-verify |

**Default if no ruling:** **A** de facto (nothing moves; no index is written) — but C3 stays
**BLOCKED** because its verification `missing=0` (`:164`) cannot pass (below, §2 G3).
**Effect:** unblocks C3's shape decision only. C3 also needs its inventory re-derived at the
5,862-file scale (`plans/work-p6-readiness-s26.md:52`; `plans/phase6-c3-latest-status-s27.md`).

### Q7 — `phase6-ops-docs.md`: keep separate (deferred), or fold a summary in?

**Asked** (`:203`): "**`phase6-ops-docs.md` fate:** keep as a separate **deferred** plan (C7) **or**
fold a summary into the consolidation doc. *Affects C7.*"

**Live state.** `plans/phase6-ops-docs.md` exists (32,963 B). C7's own plan lineage still carries an
**operative CHANGES_REQUESTED** (3 RCs at `review-phase6-c7-deferred-plan-fix3-s24.md`); the newest
`phase6-c7-deferred-plan-fix5-s27.md` is unreviewed and the latest "APPROVED" is a byte-identity
check only (`plans/phase6-c7-latest-status-s27.md:17-29`). C7 is additionally gated on E6 release +
"D-009/E6 gate release + user go" (`plans/phase6-chunk-precheck.md:17`), and E6's authorization is
recorded as an execution authorization, not a release (`review-phase6-chunk-precheck-20261212.md:29`).

| Option | Exact action |
|---|---|
| **A — keep separate (default)** | No file operation; C7 stays deferred. |
| **B — fold a summary** | Add a summary section to the consolidation doc; C7's plan then needs another review cycle. |

**Default if no ruling:** **A**. Ruling Q7 changes nothing today: C7 cannot execute until its plan
line is re-reviewed and the E6 release gate is separately released.
**Effect:** none on the critical path — this is the **last** question to answer.

---

## 2. Four prerequisites that are **not** Q1–Q7

| ID | Gate | Evidence | Why it matters |
|---|---|---|---|
| **G1** | **Explicit execution go.** Phase 1–6 are approved "as written in `plans/phase-plan-r4.md`", but with "**HOLD for explicit user go before Phase 1 execution**". | `decisions.md:63` | Without a go, even a fully-ruled Q-set produces no edits. This is the *first* answer needed, and it is one sentence. |
| **G2** | **Push/tag/release remains banned.** | `decisions.md:62` | Any execution must stay local; a chunk that expects to publish is mis-scoped (`plans/phase6-execution-plan.md:200`). |
| **G3** | **The `missing=0` acceptance test cannot pass today.** Live gate: `Scanned 7351 Markdown files, 891 relative link(s). OK=531 WARN=0 FAIL=360`, exit 2. Failures live in `phase5-results/source-snapshot*/tree/...` (frozen snapshots), not in `docs/`: **0** `docs/` findings. | capture `/home/node/tmp/opencode/p6-ruling-s27/live.out:1-2`; every chunk's verification line (`plans/phase6-execution-plan.md:152,158,164,170,176,182`) | Every chunk is declared "done" only on `missing=0`. Either the gate is re-scoped (approved contingency audit exists) or no chunk can ever be verified. **This is a process blocker, not a user preference** — but if the user wants Phase 6 "done", one of the two must be chosen. |
| **G4** | **A ruling is a `decisions.md` entry**, not a work note, review approval, status log or checked box. | `work-p6-c2-decision-package-s26.md:38-43` | Each Q answer needs a dated entry naming the option + scope, and owner supersession of the old "keep-or-move / verify-or-banner" wording. |

---

## 3. Minimum needed to unblock Phase 6 execution

Ordered by cost, and by what actually unblocks what (chunk gates from
`plans/phase6-execution-plan.md:149-191` and `plans/work-p6-readiness-s26.md:139-155`).

| Tier | Answer | Unblocks | State after |
|---|---|---|---|
| **T0** | **G1: "go"** | any edit at all | Phase 6 execution permitted (local only, per G2) |
| **T1** | **nothing** | **C1** (4 `git mv` + `docs/README.md`) | C1 needs **no** Q answer; its blockers are its own plan/review chain + provenance gate (`plans/phase6-c1-execution-plan-draft-fix2-s27.md` §0/§7) |
| **T2** | **Q2=A, Q1=A, Q5=B** | **C2** | all three option sets already approved; total diff ≈ 5 added lines in `README.md` + 2 policy records |
| **T3** | **Q6=A (lean)** | **C3**'s shape | C3 still needs a re-derived inventory at 5,862 files before it can execute |
| **T4** | **G3: re-scope the link gate** | every chunk's "done" test | without it T1–T3 produce unverifiable work |
| **T5** | **Q4=B** | per-chunk local commits | otherwise chunks land as uncommitted tree edits |
| — | Q3, Q7 | nothing today | answer whenever; defaults are safe |

**Shortest viable answer set: `G1 go` + `Q1=A, Q2=A, Q5=B, Q6=A`** (plus G3 decision). That admits
C1, C2 and C3's planning; C4–C6 then follow their DAG (`:191`); C7 stays deferred either way.
**Not needed before any edit:** Q3 (no deletion is planned) and Q7 (C7's plan line is unreviewed).

---

## 4. Copy-paste answer sheet

```text
G1 execution go:        GO / HOLD (default: HOLD)
G3 link gate:           RE-SCOPE to docs/+plans/ (recommended) / FIX ALL 360 / HOLD
Q1 GEMINI.md:           A retire (default) / B banner stub
Q2 memdio-issues.md:    A keep at root (default) / B move to docs/history/
Q3 deletion:            A none (default) / B authorize (attach path list)
Q4 publishing:          A hold (default) / B local commit per chunk / C push (needs decisions.md:62 superseded)
Q5 perf table:          A run >=5-repeat benchmark then rewrite / B UNVERIFIED banner (recommended)
Q6 plans/ depth:        A lean (recommended) / B full 9-category
Q7 ops-docs fate:       A keep separate deferred (default) / B fold summary
```

A one-line reply such as `G1 GO; Q1 A; Q2 A; Q5 B; Q6 A` is sufficient: every option's action and
text is already fixed above, and the `decisions.md` entries can then be written by their owners.

---

## 5. Facts in the governing plan that are stale (they change the *effects*, not the questions)

| Plan claim | Live value | Citation |
|---|---|---|
| "Root `.md` (6)" | **8** (`PARITY.md`, `README.md`, `backlog.md`, `decisions.md`, `memdio-issues.md`, `phase5-report.md`, `rust-ai-tooling.md`, `status.md`); `GEMINI.md`/`AGENTS.md` absent | `plans/phase6-execution-plan.md:25` vs `ls -1 *.md` |
| "`plans/` holds ~236 flat files" | **5,862 `*.md`** (5,874 entries) | `:28` vs `ls -1 plans/*.md \| wc -l` |
| "49 `phase-plan` refs" | **334 files / 2,148 occurrences** in `plans/` | `:69,202` vs `grep -ro phase-plan` |
| "update 16 `GEMINI` refs" | 1 file (`status.md`) with 25 log-line hits outside `plans/`/snapshots; 0 links | `:197` vs scoped `grep` |
| `memdio-issues.md` = 376 B / 4 lines (s26) | **680 B / 6 lines**, new 2026-12-17 entry | `work-p6-c2-decision-package-s26.md:54` vs live file |
| "`.cao-tasks/20261205-phase0-resume/`" holdings | absent; `.cao-tasks/` holds only `verification/` (4 files) | `.cao-tasks` listing |
| "no `plans/archive/` split yet" | `plans/archive/` exists with `CONSOLIDATION-SUMMARY.md` | `:28` vs `ls plans/archive` |

These do not create new user questions; they mean **"lean" is the only size-aware answer** for Q6 and
that Q1's "16 refs" work item is void.

---

## 6. Read-only statement

No file was created or edited except this one. No `decisions.md`, plan, source, doc or evidence file
was touched; no Git command beyond reads (`git log`, `git ls-files`, `git status` not used to stage);
no commit, push, test, build or benchmark. One read-only checker run
(`python3 scripts/check_relative_links.py`, exit 2) was captured under
`/home/node/tmp/opencode/p6-ruling-s27/live.out`; it writes no repo file. No user was contacted and
nothing here is a ruling: every "default" is the current live state, not a decision.