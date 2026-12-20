# P6 C2 Disposition — Final Decision Table (B1–B6 / O1–O4) — s24

**Date:** 2026-12-17 08:26Z · **Branch:** `phase5-parity` @ `64fae9b`
**Mode:** read-only. No source/plan/README edits, no git mutations, no benchmarks,
no network. This file is the only artifact written.

**Inputs (latest on disk):**
- `plans/phase6-c2-disposition-analysis-fix3-s24.md` (32,593 B, 2026-12-17 07:57Z) —
  the latest disposition analysis. **No fix4 exists on disk**; fix3 is the current
  governing analysis.
- `plans/review-phase6-c2-disposition-analysis-fix3-s24.md` (2,599 B, 2026-12-17
  08:02Z) — verdict **CHANGES_REQUESTED** (2 required changes open; see §4).
- Live tree re-verified at the capture instant below.

**Capture instant for every number in this file:** 2026-12-17T08:25:34Z–08:26Z UTC,
branch `phase5-parity`, HEAD `64fae9b`. The tree is shared with concurrent agents;
counts are point-in-time and drift (drift vs fix3's 07:56Z capture is noted in §5).

---

## 1. Rulings under decision (Q1 / Q2 / Q5) — options and recommendations

| Q | Decision to record | Recommended option | Fix3 ref | In-C2 bytes |
|---|---|---|---|---|
| **Q1** | `GEMINI.md` — delete/retire vs bannered pointer | **A — “retire `GEMINI.md`; pointer policy unresolved”** | fix3 §2 (L203–252) | none — file already absent (L205–224) |
| **Q2** | `memdio-issues.md` — keep at root vs move to `docs/history/` | **A — keep at root** | fix3 §3 (L254–290) | none (Option A edits no C2 byte) |
| **Q5** | `README.md` performance table — banner vs source every number | **B now** (four-line UNVERIFIED banner inside L18–26, no number changed, L28 footnote untouched); **A only as a separate benchmark task** | fix3 §4 (L291–421) | L18–26 only (per `plans/phase6-execution-plan.md:158`); footnote L28 outside C2 |

Key evidence facts (fix3 §2.1/§3.1, live-reconfirmed this session §5):
- `GEMINI.md` **absent**, untracked, no commits in checked refs, ignored by
  `.gitignore:200`; `AGENTS.md` **absent** and ignored by `.gitignore:199`
  (canonical pointer of `plans/phase6-docs-consolidation-plan.md:420`).
  → checkout has **zero** agent pointers; Q1=A does **not** satisfy the pointer
  criterion (fix3 §2.2; review RC2 — see §4).
- `memdio-issues.md` present, 376 B, **tracked**; content is an **open** follow-up
  (`## 2026-12-11 (session 4)` CRC-mismatch entry); 0 Markdown link targets.
- README perf table: heading L18, table L20–26 (5 rows: 67ms¹/15ms¹/<1ms¹/150ms¹/
  127ms¹), footnote L28. All 5 rows lack qualifying provenance (host, n, IQR/SHA)
  in the scanned tree (fix3 §4.2–4.4).

---

## 2. Blocking items B1–B6 (fix3 §6.1, L492–505) — with evidence refs and open blockers

Rule (fix3 §6): an action is **blocking** if the C2 workflow cannot be called
complete/consistent without it. **None of B1–B6 is performable inside C2, and no
owner is assigned in this checkout → all recorded as BLOCKED, not scheduled.**

| id | Action | Why it blocks | Candidate owner | Evidence refs | Open blocker (current) |
|---|---|---|---|---|---|
| **B1** | Record the Q1 ruling (“retire `GEMINI.md`; pointer policy unresolved”) in a decision record | an unrecorded ruling leaves `.gitignore:199–200` / plan text describing a stub that no longer exists | supervisor / `decisions.md` owner (outside C2) | fix3 §2.4, §6.1; `.gitignore:199–200` | **BLOCKED pending assignment** — no ruling recorded in `decisions.md` |
| **B2** | Supersede the stale **operative** Q1/Q2 text: `phase6-execution-plan.md` §4 C2 + §5 items 1–2; `phase6-docs-consolidation-plan.md` (§8 pointer criterion, Q1/Q2 sections); `phase6-docs-merge-map.md:47–48`; `phase6-chunk-precheck.md`; `phase6-ops-docs.md` | these are executable instructions; leaving them byte-exact keeps “delete or banner / keep or move” open after it was ruled | governing-plan owner (supervisor) + merge-map owner; **not C2** | fix3 §6.1 (B2 row); the 5 named files | **BLOCKED pending assignment**; order: **after B1/B3 rulings** |
| **B3** | Record the Q2 ruling (“keep at root”) and supersede the “keep-root **or** move to `docs/history/`” text + its “8 refs” instruction | same as B2 for Q2; Option A edits no C2 byte but does not resolve the instruction | supervisor + merge-map/precheck owners | fix3 §3.3, §6.1 (B3 row) | **BLOCKED pending assignment**; in parallel with B1 |
| **B4** | Q5 user ruling on banner (B) vs source-every-number (A) | `phase6-execution-plan.md:201` (§5 item 5) makes this a user decision; C2 must not choose it | user (via supervisor) | fix3 §4.5; `plans/phase6-execution-plan.md:201` | **BLOCKED pending user ruling**; the banner edit itself is **in C2** once ruled |
| **B5** | Make the repo-wide link gate green (or formally re-scope it): live `plans/` failures + 258 archive-tree failures | C2's declared verification (`missing=0`) cannot pass otherwise; archive-tree failures are also a C3/merge-map concern | plans librarian (C3) / merge-map owner / supervisor for the gate definition | fix3 §5.2, §6.1 (B5 row); C5 audit fix2 §0 (absolute-gate prohibition, §4 below) | **BLOCKED pending assignment**, and **cannot be closed unilaterally**: per the APPROVED C5 contingency audit (fix2 §0), the absolute gate stays blocked until `FAIL=0 WARN=0` exit 0; “formally re-scope” requires a **reviewed authorized change with an independent omitted-finding inventory** — see §4 RC2c |
| **B6** | Publication (`git push`/PR/tag/release) | `decisions.md:62` and execution-plan §5 item 4 forbid it without authorization | user (via supervisor) | fix3 §6.1 (B6 row); `decisions.md:62` | **BLOCKED pending authorization** |

**Order (fix3 §6, L507–512):** B1 → B2; B3 ∥ B1; B4 before the C2 banner write;
B5 before the final commit gate; B6 last.

**Gate state measured this session (08:26Z):** strict checker rc=**2**,
`OK=531 WARN=0 FAIL=359` = **101 live + 258 snapshot** findings; 355/359 are
`.cao-tasks/20261205-phase0-resume/*` targets; 4 are the `phase3-wheel极matrix.md`
typo (1 live `plans/phase3-linux-targets.md:320` + 3 archived copies). Drift vs
the review's 08:02Z verification (FAIL=344 = 86+258) is +101/86 live-side, from
concurrent shared-tree writes (§5).

---

## 3. Optional items O1–O4 (fix3 §6.2, L507–515)

Optional = an alternative branch not taken, or future work whose absence does not
make the current documents false.

| id | Action | Why optional | Caveat surfaced by review fix3 (RC2b, §4) |
|---|---|---|---|
| **O1** | Create/track `AGENTS.md` (single-pointer convention) | only needed to satisfy `phase6-docs-consolidation-plan.md:420`; outside C2 and not implied by Q1=A | **Not optional for the criterion**: unless a separately authorized policy amendment changes it, the zero-pointer checkout cannot satisfy `phase6-docs-consolidation-plan.md:420` (which presupposes `AGENTS.md`). Optional *for the Q1 ruling*; a live **plan-completion gap** for the pointer criterion — keep distinguished from Q1 (review RC2b) |
| **O2** | Generate new ≥5-repeat median+IQR + cold-start evidence for all five README operations | only if the user chooses Q5 Option A instead of the banner; a new benchmark task, **no local benchmark on this host** (benchmarks run on cao-ctl mac / a37) | none — remains optional |
| **O3** | Re-create `GEMINI.md` as a bannered pointer (Q1 Option B) | the alternative branch that was not recommended | none — remains optional |
| **O4** | `.gitignore`/`status.md` clean-up beyond supersession | cosmetic; no ruling depends on it | none — remains optional |

---

## 4. Open blockers on the analysis itself (review fix3 = CHANGES_REQUESTED)

`plans/review-phase6-c2-disposition-analysis-fix3-s24.md` (2026-12-17 08:02Z)
verdicts **CHANGES_REQUESTED**; two required changes remain open and must be
addressed by a fix4 before the analysis (and therefore this final table) can be
considered review-approved:

**RC1 — Align search scope and conclusions** (review L7; targets fix3
L52–108, 311–374). The scanner unconditionally excludes `.git`, `.venv*`,
`node_modules`, `target`, `dist`, `.cao-tasks`, silently skips unreadable files,
and searches only five exact byte strings. Consequences the table must carry:
- S-B is **not** “nothing excluded” — exclusions exist and are declared.
- The exclusions cannot simply be asserted to contain no evidence.
- Absence of the five literals is **not proof** that no measurement artifact or
  qualifying provenance exists anywhere in the checkout (values can appear as
  spaced units or numeric JSON).
- Report exactly which scopes/files were searched/skipped; surface read failures;
  either inspect other relevant formats/evidence or qualify the conclusion to
  exact-literal matches in the scanned files.
- The quoted scanner output must be identified as **abbreviated**, not verbatim;
  provide a **durable self-contained reproduction** instead of mutable `/tmp` scratch.

**RC2 — Fix remaining governance and gate inconsistencies** (review L8; targets
fix3 L234–250, 452–470, 492–512):
- **RC2a.** Q1-A cannot literally “remove” an already-absent stub — the ruling
  wording is “retire” of an absent file; the decision record must say exactly that.
- **RC2b.** The zero-pointer state does **not** satisfy the governing pointer
  criterion (`phase6-docs-consolidation-plan.md:420`); `AGENTS.md` creation (O1)
  is **not optional for satisfying that criterion** unless a separately
  authorized policy amendment changes it. Distinguish that **unresolved
  plan-completion blocker** from the separate Q1 ruling (carried into §3 caveat).
- **RC2c.** B5 must not say the absolute gate may be “formally re-scope[d]”
  unilaterally — that contradicts the APPROVED C5 contingency audit (fix2 §0):
  the absolute strict gate remains blocked until the checker reports
  `FAIL=0 WARN=0` and exit 0 under an approved policy; no skip, exception,
  rewrite, or exclusion is authorized. B5's re-scope branch therefore requires a
  **reviewed authorized change with an independent omitted-finding inventory**,
  and the current absolute gate stays **blocked** until then (carried into §2 B5).
- **RC2d.** Of the 258 archive-tree failures, **3 are the copied typo**
  (`phase3-wheel极matrix.md`), not missing `.cao-tasks` targets — recorded in
  §2's gate-state line (verified this session: 4 typo findings total = 1 live +
  3 archived; 355/359 are `.cao-tasks`).

