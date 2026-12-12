# Phase 6 — Operational Release and Documentation Consolidation (DETAILED PLAN)

**Task:** P6 (`backlog.md` L30) · **Output:** this file only · **Date:** 2026-12-11
**Author:** developer worker (Qwen4 Max, martllm), CAO worker under supervisor `19c29b58`
**Mode:** PLANNING-ONLY per D-003 (`decisions.md` L26). No source edits, no remote-host access, no credentials, no benchmarks, no commit/push/tag. Exactly one new file written: `plans/phase6-ops-docs.md`.
**Status:** DRAFT — unapproved. Phase 6 itself is INFERRED/LOW confidence in the reconstructed plan (`plans/phase-plan.md` L145); this detail plan inherits that caveat and must be reviewed (R4, `backlog.md` L36) and user-approved before any execution.

---

## 1. Mandate

`plans/phase-plan.md` L143–151 defines Phase 6:
- **Goal (L147):** "make the release maintainable by someone who was not in the session."
- **Work (L149):** one authoritative release/runbook set replacing the root-level scatter of `e*-review.md`, `release-handoff-review*.md`, `HANDOFF-*`; automated stale-claim sweep (hash/pin drift vs HEAD); remote-host lifecycle automation (Agent37 create/verify/delete, no credentials persisted); archived evidence index; final release state audit.
- **Entry (L151):** Phase 1 released. **Exit (L151):** a single runbook path reproduces a release from a clean checkout; no stale pins or hashes in any shipped doc.

This plan designs all five work items, grounded in files actually read (listed in §9). It does **not** re-do sibling work: P11 (`plans/stale-claims-inventory.md`, landed) owns the claim inventory; P7 (`plans/release-cut-workflow.md`, landed) owns git sequencing; P8 (`plans/phase0-risk-register.md`, landed) owns the risk register. Phase 6 consumes their outputs.

---

## 2. Current-state inventory (verified read-only, 2026-12-11)

### 2.1 Repo root — 19 `.md` files (counted via `ls -1 *.md | wc -l`)

**Session-review scatter (7 files, 201 lines total)** — the consolidation target named in `plans/phase-plan.md` L149:

| Root file | Bytes | Lines | Task-dir copy? | Triage verdict (`.cao-tasks/20261205-phase0-resume/root-doc-triage-20261211.md`) |
|---|---:|---:|---|---|
| `e3-decision-request-review.md` | 1894 | 31 | DIFFERS | SUPERSEDED — root lacks Round 2 content (L26–29) |
| `e4-runbook-result-accuracy.md` | 1775 | 16 | DIFFERS | Both functional; root more detailed (L31–35) |
| `macos-wheel-check-proposal-review.md` | 2752 | 34 | none | APPROVED / ACTIONABLE (L13) |
| `release-handoff-review.md` | 2186 | 22 | none | APPROVED / ACTIONABLE (L9) |
| `release-handoff-review-2.md` | 2062 | 17 | none | CHANGES_REQUESTED / **STALE** (L11) |
| `wheel-link-validation-execution-review-2.md` | 2083 | 37 | none | APPROVED / ACTIONABLE (L12) |
| `wheel-link-validation-execution-review-2-caveats.md` | 2852 | 44 | none | APPROVED / non-blocking caveats (L14) |

Byte sizes/line counts measured with `wc`; "DIFFERS" verified with `cmp -s` against `.cao-tasks/20261205-phase0-resume/` copies. All 7 are untracked (`git status --porcelain` shows `??` for each).

**Other root docs (not scatter, keep or repurpose):**
- `README.md` (13,253 B) — product doc; contains an unsourced performance table (L18–26), see §4.2 item 3.
- `dev-result.md` (14,662 B) — distribution-followup result (native package rename `memdio_rs_native`, loader activation, fallback); DIFFERS from task-dir copy; untracked.
- `rust-analyzer-crash.md` (33,452 B) — tooling incident record; untracked. Related open fix: RA durability (`rust-toolchain.toml` components) is unapproved/unapplied per `HANDOFF-2026-12-11-supervisor-restart.md` §6.6.
- `rust-ai-tooling.md` (6,169 B) — mandatory Rust routing rules (AGENTS.md pointer); keep at root.
- Session state: `status.md` (179 lines), `backlog.md` (48 lines), `decisions.md` (35 lines) — all untracked; these are the live supervisor state trio, not release docs.
- Agent pointers remaining after D-010 (2026-12-12) are `GEMINI.md`, a squad pointer, and `AGENTS.md`, which points at squad + `rust-ai-tooling.md`.

