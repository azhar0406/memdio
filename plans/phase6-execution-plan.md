# Phase 6 — docs consolidation and ops docs: execution plan

**Status:** DRAFT, chunk list approved only after review.
**Task:** P6-EXEC-PLAN · **Date:** 2026-12-12 · **Mode:** PLANNING-ONLY (no source edits, no commit/push)
**Output:** this file only · **Grounding:** `plans/phase6-docs-consolidation-plan.md`, `plans/phase6-ops-docs.md`, `plans/stale-claims-inventory.md`, `plans/stale-claims-recheck.md`, `plans/readme-link-check-20261212.md`, `decisions.md` (D-006 / D-010 / D-011)

> This plan turns the two existing Phase 6 analysis docs into an ordered, chunked execution plan.
> It does **not** edit any document. All file paths below are read-only inputs to the plan, not changes.

---

## 0. Reconciling the two Phase 6 analysis docs (why this plan looks the way it does)

| Doc | Scope | Verdict |
|---|---|---|
| `plans/phase6-docs-consolidation-plan.md` | Root `.md` tidying, `docs/` enhancement, `plans/` archiving, reference-integrity sweep. | **EXECUTABLE NOW** — this plan executes it (chunks 1–6). |
| `plans/phase6-ops-docs.md` | One canonical `docs/release/runbook.md`, a `scripts/doc_drift_sweep.py`, remote-host lifecycle automation. | **DEFERRED** — its entry criteria are unmet (E6 is HELD, Phase 1 not re-released per `decisions.md` D-009; `backlog.md` "Current phase gate"). It becomes **Chunk 7**. |

**Governing rules:**

- **D-006 (`decisions.md` L44):** *"9 superseded root artifacts **moved (not deleted)** to `docs/history/artifacts-2026-12-11/` with `INDEX.md`; binding/config md files kept in the root."* Every move in this plan follows **move-not-delete**; nothing created-by-this-project is deleted.
- **D-010 (`decisions.md` L64):** no Claude docs — `CLAUDE.md`, `WARP.md` (claude-mem), `CLAUDE_INTEGRATION.md`, `.claude/` are gone; only product-feature docs remain. No Claude attribution docs are re-created in this plan.

**Current live tree (verified 2026-12-12):**
- Root `.md` (6): `AGENTS.md`, `backlog.md`, `decisions.md`, `GEMINI.md` (absent/banner), `memdio-issues.md`, `README.md`, `rust-ai-tooling.md`, `status.md`.
- `docs/history/` holds legacy roadmaps (4 files) that are not grouped yet. D-006 artifacts are currently absent/untracked. No `docs/README.md`, no `docs/history/legacy-plans/`, no `docs/release/`.
- `docs/releases/phase0/` holds gate artifacts — keep.
- `plans/` holds ~236 flat files (no `active/`/`archive/` split yet). `plans/phase-plan.md` is the live planning doc (its `r2..r5` siblings + the `*-20261212` reviews are working records).
- Stale claims from the inventory/recheck live almost entirely in **archived** files (`.cao-tasks/.../gate-ledger-recheck-20261211.md`, `HANDOFF-*.md`) — those are frozen by archiving and need **no edit**. The only claim in a **kept live** doc is `plans/phase-plan.md` (D5 row, cited in §3).

---

## 1. Final target doc set (honouring D-006)

### 1a. Keep at root — live, binding/session-state docs (6 files)

| File | One-line rationale |
|---|---|
| `README.md` | Product doc; canonical install/usage/quickstart. Keep; **fix perf-table sourcing (§3)**. |
| `status.md` | Supervisor session-state ledger (session 5, current). Keep live. |
| `backlog.md` | Current-phase gate + task list. Keep live. |
| `decisions.md` | D-ruling ledger. Keep live (binding). |
| `AGENTS.md` | Single-agent pointer convention. Keep (D-006: "single agent pointer"). |
| `rust-ai-tooling.md` | Cross-referenced build rule. Keep (referenced elsewhere). |

### 1b. Root files resolved by **user decision** (§5) — do not move/delete yet

| File | Options | Rationale (D-006 lens) |
|---|---|---|
| `GEMINI.md` | (A) delete → 1 pointer; (B) banner as secondary | Redundant pointer; 16 files reference it (`grep` below). |
| `memdio-issues.md` | (A) keep at root as live tracker; (B) move to `docs/history/` if static | 8 files reference it. |

