# Phase 6 C2 rulings brief — live-tree audit (session 23)

**Task:** audit `plans/phase6-c2-rulings-brief.md` against the live tree; read-only.
**Date:** 2026-12-16 (audit window 18:50–18:54 UTC) · **Branch:** `phase5-parity` · **HEAD:** `64fae9b`.
**Brief audited:** `plans/phase6-c2-rulings-brief.md` (170 lines, mtime 2026-12-16T18:25Z).
**Mode:** read-only — no source, plan, or README edits; this file is the only output.
**Note on shared worktree:** `plans/phase6-execution-plan.md`, `plans/phase6-chunk-precheck.md`
and `status.md` were modified at 18:50Z (parallel work). Every line citation below was
re-checked against the current file contents, not against the brief's assumption.

---

## 0. Verdict on the brief's live-fact table (§ "Live-fact check")

| Brief claim | Live value (2026-12-16) | Status |
|---|---|---|
| `GEMINI.md` absent (`ls: cannot access`) | absent; also absent anywhere in tree (`find . -name GEMINI.md` → nothing) | **CONFIRMED** |
| `GEMINI.md` gitignored at `.gitignore` L200 | L200 = `GEMINI.md`; but L199 = `AGENTS.md` too (comment at L198) | **CONFIRMED + one omission** |
| `AGENTS.md` absent at repo root | absent, **and gitignored (L199), untracked, no copy anywhere, no git history** | **CONFIRMED + extra facts** |
| Root `.md` (8) | `PARITY.md README.md backlog.md decisions.md memdio-issues.md phase5-report.md rust-ai-tooling.md status.md` | **CONFIRMED** |
| `memdio-issues.md` present, 376 B, tracked, session-4 log | 376 B, `git ls-files` returns it, 4-line dated log (2026-12-11, session 4, CRC mismatch, "not a blocker") | **CONFIRMED** |
| README perf table L18-26 (5 rows) + footnote L28 | verbatim as described (superscripts are U+00B9 `¹`); table rows at L22/23/24/25/26, footnote L28 | **CONFIRMED** |
| Phase 4 evidence dirs exist | `phase4-results/{a37,composed,composed2,mac,mac2}` all present | **CONFIRMED** |
| "16 `GEMINI` references across files" | **61 matching lines across 15 files** (`git grep -n -I GEMINI \| wc -l` / `git grep -l -I GEMINI \| wc -l`) — tracked files only, snapshot at this audit's verification re-run (2026-12-17); the 58/15 figure measured in the 2026-12-16 audit window already moved under concurrent edits. These are historical tracked-file snapshots, **not** all live-tree references (untracked plan drafts excluded) and **not** a required edit set | **STALE (re-verified 2026-12-17)** |
| "8 `memdio-issues` refs" | **35 matching lines across 15 files** (same commands) — same snapshot/caveat as above | **STALE (re-verified 2026-12-17)** |
| `status.md` L284 lists `GEMINI.md` in the root set | L284 (current) still says: "Kept in the root (binding/config/source of truth): `AGENTS.md`, `README.md`, `status.md`, `backlog.md`, `decisions.md`, `rust-ai-tooling.md`, `GEMINI.md`." | **CONFIRMED (stale claim in status.md)** |
| Success criterion (consolidation L420) = "exactly one agent pointer" | L420 actually reads: "Root contains exactly one agent pointer (`AGENTS.md`) OR two (`AGENTS.md` + bannered `GEMINI.md` per operator decision)" | **PARTIAL** (brief's A-consequence narrows it) |
| C2 verification `python3 scripts/check_relative_links.py` → `missing=0` | run now: `Scanned 308 Markdown files, 218 relative link(s).` → `OK=132  WARN=0  FAIL=86`, exit **2**. The script prints OK/WARN/FAIL, never a `missing=` token | **NOT MET TODAY** (see §4) |

Root-inventory snapshot drift (brief §"Planning-input drift") is **CONFIRMED**:
`plans/phase6-execution-plan.md` L25 lists `.md` 8 but names `AGENTS.md` and `GEMINI.md`
(both absent) while omitting `PARITY.md` and `phase5-report.md` (both present).

---

## 1. Q1 — `GEMINI.md` keep-or-move (live facts, exact lines, consequences)

### 1.1 Presence / tracking (commands re-run today)

```
$ ls -la GEMINI.md AGENTS.md
ls: cannot access 'GEMINI.md': No such file or directory
ls: cannot access 'AGENTS.md': No such file or directory
$ git ls-files GEMINI.md AGENTS.md          # (no output — neither is tracked)
$ git log --all --oneline -- GEMINI.md AGENTS.md   # (no output — no history)
$ find . -name GEMINI.md -o -name AGENTS.md        # (no output)
```

`.gitignore` L198-200 (verbatim):

```
198	# Per-tool agent instruction stubs (squad-generated, near-identical)
199	AGENTS.md
200	GEMINI.md
```

Consequence: **neither pointer file exists, neither is tracked, neither can be
recovered from git history**, and *both* root names are ignored by `.gitignore`
(L199-L200) — the brief only records the `GEMINI.md` half of this.

### 1.2 Reference inventory (live, current)

`git grep -n -I GEMINI` → **58 lines / 15 files**:

| File | Lines |
|---|---|
| `.gitignore` | 1 (L200) |
| `status.md` | 1 (L284) |
| `plans/phase-plan-r3.md` | 1 |
| `plans/phase6-chunk-precheck.md` | 3 (L12, L24, L30) |
| `plans/phase6-consolidation-dryrun.md` | 6 |
| `plans/phase6-docs-consolidation-plan.md` | 12 |
| `plans/phase6-docs-merge-map.md` | 3 |
| `plans/phase6-execution-plan.md` | 7 |
| `plans/phase6-ops-docs.md` | 2 |
| `plans/phase6-stale-claims-20261212.md` | 12 |
| `plans/review-phase-plan-r4-staleness-20261212.md` | 2 |
| `plans/review-phase6-chunk-precheck-20261212.md` | 1 |
| `plans/review-phase6-consolidation-20261212.md` | 5 |
| `plans/review-r9-phase-plan-r2.md` | 1 |
| `plans/untracked-inventory.md` | 1 |

`git grep -n -I AGENTS` → **45 lines / 14 files** (`.gitignore` L199, `status.md` L284,
12 `plans/*` files: phase-plan-r3, phase6-chunk-precheck, phase6-docs-consolidation-plan,
phase6-docs-merge-map, phase6-execution-plan, phase6-ops-docs, phase6-stale-claims-20261212,
review-phase-plan-r4-staleness-20261212, review-phase6-chunk-precheck-20261212,
review-r9-phase-plan-r2, stale-claims-inventory, untracked-inventory).

**Zero markdown links target either file** — `git grep -n -E '\]\([^)]*(GEMINI|AGENTS)\.md'`
returns nothing. All 58/45 hits are prose mentions; no relative-link rewrite is forced by
either disposition, and `check_relative_links.py` cannot detect them (the plan's
proof is `git grep` per execution plan L158).

Stale snapshot the brief quotes: `plans/phase6-docs-consolidation-plan.md` L31 still says
`| GEMINI.md | 132 B | Squad pointer | MAYBE | Redundant if only AGENTS.md is the single pointer |`
— no 132 B file exists on disk and none is recoverable from history.

### 1.3 Options exactly as written (current lines)

- `plans/phase6-execution-plan.md` L50: `| GEMINI.md | (A) delete → 1 pointer; (B) banner as secondary | Redundant pointer; 16 files reference it (grep below). |`
- `plans/phase6-execution-plan.md` L197: `1. **GEMINI.md keep-or-move:** delete (→ single-pointer convention, update **16** GEMINI refs) **or** banner as secondary pointer.`
- `plans/phase6-docs-consolidation-plan.md` L121: `**Option A (Strict):** Keep ONLY AGENTS.md as the single agent pointer. Delete GEMINI.md.`
- `plans/phase6-docs-consolidation-plan.md` L123: `**Option B (Lenient):** Keep AGENTS.md as the PRIMARY pointer, but retain GEMINI.md as a legacy pointer (documented as secondary/background).`
- `plans/phase6-docs-consolidation-plan.md` L125: recommendation A ("strict single pointer"), invoking "byte-identical redundant content" from the 2026-12-11 handoff.
- `plans/phase6-docs-merge-map.md` L45: (A) `git rm GEMINI.md`; update **16** refs in consolidation plan L31, L101, L121–L123; re-grep. (B) prepend at line 1: `> **NOTE — legacy pointer.** Redirect: see AGENTS.md for the canonical single-agent convention.`
- Gate: `plans/phase6-chunk-precheck.md` L30: C2 is gated behind the 3 rulings; C1/C3 can run.

### 1.4 Consequences, corrected for live facts

**Option A (strict delete / single pointer):**
- `git rm GEMINI.md` **fails today** ("pathspec did not match") — file absent and untracked; nothing to delete, no history to remove.
- The convention's survivor `AGENTS.md` is itself **absent, untracked, gitignored (L199)**; making it the single pointer requires (a) authoring content not present on disk in this checkout (the merge-map banner text is the only fragment found here), and (b) a mechanism to **track** `AGENTS.md` despite the L199 ignore — either a `.gitignore` L199 edit **or** an authorized `git add -f`. Both the `.gitignore` edit and an explicit `git add -f` (which is a deliberate, review-visible override of the ignore policy) are outside C2's declared file set (execution plan L157: `GEMINI.md`/`memdio-issues.md`/`README.md` L18-26 only); the tracking decision is a policy/ownership ruling, not a pure technical necessity.
- **Recovery caveat:** "absent from git history" was verified only by `git log --all --oneline -- GEMINI.md AGENTS.md` (empty) and a checkout-wide `find` (empty) on **this checkout**. That does **not** prove the former contents are unrecoverable from other clones, hosts, backups, or unreachable history. Qualify as: *not found in this checkout or reachable refs checked; recovery from elsewhere (e.g. the workstation that performed the earlier move) unverified*.
- Stale claims that then need correction: `status.md` L284 (lists `GEMINI.md`), execution plan L25 (root `.md` list), consolidation L31 (132 B), precheck L12 ("All 3 present at root").
- Success criterion: L420 permits **one OR two** pointers, so a two-pointer outcome is not a criterion failure — the brief's A-row understates this.
- The "16 refs" rewrite target is much larger today (**61 lines/15 files** tracked; see §0 snapshot caveat), but all are prose records under `plans/` and `.gitignore`/`status.md`; the actionable edit set named by merge map L45 (consolidation L31, L101, L121-L123) is 5 lines, not 16.
- **No disposition above authorizes re-creating or tracking a pointer file**; that is an additional policy decision layered on the A/B ruling.

**Option B (banner in place):**
- Requires **re-creating** `GEMINI.md` (absent, ignored at L200); its historical content is not on disk in this checkout and not in reachable refs checked here → the "byte-identical redundant content" claim cannot be reproduced from this checkout alone.
- Keeping it tracked needs a `.gitignore` L200 edit **or** an authorized `git add -f` — a policy/ownership decision outside C2's file set (same gap the brief already notes).
- Nothing breaks link-wise (no links target it); all 61 tracked mentions keep resolving as prose.
- Criterion L420 already allows two pointers "per operator decision", so B is criterion-compatible as written.
- 61-mention cleanup is deferred, not done.

---

## 2. Q2 — `memdio-issues.md` disposition (live facts, exact lines, consequences)

### 2.1 Presence / content

`-rw-r--r-- 376 B`, `git ls-files memdio-issues.md` → tracked. Full content:

```
1	# memdio issues log
2	## 2026-12-11 (session 4)
3	- Worker 8de604c6 reported memdio decode 35087515 … fails with a CRC mismatch. New records encode/decode fine … Possible corruption in that one stored object; not reproduced by the supervisor. No secrets involved.
4	- Not a blocker; flagged for a future store-integrity check.
```

Same content the brief describes ("static vs live" undecidable from content alone; consolidation
L444 records the original author did not decide it).

### 2.2 Reference inventory (live)

`git grep -n -I memdio-issues` → **33 lines / 14 files** (brief says 8):

| File | Count | Notes |
|---|---|---|
| `plans/phase6-execution-plan.md` | 7 | L25, L51, L72, L86, L157, L158, L198 |
| `plans/phase6-docs-consolidation-plan.md` | 5 | L36, L151, L250, L409, L444 |
| `plans/phase6-chunk-precheck.md` | 3 | L12, L24, L30 |
| `plans/phase6-consolidation-dryrun.md` | 3 | L14, L29, L57 |
| `plans/phase6-stale-claims-20261212.md` | 2 | L5, L75 |
| `plans/phase6-docs-merge-map.md` | 2 | L46, L199 |
| `plans/review-phase-plan-r4-staleness-20261212.md` | 2 | L17, L75 |
| `plans/review-phase6-consolidation-20261212.md` | 2 | L12, L85 |
| `plans/phase-plan-r3.md` | 2 | L231, L339 |
| `plans/phase-plan-r4.md` | 1 | L247 |
| `plans/phase-plan-r5.md` | 1 | L254 |
| `plans/review-phase6-chunk-precheck-20261212.md` | 1 | L13 |
| `plans/review-r11-phase-plan-r3.md` | 1 | L25 |
| `plans/review-r12-phase-plan-r4.md` | 1 | L65 (claims "untracked" — stale; file is tracked) |

No markdown link targets `memdio-issues.md` (`git grep -n -E '\]\([^)]*memdio-issues\.md'` → empty).

### 2.3 Options exactly as written

- `plans/phase6-execution-plan.md` L51: `| memdio-issues.md | (A) keep at root as live tracker; (B) move to docs/history/ if static | 8 files reference it. |`
- `plans/phase6-execution-plan.md` L198: keep at root as live tracker **or** move to `docs/history/`.
- `plans/phase6-docs-consolidation-plan.md` L36 / L151 / L250 / L409 / L444 (evaluate → move if static; decision deferred at L444).
- `plans/phase6-docs-merge-map.md` L46: (A) keep at root (default); (B) `git mv memdio-issues.md docs/history/`; update **8** refs in consolidation L36, L151, L250, L409.
- `plans/phase6-docs-merge-map.md` L199: S2 — user must explicitly choose keep (A) or move (B).

Internal arithmetic gap: the brief's Option-B sentence says "update 8 refs in
`plans/phase6-docs-consolidation-plan.md` L36, L151, L250, L409 (merge map L46; execution plan L72, L86)"
— that lists 4 + 1 + 2 = 7 lines, and the live grep is 33 lines/14 files. The "8" is a
snapshot count, not a current one.

### 2.4 Consequences, corrected

**Option A (keep at root):**
- Zero ref churn; no links to break.
- Root keeps 8 `.md`; every prose count elsewhere stays valid (except the two stale "untracked" mentions, e.g. review-r12 L65).
- Leaves the static-vs-live question open indefinitely; the single 2026-12-11 CRC note stays unactioned.

**Option B (move to `docs/history/`):**
- Target exists: `docs/history/` currently holds only the 4 legacy roadmaps; it is **not frozen**
  (the freeze is `docs/releases/phase0/*`, stated in `plans/phase6-chunk-precheck.md` L9 column and
  `plans/phase6-c3-prep-s23.md` L26 — `decisions.md` itself carries no directory freeze; D-006's
  default is move-not-delete). The move also touches nothing under D-007's 1.3x claim.
- `git mv` works (file is tracked) — unlike the `GEMINI.md` case.
- Ref rewrite set: at minimum the 7 decision lines above; the full live surface is 33 lines/14 files (mostly historical records, which need no edit but would read stale).
- Risk unchanged from the brief: if the file is actually a live tracker, an archive path hides it; and the root then holds 7 `.md` (plans' "8 root" snapshots drift again).

---

## 3. Q5 — README perf table (live facts, exact lines, consequences)

### 3.1 Exact current README lines (verified byte-for-byte)

```
18	## Performance
19	(blank)
20	| Operation | Time |
21	|-----------|------|
22	| Store memory | 67ms¹ |
23	| Retrieve memory | 15ms¹ |
24	| Word search (FTS5) | <1ms¹ |
25	| Semantic search | 150ms¹ |
26	| MCP server cold start | 127ms¹ |
27	(blank)
28	¹ These are single-run measurements from development. Provenance (host, n, date) not found in the repo. For verified timing results with median+n statistics, see Phase 4 results (`phase4-results/mac2/results/`). For the four-cell cross-host composition (Mac Mini short/long + Agent37 short/long, with Agent37 non-decision grade), see `phase4-results/composed2/`.
```

`grep -n UNVERIFIED README.md` → no match. The footnote already declares single-run/no
provenance and links Phase 4, but does not use the word "UNVERIFIED".

### 3.2 Options exactly as written

- `plans/phase6-execution-plan.md` L201: verify each number against a ≥5-repeat median+IQR report, **or** mark the table `"UNVERIFIED — needs Phase 4 benchmark data."`
- `plans/phase6-docs-consolidation-plan.md` L408 (decision wording), L246-247: C1.2 trace each number to a ≥5-repeat median+IQR report; C1.3 document sourcing in footer/inline **or** mark `"UNVERIFIED — needs Phase 4 benchmark data"`.
- `plans/phase6-docs-merge-map.md` L56: A = replace each number with the median+IQR figure from a ≥5-repeat benchmark report; B = wrap the table block in `> **UNVERIFIED** — needs Phase 4 benchmark data confirmed.` Keep the table.
- Scope: execution plan L157 restricts C2 to `README.md` **L18–26 only**; L28 (footnote) is outside the window.

### 3.3 Can Phase 4 data satisfy Option A? (live check)

Phase 4 evidence that exists:

- `phase4-results/mac2/results/{long,short}/` with `postfix-timing-mac-*-r01..r05.json` — **5 repeats per cell**, plus parity JSON/summary and raw dirs; same for `phase4-results/mac/results/`.
- `phase4-results/stats-recompute-mac.md` recomputes codec `mean_ms` per round with `median`, `speedup_median`, `stability` (rel_diff ≤ 0.10).
- `phase4-results/verification.md`: median/IQR endpoints for codec speedup at L92-99 and L129-131 (Python median 3.1333 ms, IQR 0.0644; Rust median 3.2028 ms, IQR 0.0223; speedup median 0.9723), but its result table L16 records **"Long statistic recomputation — FAIL"** (recomputed 0.9723 vs parity JSON 0.9783).

But the measured surfaces do not match the README rows:

- Timing JSON `gate_snapshot` carries `codec.{python,rust}.mean_ms` (~3.1/3.2 ms), `semantic` (Python `mean_ms` 15.14 ms, `n_ops` 4; Rust `available:false`), and `required_speedup: 1.3` (the D-007 deferred gate value, still in the snapshot).
- No Phase 4 artifact measures store latency, retrieve latency, FTS5 word search, or MCP cold start: `grep -rl -i "fts5\|cold start" phase4-results` → **0 files**; `"store"`/`"retrieve"` do not appear as metrics.
- The README's "Semantic search 150ms" does not correspond to the Phase 4 semantic `mean_ms` of 15.14 ms (different op count/workload and unit context).

**Consequence of A (verify):** demonstrate host/n/date sourcing for 5 rows; only 0-1 of them (semantic, loosely) has a candidate on disk — 4 of 5 have **no ≥5-repeat source in the repo**, so A cannot be completed by documentation alone. It would require new benchmark runs (outside C2, needs a host and operator authorisation) and must avoid the D-007 1.3x claim (decisions.md L50-60). Highest confidence, highest cost, currently **blocked on missing data**, not on effort.

**Consequence of B (banner):** keep the table, add an explicit unverified marker. In-scope only if the banner text sits inside L18-26 (e.g., wrapping the heading+table block L18-26, as merge-map L56 words it); any edit to the footnote L28 (inline-source/footer variant in consolidation L247) exceeds the declared window and needs an operator scope exception. No number changes; no D-007 exposure. Note the two written banner texts differ (`… benchmark data confirmed.` vs `… benchmark data`), so the exact string needs to be fixed when ruling.

---

## 4. Non-Q findings that change C2's feasibility

1. **C2's verification command does not pass today, for reasons unrelated to Q1/Q2/Q5.**
   `python3 scripts/check_relative_links.py` → `Scanned 308 Markdown files, 218 relative link(s). OK=132  WARN=0  FAIL=86`, exit **2**. 85 failures are `../.cao-tasks/20261205-phase0-resume/*` links (session-archive dir not in the repo); 1 is the known C3 typo `plans/phase3-linux-targets.md:320` (`phase3-wheel极matrix.md`). The plan/brief expectation `missing=0` also does not match the script's output vocabulary (OK/WARN/FAIL). C2 cannot use this as its exit gate until the check is scoped (README-only) or the `.cao-tasks` links are addressed elsewhere.
2. **Presence assumptions in the gating docs are stale.** `plans/phase6-chunk-precheck.md` L12 still argues "All 3 present at root" for C2's file set; only `memdio-issues.md` and `README.md` are present (GEMINI/AGENTS absent). `plans/phase6-execution-plan.md` L25 still lists the old root set.
3. **No link safety net exists for the pointer files** — no markdown link to GEMINI.md or AGENTS.md anywhere, so the checker cannot verify either disposition; the only verifier that works is `git grep`, as execution plan L158 already says.
4. **Both agent-pointer files are gitignored** (L199-L200). Any ruling that keeps or creates a tracked pointer needs a `.gitignore` change that no chunk currently owns.

---

## 5. Ruling-relevant deltas vs the brief (what must be corrected before use)

| # | Brief statement | Live correction |
|---|---|---|
| 1 | "16 `GEMINI` refs" | 58 lines / 15 files (actionable doc edits: 5 lines per merge-map L45) |
| 2 | "8 `memdio-issues` refs" | 33 lines / 14 files (section lists only 7 lines internally) |
| 3 | `.gitignore` L200 only | L199 `AGENTS.md` is also ignored; AGENTS.md absent/untracked/no history |
| 4 | Option A "keep ONLY `AGENTS.md`" | `AGENTS.md` does not exist and cannot be recovered; authoring it + un-ignoring it is outside C2's file set |
| 5 | "Success criterion L420 = exactly one pointer" | L420 allows one OR two pointers per operator decision |
| 6 | Verification `missing=0` | Script prints OK/WARN/FAIL and currently exits 2 (FAIL=86, 85 of them `.cao-tasks`) |
| 7 | Q5 Option A assumed feasible | No Phase 4 data for 4 of 5 rows (no store/retrieve/FTS5/cold-start metrics); semantic 150ms ≠ 15.14 ms measured |

No ruling is made here; options and consequences above remain for the operator.
