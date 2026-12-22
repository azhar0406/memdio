# Phase 6 C2 rulings brief (analysis only, no choice made)

**Task:** P6-C2-RULINGS-BRIEF · **Date:** 2026-12-16 · **Mode:** ANALYSIS-ONLY (no edits, no choice)
**Chunk:** C2 "Root-docs maintainer" (Dev B) in `plans/phase6-execution-plan.md` §4 (L155-158).
**Owned file set (§4 L157):** `GEMINI.md` (edit/delete/banner), `memdio-issues.md` (edit/move),
`README.md` (perf-table edit at **L18-26 only**). No other file.
**Verification command (§4 L158):** `python3 scripts/check_relative_links.py` → `missing=0`;
`uv pip install -e . --dry-run` exit 0; `git grep -n "GEMINI\|memdio-issues"` consistent with the chosen disposition.

**Sources read:** `plans/phase6-execution-plan.md` (§1b L50-51, §2 L85-87, §4 L155-158, §5 L197-201),
`plans/phase6-chunk-precheck.md` (chunk table, flag 1), `plans/phase6-docs-consolidation-plan.md`
(L29, L31, L36, L101, L121-125, L149-151, L245-250, L336, L381, L407-409, L420, L444),
`plans/phase6-docs-merge-map.md` (L45-46, L52-56, L198-199, L209), `decisions.md` (D-006 L44,
D-007 L50-60, D-010 L64, D-011 L87).

---

## Live-fact check before ruling (verified 2026-12-16, read-only)

| Fact | Verified value | Command |
|---|---|---|
| `GEMINI.md` on disk | **ABSENT** (`ls: cannot access 'GEMINI.md'`) | `ls -la GEMINI.md` |
| `GEMINI.md` tracked by git | No — ignored via `.gitignore` L200 | `git ls-files`, `grep -n GEMINI .gitignore` |
| `AGENTS.md` on disk | **ABSENT** at repo root | `ls -la AGENTS.md` |
| Root `.md` now | `PARITY.md`, `README.md`, `backlog.md`, `decisions.md`, `memdio-issues.md`, `phase5-report.md`, `rust-ai-tooling.md`, `status.md` | `ls -1 *.md` |
| `memdio-issues.md` on disk | present, 376 B, tracked, dated log (session 4, 2026-12-11 entry) | `ls -la memdio-issues.md`, `head` |
| `README.md` perf table | L18-26: 5 rows (Store 67ms, Retrieve 15ms, FTS5 <1ms, Semantic 150ms, MCP cold start 127ms), footnote L28 | `sed -n '14,32p' README.md` |
| Phase 4 evidence dirs | `phase4-results/mac2/results/`, `phase4-results/mac/results/`, `phase4-results/composed2/results` all exist | `ls -d phase4-results/*` |

**Planning-input drift (does not change the questions, but changes their consequences):**
the plans say "Root `.md` (8)" including `GEMINI.md` and `AGENTS.md` (execution plan L25);
on 2026-12-16 `GEMINI.md` is absent (gitignored) and `AGENTS.md` is absent, while
`PARITY.md` and `phase5-report.md` are present. The plans' reference counts were taken
against the earlier tree, so "16 GEMINI refs" / "8 memdio-issues refs" are now mostly
references inside `plans/` records, not live links to a real file.

---

## Q1 (GEMINI) — user-gated ruling

**Exact question (execution plan §5 item 1, L197; consolidation plan §7 Q1, L407; merge-map L198):**
`GEMINI.md` keep-or-move: **strict delete** (→ single-pointer convention) **or** **banner in-place** as a secondary/legacy pointer?

**Options as written:**
- **Option A (Strict):** keep ONLY `AGENTS.md` as the single agent pointer; delete `GEMINI.md`.
  (Consolidation plan L121; merge map L45: `git rm GEMINI.md`, update 16 refs in
  `plans/phase6-docs-consolidation-plan.md` L31, L101, L121-123, re-grep `GEMINI` after delete.)
- **Option B (Lenient):** keep `AGENTS.md` as PRIMARY, retain `GEMINI.md` as a legacy pointer
  documented as secondary/background. (Consolidation plan L123; merge map L45: prepend at line 1
  `> **NOTE — legacy pointer.** Redirect: see `AGENTS.md` for the canonical single-agent convention.`)