**Already cleaned:** D5 deleted 3 byte-identical root duplicates (`e4-auth-runbook-path-consistency-review.md`, `e6-gate-run-checklist-draft.md`, `manifest-pending-recheck.md`) — `HANDOFF-2026-12-11-supervisor-restart.md` §4 row 1; sha256 identity evidence in `d5-deletion-readiness-20261211.md` (table, L5–9). The 7 files above are what remains.

### 2.2 Task archive — `.cao-tasks/20261205-phase0-resume/`

Measured counts: **691 entries, 641 `.md` files**; of those, **209** match `*-review*`, **138** match `*-task*`, **102** match `*result*`; **27** match `e*-review*`; **3** `HANDOFF-*` (`HANDOFF-2026-12-10.md`, `HANDOFF-2026-12-11.md`, `HANDOFF-2026-12-11-supervisor-restart.md`); **4** `release-handoff*` (`release-handoff.md`, `-fix-log.md`, `-review-3.md` plus the fix log); ~50 filenames contain `runbook`. There are 17 `.cao-tasks/` task directories in total (`ls .cao-tasks/`), the largest being this one.

**The four live runbooks today** (all in the task dir):

| Runbook | Size | Header status | Role |
|---|---:|---|---|
| `e4-wheel-rebuild-runbook.md` | 21,629 B / 400 L | "DRAFT. NOTHING HERE HAS BEEN EXECUTED" (L6–8), Rev 2+ | wheel rebuild + per-host validation |
| `e5-preflight-runbook.md` | 44,022 B / 760 L | "READY TO EXECUTE — NOT EXECUTED" (L2–3); re-frozen 2026-12-11, 19/19 paths match HEAD `6f7ba48` per gate ledger | per-host preflight, 18-row MD5 gate + rust.yml reference-only (L71) |
| `e6-execution-runbook.md` | 3,875 B / 68 L | "READY TO EXECUTE / NOT EXECUTED" (L2); pass = exit 0 **and** `gate.passed == true` (L60) | four gate runs `{mac,a37}×{short,long}` |
| `next-session-runbook.md` | 24,558 B / 326 L | Rev 3, READY-TO-EXECUTE/NOT-executed (L1) | Phase 0 commit prep §A/§B + **§C heredoc = authoritative build-tree hash lock** |

**Hash authority chain (critical for the merge):** `postfix-SOURCE_HASHES.txt` L14–23 declares itself a *historical capture* (2026-12-09 at `c1c4848`) and states "the §C heredoc in `next-session-runbook.md` is authoritative (14 rows: 10 frozen + 4 re-frozen); this file's lock table is provenance only." Its addendum also records deliberately deferred lock-table rows (L26 `run_bench.py`, L30 `_loader.py`, L31 `__init__.py`, mirror L48) tracked by `c-refreeze-plan-20261211.md` §5.3. Any consolidated runbook must preserve this precedence, not flatten it.

**Existing index:** `DELIVERABLES-INDEX.md` (task dir) — "Last built: 2026-12-10" (L5). It predates all session-3 artifacts (C capture `e4-a37-buildtree-md5.md`, `postfix-preflight-{a37,mac}.txt`, the restart handoff), so it is already stale as an index.

### 2.3 `docs/` — historical roadmaps only

`docs/` contains only `history/` with 4 files: `IMPLEMENTATION_PLAN.md` (2,080 B), `memdio-complete-plan.md` (37,024 B), `MVP_PLAN.md` (2,051 B), `progress-checklist.md` (2,798 B). `plans/phase-plan.md` (disambiguation warning, "How this document was built" section) explicitly states these use **different, historical phase numbering** and were deliberately not merged. Phase 6 must keep them quarantined as history, not fold them into the release set.

### 2.4 Live git state (verified read-only this session)

`git rev-parse --abbrev-ref HEAD` → `phase0-ci-verify`; `git log --oneline -3` → `62096dd` (chore(gitignore), D4) / `6f7ba48` / `16c6208`; `main` = `c1c4848`; both phase0 branches at `62096dd`, ahead 1 of origin (`6f7ba48`), nothing pushed (`HANDOFF-2026-12-11-supervisor-restart.md` L34). `git show --stat 62096dd` → **only `.gitignore`, 22 insertions**. Working tree: 19 untracked top-level entries, no tracked modifications.

