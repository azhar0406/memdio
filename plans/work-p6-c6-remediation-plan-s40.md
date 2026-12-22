# WORK — P6-C6 source-side link remediation plan (s40)

- Captured: 2026-12-20T11:06:21Z (UTC). HEAD `6942817a9326aef21821532e5dcf4c9c1c8c9f4c`, branch `phase6-archive`.
- Role: planning document only. **No edits, no deletions, no checker changes were executed by this task.** Execution authorization: none granted here; every action below is a candidate awaiting its owning stream.
- Governance inputs (read in full before drafting): `plans/work-p6-c5-link-baseline-s40.md` + `plans/c5-link-baseline-s40.json` (fixed by 3c0b5996; route A reconciliation `post_capture_reconciliation`), `plans/work-phase6-c5-contingency-audit-fix2-s24.md` §2.2 (link-remediation ownership and order) and §4.2 (fail-closed contingency table) — exact on-disk filename verified with `ls`, and `plans/phase6-link-fix-plan-s23.md` (historical; its WARN/skip-policy proposals are **superseded** by decisions.md v1797758855 option A: no checker exception, no downgrade, no broad exclusion).
- Ordering: decisions.md v1797759190 closed A — C6 remediation is owned by a separate C6 verification/remediation stream and must land **before** C5 acceptance; C5 acceptance requires the absolute strict gate `FAIL=0 WARN=0 exit 0`.
- Route A (v1797758855 closed A): source-side retirement/repairs under approved ownership; checker policy unchanged; prohibitions: no checker edit or checker-exception inventory, no SKIP_DIRS or broad exclusion, no FAIL→WARN downgrade, `--json` on exit 2 is not a clean gate.

## 1. Baseline and reconciliation (absolute strict gate at capture)

Baseline capture (baseline JSON `baseline` block): `python3 scripts/check_relative_links.py --root .` — 7,689 Markdown files, 987 targets, OK=595 **WARN=0 FAIL=392, exit 2**. Checker `scripts/check_relative_links.py` sha256 `889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6` (re-verified unchanged at this capture; `scripts/c3_link_gate.py` sha `8ed5ef13332c19964d5b66d9ff99d85b7819791cb83bc6b4b9a1264d8c77842a`).

| Group | Findings | Owning files | Candidate action source |
|---|---:|---:|---|
| root `plans/` (incl. `plans/archive/` live-only row) | 102 | 9 | baseline JSON `remediation_inventory.by_source_path` (live rows) |
| `phase5-results/` snapshot trees + nested mirror | 258 | 21 | same (snapshot rows) |
| `.pytest-tmp/` scratch test roots | 32 | 32 | same (scratch rows) |
| **Total (baseline)** | **392** | **62** | reconciliation: 102+258+32 = 392 ✓; 9+21+32 = 62 ✓; OK+WARN+FAIL = 595+0+392 = 987 ✓ |

Identity analysis (baseline JSON `identity_analysis`): 110 distinct canonical identities — 94 with multiplicity 4 (= 86 classic live-plan findings replicated live + in 3 snapshot trees, plus 8 pytest fixture findings replicated across 4 scratch roots) and 16 live-only (15 in `plans/work-p5-master-evidence-index-s24.md`, 1 typo in `plans/archive/work-p6-merge-map-check-j-s26.md`). 94×4 + 16×1 = 392 ✓.

**Drift recorded separately (not substituted into the baseline):** the independent post-capture reruns and this task's fresh rerun show FAIL=**395**, WARN=0, 991 targets, exit 2 (+3 findings / +3 files, 0 removed). The +3 are intentional broken-link fixtures of the separate validator stream: `plans/phase6-c5-validator/tests/fixtures/v3_rewrite_ok/archive/rw.md:3`, `.../v4_old_present/plans/test.md:3`, `.../v4_unresolved/plans/test.md:3`. Baseline 392/62 stays the plan of record; at execution time the C6 stream must re-baseline to the then-current full capture (65 paths) under audit §3.3/§4.2. Both dated counts (392 at the 09:37Z baseline capture; 395 at later reruns) are **historical snapshots** — the live count varies while concurrent streams run, so the only count authoritative for execution is the executing stream's own fresh capture, and any unexplained delta against it is a no-write stop (audit §4.2), not a value to patch into this plan.

## 2. Group G1 — root `plans/` (102 findings, 9 files; stream: C6)

