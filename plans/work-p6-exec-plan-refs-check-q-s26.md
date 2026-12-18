# P6-EXEC-PLAN-REFS-CHECK-Q-S26 — `plans/` path references in `plans/phase6-execution-plan.md`

**Capture cutoff: 2026-12-17 16:11:00Z** (tree under heavy concurrent authoring; counts are instant-dependent).
Read-only: only this report file was written. No source edits, no git mutations, no benchmarks.

## 1. Target doc identity

| Property | Value |
|---|---|
| Path | `plans/phase6-execution-plan.md` |
| Size / lines | 22,875 B / 276 L |
| mtime | 2026-12-17 **03:42:31Z** |
| Tracked / worktree | tracked, clean |
| Self-dating | `**Date:** 2026-12-12 · **Mode:** PLANNING-ONLY` (:4); no commit id claimed |
| Review | `plans/review-phase6-execution-plan-s23.md` (4,900 B) at **2026-12-16 18:49:04Z → CHANGES_REQUESTED**, 6 required changes (:9–:14). The CR **predates the current bytes by ~9 h** and no `-fix` successor of this doc and no re-review exist → **the live revision is unreviewed**. |

## 2. Method

All `plans/`-prefixed path tokens (incl. `phase5-results/…/tree/plans/…` forms) were extracted with a
left-boundary rule `(?<![-\w/])` so that `docs/history/legacy-plans/X.md` is **not** mis-tokenised as
`plans/X.md` (a first pass without that boundary produced 9 phantom "absent" paths — corrected), then tested
with `os.path.exists()` from the repo root. **17 distinct `plans/` tokens, 58 mentions → 12 present, 5 absent.**
Secondary census over the same doc covered `docs/`-prefixed refs and §8's `venv/…` rows.

## 3. PRESENT as written (12 of 17)

| Path | Mention lines | Live at capture |
|---|---|---|
| `plans/` (dir) | 16,28,67,69,164,202 | exists, 1,926 entries |
| `plans/archive/` (dir) | 69,90,163,266 | exists, contains exactly 1 file |
| `plans/archive/CONSOLIDATION-SUMMARY.md` | 91,175,176 | 2,453 B / 42 L, tracked |
| `plans/phase-plan.md` | 28,29,88,137,139×2,169,170 | 13,200 B / 185 L, tracked |
| `plans/phase3-linux-targets.md` | 253,262×2,266 | 24,432 B / 378 L, tracked |
| `plans/phase3-wheel-matrix.md` | 253 | 11,426 B / 61 L, tracked |
| `plans/phase6-docs-consolidation-plan.md` | 5,16,85,86,228 | 22,873 B / 452 L, tracked |
| `plans/phase6-ops-docs.md` | 5,17,228 | 32,963 B / 252 L, tracked |
| `plans/readme-link-check-20261212.md` | 5,228 | 4,200 B / 48 L, tracked |
| `plans/review-phase-plan-r4-staleness-20261212.md` | 89×2 | 11,854 B / 102 L, tracked |
| `plans/stale-claims-inventory.md` | 5,228 | 19,496 B / 331 L, tracked |
| `plans/stale-claims-recheck.md` | 5,88×2,137,170,228 | 19,995 B / 461 L, tracked |

All 58 mentions are inline-code paths, **none** is a Markdown link (`](plans/…` = 0 hits) — so this doc's
plans-refs are invisible to `scripts/check_relative_links.py` and will not be caught by the C1 gate.

## 4. ABSENT as written (5 of 17)

| Path | Lines | Classification |
|---|---|---|
| `plans/*.md` | 90,262,266 | **Not a defect** — a glob inside prose ("~236 flat `plans/*.md`"). Live glob matches **1,933** files, so the *count* attached to it (~236) is capture-scoped-stale, the shape is fine. |
| `plans/README.md` | 69,163 | **Prospective** — §1e/:69 and the C1 file-set :163 both say "(new)"; correctly absent (`plans/README.md` does not exist). |
| `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` | 92,140 | **Prospective** — C5 destination; `plans/archive/phase0/` itself absent → C5 unexecuted. |
| `plans/reference-manifest.txt` | 91,140,175,176 | **Prospective** — C5 audit-trail output; absent → C5 unexecuted. Note :176's verification command `grep -c "^" plans/reference-manifest.txt` cannot pass today. |
| `plans/stale-claims-20261212.md` | 228 | **Mis-cited name (the one genuine path error).** No such path ever existed: `git log --all -- '*stale-claims-20261212*'` finds only `plans/**phase6-**stale-claims-20261212.md` (added at `753805d` 2026-12-12), and that file **is present live and tracked** (8,315 B / 85 L, mtime 2026-12-16 12:27:45Z). The doc dropped the `phase6-` segment. Its sub-claim "(L75 `11 live`→`8`)" checks out: L74 records the stale "**10** … at R9" and **L75** carries `11 live` with the correction to **8** — VERIFIED, but only via the correctly-named file. |

**Score: 4 of the 5 absences are honest "to be created" references; 1 is a wrong path.** 12/17 exact.