---

## 3. Design item 1 — ONE authoritative release/runbook set

### 3.1 Target layout (execution-phase proposal; nothing created now)

New canonical home: **`docs/release/`** — tracked, shipped, versioned with the release. Five documents, one owner per fact:

| # | File | Content | Absorbs (source of truth today) |
|---|---|---|---|
| 1 | `docs/release/README.md` | Entry point: reading order, doc map, "what is verified vs not" pointer | new; replaces ad-hoc read-order lists in the 3 HANDOFF files |
| 2 | `docs/release/release-state.md` | Single live gate ledger E1–E6 + branch/artifact/wheel-hash truth + links to evidence | live rows of `gate-ledger-recheck-20261211.md`, `final-release-state-audit.md`, `branch-state-recheck-20261211.md`, wheel SHA256s from handoff L58 |
| 3 | `docs/release/runbook.md` | ONE executable release runbook, sections §A–§F below | merge of `next-session-runbook.md` (§A/§B/§C), `e4-wheel-rebuild-runbook.md`, `e5-preflight-runbook.md`, `e6-execution-runbook.md` |
| 4 | `docs/release/ops.md` | Remote-host lifecycle, env-server procedure, Mac SSH procedure, locale rules, cleanup | §5 of this plan; `20261204-benchmark-machines/dev-result.md` L45–61; handoff §5/§8 |
| 5 | `docs/release/evidence-index.md` | Archived evidence index across all 17 task dirs, status legend, supersession map | successor to `DELIVERABLES-INDEX.md` (L5 stale); consumes P12 output when it lands |

**Runbook §A–§F skeleton** (merge, not rewrite — semantics preserved verbatim where possible):
- **§A Start conditions & git prep** — from `next-session-runbook.md` §A/§B; git sequencing *delegates to the approved P7 workflow* (`plans/release-cut-workflow.md`), never duplicates it.
- **§B Source-hash freeze gate** — the `next-session-runbook.md` §C heredoc stays the single authoritative hash lock (per `postfix-SOURCE_HASHES.txt` L14–23). The historical manifest is linked as provenance, never inlined as live values.
- **§C Wheel rebuild + validation** — from `e4-wheel-rebuild-runbook.md` (Rev 2+ reviewed content).
- **§D Per-host preflight** — from `e5-preflight-runbook.md`: 18-row executable MD5 gate + rust.yml reference-only (L71, L146–173), fail-closed staging, stop-at-first-failed-box. **HEAD-pin semantics must be re-decided at merge time** (see §4.2 item 1 and §8 risk R2).
- **§E Gate runs** — from `e6-execution-runbook.md`: four runs, tolerance `0.25` explicit, pass = exit 0 ∧ `gate.passed == true` (L60), artifact names `postfix-gate-{mac,a37}-{short,long}.{json,md}`.
- **§F Archive, cleanup, release cut** — artifact SHA256/size recording, per-host cleanup and isolated-instance deletion checks (`e6-execution-runbook.md` L66), tag/publish steps marked **USER-OWNED** (handoff L34, §8).

### 3.2 Document lifecycle rules (adopt existing conventions, make them explicit)

1. **One canonical owner per fact.** Gate status lives only in `release-state.md`; hashes only in runbook §B; host procedure only in `ops.md`. Everything else links.
2. **Historical docs are never rewritten.** Append dated addenda or supersession banners — the established pattern (`postfix-SOURCE_HASHES.txt` L14 addendum; `stale-claims-sweep.md` L2 superseded banner; `final-gate-ledger-check.md` dated annotation per gate ledger item 10).
3. **`.cao-tasks/` is an immutable archive.** No consolidation edits inside it; the canonical set copies content out and links back.
4. **Root scatter disposition** (execution phase, user-approved, D5-style): for each of the 7 files in §2.1, first re-verify byte-identity and reference-freedom (`d5-deletion-readiness-20261211.md` method: sha256 + `cmp` + `git grep`/`rg` reference check), then **move** (not delete) into the task dir under an `archive/root-scatter-20261211/` subfolder, preserving filenames so existing references in task-dir docs keep resolving. `release-handoff-review-2.md` is STALE (triage L11) — it gets a supersession banner pointing at `release-handoff-review-3.md` (task dir) before archiving. The two DIFFERS files (`e3-decision-request-review.md`, `e4-runbook-result-accuracy.md`) need a canonical-version ruling first (triage L50 already flags this).
5. **Shipped-doc set** after consolidation: `README.md`, `docs/release/*`, `rust-ai-tooling.md`, agent pointers, `docs/history/*` (bannered as historical). Session state (`status.md`, `backlog.md`, `decisions.md`) stays root-level and untracked-or-committed per supervisor decision — it is session machinery, not release documentation.
6. **Agent pointer dedup — DONE:** D-010 resolved the redundant agent pointers on 2026-12-12. The remaining pointers are `GEMINI.md` and `AGENTS.md`.

