# P6-C5-CHECKLIST-FIX3-CHECK-R-S26 — claims in `plans/phase6-c5-execution-checklist-fix3-s24.md`

**Capture cutoff: 2026-12-17 16:26:56Z.** Read-only run: only this report file written. No source/plan/evidence
edits, no git mutations, no benchmarks. Repo `phase5-parity` @ `e1b90664…`; the only dirty tracked files are
`memdio-issues.md` and `status.md`.

## 1. Target identity and review state

| Property | Value |
|---|---|
| Path | `plans/phase6-c5-execution-checklist-fix3-s24.md` |
| Size / lines | 19,673 B / **337 L** (the APPROVED review also says "337 lines" → matches) |
| mtime | 2026-12-17 **07:59:51Z** |
| Tracked | tracked |
| Header state | `**Status: BLOCKED.**` + "This checklist authorizes **no execution**; C5 remains BLOCKED" (:3, :8) |
| Review | `plans/review-phase6-c5-execution-checklist-fix3-s24.md` (mtime **08:24:12Z**) → **APPROVED**; both fix2 CR items marked "verified", C5 BLOCKED scope explicitly accepted |
| Chain | `…-checklist-s24` (07:02:50, CR 07:09:50) → `-fix` (07:13:56, CR 07:43:41) → `-fix2` (07:50:54, CR 07:56:30, 2 items) → **`-fix3` (APPROVED)**; no `-fix4` exists |

This is the first doc in the C5 chain to clear review. Its two required changes are the CR items of
`review-phase6-c5-execution-checklist-fix2-s24.md` (`:7` fix+fixture-test the wrapper; `:8` genuinely disjoint
roles at `fix2:65–105`).

## 2. §0 "blocking facts" — the failure taxonomy reproduces **exactly**

Doc (:20–22): last run `OK=264 WARN=0 FAIL=172`, exit 2, decomposing into "**85** `.cao-tasks` missing-target
findings + **1** typo **per tree** (live `plans/` and preserved snapshot `tree/plans/`)".

Live strict run with `--json` at 16:24:47Z: `scanned_files=3484 total_targets=890 ok=531 warn=0 fail=359`,
**exit 2**. Parsing the 359 broken findings by tree:

| Tree | `.cao-tasks` targets | typo findings | total |
|---|---|---|---|
| live (working tree) | 100 | 1 | **101** |
| `source-snapshot-final-s24/tree/` | **85** | **1** | 86 |
| `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` | **85** | **1** | 86 |
| `source-snapshot-s24/tree/` | **85** | **1** | 86 |

- The doc's "85 + 1 per tree" is **exactly right for every snapshot tree**, and the typo is the single real one:
  `plans/phase3-linux-targets.md:320 → phase3-wheel极matrix.md` (CJK mojibake), replicated once per tree.
- The doc's FAIL=**172** = 86 × 2 trees. Today = 101 + 86×3 = **359**. The +187 delta reconciles **exactly**:
  **+86** from a third snapshot tree (`source-snapshot-final-s24`) that was committed at `dfdef82`
  **08:28:07Z — i.e. 28 min *after* this doc was written**, and **+15** of new live `.cao-tasks`-targeting
  findings authored since (largest single source: `plans/work-p5-master-evidence-index-s24.md`, 15). So the
  headline is capture-scoped-stale but its **model is still precisely correct**, and the doc anticipated it
  ("counts are time-sensitive; a fresh JSON/identity baseline is required at a future preflight").
- Live `.cao-tasks` concentration: `plans/e6-verify-completion.md` 29, `plans/release-cut-workflow.md` 25,
  `plans/work-p5-master-evidence-index-s24.md` 15, `plans/phase3-wheel-matrix.md` 14,
  `plans/e6-acceptance-checklist.md` 9, `plans/phase3-linux-targets.md` 4 — all point into
  `.cao-tasks/20261205-phase0-resume/`, a directory that no longer exists (`.cao-tasks/` holds only
  `verification/`).

## 3. §1.1 root cause — reproduced verbatim on live output

The quoted bug (`re.findall(pattern, stdout, re.M)[0].groups()`) was re-run against the **real** checker stdout:

```
AttributeError: 'tuple' object has no attribute 'groups'
```

— identical message to the doc's (:44). The doc's fix is also verified: `re.search(...).groups()` on the same
input returns `('3484','890')` and `tuple(map(int, …))` → `(3484, 890)`, matching the JSON counters
`scanned_files`/`total_targets`. Both corrected regexes in §1.2 match live output **exactly once** each, so the
"single-match guard" is well-posed: `^Scanned (\d+) Markdown files, (\d+) relative link\(s\)\.$` (1 match) and
`^OK=(\d+)  WARN=(\d+)  FAIL=(\d+)$` (1 match — note it requires the checker's **double** spaces; a
single-space variant does not match, so the wrapper is correctly tied to `render_human` L232).
The §1.2 finding-line parser `re.fullmatch(r"  (.*):(\d+)  (link|image|definition)  (.*?) -> (.*)", line)`
parsed **all 359** real BROKEN lines from the live run.

## 4. §1.3 fixture evidence — reproduces, but the artifacts are gone