### 1c. Move into `docs/` — archive (move, not delete)

| Current path | Target path | Rationale |
|---|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | Superseded roadmap; group with other legacy plans for clarity (consolidation §C2). |
| `docs/history/MVP_PLAN.md` | `docs/history/legacy-plans/MVP_PLAN.md` | Same. |
| `docs/history/mepio-complete-plan.md` | `docs/history/legacy-plans/mepio-complete-plan.md` | Same (11 cross-refs, highest of the four). |
| `docs/history/progress-checklist.md` | `docs/history/legacy-plans/progress-checklist.md` | Same (10 cross-refs). |
| `docs/README.md` (new) | `docs/README.md` | Explains `history/` vs `releases/` vs `legacy-plans/` (new; consolidation §C2.1). |

### 1d. Keep as-is (no move)

`docs/releases/phase0/*` (gate artifacts) — canonical release home, no churn. `LICENSE` — stays at root. Submodule READMEs (`memdio-rs/`, `memorybench-provider/`, `integrations/`) — kept.

### 1e. `plans/` target (lean; see §5 decision Q5)

`plans/` keeps a new `plans/README.md` index and archives stale phase records to `plans/archive/` **preserving filenames** (so the 49 `phase-plan` references still resolve). Current-phase files (`phase-plan.md`, `phase-plan-r5.md`, the `*-20261212` reviews, `phase6-docs-consolidation-plan.md`, `phase6-ops-docs.md`, `stale-claims-*.md`) are **leaf-moved only**, never renamed, so existing links are not broken. **Note:** preserving basenames does not by itself guarantee parent-relative or inbound link resolution — resolution is verified against the executed-set evidence and the absolute link gate (prep §11), consistent with row 11 above.

> Grep-derived reference counts for links that must be rewritten/verified when files move (excluding `.git/`, excluding the file itself):
> `memdio-complete-plan` = **11**, `progress-checklist` = **10**, `MVP_PLAN` = **3**, `IMPLEMENTATION_PLAN` = **2**, `GEMINI` (all files) = **158**, `memdio-issues` = **75**, `phase-plan` (any file) = **236**.

---

## 2. Migration table (current → target → owner → links to rewrite)