### 3.3 Merge safety

The e5 re-freeze precedent is the template: plan → independent diff audit → apply → re-verify (`e5-refreeze-plan-20261211.md`, `e5-refreeze-diff-audit-20261211.md`, `c-refreeze-diff-audit-20261211.md` per gate ledger E5 row). The runbook merge must ship with a **diff audit proving the union of executable blocks is semantically unchanged** (modulo the decided HEAD-pin fix), reviewed by a second agent before it becomes canonical.

---

## 4. Design item 2 — automated stale-claim sweep (hash/pin drift vs HEAD)

### 4.1 Why automation

The gate ledger consolidated **11 stale statements** in one audit (`gate-ledger-recheck-20261211.md` L18–30), and P11 has since found **31 stale/contradictory claims across 7 files** (`plans/stale-claims-inventory.md`, Executive Summary). Manual sweeps exist (`stale-claims-sweep.md` — 509 files swept 2026-12-10; `stale-line-ref-sweep-part1/2.md`) but they are one-shot and themselves go META-STALE (legend, `stale-claims-sweep.md` L9–11). Drift recurs after *every* commit touching frozen paths — items 4 and 9 of the ledger show rust.yml drifting twice in two days.

### 4.2 Live drift instances verified THIS session (seed cases for the sweep)