All exact lines/targets below were re-derived from a fresh `--json` run at this capture; per-file counts match the frozen baseline §5.1 exactly, so lines are valid for the baseline finding set. Dominant cause: links into the transient session-artifact directory `.cao-tasks/20261205-phase0-resume/` (absent; 100 of 102) plus 2 typo links `phase3-wheel极matrix.md` (expected `phase3-wheel-matrix.md`).

| File | n | Lines | Targets (grouped) | Proposed source-side action (meaning-preserving) |
|---|---:|---|---|---|
| `plans/e6-verify-completion.md` | 29 | 3,14,14,23,23,37,37,37,37,41,42,43,43,44,48,50,51,52,52,53,57,57,59,59,60,60,61,65,65 | `../.cao-tasks/20261205-phase0-resume/{e6-result-a37.md ×7, e6-execution-result.md ×6, e6-execution-runbook.md ×3, e5-preflight-runbook.md ×2, +4 more}` | de-link in place (see 2.1) |
| `plans/release-cut-workflow.md` | 25 | 14,14,18,19,19,19,20,20,20,21,25,25,26,51,51,55,55,57,61,61,62,63,67,67,67 | `{HANDOFF-2026-12-11-supervisor-restart.md ×8, e6-execution-runbook.md ×7, ci-status-20261211.md ×3, e6-readiness-recheck-20261211.md ×2, +4 more}` | de-link in place |
| `plans/work-p5-master-evidence-index-s24.md` | 15 | 769,776,874,874,874,1155,1162,1279,1279,1279,1969,1976,2074,2074,2074 | `{e6-execution-runbook.md ×9, e6-readiness-recheck-20261211.md ×3, rebuild-readiness-checklist.md ×3}` | de-link in place (live-only identities) |
| `plans/phase3-wheel-matrix.md` | 14 | 15,15,19,25,25,32,34,38,38,46,50,57,57,61 | `{macos-ci-run-result.md ×4, distribution-followup-result.md ×2, e4-execution-result.md ×2, ci-status-20261211.md ×1, +2 more}` | de-link in place |
| `plans/e6-acceptance-checklist.md` | 9 | 3,8,8,9,10,15,40,51,55 | `{e6-execution-runbook.md ×7, e5-preflight-runbook.md ×1, rebuild-readiness-checklist.md ×1}` | de-link in place |
| `plans/phase3-linux-targets.md` | 4 | 320,374,375,376 | **320**: typo `phase3-wheel极matrix.md#L17` (review §3 correction; re-verified from source at rev-2 capture); **374/375/376**: `.cao-tasks` de-links `e4-execution-result.md`, `e4-a37-leg-result.md`, `postfix-linux-wheel-artifact/` | de-link ×3 (lines 374–376) + **typo repair at line 320** keeping the same-directory target for this root-level source: `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md` (anchor `#L17` preserved; target exists) |
| `plans/phase3-abi3-decision.md` | 3 | 3,73,127 | `postfix-SOURCE_HASHES.txt` ×3 | de-link in place |
| `plans/phase3-remote-runbook-mac.md` | 2 | 27,29 | `e4-wheel-rebuild-runbook.md`, `postfix-SOURCE_HASHES.txt` | de-link in place |
| `plans/archive/work-p6-merge-map-check-j-s26.md` | 1 | 46 | typo `phase3-wheel极matrix.md` | **typo repair** → `../phase3-wheel-matrix.md` (review §4 correction: a root-level `phase3-wheel-matrix.md` replacement string would resolve to absent `plans/archive/phase3-wheel-matrix.md` — probed False; `../phase3-wheel-matrix.md` resolves to `plans/phase3-wheel-matrix.md` — probed True under the unchanged checker) |

### 2.1 De-link-in-place convention (repair, not deletion)

`../.cao-tasks/20261205-phase0-resume/<name>` pointed at transient Phase-0 session artifacts that were never repository content; the files are **missing** (no moved target exists anywhere in the tree — snapshot copies at G2 hold the same broken links, not the targets). Meaning-preserving rewrite: convert the Markdown link to literal text carrying label and original target, e.g.
`[E6 execution result](../.cao-tasks/20261205-phase0-resume/e6-execution-result.md)` → `` `E6 execution result` (`../.cao-tasks/20261205-phase0-resume/e6-execution-result.md`, transient session artifact) ``.
This retires the failing link while keeping the historical reference human-readable; no content deletion. Where a whole row/sentence exists only to carry such a link, retiring the row is acceptable **only** with owner sign-off (deletion gate, §5). Typo repairs point at an existing target and change only the corrupt character run (identity: same line, corrected target).

