# P6 link-fix plan — live claim verification (s26, check E)

**Task:** `P6-LINK-FIX-CHECK-E-S26` — verify the claims in `plans/phase6-link-fix-plan-s23.md`
against live files; write this report only.
**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, plan, decision,
review, checklist or script was edited; no Git mutation; no test, build, benchmark or network.
Commands were limited to `ls`, `stat`, `sha256sum`, `wc`, `sed`, `grep`, `find`, read-only Python
checks, and `git rev-parse/status/log/show/ls-files`. Checker output captures were written only under
`/home/node/tmp/opencode`.
**Capture:** 2026-12-17T15:10–15:13Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Tracked tree differs from HEAD only by
the pre-existing ` M status.md` (not touched here).
**Target:** `plans/phase6-link-fix-plan-s23.md` — 109 lines / 9,641 B, sha256
`c134fa4e47dbd85b032f5e56806bca151055dbf93a32d2919c04aeded86a2b41`, mtime 2026-12-17 03:27:50Z,
tracked at `dfdef82` (WIP snapshot commit, 2026-12-17), clean. Content is dated 2026-12-16. Identical
copies exist in the s24 snapshot trees. No dedicated review file exists; later s24 work records call
it an **unapproved s23 read-only analysis** (`plans/work-p6-c4-linkgate-analysis-s24.md:83`,
`plans/phase6-c3-prep-fix-s24.md:357` HOLD). The newer `plans/phase6-link-baseline-s23.md`
(mtime 2026-12-17 04:21Z, 443 lines, 46,269 B) is the authoritative baseline it cites.

---

## 1. Verdict

**Not reliable as a factual plan; only the copied inventory table is accurate.** The target reproduces
the 22-row target table, the 64/21/1 category counts, the 218 relative-link total, their 86-link sum, and the external-link skipping rule. Most behavioural, ownership, example and
expected-outcome claims do not match the live checker or the cited baseline:

- Category A is reported as **WARN (not FAIL)** and the checker is described as treating
  `.cao-tasks` like `docs/history/legacy-plans`; live `is_warn_dir` only matches exact root-relative
  first three segments `docs/history/legacy-plans` and `.cao-tasks` links are **FAIL** (`WARN=0`).
- The target claims `.cao-tasks` is being populated by Phase 6 moves; the archive is absent and
  declared immutable (`plans/phase6-ops-docs.md:102`), and no Phase 6 chunk moves files into it.
- The proposed warning downgrade is said to "keep the job green" and to reach exit 0 under
  `--strict`; under the live script warnings still exit 2, and the baseline §1.1 explicitly rejects
  the segment rule and "warning downgrade".
- Ownership is attributed entirely to C3, contradicting baseline §7 (C3 conditional on approval,
  C6 owns the checker option, C5 pending, no exclusion approved).
