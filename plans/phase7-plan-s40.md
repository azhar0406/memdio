# Phase 7 proposal (s40) rev 2 — for independent review

UTC 2026-12-20T19:40Z · developer 3d3fc688 · Authority: closed vote **v1797794409 A** (bounded discovery/planning;
execution on reviewed approved chunks; user-only actions excluded). Rev 2 applies `plans/review-phase7-plan-s40.md`
(CHANGES_REQUESTED): true C7 review state, D-003/commit resolution, P7-2 ownership disposition, truthful P7-4/P7-5
acceptance, full U1–U10, replayable evidence. Phase 6 is complete: HEAD = origin/phase6-archive =
`8b052b28375a1addfd6e1c9c9285cd720d6ca7d4`; strict gate rc 0 (`OK=556 WARN=0 FAIL=0`; reviewer re-measure
19:32:29Z, 7,623 files). Roadmap files are Phase 0–6 only; no `Phase 7` mention exists.

## 1. Basis — what Phase 7 can and cannot do (5 lines)

1. CAN: reviewed, chunk-approved Phase 7 work under vote A — planning docs, reviews, inventories, additive
   tooling, verification re-runs. Vote A (recorded in `decisions.md`, 3 A) is the post-review authority for
   approved chunks; **D-003** (`decisions.md:26-30`) governed the E-held *Phase 6 planning-only* mode — each
   approved Phase 7 chunk supersedes it for that chunk's declared boundary, and unapproved work stays held.
2. CANNOT: any of **U1–U10** (`plans/phase6-user-gated-items.md:9-18`): U1 push, U2 merge to main, U3 tag push,
   U4 GitHub Release, U5 PyPI, U6=N1 secret-like redaction of untracked docs/evidence, U7=N2 intent reconciliation
   of the rewritten mac-rerun-record, U8=N3 authorized commit of README/status fixes + untracked evidence,
   U9 deletion of legacy docs/gate artifacts/`.cao-tasks/*`, U10 remote/agent lifecycle (Agent37 delete, stalled
   workers; D-005). Never reproduce secret values or redaction patterns.
3. CANNOT: create `docs/release/` or run release/remote operations; no secrets/credentials access; no touching
   protected Agent37 `a7yr9xquq7`. Local commits that stay unpushed are allowed by the local-only rule
   (`plans/phase6-user-gated-items.md:22-23`; local docs-only commit precedent cited at
   `plans/phase6-execution-plan.md:210`, ref `3a98779`), **but** the U8 row itself requires user approval of the
   commit scope — so any commit whose scope is U8-shaped needs that named approval before it executes.
4. CANNOT: perform destructive removals (U9) — Phase 7 lists candidates only.
5. CANNOT: execute C7 ops-docs: fix-s27 §3 gates 1/1b UNRESOLVED, 3 PARTIAL, 4 unconfirmed, 5 UNMET — conjunctive;
   Phase 7 only prepares (remediation planning + tooling + inventory).

## 2. Chunks (disjoint owner file sets)