Owner: C6 stream. Target status: missing (no moved counterpart). Risk: low — historical prose; audit §4.2 row “stale inbound link” applies: label-only basenames are not targets, parsed-target semantics must be re-verified after edits.

## 3. Group G2 — snapshot trees / mirrors (258 findings, 21 files; stream: C6, retirement gate)

Three trees carry byte-identical copies of the same 7 classic live-plan files, 86 findings each — the 3×7 = 21 file paths:

| Tree (7 files each) | Findings | Relationship |
|---|---:|---|
| `phase5-results/source-snapshot-s24/tree/` | 86 | copy of live G1 files (identical file/line/kind/target) |
| `phase5-results/source-snapshot-final-s24/tree/` | 86 | identical copy |
| `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` (nested mirror) | 86 | identical copy (duplicate-of-duplicate) |

**Byte-for-byte verified at this revision:** all 21 finding-owning copies (7 leaf files × 3 trees) hash-identical to the live originals (21/21 sha256 match; my own recheck, matching baseline §6.1). The proved statement is therefore narrow: retiring a copy loses nothing **of the 21 finding-owning files themselves**; baseline §6.1 limits its identity claim to “these 7 files” and does **not** attest redundancy of the trees' remaining content, so an unqualified “loses no unique information” claim is withdrawn. Candidate actions (all source-side; every variant needs owner/user approval for the **actual** scope, and trees 2 and 3 overlap so their file counts must never be summed as independent deletion sets):

- **G2-a1 (narrow retirement, review-preferred variant):** remove exactly the 21 finding-owning file paths listed above (the approved exact list), leaving the trees otherwise intact. The three trees hold far more than these copies (at this capture: `source-snapshot-s24/tree` 690 files / 690 tracked; `source-snapshot-final-s24/tree` 1,544 files / 1,541 tracked, **including** the nested mirror; nested `.../source-snapshot-s24/tree` 693 files / 690 tracked — overlapping subset of its parent, and note 3 untracked files inside the nested mirror needing disposition). Owner/user approval covers the 21-path list plus a decision on the resulting “hole” semantics in the frozen trees.
- **G2-a2 (whole-tree retirement, only with full review):** permitted solely with a complete NUL-safe inventory (`find <tree> -type f -print0` recorded per tree) plus provenance/disposition review of **every** other affected path (hundreds of non-plan and non-finding Markdown files), with the nested mirror treated as part of its parent's deletion set (single combined set: `source-snapshot-final-s24/tree` incl. nested + `source-snapshot-s24/tree`; fs 690 + 1,544 with 693 overlapping, 3 untracked under the mirror), every claimed duplicate verified byte-for-byte (done for the 21; unproven for the rest), and owner/user approval of that actual scope.
- **G2-b (no deletion):** after G1 lands, regenerate each snapshot tree from the repaired live files via the Phase 5 snapshot procedure — trees remain present; rewrites point-in-time copies; needs phase5-results owner approval. If G2-a1/G2-a2 scopes are not approved, select G2-b or leave the trees (gate stays RED and C5 stays blocked — an accepted outcome of the ownership gate, not a reason to widen scope silently).

Stop: choosing neither → gate stays RED; editing snapshot files in place is rejected (breaks freeze semantics). Retirement/removal is a **removal-gated** action — owner/user approval required before C6 executes it.

## 4. Group G3 — `.pytest-tmp/` scratch (32 findings, 32 files; stream: C6 + test owner)

Four pytest scratch roots (`full`, `full2`, `full3`, `full4`), each with the same 8 fixture files (`test_broken_image_is_fail0/a.md`, `test_broken_link_is_fail0/a.md`, `test_broken_reference_definiti0/a.md`, `test_exit_two_when_broken0/a.md`, `test_json_output0/a.md`, `test_legacy_plans_link_warns_n0/a.md`, `test_skipped_directories_are_n0/good.md`, `test_strict_promotes_warning_t0/a.md`) → 8 identities × 4 roots = 32 findings. Targets are intentionally-broken fixtures (`nope.md`, `missing.md`, `also-broken.md`, `docs/history/legacy-plans/future.md`, `images/missing.png`). `.pytest-tmp/` is untracked scratch (git porcelain `?? .pytest-tmp/`), left behind by checker self-tests.