- Examples and counts are wrong in several rows (`phase3-wheel-matrix.md` exists and is tracked;
  `manifest-addendum-20261211.md` is category A; 17 distinct targets vs 22 total/16 A; "91 lines,
  5 rare" has no basis in the script output).

---

## 2. Claim-by-claim verification (live at capture unless noted)

| # | Target claim (line) | Live evidence | Result |
|---:|---|---|---|
| 1 | Header: date 2026-12-16; read-only; scan command `check_relative_links.py --root . --strict --json` (`:1–6`) | Content date matches; tracked in `dfdef82` after mtime 03:27:50Z. `--json` takes a required output path (`scripts/check_relative_links.py:222`), so the displayed command is incomplete as written. The baseline it cites was written later (mtime 04:21Z). | **Partly TRUE; command incomplete** (D8) |
| 2 | Scanned **325** Markdown files, **218** relative links/images/definitions, exit **2** (`:8–9`) | `218` targets and exit 2 match `plans/phase6-link-baseline-s23.md:12` (`392` files, `218` links, exit 2) and live at 15:11Z (`3175` files, `890` targets, exit 2); no live or historical record of `325` was found. | **218/exit TRUE; 325 unreconciled** (D8) |
| 3 | Output **"91 lines, 5 rare"** = 5 rare findings (warnings/breaks) out of 218 targets (`:10`) | The checker has no "rare" concept or output; `render_human` emits a header, `OK/WARN/FAIL` line and one line per finding (`scripts/check_relative_links.py:229–242`). Baseline has `WARN=0 FAIL=86`; live has `WARN=0 FAIL=359`. | **FALSE / unsupported** (D2) |
| 4 | Raw JSON written to `/tmp/clk.json` (split for tool limits); fields `total_targets`, `ok`, `warn`, `fail`, `broken` (`:11`) | `/tmp/clk.json` is absent. The script does write JSON when `--json PATH` is given (`:257–270`), with those fields (`:258–268`). Scratch artifact unverifiable. | **Schema TRUE; artifact unverified** (D8) |
| 5 | Category A: 64 links + 17 distinct broken targets (line 58–60); status **WARN (not FAIL)**; script marks `is_warn_dir` true for legacy, `.cao-tasks` analogous and currently skipped; dirs still being populated by Phase 6 moves (`:17`) | 64 A links match baseline §2 and target table; distinct A targets = **16**, not 17 (22 total: 16 A/5 B/1 C). Baseline line 58 is a source row, not a total. Live `is_warn_dir` (`scripts/check_relative_links.py:173–178`) is exact `tuple(rel.parts[:3]) == ("docs","history","legacy-plans")`; `.cao-tasks` is in `SKIP_DIRS` only for **source** scanning (L29), not target classification. `.cao-tasks` targets are **FAIL**: baseline `WARN=0 FAIL=86`; live has `355` broken `.cao-tasks` links + `4` typo links = 359 fails. `.cao-tasks/20261205-phase0-resume` is absent from tree, index and refs (baseline L151) and `plans/phase6-ops-docs.md:102` declares `.cao-tasks/` immutable; C1 moves 4 root docs to `docs/history/legacy-plans/` and C3 moves plans to `plans/archive/` (execution plan L151/L163), not into `.cao-tasks`. | **Status and premise FALSE; count partly wrong** (D1/D4/D6) |
| 6 | Category B: 21 links (line 58); generated artefacts such as `phase3-wheel-matrix.md`, `manifest-addendum-20261211.md`; 21 links across B (`:18,64–68,85–86`) | Total B links = **21** (matches table/baseline). Examples are wrong: `plans/phase3-wheel-matrix.md` exists and is tracked (also a source file in baseline §5 rollup L177); `manifest-addendum-20261211.md` is **category A** in both target table `:38` and baseline L203. Actual B targets are `postfix-SOURCE_HASHES.txt`, `ci-status-20261211.md`, `macos-ci-run-result.md`, `postfix-gate-a37-short.json`, `postfix-linux-wheel-artifact/`. `phase3-wheel-matrix.template.md` is absent live. | **Count TRUE; examples FALSE** (D7) |
| 7 | Category C: one real link e.g. `phase3-wheel极matrix.md` pointing inside repo; status FAIL if missing (`:19`) | Baseline §4 L159 identifies the single C finding at `plans/phase3-linux-targets.md:320` as `phase3-wheel极matrix.md` (glyph typo) with real file `plans/phase3-wheel-matrix.md` existing. Live confirms both files. Target table `:43` silently renders the target as `phase3-wheel-matrix.md` (glyph dropped). | **Substance TRUE; table target misspelled** (D6) |
| 8 | Distinct broken targets (lines 156–190), 20+ distinct, table is an excerpt; full list spans baseline lines 180–200 (`:20,22,26–49`) | Baseline §6 is lines **187–214**, table rows **191–212**, 22 rows. Target table rows `:26–47` contain all **22** rows (16 A/5 B/1 C) summing 64/21/1 = 86, so it is not an excerpt. Baseline lines 180–200 cross §5/§6 and are not the list. | **Table TRUE; line refs/count wording FALSE** (D6) |
| 9 | Script rules: `is_external` skips `http(s)`, `mailto:`, `tel:`, `javascript:`, `data:`, `#` and empty; `is_warn_dir` warns under `docs/`, `history/`, `legacy-plans/` **or** `.cao-tasks/...`; else fail (`:51–55`) | `EXTERNAL_RE` and `is_external` match (`scripts/check_relative_links.py:36,110–111`), including targets normalized to empty for `#...`; findings are skipped before `total_targets` counting (`:186–188`). `is_warn_dir(resolved, root)` takes `root` too and requires exact first three relative segments `("docs","history","legacy-plans")` (`:173–178`); there is **no** `.cao-tasks` or generic "lies under docs/history/legacy-plans" rule. `resolved.exists()` is tested before warn (`:190–193`). | **External TRUE; warn-dir FALSE** (D1) |
| 10 | Fix 5.1: route `../.cao-tasks/` and docs/history/legacy-plans to **warn**; "keeps the job green"; Phase 6 moves files into `docs/history/legacy-plans/` or `.cao-tasks/...`; scope ~64 links + 17 targets; single owner C3 (`:59–62`) | Under `--strict`, warnings still exit **2** (`scripts/check_relative_links.py:223–225,274–276`); baseline §1.1 L39 **withdraws/rejects** the `.cao-tasks` segment rule and L45 says "No warning downgrade". C3 leaf-move is `plans/README.md` + moves into `plans/archive/` (execution plan L163); `.cao-tasks` is not a move target. Baseline §7 assigns only the 7 source files conditionally to C3 and offers C6 a checker exception as an alternative; nothing is approved (`work-p6-c4-linkgate-analysis-s24.md:83`; C3 prep fix L357 HOLD). | **FALSE / conflicts with baseline** (D3/D4/D5) |
| 11 | 5.2 Generated outputs: `phase3-wheel-matrix.md`, `manifest-addendum-20261211.md`, `postfix-*`, `ci-status`, `macos` generated/not committed; create placeholders or template-based files; template `phase3-wheel-matrix.template.md` (`:64–68,92–100`) | `plans/phase3-wheel-matrix.md` exists and is tracked; `plans/phase3-wheel-matrix.template.md` and `-template.md` are absent; `manifest-addendum-20261211.md` exists only as a missing `.cao-tasks` session artifact (category A), not a tracked output; `phase5-results/c12-raw-*` and `local-evidence.md` are phase5 evidence, not missing plans. Creating placeholder evidence files is proposed only and conflicts with baseline's verified-identity contract. | **Examples FALSE; template ABSENT; proposal unapproved** (D7) |
| 12 | 5.3 Actual project link: verify whether `phase3-wheel-matrix.md` exists; if missing create from wheel matrix template; fix gives ok (`:70–72`) | Real file exists and is tracked; baseline L159 already records it. The fix is a one-character source edit at `plans/phase3-linux-targets.md:320` (requires C3 content scope), not creation from a template (template absent). | **Exists TRUE; proposed source creation inapplicable** (D7) |
| 13 | 5.4 External targets skipped as intentional exclusions (`:74–76`) | Matches `EXTERNAL_RE` (`:36`), `is_external` (`:110–111`), and `check_root` skip (`:186–188`); anchors normalize to `""` and are skipped. | **TRUE** |
| 14 | 5.5 Ownership: defined by baseline §7; all `.cao-tasks/*` files belong to C3 leaf-move; listed 7 files also C3 (rollup table lines 151–160); other files owners C1–C4; C3 alone can resolve all broken targets; sub-task A move/generate 64 links (`:78–87`) | Baseline §7 (L216–229) says: C3 owns the 7 `plans/*.md` files **only if** explicit per-file move/content scope approved; C6 owns `check_relative_links.py` and is offered A+B-non-repointable (83) as an alternative policy exception; C5 pending; C1/C2/C4/C7 none. `.cao-tasks` files do not exist and are not a leaf-move set. Baseline rollup is L171–183 (table L173–181), not 151–160. `local-evidence.md`/`c12-raw-*` live under `phase5-results/`, not in baseline §7. "Single coordinated effort by C3" is contradicted by §7/§1.1 and is unapproved. | **Substantially FALSE** (D3) |
| 15 | Recommended actions 1–5: add skip rule; create missing generated files; verify remaining "17 distinct" targets; re-run strict expecting exit 0; document policy in this file and update baseline read-only (`:89–103`) | Step 1 conflicts with baseline §1.1; step 2 would create placeholders for missing evidence and already-existing `phase3-wheel-matrix.md`; step 3 count is wrong (22 distinct; 16 A); step 4 strict exit 0 cannot occur with warnings present; step 5 is self-referential and says update baseline "only as read-only reference (no edits)". | **Defective proposal** (D3/D5/D6/D9) |
| 16 | Expected outcome: after steps 1–3 strict returns exit 0 or at least fail=0 with only warn entries for `.cao-tasks`; no git operations performed (`:105–109`) | Under `--strict`, warning-only yields exit **2** and `is_clean` is false unless warn=0 (`scripts/check_relative_links.py:81–82,223–225,274–276`); baseline L45 says no warning downgrade. The "no git operations" claim about history is not independently testable; the file is committed in `dfdef82`. | **FALSE under strict semantics** (D5) |

---

## 3. Defects and observations

- **D1 — Checker `is_warn_dir` behavior is misreported; category A status is wrong (`:17,51–55`).**
  `is_warn_dir(resolved, root)` requires exact root-relative first three segments
  `("docs","history","legacy-plans")` (`scripts/check_relative_links.py:173–178`). It has no
  `.cao-tasks` branch; `.cao-tasks` in `SKIP_DIRS` only excludes it from source-file walking. The
  target table therefore labels 64 links **WARN** when the checker returns them as **FAIL**
  (baseline `WARN=0 FAIL=86`; live `355` `.cao-tasks` broken findings).
- **D2 — "91 lines, 5 rare" is not a checker result (`:10`).** The script has no "rare" output.
  Its summary is `Scanned N ..., M relative link(s).` / `OK=.. WARN=.. FAIL=..`, followed by
  `WARN:`/`BROKEN:` lines (`render_human`, L229–242). At the baseline it was `WARN=0 FAIL=86`, not
  5 findings. The number appears to be a tool-output digest artifact, not a scan count.
- **D3 — Ownership contradicts baseline §7 (`:78–87`).** Baseline §7 gives C3 only the 7
  `plans/*.md` source files and only **if** approved; C6 owns `scripts/check_relative_links.py` and
  is offered A+B-non-repointable (83 links) as a policy-exception alternative; C5 is pending;
  C1/C2/C4/C7 own none. There is no `.cao-tasks` C3 leaf-move set (the archive is absent and
  immutable, `phase6-ops-docs.md:102`), and baseline rollup lines are 171–183, not 151–160. The
  assertion that a single C3 effort resolves all broken targets is unsupported and conflicts with
  the baseline's alternatives/approval gates.
- **D4 — False premise that Phase 6 is populating `.cao-tasks` (`:17,60`).** Baseline L151 says
  `.cao-tasks/20261205-phase0-resume` is absent from tree, index and refs; `phase6-ops-docs.md:102`
  says `.cao-tasks/` is an immutable archive; C1/C3 move destinations are
  `docs/history/legacy-plans/` and `plans/archive/` (execution plan L151/L163). The broken links
  point to a deleted/untracked session tree, not to files awaiting a Phase 6 move.
- **D5 — Warning downgrade cannot make the strict gate green (`:61–62,102,107`).** Under
  `--strict`, warnings exit 2 (`scripts/check_relative_links.py:223–225,274–276`). Baseline §1.1
  explicitly rejects the `.cao-tasks` segment-sequence rule (L39) and states "No warning downgrade"
  (L45); its required exception contract keeps `--strict` exit 2 for any warning. The target's
  "keeps the job green" and "exit 0 or at least fail=0 with only warn entries" are therefore
  wrong under the live contract.
- **D6 — Count and line-reference errors (`:17,20,49,101`).** Distinct targets are 22 total
  (16 A/5 B/1 C), not 17 A / "17 distinct"; the target's own table has all 22 rows, not an excerpt.
  Baseline §6 is lines 187–214 (table 191–212), not "156–190" or "180–200"; "line 58–60"/"line 58"
  point into the baseline's per-finding table, not category totals. The C target in the table omits
  the `极` glyph (`phase3-wheel-matrix.md` vs `phase3-wheel极matrix.md`).
- **D7 — Wrong category B/generated examples and template absence (`:18,65,68,71,94`).**
  `plans/phase3-wheel-matrix.md` exists and is tracked; `manifest-addendum-20261211.md` is
  category A in both target and baseline tables; `phase3-wheel-matrix.template.md` does not exist
  (neither does the hyphen variant). These errors propagate into Recommended actions 2–3.
- **D8 — Scan metadata is unreconciled (`:6–11`).** `325` files is not reproducible: the cited
  baseline records `392` files / 218 links / exit 2 at the same baseline, and live at 15:11Z is
  `3175` files / `890` targets / `OK=531 WARN=0 FAIL=359` exit 2 (22 distinct targets, 355
  `.cao-tasks` links + 4 typo links). `/tmp/clk.json` is absent. The displayed command omits the
  required `--json PATH` argument.
- **D9 — Process/self-reference issues (`:103`).** Step 5 says to document the skip policy in this
  same file while updating the baseline "only as read-only reference (no edits)", which is
  self-referential and internally ambiguous. No dedicated review exists; later s24 documents
  explicitly treat this plan as an unapproved read-only analysis and place it on HOLD.

---

## 4. Scope, limits and read-only statement

- Verified against the live tree at 2026-12-17T15:10–15:13Z, the tracked blobs, the live checker
  (`scripts/check_relative_links.py`, sha256 `889a3ee3...`), and `plans/phase6-link-baseline-s23.md`
  (443 lines, sha256 `c05d3d7b...`). The checker was run read-only with output captured under
  `/home/node/tmp/opencode`; no repo files other than this report were written.
- `/tmp/clk.json` and any 325-file scan artifact are not on disk, so the target's original output
  capture cannot be replayed; live and baseline runs are reported instead. No Git mutation,
  benchmark, network or source edit was performed.
- At capture, tracked changes were only the pre-existing ` M status.md` (not touched here).