**Review-verified facts** (review L12, 08:02Z): five literals absent in 153 Phase 4
files and 118 current non-archive Phase 5 files; 32 Phase 5 hits per literal all
inside the two snapshot trees; tracked counts 64 GEMINI lines/15 files and 37
memdio-issues lines/15 files; strict checker OK=528 WARN=0 FAIL=344 (86 live,
258 archive). Read-only compliance held in the review itself.

---

## 5. Current live state (re-verified 2026-12-17T08:25:34Z–08:26Z)

| Fact | fix3 capture (07:56Z) | review verify (08:02Z) | this session (08:26Z) | Drift? |
|---|---|---|---|---|
| `GEMINI.md` | absent, untracked, ignored | absent | **absent**, `ls` = No such file | none |
| `AGENTS.md` | absent, untracked, ignored | absent | **absent** | none |
| `.gitignore` pointer ignores | L199 `AGENTS.md`, L200 `GEMINI.md` | — | **L199/L200 confirmed** | none |
| `memdio-issues.md` | present 376 B tracked | present | **present 376 B, tracked** | none |
| GEMINI tracked mentions | 64 lines / 15 files | 64 / 15 | **65 lines / 15 files** (fix3 §2.1 scope) | **+1 line** (drift) |
| memdio-issues tracked mentions | 37 lines / 15 files | 37 / 15 | **35 lines / 15 files** (fix3 §2.1 scope) | **-4 lines** (drift) |
| README perf table L18–26 | 5 rows, ¹ superscripts | — | **unchanged** (67ms/15ms/<1ms/150ms/127ms), footnote L28 present | none |
| strict checker | OK=528 FAIL=344 (86+258) | OK=528 FAIL=344 | **rc=2, OK=531 FAIL=359 (101 live + 258 archive)** | **+15 findings live-side** (shared-tree drift); 258 archive-side stable |
| typo findings | — | 3 archived copies | **4 total: 1 live (`plans/phase3-linux-targets.md:320`) + 3 archived** | consistent with RC2d |

