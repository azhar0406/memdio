# Review R10 — state-docs-fixes.md + e6-execution-runbook.md CR-1/CR-2/CR-3

**Verdict:** CHANGES_REQUESTED
**Reviewer:** DeepSeek V4 Pro (reviewer agent) · 2026-12-11
**Scope:** (a) `plans/state-docs-fixes.md` — are quoted current texts real, are replacements
correct against live files; (b) the CR-1/CR-2/CR-3 fixes now in
`.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` against `memdio-rs/bench/run_bench.py`.
No files edited (review only).

---

## PART (a) — `plans/state-docs-fixes.md`

The file is a **fix spec** mapping `plans/review-state-docs.md` §2's 10 findings to edits. It was
rewritten while this review ran (15,488 B → 6,082 B) and is now **incomplete and truncated**.

### Ground truth that the file claims — verified CORRECT

| Claim | Live check |
|---|---|
| git: `phase0-ci-verify` @ `62096dd`; `phase0-commit`=`62096dd`; both `origin`=`6f7ba48`; `main`=`c1c4848` | ✅ all confirmed via `git` |
| `~/.cao-profiles/models.conf` = 17 non-comment lines; no `*.bak` | ✅ `wc -l`=20, non-comment=17; `ls *.bak` none |
| `backlog.md` 5,221 B, `decisions.md` 4,629 B, `plans/phase-plan.md` 12,890 B | ✅ all three sizes exact |
| supervisor `2d380b51`; 16 workers (12 dev + 4 rev) all `completed`, 0 pending | ✅ `cao-ctl roster`/`workers` confirm (supervisor is `processing`, correctly not counted among "16 workers") |
| items 1–3 OBSOLETE quotes (`status.md` L7, L8, L11) | ✅ byte-for-byte match live file |
| HANDOFF still stale (L70, L71, L78–90, L88) → items 6–9 CONFIRMED | ✅ HANDOFF mtime unchanged (17:28:05); all four stale lines still present verbatim |

### Defects

**A1. [BLOCKING] The file is truncated and the promised fix content is missing.**
`plans/state-docs-fixes.md:90` ends mid-sentence with `…should not hard-code a third term.MARKER_B_PLACEHOLDER`.
The summary table (lines 23–28) promises `HA-1…HA-4` (§B, HANDOFF) and `PP-1…PP-4` (§C, phase-plan),
but **none of §B or §C exists**, and ST-5's "Reason" bullet is cut off. 5 of the 10 findings have no
fix content to apply. This alone blocks use of the file as a fix spec.

**A2. Typo.** `plans/state-docs-fixes.md:27` — item 9 verdict reads `CONFOIRMED` (→ `CONFIRMED`).

**A3. Item 4 "OBSOLETE (already fixed)" verdict is factually wrong.**
Lines 63–66 claim: *"grep for `full.bak|one-dev.bak` in `status.md` now hits only the explicit
'do not exist' confirmation at L224 and the already-superseded history-line at L106, tagged
'(superseded)'"*, and that the "handover-summary block no longer cite[s] any `.bak` file".
Live `status.md` still cites `models.conf.full.bak` as restorable at **L56, L106, L147, L156**
(plus the do-not-exist confirmations at L200 and L224). Specifically:
- `status.md:147` — *"Fleet never deployed. `models.conf` reduced to … ; full roster in
  `models.conf.full.bak`."* — sits inside **"Summary at handover"** (the exact handover-summary
  block the fix claims was cleaned) and is **not** tagged superseded.
- `status.md:106` has **no** `(superseded)` tag at all, contradicting the "tagged '(superseded)'"
  claim (the actual supersedes banner is `status.md:230`, not L223).