- **G3-a (preferred):** retire the four scratch roots. Scope bound (review §5 correction): the “8 per root” figure is the number of **finding-owning** files, not the roots' contents — each `.pytest-tmp/full*` root currently holds **132 files, including 32 Markdown files, across 225 fixture directories** (my recheck: 227 directory entries including the root itself), so whole-root removal deletes considerably more than the 8 broken-link files. Therefore G3-a's removal gate must explicitly include **all** generated root contents, whose untrackedness and regenerability I verified (`git ls-files -z -- .pytest-tmp` → 0 tracked paths; content is regenerated by re-running the checker test suite); alternatively narrow the approved list to enumerate only the intended generated roots/files (e.g. exactly the 32 finding-owning files, leaving residual scratch in place). Removal-gated but minimal risk once scoped.
- **G3-b (durable):** give the checker test suite a tmp-root cleanup (pytest tmp_path/autouse) so reruns no longer persist `full*` roots — a test-infra change, not a checker-policy change; still needs the test owner.
- Stop: re-running tests without G3-b re-creates the findings — verification must run after cleanup and without rerunning those tests into the same root, or G3-b must land first.

## 5. New drift class — validator fixture findings (+3, outside the 62)

The three `plans/phase6-c5-validator/tests/fixtures/**` findings (lines all :3) are **intentional** broken links used as validator test fixtures. They are the validator stream's property, not C5/C6 prose. Options for that owner (recorded, not decided here): keep fixture targets inside a non-Markdown extension (e.g. `*.md.fix`) so the unchanged checker does not scan them, relocate fixtures outside scanned scope, or move to G3-style scratch placement. Until resolved they keep the strict gate RED (+3) at execution time — a stop condition under audit §4.2 (“strict checker reports failures”) that the C6 gate must cover; no checker exception may absorb them.

## 6. Sequencing, risks, stop conditions

Order (v1797759190 A): G1 repairs (9 files) → G2 retirement (or G2-b regeneration) → G3 scratch retirement + optional G3-b → validator-owner fixture fix (§5) → absolute strict gate green → C5 acceptance. Any order that leaves any group unrepaired leaves the gate RED; C5 acceptance is blocked until FAIL=0 WARN=0 exit 0.

Stop conditions (audit §4.2, no-write/no-move stops): source absent/hash/line mismatch at execution → refresh and re-approve this plan against the then-current capture; any **new** broken identity appearing → triage to its owning stream before gate evaluation; snapshot destination/provenance ambiguity or a decision to keep snapshots without G2-b → owner decision required; any proposal to weaken the checker (skip, exclusion, downgrade) → reject under route A; ambiguity in any de-link rewrite (label vs target) → stop, no cleanup-to-green.

## 7. Deterministic verification commands (all read-only)