Rebuilt independently in `/home/node/tmp/opencode/c5fx/repo` (`a.md` → `b.md`, `b.md` present):
exit **0**, stdout `Scanned 2 Markdown files, 1 relative link(s).` / `OK=1  WARN=0  FAIL=0`, JSON
`{scanned_files:2, total_targets:1, ok:1, warn:0, fail:0, broken:[], warnings:[]}` — **byte-for-byte the values
the doc quotes** (:219–220). Caveat: the doc's own fixture tree `/tmp/opencode/c5-gate-fixture` is **ABSENT**
now (scratch space was cleaned), so its §1.3 evidence is re-derivable but no longer on disk. The 7-row fixture
table (:225–233) and the §2.2 list (:311–319) are **required fixtures, not results** — the doc says so
("Fixtures still required before any real use"), and the APPROVED review treats them as design coverage, not
executed proof. Consistent with `phase6-results/` being absent (no C5 evidence tree was ever created).

## 5. Cited anchors — 6 exact, 1 drifted, 1 dangling

| Cite | Live | Verdict |
|---|---|---|
| `scripts/check_relative_links.py` `render_human` L229–242 | `def render_human` at **229**, body through **242** | **VERIFIED exact** |
| JSON `main` L245–280 | `def main` at **245**; file is **280 L** (`sys.exit(main())` at 280) | **VERIFIED exact** |
| `Finding` L53–59 | `@dataclass` **50**, `class Finding` **51**, fields `path/line/target/kind/status/resolved` **54–59** | anchor **drifted ~2 lines** (starts at 51; L53 is the docstring/blank); substance right, `kind ∈ {link,image,definition}` confirmed at **L57** |
| `render_human` L236–241 finding format | the `"  {path}:{line}  {kind}  {target} -> {resolved}"` format is emitted at **L237** (warnings) and **L241** (broken) | **VERIFIED** (range covers both) |
| `plans/phase6-execution-plan.md` §1c/§2 **L57–60, L80–83** | §1c table rows at **57–60**, §2 rows **80–83** | **VERIFIED exact** |
| `plans/work-phase6-c5-contingency-audit-fix2-s24.md` §6, called "approved" | §6 = `## 6. Preconditions for reconsidering C5` (:201); its review (06:59:20Z) verdict = **APPROVED** | **VERIFIED** |
| "**the §94 set**" (:254, R_LIVE source) | fix2 has sections **0–8** only; no §94 exists in fix2, fix3 or c5-prep | **dangling reference** — almost certainly c5-prep §3's protected table, which does have exactly **94 rows**; substance traceable, citation broken |

## 6. §0 / §2 factual sub-claims

- "`C1` stays held pending the reviewed amendment resolving `mepio-complete-plan.md` vs `memdio-complete-plan.md`"
  → **VERIFIED and real**: `docs/history/memdio-complete-plan.md` exists (37,284 B); `mepio-complete-plan.md`
  exists nowhere; the misspelling occurs twice, at `phase6-execution-plan.md:59` and `:82` (the very §1c/§2 rows
  §0 points at). My independent check in `work-p6-exec-plan-refs-check-q-s26.md` §5.1 found the same defect.
- "The review's prior 'root-level C1 sources' claim was mistaken — the plan's current sources are
  `docs/history/`" → **VERIFIED**: all four §1c rows name `docs/history/*` as the current path.
- "retained verbatim in force: §1 no-write gate order, §3 move/edit lifecycle, §4 Git-state verification,
  §6 evidence comparison, §7 fail-closed abort" → **VERIFIED**: those sections exist in fix2 at `:32`, `:127`,
  `:148`, `:337`, `:355` (fix2 sections 0–8 all present).
- R_SUMMARY decision pair → `plans/archive/CONSOLIDATION-SUMMARY.md` present (2,453 B, tracked, the *only* file
  under `plans/archive/`); `plans/archive/phase0/` **absent**. Both branches of :282–287 describe live state correctly.
- "no summary, manifest, rewrite, move … is authorized here" → consistent: `plans/reference-manifest.txt`
  absent, `phase6-results/` absent, `docs/README.md` absent, `plans/archive/` still holds 1 file → **C5 executed nothing**.

## 7. Verdict

**Sound and approved.** Every load-bearing claim re-verified: the root-cause `AttributeError` reproduces on live
output, the corrected parser matches real checker output exactly once each and parses all 359 findings, the clean
fixture reproduces the doc's quoted numbers byte-for-byte, the "85 + 1 per tree" taxonomy is exact for all three
snapshot trees, and every source anchor is real. Cautions, none blocking (the review approved with them):
(1) the §0 headline `OK=264/FAIL=172` is already superseded (**531/359**) and the +187 delta is fully explained
by a snapshot tree committed 28 min after the doc; (2) `§94` is a dangling cross-reference that should name
c5-prep §3's 94-row protected table; (3) the `Finding` cite is 2 lines off (class begins at L51); (4) §1.3/§2.2
fixtures are **design commitments** — none is on disk, so the gate is still unproven and "gate unavailable"
(:310) remains true; (5) the doc's own `/tmp/opencode` fixture evidence no longer exists. C5 remains correctly
**BLOCKED** — C1–C4 unexecuted, nothing of C5 has run.