So the status.md half of review item 4 / fix item 2 ("drop or correct the `.bak` restore
instructions at status.md L108/L149") was **not** done; only the header (L5–13) was fixed.

**A4. ST-5 line number is stale (off by two).**
`plans/state-docs-fixes.md:79` says the target is "Line 168", but the byte-for-byte-quoted line
`- \`cao-ctl workers\` confirms all idle/0 pending. Strike list empty. Inbox 0.` is actually
`status.md:166`. The parallel header rewrite shifted lines by 2. A fixer editing "Line 168" would
replace `status.md:168` = `**E is HELD** per user: …` instead of the intended line. The quoted
**content** is correct; the **line number** is stale despite the "verified byte-for-byte" claim.

---

## PART (b) — e6-execution-runbook.md CR-1/CR-2/CR-3 vs `run_bench.py`

The three blocking-review fixes are **substantively CORRECT** and cite the harness accurately.

### Verified accurate

- **CR-1 two-level pass criterion.** The enumerated correctness checks
  (`active_rust`, `tolerance_explicit`, `codec_measured`, `accuracy_python`, `accuracy_rust`,
  `semantic_python_measured`) all exist in `evaluate_gate` at `run_bench.py:703, 713, 723,
  747–749, 775`. The two deferred Rust-semantic failure strings match exactly:
  `semantic: real Rust measurement missing (…)` (`run_bench.py:790`) and
  `semantic speedup >= 1.3x: data missing` (`run_bench.py:801`; `REQUIRED_SPEEDUP = 1.3` at :76).
  `proxy == false` is genuinely required for `semantic_python_measured` (:765–769). The claim
  "harness deterministically exits 1 with `gate.passed == false`" is accurate
  (`measure_semantic_rust` returns `available=False` at :637/:642–643 when the crate has no
  semantic scan). ✅
- **CR-2 staging/provisioning.** Wheel filenames match the real artifacts exactly:
  `memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl`,
  `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl`, `memdio-0.2.0-py3-none-any.whl`.
  The pip command and its "checklist §4.2" citation (`e6-execution-runbook.md:92`) match
  `rebuild-readiness-checklist.md:255–256` and `pyproject.toml`. Roundtrip/semantic-memory values
  (20/200) match the checklist. ✅
- **CR-3 exit-code handling line refs.** Overwrite hazard `run_bench.py:985–988` (the
  `bench_gate.{json,md}` `write_text` calls) ✅; exit 0/1 `run_bench.py:1007` ✅; exit 2
  `run_bench.py:947–950` with stderr `harness error: cannot load Python backend: …` and no report
  written ✅. The `rc=0; <cmd> || rc=$?` guard and `--roundtrips/--semantic-memories/--out-dir`
  flags all exist in the harness (`run_bench.py:931, 934, 937`). ✅

### Minor observations (not blocking)

- **`sqliteai-vector` (pip) vs `sqlite_vector` (import).** The runbook installs `sqliteai-vector`
  but verifies with `import … sqlite_vector` (`e6-execution-runbook.md:45, 95`), matching
  `run_bench.py:540` and `memdio/core/storage.py:68`, and `pyproject.toml:30` declares
  `sqliteai-vector>=0.9.0`. Distribution-name ≠ import-name is the project's own convention, so
  this is consistent — but confirm the `sqliteai-vector` distribution actually provides the
  `sqlite_vector` module before execution.
- **CR-3 exit-2/crash fallback is prose-only.** The gate blocks write exit codes via
  `tee results/<run-id>/exit_code.txt` (`e6-execution-runbook.md:119, 124, 142, 147`), which
  assumes the out-dir exists; on exit 2 the harness returns before `out_dir.mkdir`
  (`run_bench.py:984`), so the tee would fail. The note at :127/:150 documents the fallback path
  but the bash does not implement it. Non-fatal (no `set -e` in the gate blocks), but the operator
  must act manually.
- Byte size: the task brief said the runbook is 20,855 B; it is now **23,987 B** (grew after the
  CR-1/CR-2/CR-3 edits) — expected, not a defect.

---

## Bottom line

- Part (b) CR-1/CR-2/CR-3: **correct** — approve as-is modulo the two minor notes.
- Part (a) `state-docs-fixes.md`: **not usable as a fix spec** — truncated (§B/§C missing), one
  typo, one wrong OBSOLETE verdict (item 4), and one stale line number (ST-5). Needs a rewrite
  before the supervisor applies it to its own files.

## Blockers / open decisions for the supervisor

1. `state-docs-fixes.md` is mid-write (`MARKER_B_PLACEHOLDER` at line 90); the worker should
   finish §B (HA-1…HA-4) and §C (PP-1…PP-4) and fix A2–A4 before any application.
2. Confirm whether the remaining `.bak` restore instructions at `status.md:56/106/147/156` are
   intended to stay as superseded historical record (the L230 banner) or be corrected — item 4's
   "already fixed" claim is wrong either way.
3. Confirm `sqliteai-vector` (pyproject) resolves to the `sqlite_vector` import the harness uses.