## 5. Adjacent findings (found while checking, outside the `plans/` scope)

1. **`mepio` typo in the §1c/§2 migration table (:59, :82) — 2 mentions of a nonexistent file.** The table lists
   the current path as `docs/history/mepio-complete-plan.md` and the target as
   `docs/history/legacy-plans/mepio-complete-plan.md`. The real file is `docs/history/**memdio**-complete-plan.md`
   (37,284 B). As written, C1's move row 3 would fail: `git mv docs/history/mepio-complete-plan.md …` → no such file.
2. **`docs/` refs:** present — `docs/history`(:199), `docs/history/`(:26,51,86,198),
   `docs/history/IMPLEMENTATION_PLAN.md`(:57,80), `…/MVP_PLAN.md`(:58,81), `…/progress-checklist.md`(:60,83),
   `docs/releases/phase0`(:199,27, 9 entries). Absent — `docs/README.md`(:26,61,84,151,152,191, prospective "new"),
   `docs/history/legacy-plans/` + its 4 moved paths (:26,57–60,80–83,151,152,243,246 — prospective target dir,
   not yet created), `docs/release/` + `runbook.md` (:26,187,191, prospective), `docs/history/artifacts-2026-12-11/`
   (:21, absent), `docs/history/*` and `docs/releases/phase0/*` (globs).
3. **§1a/§1b root keep-list is stale:** :43 names `AGENTS.md` and :50 `GEMINI.md` as live root files. Both are
   **absent from the working tree *and* from `HEAD`** (`git cat-file -e HEAD/AGENTS.md` → no). Live root has 8
   `.md` files: `PARITY README backlog decisions memdio-issues phase5-report rust-ai-tooling status`.
4. **§8.2 baseline is superseded.** Doc: "scanned **310–324**, links **218**, OK **132** / WARN **0** / FAIL **86**,
   exit 2" and a `--strict` line "`OK=231 WARN=0 FAIL=5`" (:241–:246), with the note that the count "is now stable
   at 324" (:248). Live strict run at **16:04:07Z**: `Scanned 3408 Markdown files, 890 relative link(s).
   OK=531 WARN=0 FAIL=359`, **exit 2**. The exit code and `WARN=0` still hold; every count is stale by an order
   of magnitude (the tree grew ~10× since 2026-12-12). The "stable at 324" claim is now FALSE.
5. **§8.2 internal inconsistency:** the doc calls the strict line "identical head line" yet quotes
   `OK=231 WARN=0 FAIL=5` against its own `OK=132 WARN=0 FAIL=86` (:243) — 231+5=236 ≠ 218 checked. The two
   quoted runs describe different trees; one of the two is wrong.
6. **§8.3 FAIL table:** row 1 VERIFIED — `plans/phase3-linux-targets.md:320` really contains
   `([phase3-wheel-matrix.md#L17-L21](phase3-wheel极matrix.md#L17))`, the CJK-mojibake typo, and the real
   `plans/phase3-wheel-matrix.md` exists. Rows 2–5 cite `venv/lib/python3.14/site-packages/onnxruntime/Privacy.md`
   — **absent**: there is no `venv/` (only `.venv/`, python3.11), onnxruntime is installed nowhere in it, and
   `Privacy.md` has 0 hits tree-wide. Those 4 rows are capture-scoped (the venv was removed/rebuilt), not FALSE
   at capture — but the prefix `venv/` vs live `.venv/` means the cited paths would not resolve even when it existed.
7. **Gate-cmd cites:** `scripts/check_relative_links.py` (:136, tracked, 9,593 B / 280 L) and `.venv/bin/python`
   (:246) are both live and runnable **now** (`.venv/bin/python` exists; the earlier "no `.venv`" state is
   itself obsolete at this capture). But the acceptance text "`missing=0`" (:132, :136–:140) is the doc's **own**
   snippet's output format (:128 `print(f"checked=… missing=…")`), not the shipped checker's, which prints
   `Scanned N Markdown files, M relative link(s)` + `OK=/WARN=/FAIL=` (:231). Read literally, acceptance item 1
   can never be satisfied by the checker it cites.

## 6. Verdict

- **Path references: 12/17 exist.** Of the 5 absent, 4 are correctly-labelled future outputs (`plans/README.md`,
  `plans/reference-manifest.txt`, `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`, and the `plans/*.md` glob) and
  **1 is a wrong path** (`plans/stale-claims-20261212.md` → real name `plans/phase6-stale-claims-20261212.md`).
- Two **wrong-name defects** do exist and would break execution: the `mepio-complete-plan.md` typo (2 mentions) and
  the missing `phase6-` segment (1 mention). Both are pure-copy defects; the rest of the inventory is honest.
- The doc's whole §8 baseline, §1a root list, and "stable at 324" claim are **capture-scoped-stale** (2026-12-12
  view vs a 12-17 tree), which is exactly what `review-phase6-execution-plan-s23.md` item 1 demanded; the current
  bytes (12-17 03:42Z) still say `~236` flat plans vs 1,933 live, so **that CR item is not actually fixed** and the
  revision is unre-reviewed.