1. **HEAD pin drift in the e5 runbook.** `e5-preflight-runbook.md` L124 (`git rev-parse HEAD # expect 6f7ba4806c59…`) and L191 (fail condition "HEAD ≠ `6f7ba480…` with manifest-matching tree") vs live HEAD `62096dd` (verified via git, §2.4). Since `62096dd` changes only `.gitignore` (verified `git show --stat`), the 19 frozen paths are unaffected — but the runbook's literal staging gate would FAIL today. **Decision needed at merge:** strict pin allowlist (`{6f7ba48, 62096dd, …}`) vs "HEAD arbitrary, frozen-path MD5s must match" semantics. The latter is more maintainable; the former is the reviewed status quo. Do not silently change it (R2).
2. **The gate ledger itself is now stale.** `gate-ledger-recheck-20261211.md` L23 (item 4) and L32–38 ("Live-state facts") say C/D/E unexecuted and `e4-a37-buildtree-md5.md`/`postfix-preflight-*` absent; the restart handoff L46–48 records C and D **DONE** (14/14 MD5s; GREEN 18/18 both hosts) and E held. Classic META-STALE — the sweep must classify dated audits as HISTORICAL once superseded, and only flag *live* docs.
3. **README performance table marked NEEDS-SOURCE.** `README.md` L18–26: 67 ms store / 15 ms retrieve / <1 ms FTS5 / 150 ms semantic / 127 ms cold start — provenance not found in repo, marked with footnote referencing `phase4-results/mac/results/` for verified timing data. `plans/phase4-claims-audit.md` classifies as NEEDS-SOURCE. Phase 6 can either find source data or remove. Exit criterion: every shipped timing number cites a Phase-4-style report, or is explicitly marked unverified/removed.
4. **Evidence index stale.** `DELIVERABLES-INDEX.md` L5 "Last built: 2026-12-10" — missing all session-3 artifacts (handoff L46–47: `e4-a37-buildtree-md5.md` 5,543 B; `postfix-preflight-a37.txt` 13,596 B; `postfix-preflight-mac.txt` 7,826 B).
5. **Known-deferred manifest rows.** `postfix-SOURCE_HASHES.txt` addendum: lock-table rows L26/L30/L31/L48 deliberately deferred to the authorized run step. The sweep must carry these as **HELD** (intentional, tracked) rather than STALE, with an expiry condition ("resolved when §C re-freeze rows applied").
6. **Phase-plan Phase 0 table superseded.** `plans/phase-plan.md` Phase 0 rows (D4 "uncommitted", D5 "READY, NOT DELETED", E5/E6 "NOT STARTED") contradict handoff §4; P11 inventory items 1–3 confirm. The phase-plan needs a dated supersession addendum, not a rewrite (it is the user's unapproved reconstruction).

### 4.3 Sweep mechanism design — `scripts/doc_drift_sweep.py` (execution-phase artifact)

Read-only, stdlib-only Python (no new deps; Python CI is red per handoff §5.4, so the sweep must not depend on it). Design:

**Inputs**
- `docs/release/sweep-manifest.json` — canonical doc list, frozen-path→MD5 registry (extracted once from runbook §B heredoc, then machine-owned), wheel SHA256 registry, HEAD-pin policy (allowlist or tree-match mode, per R2 decision), HELD items with expiry conditions.
- Seed claim list from P11 (`plans/stale-claims-inventory.md`) for status-string checks.

**Checks (each emits findings with file+line)**
1. **Hash drift:** for every frozen path, recompute MD5 from `git show HEAD:<path>` and from the working tree; compare to registry. Report path, expected, got-at-HEAD, got-in-tree. (Method precedent: gate ledger header — independent recomputation of all 19 frozen MD5s.)
2. **HEAD pin:** `git rev-parse HEAD` vs policy; also scan canonical docs for 40-hex SHA tokens and flag any presented as "current" that is not HEAD or an allowlisted ancestor.
3. **Wheel fingerprints:** re-hash archived wheels in `dist/` (SHA256) vs registry (handoff L58 values; gate ledger E4 row re-hash precedent).
4. **Status-claim drift:** regex for live-status phrases ("NOT STARTED", "NOT EXECUTED", "uncommitted", "READY, NOT DELETED", "no live CI run yet") in canonical docs; compare against `release-state.md` truth table. Dated/historical docs exempt.
5. **Cross-reference integrity:** every `file.md L<n>` / `§` anchor cited in canonical docs must resolve (file exists, line in range) — automates the `stale-line-ref-sweep-part1/2.md` method.
6. **Secret scan:** fail on any credential-shaped string (API keys, `ENV_TOKEN=` values, passwords) in canonical docs and sweep output — precedent: `secrets-scan.md` (task dir). Output redacts as `<REDACTED>` (handoff L98).

**Classification** — reuse the proven legend (`stale-claims-sweep.md` L9–11): **STALE** (live doc asserts superseded state → actionable), **HISTORICAL** (dated log/snapshot → exempt), **HELD** (intentional, tracked with expiry), **META-STALE** (a sweep whose finding was since fixed → auto-close).

**Output & exit codes:** `drift-report.json` + human `.md`; exit 0 = clean, 1 = STALE findings, 2 = tool error (missing path, unreadable file). Fail-closed. All sort/comparison pipelines use `LC_ALL=C` — the D-001 lesson (`decisions.md` L6; handoff L56; `postfix-preflight-mac.txt` L40, L51).

**Cadence & hooks:** run (a) after any commit touching a frozen path, (b) before any release cut (P7 workflow calls it as a pre-tag gate), (c) on demand. Optional CI job only after Phase 2 restores Python CI green — do not couple the sweep to the red workflow.

**Scope tiers:** Tier 1 canonical (`docs/release/*`, README) — must be clean to exit Phase 6. Tier 2 session state (`status.md`, `backlog.md`, `decisions.md`, `plans/*`) — current-or-annotated. Tier 3 archive (`.cao-tasks/`, `docs/history/`) — exempt, banner-checked only.

---

## 5. Design item 3 — remote-host lifecycle automation (no credentials persisted)

### 5.1 Existing assets (verified by reading, not by running)

- **`.cao-tasks/20261204-benchmark-machines/a37.py`** (3,959 B, read in full): minimal Agent37 client. `get_key()` (L25–38) reads `AGENT37_API_KEY` from env or fetches it from `http://127.0.0.1:8765/env` with `Bearer $ENV_TOKEN`; **never prints the key, never reads `.env`**. Subcommands: `create` (defaults: template `agent37-base`, 2 vCPU / 4 GB / 12 GB, region us, auto-sleep 1800 s, budget cap 0), `list`, `get`, `delete`, `exec` / `exec-root` / `exec-bg` (sandbox API).
- **Verified lifecycle procedure** (`.cao-tasks/20261204-benchmark-machines/dev-result.md` L45–61): create → poll `get` until `running` → exec → `delete` → confirm `GET` 404 **and** `list` empty. Billing precheck `GET /v1/billing` (L39). Instance `qmtcj5rq3r` full cycle verified 2026-12-04; deletion permanent, ends billing (L60–61).
- **Session-3 helpers** (handoff §4 note: "secret-free, safe to keep"): `c-capture-transfer.py`, `c-e5-a37-upload.py`, `pull_a37_file.py`, `pull_mac_file.py` (task dir).
- **Mac Mini path** (`mac-retry-result.md` L16, L38, L70): Tailscale node, password SSH via `expect` (no `sshpass` on the operator machine), password supplied at runtime in-memory only. Reachability precheck required — the node was offline earlier (`dev-result.md` Summary; CAO memory entry 2026-12-04).
- **Standing secrets rule** (handoff L98): credentials from env-server at use time, redacted `<REDACTED>`, never persisted; root path 404 is normal.
- **Open lifecycle debt** (handoff L57): instance `qolohnofwe` (`memdio-c-md5-20261211`) STILL RUNNING (auto-sleeps after 30 min idle); deletion awaits USER approval; never delete other users' resources.

### 5.2 Automation design — promote to `scripts/a37.py` + `docs/release/ops.md`

Execution-phase work (user-authorized; remote actions remain individually gated):

1. **Promote `a37.py` to `scripts/a37.py`** unchanged in its secrets contract, plus new subcommands:
   - `ensure --name memdio-<purpose>-<date>` — idempotent create-or-reuse: `list` first, match by exact name prefix `memdio-`; reuse a running match, else create. Prevents duplicate paid instances.
   - `wait-running ID --timeout 300` — poll `get` with backoff; fail closed on timeout.
   - `verify ID` — host fingerprint capture (uname, Python version, glibc) compared against the expected profile recorded in `e4-a37-buildtree-md5.md` (Debian 12, glibc 2.36, Python 3.11.2 — handoff L46). Mismatch → stop before any transfer.
   - `delete ID --confirm` — delete, then verify 404 + name absent from `list`; write the confirmation into the instance registry. **Refuses any instance whose name does not start with `memdio-`** (hard guard for the handoff L57 rule).
   - `prune --dry-run` — list `memdio-*` instances with age/idle state; default dry-run; actual deletion only with explicit per-instance user approval. No TTL auto-delete in v1.
2. **Instance registry** — `.cao-tasks/<task>/instances.json`: id, name, purpose, created-UTC, last-status, deleted-UTC, deletion-confirmation. **No credential fields, ever.** Gives the supervisor a one-command answer to "what is still running and billing?" (the `qolohnofwe` disclosure problem).
3. **Lifecycle state machine in `ops.md`:** `create → wait-running → verify → transfer frozen tree (c-capture-transfer.py pattern, MD5-gated) → run (preflight/gate per runbook §D/§E) → capture artifacts (pull_*_file.py) → delete --confirm → registry closed`. Every transition logs a secret-free line; any failure stops the machine and leaves the instance for explicit supervisor decision (never silent auto-delete on error).
4. **Billing guard:** `GET /v1/billing` before every create (dev-result L39 precedent); refuse create if past-due. Budget cap stays 0 (managed) as in `a37.py` defaults.
5. **Mac Mini procedure in `ops.md`:** `tailscale status` reachability precheck → expect-driven SSH (password in-memory only) → **`LC_ALL=C` on every sort/comparison pipeline** (D-001 lesson, pending user ruling — if the user rules option (b), the set-comparison variant replaces it; ops.md must record whichever is ruled).
6. **Verification of the automation itself:** one authorized end-to-end rehearsal on Agent37 (create → verify → delete → 404 confirm) with a secret scan of all produced artifacts, before the automation is declared done. No benchmark workload needed for the rehearsal.

---

## 6. Entry and exit criteria

### Entry (all required; none met today)
1. Phase 1 released per `plans/phase-plan.md` L151 — i.e., E6 four runs PASS, tag cut (P7 workflow executed under user authorization). Today E is HELD (`backlog.md` "Current phase gate"; handoff L48).
2. D-001 ruled by the user (`decisions.md` L6–16) — the locale decision changes runbook §D and ops.md content.
3. `plans/phase-plan.md` Phases 1–6 approved (handoff §6.3) and this plan reviewed via R4 (`backlog.md` L36).
4. Sibling inputs landed and reviewed: P7 release-cut workflow, P8 risk register, P11 stale-claims inventory (all three present in `plans/` today), P12 evidence index (assigned per `status.md` L175; **not yet landed** — `plans/` contains no evidence-index plan at writing time).
5. Planning-only hold (D-003) lifted by the supervisor; remote/credential/destructive actions individually user-authorized (handoff §8).

### Exit (all required, each mechanically checkable)
1. **Single runbook path:** `docs/release/runbook.md` §A–§F reproduces a release from a clean checkout in an authorized dry run; diff audit proves semantic preservation of the four source runbooks (§3.3).
2. **Sweep green:** `doc_drift_sweep.py` exit 0 on Tier 1 (canonical) docs — no STALE pins/hashes/status claims; HELD items all carry expiry conditions; report archived.
3. **Root scatter resolved:** the 7 files of §2.1 archived with reference checks (or bannered canonical versions per triage rulings); root holds only the shipped set + session state (§3.2 rule 5).
4. **Evidence index current:** `docs/release/evidence-index.md` covers session-3 artifacts (C capture, both preflights, restart handoff) and all 17 task dirs; `DELIVERABLES-INDEX.md` bannered superseded.
5. **Lifecycle automation verified:** §5.2 rehearsal passed with 404+list confirmation; registry exists; `qolohnofwe` disposition resolved by user decision (delete or explicitly retain — handoff L57/L68).
6. **No secrets persisted:** secret scan clean over `docs/release/`, `scripts/`, registries, and rehearsal artifacts.
7. **README claims honest:** every performance number sourced to a ≥5-repeat median+IQR report (Phase 4 output) or marked unverified/removed (`README.md` L18–26 today).
8. **Final release state audit:** a fresh independent audit (pattern: `final-release-state-audit.md` + gate-ledger recheck) confirms 1–7 and is indexed.

---

## 7. Execution-phase work breakdown (single-file outputs; nothing starts now)

| ID | Task | Depends on | Output (one new file each) |
|---|---|---|---|
| W1 | Runbook merge plan: exact section mapping + HEAD-pin policy decision brief (R2) | Entry 1–3 | `plans/phase6-runbook-merge-plan.md` |
| W2 | Apply merge → `docs/release/runbook.md` + independent diff audit | W1 approved | `docs/release/runbook.md` (+ audit file by reviewer) |
| W3 | `release-state.md` + `docs/release/README.md` from live ledger/handoff truth | W2 | `docs/release/release-state.md`, `docs/release/README.md` (two files → split into W3a/W3b if the one-file rule applies per task) |
| W4 | Sweep manifest + `scripts/doc_drift_sweep.py` + first full sweep report | W2, P11 | `scripts/doc_drift_sweep.py` (+ manifest/report as separate tasks) |
| W5 | `scripts/a37.py` promotion + registry schema + `docs/release/ops.md` | Entry 5, D-001 | `docs/release/ops.md` (script promotion = separate approved code task) |
| W6 | Root-scatter archive moves (D5-method, user-approved) + supersession banners | W3 | archive manifest file |
| W7 | Evidence index rebuild (consumes P12) | W3, P12 | `docs/release/evidence-index.md` |
| W8 | Authorized lifecycle rehearsal + final release state audit | W4, W5 | rehearsal report; audit report |

Every W-task ends with an inbox report; destructive/remote steps carry explicit user authorization references. Reviews follow the two-agent pattern used throughout Phase 0 (result + independent review).

---

## 8. Risks and open questions

- **R1 — Merge semantic drift.** Four runbooks, ~108 KB combined, overlapping hash tables. Mitigation: §3.3 diff-audit gate; heredoc §C remains the only hash authority.
- **R2 — HEAD-pin policy (user/supervisor decision).** Strict pin (reviewed status quo, fails at `62096dd` today) vs frozen-tree-match (maintainable, weaker provenance). §4.2 item 1. Do not infer.
- **R3 — Archive moves break references.** Task-dir docs cite the root filenames (grep found references in `root-md-integrity-scan.md`, `final-release-state-audit.md`, `commit-readiness-inventory.md`, others). Mitigation: preserve filenames inside the archive subfolder; re-run cross-ref check (sweep check 5) after moves.
- **R4 — Python CI red** (handoff §5.4) blocks any CI hook for the sweep until Phase 2. Sweep stays standalone.
- **R5 — Live API drift.** `a37.py` was verified 2026-12-04; Agent37 API behavior today is unverified (no remote access under the hold). The §5.2 rehearsal is the mitigation.
- **R6 — Billing leak.** `qolohnofwe` still exists (handoff L57); auto-sleep ≠ deletion. Registry + prune dry-run surface it; deletion remains user-gated.
- **R7 — backlog/status mismatch.** `backlog.md` ready-task table lists P1–P8 only (L20–36); `status.md` L175 additionally assigns P9–P12. P11/P12 exist in the latter but not the former. Supervisor should reconcile so Phase 6 entry condition 4 is unambiguous. (P9 `phase1-gate-execution.md` has landed despite not being in the backlog table.)
- **Open questions for the user:** (a) HEAD-pin policy R2; (b) canonical version of the two DIFFERS root files (triage L50); (c) is `docs/release/` the right permanent home vs `docs/` root; (d) should `dev-result.md` / `rust-analyzer-crash.md` be archived into task dirs or kept as root engineering notes; (e) confirm Phase 6 entry really waits for Phase 1 release, or may start its doc-consolidation half earlier under explicit authorization (the plan as reconstructed says wait — `plans/phase-plan.md` L151).

---

## 9. Sources actually read (grounding list)

Read in full or in cited sections this session: `HANDOFF-2026-12-11-supervisor-restart.md` (full), `status.md` (full), `decisions.md` (full), `backlog.md` (full), `plans/phase-plan.md` (full), `gate-ledger-recheck-20261211.md` (full), `root-doc-triage-20261211.md` (L1–50), `d5-deletion-readiness-20261211.md` (L1–20), `stale-claims-sweep.md` (header/legend), `postfix-SOURCE_HASHES.txt` (L1–30), `DELIVERABLES-INDEX.md` (L1–25), runbook headers + cited lines of `e4-wheel-rebuild-runbook.md`, `e5-preflight-runbook.md`, `e6-execution-runbook.md`, `next-session-runbook.md`, `postfix-preflight-a37.txt` (L5–6, L210), `postfix-preflight-mac.txt` (L40, L51), `.cao-tasks/20261204-benchmark-machines/a37.py` (full), `dev-result.md` (20261204, L1–80), `mac-retry-result.md` (grep-verified lines), root `dev-result.md` (L1–25), `README.md` (L1–40), the agent pointer files present on 2026-12-11 (full, historical read predating the D-010 cleanup on 2026-12-12), `rust-ai-tooling.md` (L1–50), `plans/stale-claims-inventory.md` (L1–30), `plans/release-cut-workflow.md` (L1–20). Git facts via read-only `git rev-parse/log/show --stat/status/branch`. File counts via `ls`/`wc`/`cmp`.

**Rust-tooling compliance:** this plan touches no Rust code. Any execution-phase script work follows `rust-ai-tooling.md` ground rules (MCP-first, kache untouched, 1.79 pin respected, parity rule for any Rust port); the sweep and lifecycle scripts are stdlib Python and shell, outside the Rust verify loop, but any change to frozen Rust-adjacent paths (`memdio-rs/bench/run_bench.py` etc.) triggers the full hash re-freeze procedure, not an ad-hoc edit.

## 10. What could NOT be verified (explicit)

1. **Live remote state** — no host access under the hold: Agent37 API behavior today, `qolohnofwe` current status (handoff L57 is the latest record), Mac Mini reachability now.
2. **E6 outcomes** — not run (handoff L48); all gate-run content here is design, not results.
3. **D-001 ruling** — still open (`decisions.md` L6); locale handling in ops.md is conditional on it.
4. **Full archive read** — 641 task-dir `.md` files; ~25 read directly,其余 covered by counts/greps and the existing index/triage docs. Individual archived claims may hide further staleness; the sweep (§4) is designed to find them mechanically.
5. **P12 evidence-index plan** — assigned (`status.md` L175) but not present in `plans/` at writing time; W7 assumes it lands.
6. **Today's Python CI status** — not re-run; "red" is the handoff §5.4 record, not a fresh observation.
7. **Tracked-doc references to root scatter** — grep found references only in untracked plans/task-dir docs; whether any *tracked* file references them was not exhaustively proven (the D5-method reference check at execution time must redo this with `git grep` on the tracked set).

## 11. Compliance statement

Planning-only respected: no source/config/runbook edits, no remote access, no credentials read, no benchmarks, no commit/push/tag, no deletions. Exactly one new file created: `plans/phase6-ops-docs.md`. English only. memdio memory used (search before start; encode ID `829be78e-10b7-41bc-88c8-b29276690eff`, tagged phase6/planning/ops/docs). Report delivered via `cao-ctl inbox send` per worker protocol.