```
# 1. Absolute strict gate — required FINAL state: exit 0, OK+WARN+FAIL == total, FAIL=0 WARN=0
python3 scripts/check_relative_links.py --root . --strict; echo rc=$?          # expect rc=0
python3 scripts/check_relative_links.py --root . --json /home/node/tmp/opencode/c6-after.json; echo rc=$?   # expect rc=0
python3 -c "import json;d=json.load(open('/home/node/tmp/opencode/c6-after.json'));assert d['fail']==0 and d['warn']==0 and not d['broken'];print('GREEN')"

# 2. Secondary gate agrees
python3 scripts/c3_link_gate.py --root . --mode strict --json /home/node/tmp/opencode/c6-gate.json; echo rc=$?  # expect rc=0

# 3. Checker unchanged (route A): EXPLICIT pin evaluation — nonzero exit on any mismatch
printf '%s  %s\n%s  %s\n' \
  889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6 scripts/check_relative_links.py \
  8ed5ef13332c19964d5b66d9ff99d85b7819791cb83bc6b4b9a1264d8c77842a scripts/c3_link_gate.py \
  | sha256sum --check --strict; echo PINS_rc=$?                                    # expect PINS_rc=0

# 4. No new broken triples / identity closure: after-state broken set must be empty, and
#    baseline 110 canonical identities must all be resolved (repaired or retired), not skipped
python3 -c "import json;d=json.load(open('/home/node/tmp/opencode/c6-after.json'));print(sorted({(f['path'],f['line'],f['target']) for f in d['broken']}))"  # expect []
git diff --name-only HEAD -- scripts/                                          # expect empty (staged+unstaged vs HEAD)

# 5. No broad exclusion introduced — FAIL-CLOSED (review §6 correction; r2 correction: split rg statuses).
#    Staged+unstaged combined diff over ALL policy/config surfaces. rg exit 0 = forbidden match -> fail;
#    rg exit 1 = successful no-match -> continue; ANY other rg status (e.g. 2) = search error -> fail closed.
D=/home/node/tmp/opencode/c6-excl; mkdir -p "$D"
git diff HEAD -- scripts/ .gitignore > "$D/excl.diff" 2> "$D/excl.err" || { echo "DIFF-CAPTURE-ERROR"; exit 1; }   # git diff HEAD = staged+unstaged vs HEAD
if [ -s "$D/excl.err" ]; then echo "DIFF-STDERR"; exit 1; fi
if rg -qi 'skip|exclude' "$D/excl.diff"; then
  echo EXCLUSION-MATCH-FOUND; exit 1
else
  rg_rc=$?
  if [ "$rg_rc" -ne 1 ]; then echo "EXCLUSION-SEARCH-ERROR (rg exit $rg_rc)"; exit 1; fi
fi
test ! -s "$D/excl.diff" || { echo "POLICY-DIFF-NONEMPTY-BUT-NO-MATCH — manual review required"; exit 1; }
echo "NO-EXCLUSION-DIFF"; exit 0

# 6. Scope hygiene
git status --short | rg "check_relative_links|c3_link_gate" ; echo rc=$?        # expect rc=1 (gates untouched)
```

### 7.1 Fail-closed verification matrix (block 5; re-run 2026-12-20T12:31Z against the r2-corrected block)

Each case exercised the exact block 5 in an isolated external Git repo (`scripts/policy.py` + `.gitignore` committed at HEAD; cases mutate staged/unstaged state between hard resets). Observed results match expectations:

| Case | Expected | Observed | Exit |
|---|---|---|---:|
| clean repo | `NO-EXCLUSION-DIFF` (only after successful empty search) | `NO-EXCLUSION-DIFF` | 0 |
| staged match (`skip-cache/` in `.gitignore`, staged) | `EXCLUSION-MATCH-FOUND` | `EXCLUSION-MATCH-FOUND` | 1 |
| unstaged match (`exclude=1` in `scripts/policy.py`) | `EXCLUSION-MATCH-FOUND` | `EXCLUSION-MATCH-FOUND` | 1 |
| nonempty unmatched (staged `bump=2`) | `POLICY-DIFF-NONEMPTY-BUT-NO-MATCH` | `POLICY-DIFF-NONEMPTY-BUT-NO-MATCH — manual review required` | 1 |
| **rg-error** (clean repo, `rg` replaced by exit-2 stub) | `EXCLUSION-SEARCH-ERROR` (review §5: rg exit 2 must NOT be accepted as success) | `EXCLUSION-SEARCH-ERROR (rg exit 2)` | 1 |
| diff-capture error (non-repo cwd, extra case) | `DIFF-CAPTURE-ERROR` | `DIFF-CAPTURE-ERROR` | 1 |

## 8. Coverage and acceptance reconciliation

- 392 baseline findings = G1 102 + G2 258 + G3 32, all 62 owning paths listed (G1: 9 named files, §2; G2: 21 paths = 3 trees × the same 7 leaf names, §3; G3: 32 paths = 4 roots × 8 named fixture files, §4) — every baseline JSON `by_source_path` row mapped to exactly one group action; every duplicate-identity group (94×4 and 8×4) covered by its group's single owning action.
- Current live drift 395 = 392 + 3 validator-fixture findings (§5), recorded separately; at execution the stream re-baselines under audit §3.3.
- Every proposal is source-side; none edits the checker, adds an exclusion, or downgrades FAIL. Removals (G2-a1/G2-a2/G3-a) are owner/user removal-gated at their **bounded** scopes and were not executed by this task; no deletion was performed anywhere.
- Output scope: this file only; `git status` porcelain at capture shows it as the sole new entry from this stream.