| id | Scope | Owner files | Verification / acceptance | Executable? |
|---|---|---|---|---|
| P7-1 | **fix5 successor** for the C7 deferred plan (corrects review §2, not "unreviewed"): `plans/review-phase6-c7-latest-status-s27.md` (11 lines, **CHANGES_REQUESTED**) evaluates `phase6-c7-deferred-plan-fix-s27.md` and requires 2 changes — (a) remove the invented `C1–C6 → C7` sequencing at fix-s27:98 (contradicts its own `:35-37,48-50` and execution-plan `:189-191` independent-DAG rule), (b) historicize the superseded 10-run parity snapshot (2026-12-17T09:35:53Z) against retained newer evidence: 30 runs / 28 queued / 2 failed / 0 successful at 12:56Z (`plans/work-p5-c13-ci-status-s26.md:128-147,174-185`) plus later queued capture (`plans/work-p5-c13-poll-s27.md:38-45`) | `plans/phase6-c7-deferred-plan-fix5-s40.md` (new); then reviewer-owned `plans/review-phase6-c7-deferred-plan-fix5-s40.md` | fix5 contains no `C1–C6` sequencing condition (`rg -c "C1–C6|C1-C6"` = 0 in sequencing context), preserves the five conjunctive gates + disjoint-file boundary, labels 10-run figures historical; independent review verdict file exists | **YES now** (planning only; C7 execution stays gated; no `docs/release/`, no release ops) |
| P7-2 | Stale-claim/doc-drift tooling: `scripts/doc_drift_sweep.py` (absent; verified 19:23Z). **Ownership disposition (review §4): P7-2 proceeds as independently approved general Phase-7 preparatory tooling, NOT C7 execution** — fix-s27 §6 lists the same path in C7's set, so the inventory report carries an explicit ownership-handoff note; deferral remains the alternative if the reviewer prefers it. Corpus (exact): `README.md`, `docs/**/*.md`, root `NEEDS_USER.md`; excluded: `plans/**`, `phase5-results/**`, `tmp*`, `.pytest-tmp/**` | `scripts/doc_drift_sweep.py`, `plans/work-p7-doc-drift-s40.md` (new) | `python3 scripts/doc_drift_sweep.py --root . --json /home/node/tmp/opencode/p7-drift-s40.json`: rc 0 = complete scan, no stale claims; rc 2 = complete scan, findings listed in JSON; rc 1 = scan incomplete/failure. Census self-check printed by the script: scanned count == `find README.md docs -name '*.md' | wc -l` + 1 (NEEDS_USER.md). Guard: `python3 scripts/check_relative_links.py --root . --strict` rc 0 before/after; no source edits | **YES now** |
| P7-3 | Status-sync `NEEDS_USER.md` (untracked, 14 lines; C5/C6-blocked + 4-dirty-file claims stale vs `8b052b2`): rewrite to current facts + complete **U1–U10** menu (ids + one-line "why user-only", no secret values) | `NEEDS_USER.md` | `rg -n "C5.*BLOCKED|C6: blocked" NEEDS_USER.md` empty; `rg -c "^- U"` = 10; link gate rc 0 | **YES now** |
| P7-4 | Local (unpushed) commit of residual session artifacts. Owned tracked paths: `decisions.md`, `status.md`, `plans/work-p5-master-evidence-index-s24.md` (9+/9−, 9 hunks — residual G1 de-link). Excluded/untouched: `phase5-results/c12-rust-verification-loop.txt`, `phase5-results/c14-phase4-schema-fixture.json`, `phase5-results/c8-native-green-run.txt`, `phase5-results/c8-red-leg-scratch-venv.txt` | git index (no new files) | After commit: `git status`-porcelain scoped to the three owned paths → empty; before/after `git status --porcelain -- phase5-results` byte-identical (same four ` M` lines); `git diff --check` rc 0; commit message records "not pushed (U1 user-only)" | **BLOCKED** on U8-shaped **user scope approval** for the commit (file itself: local commits allowed, "U8 still needs the user to approve the scope"); push remains separately U1-blocked |
| P7-5 | Untracked-cleanup **census, list-only** (no deletes): timestamped census of **every** `??` entry at execution time (24 `??` + 7 ` M` measured 19:37:36Z; reviewer counted 23 `??` + 7 ` M` at 19:30Z), each classified: proposed-deletion / retain-for-review / concurrently-owned / out-of-scope; active owner files (e.g. `NEEDS_USER.md`, s40 reports) may not be deletion candidates | `plans/work-p7-scratch-inventory-s40.md` (new) | Inventory's classified entries cover all `??` lines of a same-minute `git status --porcelain` dump (count equality asserted); proposed-deletion ⊆ `??` minus concurrently-owned | census **YES**; deletes **BLOCKED** (U9; this plan authorizes none) |
| — | **Excluded non-gate/filler**: wheel-matrix/benchmark re-runs (need a37 + user remote ops), E6 re-runs, publish actions, roadmap renumbering pending user answers to `phase-plan.md` open questions 1–4 | — | — | deferred |

## 3. Top-3 chunks ready immediately after plan review

