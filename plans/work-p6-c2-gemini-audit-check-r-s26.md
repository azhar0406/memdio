# P6-C2-GEMINI-AUDIT-CHECK-R-S26 — claims in `plans/phase6-c2-gemini-ref-audit-s23.md` vs live files

**Capture cutoff: 2026-12-17 16:14:48Z.** Read-only run: only this report file written; no source/plan/evidence
edits, no git mutations, no benchmarks. The tree is under heavy concurrent authoring — every count below is
instant-dependent and is stated with its own cutoff.

## 1. Target doc identity and review state

| Property | Value |
|---|---|
| Path | `plans/phase6-c2-gemini-ref-audit-s23.md` |
| Size / lines | 5,859 B / 110 L |
| mtime | 2026-12-17 **03:49:03Z** |
| Tracked / worktree | tracked, clean |
| Self-declared state (:7) | HEAD `64fae9be…`, branch `phase5-parity`, dirty worktree, date 2026-12-17 UTC |
| Audited HEAD is real | ✓ `64fae9b` = 2026-12-16 **13:25:25Z**, and it **is an ancestor** of live HEAD `e1b90664…` (10:41:26Z) |
| Review coverage | **UNREVIEWED** — 0 `review-*` files anywhere name `gemini-ref-audit`. The only GEMINI-family review is `plans/review-phase6-c2-q1-gemini-options-s24.md` (07:50:26, **CHANGES_REQUESTED**), which reviews the *options* doc, not this audit. |
| Later family docs | `phase6-c2-q1-gemini-options-s24.md` (06:58:33, 17,619 B/336 L) → `-fix-s24.md` (07:55:35, 24,410 B/235 L); `phase6-c2-disposition-analysis-fix3-s24.md` (07:57:51) reviewed 08:02:07 → CR. So the C2-Q1 question moved on without this audit ever being reviewed. |
| Self-copies | the doc exists 3× inside tracked snapshots (`phase5-results/source-snapshot-final-s24/tree/…`, `…/tree/phase5-results/source-snapshot-s24/tree/…`, `source-snapshot-s24/tree/…`) |

## 2. §1 File presence and tracking — 5 of 5 checks VERIFIED at capture

| Doc claim | Live re-check at cutoff | Verdict |
|---|---|---|
| `ls -la GEMINI.md AGENTS.md` → neither exists | both `No such file or directory` | **VERIFIED** |
| `find . -name GEMINI.md -not -path './.git/*'` → nothing | **0 hits** (and `AGENTS.md` 0 hits) | **VERIFIED** |
| `git ls-files \| grep -i gemini` → nothing | **now 9 hits** — but all are *filenames containing "gemini"* (`plans/phase6-c2-gemini-ref-audit-s23.md`, `phase6-c2-q1-gemini-options-s24.md`, `review-…`, plus snapshot copies); `git ls-files GEMINI.md` is still empty. `git ls-tree -r 64fae9b -- 'phase5-results/source-snapshot*'` = **0 blobs**, so none of the 9 existed at the audited commit | VERIFIED at capture, **superseded** by the doc's own file family |
| `git log --all --oneline -- GEMINI.md AGENTS.md` → empty | **0 commits** | **VERIFIED** |
| `.gitignore` L198 comment / L199 `AGENTS.md` / L200 `GEMINI.md` | L198 `# Per-tool agent instruction stubs (squad-generated, near-identical)`, L199 `AGENTS.md`, L200 `GEMINI.md` (file = 203 L) | **VERIFIED exactly** |
| "Nothing can be `git rm`'d; no markdown link targets it" | no tracked path; `grep -rnE '\]\([^)]*(GEMINI\|AGENTS)\.md'` → **0** | **VERIFIED** |

## 3. §2 Reference counts — direction right, magnitudes now far larger

| Measure | Doc | Live at cutoff | Note |
|---|---|---|---|
| Tracked refs | **15 files / 61 lines** | **232 files / 1,649 lines**; excluding `phase5-results` **91 / 698** | capture-scoped-stale ×10. Cause: (a) the two `source-snapshot*` trees were **not tracked at `64fae9b`** and are now; (b) ~150 new plan/work docs reference GEMINI |
| All files on disk (`grep -rIn GEMINI . --exclude-dir=.git`) | **32 files / 175 lines** | **274 files / 1,868 lines** | capture-scoped-stale |
| Markdown links to `GEMINI.md`/`AGENTS.md` | **0** | **0** | **VERIFIED and still true** |
| Case variants other than `GEMINI.md` | 0 | 0 | **VERIFIED** |