## 9. Rev-2 closeout of review `plans/review-p6-c6-remediation-plan-s40.md` (16d2edf9, CHANGES_REQUESTED)

- Rev-2 captured: 2026-12-20T12:13:51Z (UTC), HEAD `6942817a9326aef21821532e5dcf4c9c1c8c9f4c`, branch `phase6-archive`.
- Correction §3 (line 320 typo): G1 table row for `plans/phase3-linux-targets.md` re-assigned — verified directly from source: line 320 carries `([phase3-wheel-matrix.md#L17-L21](phase3-wheel极matrix.md#L17))`; lines 374/375/376 are the `.cao-tasks` links `e4-execution-result.md`, `e4-a37-leg-result.md`, `postfix-linux-wheel-artifact/`. Table now assigns the typo to 320 with the same-directory target; de-links to 374–376.
- Correction §4 (archived destination): row now repairs `plans/archive/work-p6-merge-map-check-j-s26.md:46` to `../phase3-wheel-matrix.md`; path probes re-run at rev-2: `plans/archive/phase3-wheel-matrix.md` absent (False), `plans/phase3-wheel-matrix.md` present (True) — the parent-relative target resolves under the unchanged checker.
- Correction §5 (bounded removal scopes): G2 split into G2-a1 (exact 21 finding-owning paths) / G2-a2 (whole-tree only with complete NUL-safe inventory + provenance/disposition review of every other path; nested mirror folded into its parent's deletion set; counts 690/690, 1544/1541 incl. mirror, mirror 693/690 with 3 untracked — independently re-counted with `find -print0`/`git ls-files -z`, overlapping trees never summed) / G2-b (regenerate, trees remain). "Loses no unique information" replaced by the proved 21/21 sha256 byte-identity statement plus the explicit non-attestation of remaining tree content. G3 §4 now states eight = finding-owning files per root and bounds whole-root removal at 132 files / 32 Markdown / 225 fixture dirs per root (my find count: 227 dir entries incl. root; `git ls-files` under `.pytest-tmp` → 0 tracked), with all generated contents inside the removal gate or an enumerated narrower list; test-owner gate and no-test-rerun stop retained.
- Correction §6 (fail-closed no-exclusion): §7 block 5 rewritten to `git diff HEAD -- scripts/ .gitignore` (staged+unstaged), hard nonzero on diff-capture error, stderr output, any `skip|exclude` match, or non-empty policy diff; `NO-EXCLUSION-DIFF`/exit 0 only after a successful empty search. Checker pins now evaluated explicitly via `sha256sum --check --strict` (`PINS_rc=0` required), not visual annotation.
- Sound anchors kept intact: strict exit 0 with FAIL=0 WARN=0; JSON `fail==0 warn==0 broken==[]`; `c3_link_gate --mode strict` exit 0; empty after-state broken triples; exact hash pins + empty `HEAD` script diff; no final test rerun. Drift section amended: dated counts (392/395) are historical snapshots; execution-time re-baseline with no-write stop.
- Totals still reconcile: G1 102 + G2 258 + G3 32 = 392 findings; 9 + 21 + 32 = 62 owning files; 94×4 + 16×1 = 110 canonical identities.

## 10. Rev-3 closeout of review `plans/review-p6-c6-remediation-plan-s40-r2.md` §5 (16d2edf9)

- Rev-3 captured 2026-12-20T12:31Z (UTC), HEAD `6942817a9326aef21821532e5dcf4c9c1c8c9f4c`, branch `phase6-archive`.
- Block 5 now distinguishes rg statuses: exit 0 → `EXCLUSION-MATCH-FOUND`/exit 1; exit 1 → successful no-match, continue; any other status (e.g. 2) → `EXCLUSION-SEARCH-ERROR (rg exit N)`/exit 1. The diff-capture/stderr guards, the explicit `sha256sum --check --strict` pins, and the non-empty-diff guard are unchanged.
- §7.1 matrix added and the full matrix re-run (isolated external repo, `scripts/` + `.gitignore` surfaces): clean→exit 0; staged match→exit 1; unstaged match→exit 1; nonempty-unmatched→exit 1; rg-exit-2 stub→`EXCLUSION-SEARCH-ERROR`/exit 1; plus diff-capture-error→exit 1. The r2 defect (rg exit 2 accepted as success) fails closed.