**Documented recommendation (not a ruling):** consolidation plan L125 recommends Option A
("strict single pointer convention"); it calls `GEMINI.md` byte-identical redundant content per
`HANDOFF-2026-12-11-supervisor-restart.md` observations.

**Consequence of A (delete):**
- Refs to update/verify: **16** `GEMINI` references across files (execution plan L72, L85;
  today's live hits: `status.md` L284, `.gitignore` L200, and 13 files under `plans/`).
- `.gitignore` L200 still lists `GEMINI.md`; the file is already absent and untracked, so a
  `git rm` would fail today ("pathspec did not match") unless the file is restored first.
- Single agent pointer convention; no legacy pointer remains.
- `status.md` L284 says the root set includes `GEMINI.md` ("Kept in the root (binding/config/source of truth) … `GEMINI.md`”) → that claim becomes stale and needs a correction.
- Success criterion (consolidation plan L420): "Root contains exactly one agent pointer (`AGENTS.md`)".
  Note `AGENTS.md` is itself absent today, so that criterion is not met by deletion alone.

**Consequence of B (banner):**
- `GEMINI.md` must be re-created (it is absent, gitignored) to carry the banner, or the banner is
  moot; `.gitignore` L200 would keep it untracked unless changed (a `.gitignore` edit is outside
  C2's file set → would need a separate owner).
- No mass ref updates required; 16 refs keep resolving if the file exists.
- Success criterion (L420) becomes "two pointers (`AGENTS.md` + bannered `GEMINI.md` per operator decision)".
- The "16 refs" cleanup is deferred, not done.

**Exact doc lines involved:**
- `plans/phase6-execution-plan.md`: L25 (root md list), L50 (§1b table), L72 (ref count), L85 (§2 row 6), L157 (C2 file set), L158 (verify), L197 (§5 Q1), L213 (DAG note).
- `plans/phase6-docs-consolidation-plan.md`: L31, L101, L121, L123, L125, L150, L248-249, L336, L381, L407, L420.
- `plans/phase6-docs-merge-map.md`: L45, L198, L209.
- `plans/phase6-chunk-precheck.md`: C2 row, flag 1.
- `plans/phase6-execution-plan.md` L85 names the ref-update locations as `plans/phase6-docs-consolidation-plan.md` L31, L101, L121-123.
- Related `.gitignore:200`, `status.md:284`.

---

## Q2 (memdio-issues) — user-gated ruling

**Exact question (execution plan §5 item 2, L198; consolidation plan §7 Q3, L409; merge map L199):**
`memdio-issues.md` disposition: **keep at root as live tracker** **or** **move to `docs/history/`** (if static archival content)?

**Options as written:**
- **Option A (keep at root):** no change; treat as live issue tracker. (Merge map L46; consolidation plan L151, L250.)
- **Option B (move):** `git mv memdio-issues.md docs/history/`; update **8** refs in
  `plans/phase6-docs-consolidation-plan.md` L36, L151, L250, L409 (merge map L46; execution plan L72, L86).

**Evidence on "static vs live":** the file (376 B) is a dated log with one session entry
("## 2026-12-11 (session 4)") about a worker CRC-mismatch report, followed by "Not a blocker; flagged
for a future store-integrity check." Consolidation plan L444 explicitly notes the author did not read
it to decide static vs live and deferred to the operator. Either reading is defensible from the
content alone; no further ruling evidence is on disk.

**Consequence of A (keep):**
- Zero ref churn; `docs/history/` stays free of it.
- Root keeps one more `.md`; the "binding/config set" framing in `status.md`/`phase-plan*.md` continues to count it (some of those lines describe it as untracked, which is now stale: it is tracked).

**Consequence of B (move):**
- 8 references need rewrite; the move target `docs/history/` is not frozen (only `docs/releases/phase0/*` is), so D-007-safe.
- Move-not-delete respects D-006 default (archive, not delete).
- If the file is actually live, moving it hides a live tracker inside an archive directory → future issues may be filed at the wrong place.

**Exact doc lines involved:**
- `plans/phase6-execution-plan.md`: L25, L51, L72, L86, L157, L158, L198.
- `plans/phase6-docs-consolidation-plan.md`: L36, L151, L250, L409, L444.
- `plans/phase6-docs-merge-map.md`: L46, L199.
- Live references today: `plans/phase-plan-r3.md` L231/L339, `plans/phase-plan-r4.md` L247,
  `plans/phase-plan-r5.md` L254, `plans/review-phase-plan-r4-staleness-20261212.md` L17 and L75,
  `plans/review-r11-phase-plan-r3.md` L25, `plans/review-r12-phase-plan-r4.md` L65 (all historical records).

---

## Q5 (perf table) — user-gated ruling

**Exact question (execution plan §5 item 5, L201; consolidation plan §7 Q2, L408; merge map L56):**
`README.md` perf-table source (L18-26): **verify each number against a ≥5-repeat median+IQR report**
**or** **mark the table "UNVERIFIED — needs Phase 4 benchmark data."**?

**Current table text (`README.md` L18-26 + footnote L28):**
- L18 `## Performance`; L20-21 header; rows: Store memory 67ms¹ · Retrieve memory 15ms¹ ·
  Word search (FTS5) <1ms¹ · Semantic search 150ms¹ · MCP server cold start 127ms¹.
- L28 footnote: "These are single-run measurements from development. Provenance (host, n, date) not
  found in the repo. For verified timing results with median+n statistics, see Phase 4 results
  (`phase4-results/mac2/results/`). For the four-cell cross-host composition … see `phase4-results/composed2/`."

**Options as written:**
- **Option A (verify):** trace each number to a ≥5-repeat median+IQR report and document sourcing
  (inline citation or footer). Consolidation plan L246-247 (C1.2/C1.3). Merge map L56 "replace each
  number with the median+IQR figure from a ≥5-repeat benchmark report".
- **Option B (banner):** keep the table, wrap it in `> **UNVERIFIED** — needs Phase 4 benchmark data confirmed.`
  (merge map L56) or mark it `"UNVERIFIED — needs Phase 4 benchmark data"` (consolidation plan L247).

**Consequence of A (verify):**
- Requires per-number provenance (host, n, date) that the footnote says was not found in the repo;
  evidence dirs exist (`phase4-results/mac2/results/`, `mac/results/`, `composed2/results`) but mapping
  each of the 5 table numbers to a ≥5-repeat median+IQR figure must be demonstrated, not assumed.
- Highest confidence, most work; any number that cannot be traced blocks the option.
- D-007 constraint: must not re-introduce the "1.3x semantic speedup" claim (decisions.md D-007 L50-60);
  replacement numbers must be plain latencies, not a speedup claim.

**Consequence of B (banner):**
- Fast, honest, low risk; table stays for reference.
- README then carries an explicit unverified marker until a later Phase 4 refresh; no number changes.

**Exact doc lines involved:**
- `README.md`: L18-26 (table), L28 (footnote). C2 may edit **L18-26 only** (execution plan L157);
  a footer/inline-source edit or a banner touching L28 raises a scope question for the operator,
  since L28 is outside the declared L18-26 window.
- `plans/phase6-execution-plan.md`: L39, L87, L157, L158, L201.
- `plans/phase6-docs-consolidation-plan.md`: L29, L149, L245-247, L408.
- `plans/phase6-docs-merge-map.md`: L52-56.
- `plans/phase6-chunk-precheck.md`: C2 row (README L18-26 sourcing), flag 1.
- `plans/readme-link-check-20261212.md`: no broken relative links in README (so only sourcing is at stake).
- `decisions.md` D-007 (L50-60): no 1.3x speedup claim may be re-introduced.

---

## Cross-ruling notes (no choice made)

- All three rulings gate only C2; C1 and C3 can run in parallel without waiting (chunk precheck flag 1).
- The plans' "8 root `.md`" snapshot no longer matches the tree: `GEMINI.md` and `AGENTS.md` are absent,
  `PARITY.md` and `phase5-report.md` are present. Whichever way Q1 goes, the operator may want the plans'
  root inventory refreshed first (outside C2's file set).
- No ruling below touches `docs/releases/phase0/*` (frozen) and none re-introduces the D-007 1.3x claim.