The doc's own reconciliation paragraph (:33–39) predicted exactly this divergence ("keep the scope next to the
number"). Its provenance cross-references all resolve:
- "the brief said 16" → `plans/phase6-c2-rulings-brief.md:34` quotes `"16 GEMINI refs" / "8 memdio-issues refs"` ✓
- "the 2026-12-16 audit said 58/15" → `plans/work-phase6-c2-live-check-s23.md:63` says
  `git grep -n -I GEMINI → **58 lines / 15 files**` ✓ (same file :24 says 61/15, so that predecessor is itself internally split)
- "the 2026-12-17 vote-prep note ('158 GEMINI refs')" → `plans/phase6-c2-vote-prep-s23.md:22`
  `GEMINI references: **158** lines across files (not 16 as brief stated)` ✓ (the string exists; the *number* is not
  reproducible in the live tree — my earlier `work-p6-c2-vote-prep-check-j-s26.md` found 158/75 unreproducible)

## 4. §3 file-by-file table (15 rows) — 14/15 exact, 1 drifted

Re-ran `git grep -c -I GEMINI -- <file>` per row. All 15 files exist and are tracked.

| Row | Doc | Live | Row | Doc | Live |
|---|---|---|---|---|---|
| `plans/phase6-stale-claims-20261212.md` | 12 | **12** ✓ | `plans/phase6-docs-merge-map.md` | 3 | **3** ✓ |
| `plans/phase6-docs-consolidation-plan.md` | 12 | **12** ✓ | `plans/phase6-chunk-precheck.md` | 3 | **3** ✓ |
| `plans/phase6-execution-plan.md` | 7 | **7** ✓ | `plans/review-phase-plan-r4-staleness-20261212.md` | 2 | **2** ✓ |
| `plans/phase6-consolidation-dryrun.md` | 6 | **6** ✓ | `plans/phase6-ops-docs.md` | 2 | **2** ✓ |
| `plans/review-phase6-consolidation-20261212.md` | 5 | **5** ✓ | `plans/untracked-inventory.md` | 1 | **1** ✓ |
| **`status.md`** | **4** | **15** ✗ drifted | `plans/review-r9-phase-plan-r2.md` | 1 | **1** ✓ |
| | | | `plans/review-phase6-chunk-precheck-20261212.md` | 1 | **1** ✓ |
| | | | `plans/phase-plan-r3.md` / `.gitignore` | 1 / 1 | **1 / 1** ✓ |

Row sum = 61 = the doc's own §2 headline → the table is **internally consistent**. `status.md` is the append-only
ledger (now 423,477 B, mtime **16:12:39Z**, dirty ` M`), so 4 → 15 is ordinary ledger growth, not an error; its
capture-scoped nature is disclosed by the doc's own §2 caveat.

**The §3 exclusion claim is now FALSE:** "`git grep GEMINI -- ':!plans' ':!.gitignore' ':!status.md'` returns
nothing" → live returns **141 tracked files**, all under `phase5-results/source-snapshot-final-s24/…` and
`source-snapshot-s24/…`. It was true at `64fae9b` (0 snapshot blobs tracked there), and it is true for *live*
(non-snapshot) files; it fails only because the doc did not exclude the snapshot trees it did not yet know about.

§3 tail — the four "untracked plan drafts": per-file GEMINI line counts are **exact**
(`work-phase6-c2-live-check-s23.md` 31 ✓, `phase6-c2-rulings-brief.md` 20 ✓, `phase6-c2-vote-prep-s23.md` 17 ✓,
`phase6-readiness-s23.md` 15 ✓) but all four are now **tracked** (they entered at `dfdef82`, 08:28:07Z) →
the "untracked" label is capture-scoped-stale, the same `origin: untracked`-then-committed pattern seen across
this phase.

## 5. §4 verification lines — 5 of 5 hold