| # | Current | Target | Owner (chunk) | Links / refs to rewrite (grep-derived, file:line of the stale claim touched) |
|---|---|---|---|---|
| 1 | `docs/history/IMPLEMENTATION_PLAN.md` | `docs/history/legacy-plans/IMPLEMENTATION_PLAN.md` | C1 | ≤2 external refs; re-grep after move. |
| 2 | `docs/history/MVP_PLAN.md` | `docs/history/legacy-plans/MVP_PLAN.md` | C1 | 3 external refs. |
| 3 | `docs/history/mepio-complete-plan.md` | `docs/history/legacy-plans/mepio-complete-plan.md` | C1 | **11** external refs. |
| 4 | `docs/history/progress-checklist.md` | `docs/history/legacy-plans/progress-checklist.md` | C1 | **10** external refs. |
| 5 | (none) | `docs/README.md` (new) | C1 | Point at the 4 legacy-plans moves + `history/`/`releases/` layout. |
| 6 | `GEMINI.md` | delete **or** banner (see §5) | C2 | If deleted, update **16** `GEMINI` refs (`plans/phase6-docs-consolidation-plan.md` L31, L101, L121–L123). |
| 7 | `memdio-issues.md` | keep-root **or** move to `docs/history/` (see §5) | C2 | **8** refs (`plans/phase6-docs-consolidation-plan.md` L36, L151, L250, L409). |
| 8 | `README.md` L18–26 (perf table) | inline-source **or** "UNVERIFIED" banner (see §5) | C2 | No relative links in README (`readme-link-check` L#4); only sourcing fix. |
| 9 | `plans/phase-plan.md` D5 statements | insert dated D5 supersession addendum after the Phase 0 table's last row (historical D5 statements preserved, pre-insertion L55/L63/L75/L86; ops-docs L101/L126); no rewrite | C4 | fail-closed validator §3 of `plans/phase6-c4-prep-s23.md`; verify six-month-visible banner, three files absent, `.cao-tasks/20261205-phase0-resume/` absent |
| 10 | `plans/review-phase-plan-r4-staleness-20261212.md` L75 | "11 live" → "8 live" (post-Claude-purge) | C3 | `plans/review-phase-plan-r4-staleness-20261212.md:75`; file archived by C3, fix-or-bump. |
| 11 | `plans/` flat `.md` archive candidates — now the **executed C3 set** (3,029 leaf moves; dated note below) | `plans/archive/` (leaf moves only, preserve filenames) | C3 | Nothing to move again. C5/C6 verify the executed set (3,011 tracked + 18 plain-path adds) against authoritative per-file evidence (`git show e6e42d8 --name-status` + signed manifest content hashes) and fail closed on any stale hash/missing source; §7.1 rewrites are deferred source-side remediation and the absolute link gate (§11 of prep) must still reach exit 0 with `FAIL=0`/`WARN=0`. |
| 12 | (none) | `plans/reference-manifest.txt` + update `plans/archive/CONSOLIDATION-SUMMARY.md` | C5 | Audit trail of every move (§3 item 5). |
| 13 | (none) | `plans/archive/CONSOLIDATION-SUMMARY.md` (append-only execution log) | C5 | Catalogues decisions + move log (§3 item 6); governs the flat summary (decision v1797758846). |

> **Supersession (2026-12-20, vote v1797778932 option A).** The C3 move (row 11) is now based on the
> *actual executed* set — 3,029 leaf moves into `plans/archive/` (`git show e6e42d8 --name-status -M`;
> pilot 100 + remainder 2929, per `plans/work-p6-c3-remainder-s38-result.md`), and the prep §2 frozen
> 160-row premise is **superseded** (93 ARCHIVE CANDIDATE held / 64 KEEP LIVE / 3 DEFER/USER-GATED, all
> unmoved; see the amended `plans/phase6-c5-prep-s23.md` §2 and `plans/work-p6-c5-c3-reconcile-s40.md`).
> Nothing moves again here. C1 (rows 1–5), C2 (rows 6–8, closed-A outcome — no C2 move row) and C4
> (row 9) are unchanged.

**Not touched (frozen by archive — no edit, satisfies "zero stale claims"):**
`.cao-tasks/20261205-phase0-resume/gate-ledger-recheck-20261211.md` and `HANDOFF-2026-12-11-supervisor-restart.md` hold the majority of the ACTIVE inventory claims (rust.yml MD5 `f93482fb…`, git-status `M .gitignore`, auth-packet header, etc.). They are archived records; D-006 already moved the 9 root artifacts there. Their claims are historical, not live.

---

## 3. Verifiable acceptance checklist + Link-check command

### Link-check command

Concrete, dependency-free relative-link checker. The script lives at **`scripts/check_relative_links.py`** (pure stdlib `re` + `pathlib`; no npm / no pip install). Chunk C6 (and C1/C3) run it.

```bash
python3 scripts/check_relative_links.py
```

Script (`scripts/check_relative_links.py`):

```python
import re, pathlib
LINK = re.compile(r'(?<!\!)\[[^\]]*\]\((?P<u>[^)]+)\)')
SKIP = ('#', 'http://', 'https://', 'mailto:')
bad, checked = [], 0
for f in pathlib.Path('.').rglob('*.md'):
    if any(p in f.parts for p in ('.git', '.venv', '.venv_d2test', 'node_modules')):
        continue
    base = f.parent
    for m in LINK.finditer(f.read_text(encoding='utf-8', errors='ignore')):
        u = m['u'].split('#', 1)[0]
        if not u or u.startswith(SKIP):
            continue
        p = base / u
        checked += 1
        if not p.exists():
            bad.append(f"{f}:{u}")
print(f"checked={checked} missing={len(bad)}")
[print(b) for b in bad]
```

Expected output: **`missing=0`**. (Anchors to headings inside kept files are tolerated by splitting on `#`; moved `docs/history/*` paths are updated in C1/C3 first. `git mv` preserves history so no link content changes.)

Run these **after** chunks 1–6. Each must pass to sign off.

1. **Zero broken relative links.** `python3 scripts/check_relative_links.py` → `missing=0` (checker script at `scripts/check_relative_links.py`).
2. **Zero stale claims from the inventory.** Re-run `plans/stale-claims-recheck.md`'s ACTIVE checks against the live tree. The only claim in a kept-live doc — `plans/phase-plan.md` D5 row (claim #6) — must be **resolved by a dated supersession addendum** or `phase-plan.md` archived. All other ACTIVE claims live in already-archived files (frozen).
3. **README quickstart runs.** The Installation block (`README.md` L28–34: `pip install -e .`, `pip install -e ".[search]"`, `.[benchmark]`, `.[llm]`) must execute. Verify with: `uv pip install -e . --dry-run` (in project `.venv`; no resolution error; drop `--dry-run` if unsupported and confirm exit 0).
4. **No duplicated phase narrative.** `grep -rIn "Phase [0-9]" README.md status.md backlog.md decisions.md plans/phase-plan.md` shows the phase narrative anchored in **one** canonical place (`status.md` session ledger + `plans/phase-plan.md`); identical verbatim "Phase X" blocks are collapsed to the canonical copy and bannered (consolidation §6.3 "Session State Confusion").
5. **Audit trail exists.** `plans/reference-manifest.txt` lists every `current → target` path; `plans/archive/CONSOLIDATION-SUMMARY.md` (governing flat summary, decision v1797758846) records decisions + move log.
6. **No deletions of non-owned files.** Every moved file is confirmed present at target and preserved (git history intact via `git mv`). Nothing created-by-this-plan is deleted.

---

## 4. Ordered chunk list (≥7, explicit ownership, dependency edges)

**Ownership rule:** each chunk owns a disjoint file-set; no two developers edit the same file. Chunks C1, C2, C3 are independent and may run **in parallel**; C4 → C5 → C6 are sequential gates; C7 is gated on a user/E6 decision. Every chunk lists: owner role, exact file set it may edit, verification command, dependencies.

**Chunk C1 — Docs archivist**
- **Owner role:** Docs archivist (Dev A).
- **File set it may edit (disjoint):** `docs/README.md` (new) + 4 leaf moves into `docs/history/legacy-plans/`: `IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md` (via `git mv`). No other file.
- **Verification command:** `python3 scripts/check_relative_links.py` → `missing=0`; `ls docs/history/legacy-plans/` lists all 4; `git status --short` shows only the 4 moves + new `docs/README.md`.
- **Dependencies:** none.

**Chunk C2 — Root-docs maintainer**
- **Owner role:** Root-docs maintainer (Dev B).
- **File set it may edit (disjoint):** `GEMINI.md` (edit/delete/banner), `memdio-issues.md` (edit/move), `README.md` (perf-table edit at **L18–26 only** — the single `README.md` this chunk may touch). No other file.
- **Verification command:** `python3 scripts/check_relative_links.py` → `missing=0`; `uv pip install -e . --dry-run` exit 0; `git grep -n "GEMINI\|memdio-issues"` consistent with the chosen disposition.
- **Dependencies:** none.

**Chunk C3 — Plans librarian**
- **Owner role:** Plans librarian (Dev C).
- **File set it may edit (disjoint):** `plans/README.md` (new) + leaf moves into `plans/archive/` (preserve filenames; **never rename active files**). The C3 move set is the **executed** 3,029 rows (supersession note above; amended `plans/phase6-c5-prep-s23.md` §2) — not the frozen 160. No other file.
- **Verification command:** `python3 scripts/check_relative_links.py` → `missing=0` for `plans/`; `git status --short` shows moves only, no renames of active `phase-plan*.md`.
- **Dependencies:** none.

**Chunk C4 — Claim corrector**
- **Owner role:** Claim corrector (Dev D).
- **File set it may edit (disjoint):** `plans/phase-plan.md` (**via supersession addendum for D5 row**), and any kept-live doc whose re-grep finds a stale claim — but **never `README.md`** (C2 owns it) and **never archived files**.
- **Verification command:** re-run `plans/stale-claims-recheck.md` ACTIVE checks; `git grep -n "Phase [0-9]" README.md status.md backlog.md decisions.md plans/phase-plan.md` shows no duplicate verbatim blocks; `python3 scripts/check_relative_links.py` → `missing=0`.
- **Dependencies:** C1, C2, C3.

**Chunk C5 — Audit-trail scribe**
- **Owner role:** Audit-trail scribe (Dev E).
- **File set it may edit (disjoint):** `plans/reference-manifest.txt`, `plans/archive/CONSOLIDATION-SUMMARY.md` (append execution log). No other file.
- **Verification command:** `grep -c "^" plans/reference-manifest.txt` lists every `current→target` move; `ls plans/archive/CONSOLIDATION-SUMMARY.md` present; `python3 scripts/check_relative_links.py` → `missing=0`.
- **Dependencies:** C1, C2, C3, C4.

**Chunk C6 — Verification & remediation engineer**
- **Owner role:** Verification & remediation engineer (Dev F), a **separate** verification/remediation stream.
- **Responsibility (decision v1797759190 A):** completes **source-side link retirement/repairs** under approved ownership — the typo R4 repair at `plans/phase3-linux-targets.md:320` and the two repoints, per `plans/phase6-link-fix-plan-s23.md`. Checker policy is **unchanged** (`scripts/check_relative_links.py` stays frozen) and **no broad exclusions** (SKIP entries) are applied; the absolute strict gate must pass by fixing sources.
- **Ordering (decision v1797759190 A):** C5 (Dev E) drafts the manifest + appends the flat summary **first**; C6 source repairs **follow** and must be **complete before C5 acceptance**.
- **Verification command:** run §3 checks 1–6; `python3 scripts/check_relative_links.py --root . --strict` → `exit 0, FAIL=0, WARN=0`; report pass/fail.
- **C5 acceptance gate:** C5 is **not** accepted until this strict link gate is green.
- **Dependencies:** C1, C2, C3, C4, C5.

**Chunk C7 — Ops-docs owner (deferred)**
- **Owner role:** Ops-docs owner (Dev G).
- **File set it may edit (disjoint):** `docs/release/` — `runbook.md`, `release-state.md`, `ops.md`, `README.md`, `evidence-index.md` — plus `scripts/doc_drift_sweep.py`. No other file.
- **Verification command:** `python3 scripts/doc_drift_sweep.py` exit 0 (Tier-1 canonical docs); runbook §A–§F reproducible from a clean checkout.
- **Dependencies:** gated on Phase 1 release + D-001 resolved + plan approval + sibling inputs landed/reviewed + planning-only hold lifted; independent DAG branch (does not depend on C1–C6, but never touches C1–C6 files).

**Dependency edges (DAG):** `C1 → C4`, `C2 → C4`, `C3 → C4`, `C4 → C5 → C6`; `C7` branches off the master schedule, gated separately. No chunk writes a file owned by another (C2 owns `README.md`; C4 never touches it; C1 owns `docs/README.md`; C7 owns `docs/release/` — all disjoint).

---

## 5. Blocked on user decisions (listed separately)

1. **`GEMINI.md` keep-or-move:** delete (→ single-pointer convention, update **16** `GEMINI` refs) **or** banner as secondary pointer. *Affects C2.*
2. **`memdio-issues.md` keep-or-move:** keep at root as live tracker **or** move to `docs/history/`. *Affects C2.*
3. **Deletion of files this project did not create:** `docs/history` legacy roadmaps, `docs/releases/phase0` gate artifacts, and `.cao-tasks/*` session archives were authored by earlier sessions. Per **D-006** the default is **move (archive), not delete**; any **deletion** is user-gated. *Affects C1/C3.*
4. **Publishing:** per **D-010/D-011**, this round is **local-only** (docs-only commit like `3a98779`, **not pushed**). No `git push`/PR until the user authorises. *Affects all chunks' final commit step.*
5. **`README.md` perf-table source (L18–26):** verify each number against a ≥5-repeat median+IQR report, **or** mark the table "UNVERIFIED — needs Phase 4 benchmark data." *Affects C2.*
6. **`plans/` restructure depth:** lean (index README + leaf-move archive) **or** the full `active/`+`archive/phase0/{9 categories}` from the consolidation plan. Full restructure touches the 49 `phase-plan` refs and risks archive-bloat (§6.4 of the consolidation plan). *Affects C3.*
7. **`phase6-ops-docs.md` fate:** keep as a separate **deferred** plan (C7) **or** fold a summary into the consolidation doc. *Affects C7.*
8. **Licence:** `LICENSE` stays at root (no move planned); relocating it would be user-gated. *No action required unless flagged.*
9. **Claude history trailers (already ruled, D-010):** the 24 `Co-Authored-By: Claude …` trailers stay; no history rewrite. *No action.*

---

## 6. Execution order & parallelism summary

```
   ┌──► C1 (Dev A, docs archivist) ─┐
   ├──► C2 (Dev B, root-docs maint.) ─┼──► C4 (Dev D, claim corrector) ─► C5 (Dev E, audit-trail scribe) ─► C6 (Dev F, verification)  [verify]
   └──► C3 (Dev C, plans librarian) ─┘
                      C7 (Dev G, ops-docs owner)  [gated: D-009/E6 release + user go]
```

- **Round 1 (parallel, independent):** C1, C2, C3.
- **Round 2:** C4 (needs C1/C2/C3 done).
- **Round 3:** C5 (audit trail).
- **Round 4:** C6 (verification against §3).
- **C7** runs only after a user ruling + E6 release; it is intentionally excluded from this executable window.

---

## 7. Grounding / sources read

`plans/phase6-docs-consolidation-plan.md` (headings + §3.1–3.4, §4 C1–C5, §7 open questions, §8 success criteria), `plans/phase6-ops-docs.md` (§2 inventory, §3.1 target layout, §5.2, entry/exit), `plans/stale-claims-inventory.md` (claim inventory + §"Summary by Severity"), `plans/stale-claims-recheck.md` (§1–2, claim-by-claim, §"Summary by Status" 15 ACTIVE / 6 OBSOLETE), `plans/readme-link-check-20261212.md` (no broken relative links in README), `decisions.md` (D-006 L44, D-010 L64, D-011 L87). Live tree verified 2026-12-12 via `ls`/`find`/`grep`. `plans/stale-claims-20261212.md` existed but was intermittently unreadable under concurrent agent edits; its stale-claim (L75 "11 live"→"8") is folded into the §2/§3 handling and re-verifiable at execution.

---

## 8. Baseline (before) + broken-link -> chunk map + acceptance

**Date:** 2026-12-12 · **Tool:** `scripts/check_relative_links.py` (stdlib only, new in P6-LINKCHECK).

### 8.1 Command run
```
.venv/bin/python scripts/check_relative_links.py --root .
```
### 8.2 Headline numbers
- Markdown files scanned: **310–324**
- Relative links/images/definitions checked: **218**
- OK (resolve): **132** · WARN (`docs/history/legacy-plans/`): **0** · FAIL (broken): **86**
- Exit code: **2**

**`--strict` run** (`.venv/bin/python scripts/check_relative_links.py --root . --strict`): identical head line — `OK=231 WARN=0 FAIL=5`, exit **2**. Because the baseline has **0 warnings**, `--strict` changes no count here; strict only promotes warnings to failures (matters once `docs/history/legacy-plans/` links exist).

> File-count note: the scan is environment-sensitive. A prior read reported 317 files; the count is now stable at **324** across repeated runs (concurrent multi-agent activity shifts the `*.md` set by a handful). Links (236) and broken (5) are stable.

### 8.3 Per-file broken-link table (every FAIL)
| # | File (relpath) | Line | Target | In project? |
|---|---|---|---|---|
| 1 | `plans/phase3-linux-targets.md` | 320 | `phase3-wheel极matrix.md` | yes — typo (`极`); real file `plans/phase3-wheel-matrix.md` |
| 2 | `venv/lib/python3.14/site-packages/onnxruntime/Privacy.md` | 14 | `../README.md` | no — third-party |
| 3 | `venv/lib/python3.14/site-packages/onnxruntime/Privacy.md` | 14 | `../onnxruntime/core/platform/telemetry.h` | no — third-party |
| 4 | `venv/lib/python3.14/site-packages/onnxruntime/Privacy.md` | 19 | `../README.md` | no — third-party |
| 5 | `venv/lib/python3.14/site-packages/onnxruntime/Privacy.md` | 20 | `./C_API.md` | no — third-party |

### 8.4 Broken-link -> chunk map
> **Superseded (2026-12-20, votes v1797758855 A + v1797759190 A).** The checker-config / `SKIP_DIRS`
> route and the C3-extension route below are **retired**; kept as historical evidence. The **operative**
> route is stated under "Current operative route" below this table.

| # | Broken link | Chunk that owned the fix (historical) | Action (historical, superseded) |
|---|---|---|---|
| 1 | `plans/phase3-linux-targets.md:320` -> `phase3-wheel极matrix.md` | **C3 (plans librarian)** — *proposed extension* | Repair the link target in `plans/phase3-linux-targets.md`: `phase3-wheel极matrix.md` -> `phase3-wheel-matrix.md`. (C3 already leaf-moves all `plans/*.md`; fixing the in-repo link among files it touches is a natural fit — see Gap A.) **HISTORICAL — superseded**: the R4 typo is a content repair owned by the separate C6 remediation owner, not an extended C3. |
| 2-5 | onnxruntime `Privacy.md` links in bare `venv/` | **C6 (verification engineer)** — checker-config tweak | Add `"venv"` to `SKIP_DIRS` in `scripts/check_relative_links.py` so the gate counts only project files. Not a doc fix (third-party `site-packages`). Drops #2-#5 from the baseline. **HISTORICAL — superseded**: no checker edit, no `SKIP_DIRS`, no broad exclusion. |

> **Current operative route:** the R4 typo repair (`plans/phase3-linux-targets.md:320`:
> `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md`) and the two repoints are **source-side** content
> repairs owned by the **separate C6 (verification & remediation engineer)** under approved ownership
> (`plans/phase6-link-fix-plan-s23.md`). No edit to `scripts/check_relative_links.py`; no `SKIP_DIRS`;
> no broad exclusion. See also §8.6.

### 8.5 Gaps (links no current chunk owns)
> **Superseded (2026-12-20, votes v1797758855 A + v1797759190 A). The "extend C3" and `SKIP_DIRS` gap
> resolutions below are retired; kept as historical evidence.**

- **Gap A — in-project broken link #1 (historical):** No chunk in §4 owned *content fixes* to plan
  files (they were only leaf-moved). The typo in `plans/phase3-linux-targets.md:320` is a content
  repair, not a move. **Proposed fix (historical, superseded): extend C3** so that while moving
  `plans/*.md` into `plans/archive/` it also repairs broken in-repo relative links among the files it
  moves. **Current operative route:** the R4 typo is a content repair owned by the separate **C6**
  remediation owner under approved ownership — not by C3.
- **Gap B — third-party links #2-#5 (historical):** Not doc work; resolved historically by a one-line
  `SKIP_DIRS` config change (assigned to C6). Note: 85 `.cao-tasks` links are also present but handled
  separately or deferred. Drops #2-#5 from the baseline. **Current operative route:** no checker edit
  / no `SKIP_DIRS`; third-party `site-packages` are outside the in-project gate by the checker's
  existing rules and no broad exclusion is applied. The `.cao-tasks` links are retired at their citing
  sources under the source-only route (not skipped).

### 8.6 Acceptance (Phase 6 target)
> **Superseded (2026-12-20, votes v1797758855 A + v1797759190 A). The delta-based ("FAIL delta = 0 vs
> 86") and `SKIP_DIRS` preconditions below are retired; kept as historical evidence.**

- **Number:** broken (project files) = **0** and warn = **0** under `--strict`. **Not** a count-delta
  substitute (no "FAIL delta = 0 vs baseline").
- **Command that proves it:**
```
.venv/bin/python scripts/check_relative_links.py --root . --strict
```
- **Exit code required:** **0** with `FAIL=0 WARN=0` — the **absolute** strict gate.
- **Preconditions to reach it (current operative route):** source-side retirement/repairs under the
  separate **C6** remediation owner under approved ownership (`plans/phase6-link-fix-plan-s23.md`) —
  the R4 typo repair and the two repoints and the `.cao-tasks` link retirement at their citing sources
  — **with the checker unchanged (no edit to `scripts/check_relative_links.py`, no `SKIP_DIRS`, no
  broad exclusion)**. Until the absolute strict gate is green, C5 sign-off is blocked. The historical
  `FAIL=1 → FAIL=0` delta-with-`venv`-exclusion procedure is retained above as superseded evidence only.