Drift is expected and documented: the tree is shared with concurrent agents and
the fix3/review files both state counts are time-dependent; this table records
the 08:26Z instant explicitly.

---

## 6. Bottom line

1. **Rulings to record:** Q1=A (“retire GEMINI; pointer policy unresolved”),
   Q2=A (keep at root), Q5=B now (banner; A only via separate benchmark task).
2. **All six blocking items (B1–B6) are BLOCKED**: no owner assigned in this
   checkout, B4/B6 await the user, and B5's re-scope branch is itself blocked by
   the C5 absolute-gate prohibition (RC2c). Order: B1→B2, B3∥B1, B4 before the
   banner write, B5 before the final commit gate, B6 last.
3. **Optional (O1–O4)** stand as fix3 §6.2, **except O1 carries the RC2b
   caveat**: optional for the Q1 ruling, but not optional for satisfying
   `phase6-docs-consolidation-plan.md:420` absent an authorized policy amendment.
4. **The analysis is not yet review-approved**: review fix3 is
   CHANGES_REQUESTED with RC1 (scope/honesty of the provenance search) and RC2
   (governance wording, B5 re-scope, typo attribution) open. A **fix4** must
   address both before this final table's recommendations can be treated as
   review-approved.

*Read-only; no source, plan, README or config edits; no git mutations; no
benchmarks. Only this file was written.*