P7-1 (author fix5 + commission review), P7-2 (sweeper + inventory), P7-3 (NEEDS_USER rewrite). Disjoint owners,
mutually independent, read-mostly/additive. P7-4 needs U8 scope approval; P7-5 deletes need U9.

## 4. Risks, ambiguities, open user-only decisions

- **Truthfulness:** fleet-eligible Phase 7 work is small — three bounded chunks. Real C7 ops-docs execution stays
  gated (fix-s27 §3 conjunctive; gates 1/1b/5 UNMET). No filler invented.
- Phase 7 vs residual C7 scope: resolved for P7-2 by explicit disposition above; roadmap labels Phase 6
  "(ops/docs)" — the reviewer should confirm the P7-1/P7-2 boundary rather than expand it.
- **U1–U10 are the complete numbered authorization list** (§1.2; U6/U7 additionally forbid echoing secret values or
  redaction patterns in any report); **roadmap open questions 1–4 separately remain user decisions**
  (`plans/phase-plan.md:190-196` — phase ordering/numbering; Phase 1 vs Phase 0; Python-CI pull-forward;
  wheel-matrix scope), exactly as the §2 deferred row states. Neither list is deleted or expanded here.
- Risk: `NEEDS_USER.md` staleness is the doc-drift failure mode itself — P7-2's corpus includes it so a sweep
  catches recurrence mechanically.

## 5. Evidence (replayable commands, UTC, results)

| UTC | Command | Result |
|---|---|---|
| 19:23Z | `git log --oneline -3`; `git rev-parse HEAD` | `8b052b2` HEAD (origin==HEAD per status.md 19:11Z) |
| 19:37:36Z | `git status --porcelain \| awk '{print $1}' \| sort \| uniq -c` | 7 ` M` + 24 `??`. Chronology: 19:30Z r1 reviewer 23/7; **19:33:34Z r1 review file created (+1 `??`)**; 19:37:36Z rev2 edited the already-untracked proposal in place (count unchanged); 19:45Z r2 reviewer 24/7 before writing its own file. The 23→24 increment is the r1 review artifact, not the rev2 proposal; the r2 review file itself adds a further `??` entry later (reviewer artifact, not developer scope) |
| 19:37Z | `sed -n '9,18p' plans/phase6-user-gated-items.md`; `sed -n '20,24p' plans/phase6-user-gated-items.md` | U1–U10 table rows (U6=N1 secret redaction, U7=N2 intent, U8=N3 commit-scope, U9 deletion, U10 remote/agent); local-commit note verbatim |
| 19:45Z (r2 review §2) | `sed -n '190,196p' plans/phase-plan.md` | "Open questions for the user" section: four unresolved roadmap questions (retained as user decisions in §4) |
| 19:37Z | `cat plans/review-phase6-c7-latest-status-s27.md` | 11 lines, **CHANGES_REQUESTED**, two required changes (fix-s27:98 C1–C6; superseded 10-run snapshot vs 30-run 28/2/0 + later queued capture) |
| 19:37Z | `sed -n '96,100p' plans/phase6-c7-deferred-plan-fix-s27.md`; `rg -n doc_drift_sweep plans/phase6-c7-deferred-plan-fix-s27.md` | line 98 sequencing claim present; §6 lists `scripts/doc_drift_sweep.py` in C7 set |
| 19:37Z | `sed -n '208,212p' plans/phase6-execution-plan.md` | local-only docs-only commit precedent (`3a98779`, not pushed); push needs user authorization |
| 19:23–24Z | `ls scripts/`; `sed -n '1,14p' NEEDS_USER.md`; `sed -n '4p;164p' plans/phase-plan.md` | sweeper absent; stale asks-file; "11 consolidated stale statements" corpus |
| 19:32:29Z (reviewer §7) | `python3 scripts/check_relative_links.py --root . --strict`; proposal sha | rc 0, 7,623 files, OK=556; rev-1 sha `1f7275c341f2…` 66 lines |

All claims above derive from files/commands read this turn. Only this plan file is created/modified; no Phase 7
or C7 execution started.
