# P6 docs merge map — claim verification J (s26)

**Task:** verify the claims in `plans/phase6-docs-merge-map.md` against live files.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, plan, evidence,
decision, fixture or review file was edited, created, moved or deleted; no Git mutation; no build,
test or benchmark. The strict link checker was read from an earlier read-only run of this session
(`/tmp/opencode/c1-live-s26.out`).
**Capture:** 2026-12-18T03:32–03:45Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`; other agents' ` M status.md` / ` M memdio-issues.md`
were not touched.

**Citations.** `mm :N` = `plans/phase6-docs-merge-map.md`; `exec :N` =
`plans/phase6-execution-plan.md`; `cons :N` = `plans/phase6-docs-consolidation-plan.md`; `dec :N` =
`decisions.md`.

---

## 0. Bottom line

**The map's factual inventory is mostly right, but its own correction is missing and two of its
four sign-off checks cannot pass.** The 2026-12-17 banner says the authoritative replacement content
is "in §5 below" — the file ends at §4 and has no §5, which five successive reviews of the fix work
have flagged (`review-phase6-merge-map-fix3`, `-fix4`, `-fix5`, all CHANGES_REQUESTED; fix5 as late
as 2026-12-17 07:57Z). Of 24 checkable claims, **14 verify, 4 are partial and 6 are wrong**, and the
§3 frozen-hash pre-check targets two records that no longer exist either. The most consequential wrong
ones are the missing §5, the post-execution summary path
(`plans/archive/phase0/CONSOLIDATION-SUMMARY.md`, which does not exist — the summary was renamed to
`plans/archive/CONSOLIDATION-SUMMARY.md` by Flag 4) and the root keep-list that still requires
`AGENTS.md`, absent since the D-010 purge.

| Claim | Verdict | Live fact |
|---|---|---|
| K1 Identity: 16,853 B, 303 L, sha256 `aa7af490…`, tracked, committed | **VERIFIED** | 16,853 B / 303 lines; sha256 `aa7af490f222…b5b56626`; blob `4360b46e…` equals the worktree blob; committed `dfdef82` 2026-12-17 08:28:07Z; mtime 2026-12-17 03:31:38Z |
| K2 Header inputs: `dec` D-006 L44, D-010 L23, D-011 L19 (`mm :4`) | **PARTIAL** | D-006 is still at L44; **D-010 is at L64** and **D-011 at L87** — L23 is an unrelated fleet line and L19 is blank. Two of the three line citations are wrong |
| K3 Banner: the authoritative content is in "§5 below" and "§5 supersedes conflicting instructions" (`mm :7`) | **WRONG** | The document contains §1, §2, §3, §4 only (303 lines). No `## 5.` exists in `plans/phase6-docs-merge-map*.md` or in any fix deliverable; `review-phase6-merge-map-fix4-s24.md:5` and `-fix5-s24.md:5` both record "The merge map has only §§1–4" |
| K4 Status of the map: approved and ready to drive C3/C1 (`mm :1–5`) | **WRONG as a status claim** | The correction work has a five-review chain, all **CHANGES_REQUESTED** (`review-phase6-merge-map-fix-s24`, `-fix2`, `-fix3`, `-fix4`, `-fix5`, the last at 07:57Z). No APPROVED review names this file |
| K5 §1a: 49 `phase-plan*` references (`mm :16`) | **VERIFIED** | `exec :69` records "the 49 `phase-plan` refs"; the number is a citation of the execution plan, and the sentence is banner-scoped as historical |
| K6 §1b: GEMINI **16** refs in `cons` L31/L101/L121–123; memdio-issues **8** refs (`mm :47–48`) | **VERIFIED** | `cons :31,:101,:121–123` and the memdio list (`:36,:151,:250,:409`) are the counted occurrences; both are the consolidation plan's edit lists, not live-corpus counts |
| K7 §1b/§2c: both files user-gated, no automated execution (`mm :50,:196–202`) | **VERIFIED** | Rows present for `GEMINI.md` (S2 delete/banner), `memdio-issues.md` (S2 keep/move), `README.md` L18–26 (S2 verify/banner); `GEMINI.md` is absent and untracked, `memdio-issues.md` present |
| K8 §1c: `README.md` L18–26 perf table; Option A median+IQR, Option B banner (`mm :54–58`) | **VERIFIED** | Heading L18, header L20–21, five data rows L22–26, footnote L28; `cons :246–247` carries both options verbatim |
| K9 §1d: stale-claims inventory "15 ACTIVE / 6 OBSOLETE" (`mm :64`) | **VERIFIED** | `plans/stale-claims-recheck.md:13–14` "15 verified ACTIVE" / "6 verified OBSOLETE" |
| K10 §1d row 1: D5 row still says "READY, NOT DELETED" in `plans/phase-plan.md` (`mm :70`) | **VERIFIED** | `plans/phase-plan.md:55` "READY, NOT DELETED — 3 root files byte-identical and unreferenced" |
| K11 §1d row 2: `review-phase-plan-r4-staleness-20261212.md` L75 says "11 live" (`mm :71`) | **VERIFIED** | `:75` "**L242** (Phase 6) — … **10 `.md` files at R9 verification time; 11 live at R3 authoring time**" |
| K12 §1e: four legacy plans, ref counts ≤2 / 3 / 11 / 10 = 26 updates (`mm :89–94,:114`) | **VERIFIED** | All four files are tracked under `docs/history/`; the per-file counts match `work-p6-c1-census-s26.md:75–78` (IMPLEMENTATION ≤2, MVP 3, memdio 11, progress 10) and the stated total 26 is the exact sum |
| K13 §1f/§2a: `docs/releases/phase0/` untouched, clean (`mm :119–129,:171`) | **VERIFIED** | 9 tracked files; `git status --porcelain -- docs/releases/phase0/` empty; no chunk owns it |
| K14 §1g: `plans/phase3-linux-targets.md:320` carries `phase3-wheel极matrix.md` (`mm :137`) | **VERIFIED** | Line 320 still contains ``[phase3-wheel-matrix.md#L17-L21](../phase3-wheel-matrix.md#L17)``; the checker reports it as the one non-`.cao-tasks` failure |
| K15 §1h: `SKIP_DIRS` holds `.git`, `.venv`, `.venv_d2test`, `node_modules` and lacks `venv` (`mm :156`) | **PARTIAL** | All four named entries are present and `"venv"` is indeed absent (`scripts/check_relative_links.py:29`), so the proposed C6 change is still open; but the live tuple has seven entries — it also contains `"target"`, `".cao-tasks"`, `"dist"` — which the row does not mention |
| K16 §2a frozen paths: the two `.cao-tasks/20261205-phase0-resume/*` records are hash-checked (`mm :169–170`) | **WRONG as an executable check** | `.cao-tasks/` now contains only `verification/`; both named records are absent, so the `sha256sum` pre-check in §3 (L249–250) cannot run and the "frozen baseline" it relies on no longer exists in the tree |
| K17 §2d prohibited automations cite `cons` L265–L344 for the former C3.14, C3.5, C4.4, C1.4 (`mm :208–211`) | **VERIFIED** | `cons :316` is C3.14, `:272` C3.5, `:329` C4.4, `:248` C1.4 — all inside the cited span, and the reasons match the M2/M5/S2/S9 rules |
| K18 §2e: D-011 at L19 says push/tag/release not authorized (`mm :213–217`) | **WRONG** | D-011 begins at `dec :87` and records the *opposite* kind of decision — the user authorised pushing `phase2-python-ci` (`753805d..ceced5f`) and then merging to main via D-012. The no-push rule for Phase 6 doc work is real governance, but it is not D-011 and not at L19 |
| K19 §2f: `docs/release/`, `scripts/doc_drift_sweep.py`, `agents/` are C7-owned and excluded (`mm :225–235`) | **VERIFIED** | `docs/release/` (singular) and `agents/` are both absent; `scripts/doc_drift_sweep.py` does not exist; `docs/releases/phase0/` (plural) is the live frozen directory, so the exclusion is consistent |
| K20 §3.4 / §4A link expectations: baseline `FAIL=5` (1 project + 4 third-party) and post-execution `FAIL=0 WARN=0, exit=0` (`mm :256–258,:274–276`) | **PARTIAL** | `FAIL=5` is a correct citation of `exec :246–257`; today the strict run is `OK=531 WARN=0 FAIL=359`, exit 2, and `FAIL=0` is unreachable while the 85 `.cao-tasks/20261205-phase0-resume/` targets stay missing (`exec §8.5`). The banner marks the relative-link count historical, but §4A is still written as a sign-off gate |
| K21 §4C/§4D audit-trail checks: `ls plans/archive/*.md` "49+ files", `test -s plans/archive/phase0/CONSOLIDATION-SUMMARY.md` (`mm :287–292`) | **WRONG** | `plans/archive/` holds exactly one file, `CONSOLIDATION-SUMMARY.md` (2,453 B), and it sits at `plans/archive/`, not `plans/archive/phase0/` — the Flag 4 rename; the `test -s` therefore fails. `review-phase6-merge-map-fix4-s24.md` RC3 and fix5 RC4 still list this C5 path as unresolved |
| K22 §4E root keep-list loop requires `README.md status.md backlog.md decisions.md AGENTS.md rust-ai-tooling.md` (`mm :294–295`) | **WRONG as an executable check** | Five of the six exist; `AGENTS.md` does not (absent, untracked, gitignored at `.gitignore:199`), so the loop exits non-zero and "root keep-list intact" can never print |
| K23 §4F: no Claude attribution docs (D-010) (`mm :297–298`) | **VERIFIED** | `CLAUDE.md`, `WARP.md`, `CLAUDE_INTEGRATION.md` and `.claude/` are all absent |
| K24 §2b keep-list rows: `AGENTS.md` "not moved", `rust-ai-tooling.md`, `backlog.md`, `LICENSE` etc. (`mm :187–194`) | **PARTIAL** | `rust-ai-tooling.md`, `backlog.md`, `LICENSE`, `opencode.json`, `.cargo/config.toml`, `Cargo.lock`, `pyproject.toml` all exist and are not in any chunk set; `AGENTS.md` is absent, so the row describes a file that no longer exists rather than one being kept |

**Defect count:** 3 major (D1–D3), 4 minor (D4–D7); K5/K8/K20's stale figures are bannered as
historical and count as citations, not defects.

## 1. The document under test

| Property | Value |
|---|---|
| Path | `plans/phase6-docs-merge-map.md` |
| Size / lines | 16,853 B / 303 lines |
| SHA-256 | `aa7af490f222ec3ffcd33e7d04cb5d84831f6e3d27261cec129a2bb8f5b56626` |
| Git | tracked, clean; blob `4360b46ebca99caaa26350ff20e7491720a57f1f` at HEAD and in the worktree; committed `dfdef82` 2026-12-17 08:28:07Z |
| mtime | 2026-12-17 03:31:38Z (the 2026-12-17 correction banner was added then) |
| Reviews | Five fix-chain reviews, **all CHANGES_REQUESTED**: `review-phase6-merge-map-fix-s24` (04:38), `-fix2-s24` (06:52), `-fix3-s24` (07:10), `-fix4-s24` (07:44), `-fix5-s24` (07:57). No review approves the map; fix4 and fix5 both record that it still ends at §4 |
| Stated mode | PLANNING-ONLY (`mm :3`) |

## 2. Defects

| # | Severity | Defect | Evidence |
|---|---|---|---|
| D1 | **Major** | The 2026-12-17 correction banner promises that the authoritative replacement for the historical counts, C3 wildcard examples, C5 destination paths and relative-link count is "in §5 below", and that "§5 supersedes conflicting instructions elsewhere in this historical map". The file has no §5; it ends at §4. Anyone executing the map therefore falls back to the superseded §1–§4 instructions the banner itself forbids | `mm :7,:11–303`; `review-phase6-merge-map-fix4-s24.md:5`; `-fix5-s24.md:5` |
| D2 | **Major** | Post-execution check D tests `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`. That path does not exist: Flag 4 renamed the summary to `plans/archive/CONSOLIDATION-SUMMARY.md`, which is where the 2,453 B stub lives. Section 4's sign-off set therefore cannot pass | `mm :290–292`; `ls` result; `plans/archive/` listing; fix4 RC3 |
| D3 | **Major** | Post-execution check E and the §2b keep-list both require `AGENTS.md` at the repo root. It is absent, untracked and gitignored, so the `test -f` loop fails and the "root keep-list intact" assertion is dead | `mm :187,:294–295`; `.gitignore:199`; `ls AGENTS.md` → absent |
| D4 | Minor | The header cites `decisions.md` D-010 at L23 and D-011 at L19. D-010 is at L64 and D-011 at L87; L23 and L19 hold unrelated text | `mm :4`; `dec :44,:64,:87` |
| D5 | Minor | §2e attributes "Push/tag/release NOT AUTHORIZED" to D-011 at L19. D-011 is the decision that *authorised* a push (`phase2-python-ci`, `753805d..ceced5f`) and D-012 then merged to main; the Phase 6 no-push rule is real but is not this ruling | `mm :213–217`; `dec :87–91` |
| D6 | Minor | §1h describes `SKIP_DIRS` as four entries plus the proposed `"venv"`. The live tuple also contains `"target"`, `".cao-tasks"` and `"dist"`, which changes what the checker already skips and therefore how the FAIL baseline is read | `mm :156`; `scripts/check_relative_links.py:29` |
| D7 | Minor | §2a/§3 hash-check `.cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md` and `HANDOFF-2026-12-11-supervisor-restart.md` as the frozen baseline, and the header cites `.cao-tasks/20261212-phase6/must-not-automate-checklist.md` (M1–M9/S1–S9) as an input. `.cao-tasks/` now contains only `verification/`; all three paths are absent, so the pre-execution step cannot produce a baseline | `mm :4,:169–170,:249–250`; `ls .cao-tasks` |

## 3. Detail

### 3.1 What the map gets right

The per-file inventory in §1 is accurate where it names live artifacts: both root-doc questions with
their exact option text and reference counts, the README perf-table window and its two options, the
D5 and "11 live" stale rows, the four legacy plans with per-file reference counts that sum to the
stated 26, the `极` typo line, the frozen release directory, the four prohibited automations with
correct `cons` line spans, and the C7 path exclusion. Section 2's freeze tables are the right shape:
`decisions.md`/`status.md` append-only checks, the H1–H4 golden files, and the C7-owned paths.

### 3.2 Why the map cannot yet drive execution

Three independent blockers:

1. **No authoritative section.** §5 is referenced twice and absent; the fix chain (five reviews, all
   CHANGES_REQUESTED) has repeatedly asked for a per-file disposition manifest and an exact link
   rewrite inventory instead.
2. **Two sign-off checks are unsatisfiable as written** (D2, D3) — one because of the Flag 4 rename,
   one because of the D-010 purge.
3. **A pre-execution check is unsatisfiable too.** Sections 2a and 3 hash-check two
   `.cao-tasks/20261205-phase0-resume/` records that no longer exist (the directory now holds only
   `verification/`), so the "frozen baseline" step cannot produce a baseline.

### 3.3 Control-chain conflict (note, not a defect of the map's text)

The map is **not** in the current C3 live set. The C3 regeneration command
(`plans/phase6-c3-prep-s23.md` §2.1, reproduced in `plans/phase6-c3-live-inventory-fix-s24.md` §2)
keeps 12 files live and makes every other top-level `plans/*.md` an archive candidate — the merge
map, the chunk precheck and the user-gated items among them. Archiving the document that defines
C3's own moves is precisely the open "preserve the control chain" item
(`review-phase6-c3-prep-s23.md:10`, `review-phase6-c3-live-inventory-fix-s24.md` review note). The
map's own §1a exclusion list omits itself as well.

## 4. Read-only statement

Only this report was written inside the repo; no Git mutation, no network call, no test, build or
benchmark. Facts came from `stat`, `wc`, `sha256sum`, `git hash-object`, `git rev-parse`, `git log`,
`git status`, `ls`, `find`, `grep`, `sed`, `nl`, `date -u`, and a previously captured
`/tmp/opencode/c1-live-s26.out` strict-checker head line. Caveats: (a) the worktree is shared, so
counts and line numbers are point-in-time; (b) the map is dated 2026-12-12 and corrected on
2026-12-17, so where the banner scopes a historical number (the 49 refs, the FAIL=5 baseline) it is
treated as a citation and marked accordingly; (c) the fresh `FAIL=359` figure comes from the same
session's read-only run, not from a run made for this task.