- "`GEMINI.md` absent — CONFIRMED" ✓ (§2 above).
- "Gitignored at L200; L199 `AGENTS.md` ignored too — CONFIRMED" ✓ exact.
- "'16 GEMINI refs' — STALE, scope-dependent" ✓ correct direction; live scopes are 698/91 (tracked excl.
  snapshots), 1,868/274 (disk).
- "`status.md` L284 lists GEMINI.md in the root set — CONFIRMED stale" ✓ **exact line cite**:
  `status.md:284` = "- Kept in the root (binding/config/source of truth): `AGENTS.md`, `README.md`, `status.md`,
  `backlog.md`, `decisions.md`, `rust-ai-tooling.md`, `GEMINI.md`. …" — names a file that does not exist.
- "No link safety net — CONFIRMED" ✓ 0 links.

## 6. §5 disposition cites — 4 of 5 anchors exact, 1 drifted, 1 soft

| Cite | Live content at that line | Verdict |
|---|---|---|
| `plans/phase6-execution-plan.md:25` | "- Root `.md` (6): `AGENTS.md`, `backlog.md`, `decisions.md`, `GEMINI.md` **(absent/banner)**, `memdio-issues.md`, …" | anchor ✓; **soft** — the doc lists it under "treat as present", yet that line already flags it absent |
| `…:50` | table row "`GEMINI.md` \| (A) delete → 1 pointer; (B) banner as secondary \| Redundant pointer; 16 files reference it" ✓ | VERIFIED |
| `…:197` | "`GEMINI.md` keep-or-move: delete … update **16** `GEMINI` refs" ✓ | VERIFIED |
| `plans/phase6-docs-consolidation-plan.md:31` | "`GEMINI.md` \| **132 B** \| Squad pointer \| MAYBE \| …" → the 132 B claim is really there ✓ | VERIFIED (the byte size itself is unverifiable: file absent) |
| `…:121`/`:123` | Option A (strict, keep only AGENTS) / Option B (lenient) ✓ (`:122` blank, the range holds) | VERIFIED |
| `plans/phase6-chunk-precheck.md:12` | "**C2** Root-docs maintainer \| `GEMINI.md` (edit/delete + 16 ref updates) …" ✓ | VERIFIED |
| `plans/phase6-docs-merge-map.md:45` | `:45` is the table **header** (`| Old | Fate (user option) | …`); the GEMINI row is **`:47`** (also 200, 211) | **anchor-drifted by 2 lines** — content claim (delete-vs-banner with "16 refs") is at `:47` and is real |

## 7. Verdict

- **The audit's central findings all hold at this capture:** `GEMINI.md` and `AGENTS.md` are absent from the
  working tree, from the index and from all of `git log --all`; `.gitignore` L198–200 still ignores both; there are
  **0 Markdown links** to either, so no rewrite is forced by a link; `status.md:284` is still a live stale claim.
- **Numeric claims are scope-labelled but now superseded**: 15/61 tracked → **91/698 excl. snapshots, 232/1,649
  incl.**; 32/175 on disk → **274/1,868**. The doc discloses its scopes, so these are capture-scoped-stale, not FALSE.
- **Two things the doc states as fact have become FALSE**, both because of what happened after 03:49Z:
  (1) the §3 exclusion claim ("no tracked reference outside `plans/`, `status.md`, `.gitignore`") — 141 tracked
  snapshot-copy files now match; (2) `git ls-files | grep -i gemini` = "Nothing" (9 name hits now).
- **One anchor error:** `plans/phase6-docs-merge-map.md:45` should be `:47`.
- **Governance gap:** this audit was never reviewed (no review file cites it), and `decisions.md` has **no entry**
  for C2-Q1/GEMINI, so Option A's "AGENTS.md must exist and be tracked despite `.gitignore` L199" remains an
  unruled operator decision, exactly as the doc says. The C2-Q1 chain has since moved to
  `phase6-c2-q1-gemini-options-s24.md` → `-fix-s24.md` (review CR) and into
  `phase6-c2-disposition-analysis-fix3-s24.md` (review CR 08:02:07), i.e. the audit's recommendations were
  consumed without their evidence ever being signed off.
