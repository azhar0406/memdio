# D-5 Phase 1 Exit Audit — Acceptance Checklist Verification

Date: 2026-12-12
Auditor: D-5 (read-only)
Scope: `plans/phase-plan-r4.md` Phase 1 acceptance criteria, L126–136
Method: verification against live repository evidence only. Read-only git commands; no
remote access; no benchmark execution. Every claim below cites a file/line/command result.

**Overall verdict: PASS — 7/7 items satisfied, three with recorded caveats (C1–C3) that do not
change the verdict but should be carried forward.**

---

## Checklist item 1 — OQ-2 / D-007 ruling recorded before the first E6 run

**Verdict: PASS**

Evidence:
- `decisions.md` L59: "**D-007 — CLOSED by USER: RATIFIED.** E3 = B is the E6 gate contract … E6 is judged by the two-level rule (raw harness contract preserved; acceptance only on exit 1 with a written report, all correctness checks true, `semantic.python.proxy == false`, and failures limited to the two deferred Rust-semantic items)." This is the written "FAIL-as-evidence accepted" form the criterion allows.
- The ruling sits in the `USER RULINGS — 2026-12-11 (session 4)` block (L58), which precedes `D-009 — E6 execution AUTHORIZED by USER (2026-12-11)` (L64) in the same file.
- D-009 (L64–66) authorizes the four runs; `e6-execution-result.md` §1 records execution under it.
- The gate contract is repeated in `docs/releases/phase0/provenance.md` L5, so the artifact archive itself states the contract it is judged by.

Caveat **C1**: `decisions.md` is **untracked** (`git status` → `?? decisions.md`; `git ls-files` → pathspec error) and its mtime is 2026-12-12 13:30, i.e. post-dated. Precedence therefore rests on the recorded ordering and on D-009 being the authorization the run record cites, not on a signed/committed timestamp. Recommend committing or dating the decisions record.

## Checklist item 2 — OQ-5 (D-001) ruling recorded before the Mac run

**Verdict: PASS**

Evidence:
- `decisions.md` L59: "**D-001 — CLOSED by USER: ACCEPTED.** Mac E5 preflight run 2 (`LC_ALL=C sort` in BOX 3.1(c), rc 0, content set correct) is an acceptable GREEN. E5 stands as GREEN 18/18 both hosts."
- Recorded in the same pre-D-009 USER RULINGS block as item 1.
- `e6-execution-result.md` header: "D-001 CLOSED (Mac E5 run 2 accepted)".
- `provenance.md` L12–14 records the tested Mac host/version, consistent with the E5 GREEN the ruling accepts.
- Same **C1** applies (untracked decisions file).

## Checklist item 3 — E6 runbook re-review resolved before the first run

**Verdict: PASS**

Evidence:
- `plans/review-r13a-e6-runbook-final.md` (mtime 2026-12-11 19:38): "Blockers: None. All three R6 blocking findings (B-1/B-2/B-3) and the R10 follow-up items (HEAD-pin waiver, executable exit-`2` fallback) are resolved. The runbook is ready to execute under the user-ratified E3 = B contract."
- `plans/review-r13b-e6-runbook-final.md` (mtime 2026-12-11 19:48): "Blockers: None … The runbook is ready to execute under the user-ratified E3 = B contract."
- Both precede the run artifacts (`docs/releases/phase0/postfix-gate-*.json` mtime 2026-12-11 20:54; run/cleanup times ~20:14–20:47 per `e6-execution-result.md` §6b and `e6-verify-completion.md`).
- The plan's own L74 flagged the re-review as pending (`review-r10-fixes.md`, CHANGES_REQUESTED); the r13a/r13b finals are the resolution of that state.

## Checklist item 4 — Four runs on remote hosts only; clean shell; explicit tolerance

**Verdict: PASS (attested)**

Evidence:
- Four runs, remote only: `e6-execution-result.md` §2 (Mac Mini, cp312/Python 3.12.13) and §3 (Agent37, cp311/Python 3.11.2, instance `nmog4egvst`); cross-host table §4 lists exactly mac-short, mac-long, a37-short, a37-long. `provenance.md` L11–13 names both hosts and their workspaces. No local run appears in any record.
- Explicit tolerance: `provenance.md` L32 "All runs used explicit `MEMDIO_ACCURACY_TOLERANCE=0.25`…"; `e6-execution-result.md` §1 same statement.
- Programmatic corroboration: each of the four `postfix-gate-*.json` reports `gate.checks.tolerance_explicit == true` (verified by parsing all four files).
- Clean shell / proxy and override hygiene: `provenance.md` L32 ("`MEMDIO_USE_RUST` unset, proxy variables unset"); `e6-execution-result.md` §1; host launch notes attested in `e6-verify-completion.md` L23 ("Mac launch notes attest the 20/20 and 200/200 flags, proxy unsets, the Rust override unset, and the approved environment").

Caveat **C2**: "clean shell" is an operator/host-report attestation; the JSON schema does not carry shell state. No independent transcript of the shell environment exists. This is exactly as the completion audit recorded (`e6-verify-completion.md` L23).

## Checklist item 5 — Each run: exit 0 and `gate.passed == true`, under the OQ-2-ruled contract; exit-2/missing-report=failure; post-run cleanup verified

**Verdict: PASS under the D-007 contract, with an explicit non-conformance note on the literal wording.**

Evidence:
- The literal condition ("exit code 0 **and** `gate.passed == true`") is **not** met by any run: all four exited 1 with `gate.passed = false` (`e6-execution-result.md` §4; `provenance.md` L27–30; verified by parsing all four JSONs: `passed=False`, 2 failures each; all four MDs contain `## Verdict: FAIL`).
- This is exactly what D-007 anticipated and ruled: acceptance is the two-level rule (exit exactly 1, report present, six correctness checks true, `semantic.python.proxy == false`, failures limited to the two deferred Rust-semantic items). The criterion itself defers to "the contract as ruled by OQ-2", and **option (iii) — FAIL-as-evidence accepted in writing — is the ratified outcome** (`decisions.md` L59–60; `provenance.md` L5). So the runs satisfy the criterion *as amended*, and the plan's parenthetical covers this case.
- Six required checks true in all four: parsed `gate.checks` = `active_rust, tolerance_explicit, codec_measured, accuracy_python, accuracy_rust, semantic_python_measured` all `true`; only `semantic_rust_measured` and `semantic_speedup` are `false`. Failure strings are the two deferred Rust-semantic items only (quoted in `e6-execution-result.md` §2; `e6-verify-completion.md` close-out addendum confirms "Both failure strings in §2 now match each JSON verbatim").
- `semantic.python.proxy == false` in all four (`e6-execution-result.md` §2–§3; `e6-verify-completion.md` L15).
- No exit 2, no missing report: `provenance.md` L32 ("No run exited 2, no report is missing"); `e6-execution-result.md` §4 ("no missing report; no exit-2/crash").
- No relabeled PASS: MD verdicts are `FAIL`; the completion record keeps raw `gate.passed=false` and issues a separate E3=B "ACCEPTED"/"PASSED under the E3 = B gate contract" verdict (`e6-verify-mac.md` L48–49; `e6-verify-completion.md` L15).
- Cleanup verified:
  - Agent37: `e6-execution-result.md` §3 — `DELETE /v1/instances/nmog4egvst` → `{"deleted":true}`; `GET` → **404 not_found**; instance list `{"data":[]}`; `provenance.md` L39 same.
  - Mac `$WORK` removed: `e6-execution-result.md` §7.1 — `/tmp/e6mac` `ls` = "No such file or directory"; `/tmp/e6inbox` absent; §1/§7 operator staging paths including `/tmp/e6stage-mac2` confirmed absent; no `run_bench` process; `provenance.md` L38 same. Independently re-checked in `e6-verify-completion.md` close-out ("I verified that `/tmp/e6stage-mac2` and the earlier operator staging paths are absent").
- Independent acceptance review: `plans/e6-verify-mac.md` L3 "APPROVED — E3 = B accepted for both Mac runs"; `plans/e6-verify-a37.md` APPROVED (per completion §5); `plans/e6-verify-completion.md` final close-out addendum "**ACCEPTED, with two documentation nits** … The prior 4/4 E3 = B acceptance stands."

Caveat **C3**: if a future reader insists on the *unamended* literal `exit 0 AND gate.passed == true`, this item is FAIL. The plan's own text routes through the OQ-2 ruling, and that ruling was ratified in writing, so the audit records PASS — but the raw harness contract was never satisfied and the completion record correctly does not claim a raw PASS (it says "raw full-gate PASS remains unavailable until a real Rust semantic path exists").

## Checklist item 6 — Four `postfix-gate-{mac,a37}-{short,long}.{json,md}` pairs, distinct out-dirs, committed with SHA256s

**Verdict: PASS**

Evidence:
- All eight files present in `docs/releases/phase0/`: `postfix-gate-{mac,a37}-{short,long}.{json,md}`.
- Distinct out-dirs defined and used per run: `e6-execution-runbook.md` L120/L125 (mac `results/postfix-mac-short`, `results/postfix-mac-long`) and L150/L155 (a37 `results/postfix-a37-short`, `results/postfix-a37-long`), with the explicit overwrite warning at L106. Four distinct `--out-dir` values, one per run.
- Committed: `git log -- docs/releases/phase0/` → `336714b docs(release): archive Phase 0 E6 evidence`; `git ls-tree -r --name-only 336714b docs/releases/phase0 | wc -l` = **9** (8 artifacts + provenance). `336714b` is an ancestor of both `phase0-commit` and `phase0-ci-verify`, and of the tagged commit `b2467ac`.
- SHA256s recorded: `provenance.md` L41–50 table with bytes + SHA256 per file. Auditor recomputed all eight with `shasum -a 256`; **8/8 match** the provenance table, and the sizes match exactly (2491/2339, 2491/2340, 2497/2354, 2501/2356).
- Integrity context: `provenance.md` L18–20 (18/18 gated-path MD5s, 3/3 wheel SHA256s); `e6-verify-completion.md` final addendum re-verified all six Mac recovery files and all six Agent37 files.
- Archive incident is disclosed and closed: `e6-execution-result.md` §6b (original Mac bytes lost at 20:29, recovery re-run under the same frozen source/runbook), and `e6-verify-completion.md` final addendum accepts the recovery files' hashes/sizes.

## Checklist item 7 — Every release act individually authorized per OQ-7; nothing published otherwise

**Verdict: PASS (authorization clear; remote facts attested, not independently verifiable offline)**

Evidence:
- `decisions.md` L69–70: "USER APPROVAL — RELEASE CUT (2026-12-11, 'go') … Authorized exactly as recommended: evidence commit, both phase0 branch pushes, annotated unsigned tag `v0.2.0`, no `main` promotion, GitHub Release with 3 wheels + 8 evidence reports + provenance, no PyPI publish, Python CI red disclosed." Each act is named individually, satisfying "explicit per-act authorization".
- Contrast with the earlier state: `decisions.md` L62 ("Push / tag / release — NOT AUTHORIZED") was superseded only by that explicit approval — correct sequencing.
- Locally verifiable facts:
  - Annotated tag exists: `git cat-file -t v0.2.0` → `tag`; `git rev-parse v0.2.0^{}` → `b2467acacb42c05c4db637a75cd5ad9ef7b521b9`; tagger/date 2026-12-11.
  - `phase0-commit` = `b2467ac`; `336714b` (evidence) is its parent-side ancestor; `main` = `c1c4848` and does **not** contain `336714b` (`git merge-base --is-ancestor` → no), matching "no `main` promotion".
  - `phase0-ci-verify` later advanced to `3a98779` (a subsequent docs-removal commit), still containing the evidence commit.
- Remote facts (push receipt, GitHub Release "published, 12 assets", `git ls-remote` verification) are recorded in `decisions.md` L73–76 but cannot be re-verified in this read-only, no-remote-access audit. No PyPI publish is claimed; none should exist (L76).
- Scope decision (OQ-7): the alternative branch ("user declines release scope entirely → Phase 1 ends at step 2") did not apply, because release scope was explicitly approved.

---

## Summary table

| # | Criterion | Verdict | Basis |
|---|---|---|---|
| 1 | OQ-2/D-007 before first run | PASS | decisions D-007 ratified, before D-009 authorization |
| 2 | OQ-5/D-001 before Mac run | PASS | decisions D-001 closed, same pre-D-009 block |
| 3 | Runbook re-review resolved | PASS | r13a/r13b "Blockers: None", 19:38/19:48, pre-run |
| 4 | 4 remote runs, clean shell, tolerance 0.25 | PASS | host reports + `tolerance_explicit=true` in all 4 JSONs |
| 5 | Exit 0 + gate.passed (as ruled) + cleanup | PASS (D-007) | 4/4 exit 1, gate false, 6/6 checks, 2 deferred failures; DELETE→404; `/tmp` removed |
| 6 | 4 pairs, distinct out-dirs, committed w/ SHA256 | PASS | 8/8 files, 8/8 hashes match, commit 336714b |
| 7 | Release acts individually authorized | PASS | decisions L69–76; annotated `v0.2.0` at `b2467ac`; main untouched |

## Caveats carried forward (non-blocking)

- **C1** — `decisions.md` is untracked and its mtime post-dates the runs (2026-12-12). The
  rulings' precedence is established by recorded ordering and D-009, not a signed timestamp.
  Action: commit/date the decisions record.
- **C2** — "clean shell" is host/operator attestation; no independent shell transcript.
- **C3** — the raw `exit 0 AND gate.passed == true` contract was never met; acceptance is the
  user-ratified E3=B two-level rule. Anyone reading Phase 1 exit without the D-007 amendment
  would see FAIL. Keep the amendment adjacent to any summary of E6.

## Audit limitations

- No remote access: push/release receipts rest on `decisions.md` L71–76.
- No benchmark execution; gate facts were read from archived JSON/MD and cross-checked by
  recomputing file hashes and parsing all four JSON reports.
- `decisions.md`, many `plans/e6-*.md` files and `.cao-tasks/` records are untracked working-tree
  files; content was audited as live evidence, not as committed history.

## Evidence commands used (read-only)

`git tag -l`, `git rev-parse v0.2.0^{}`, `git cat-file -t/-p v0.2.0`, `git branch -a`,
`git merge-base --is-ancestor`, `git log -- docs/releases/phase0/`, `git ls-tree -r 336714b`,
`git status --porcelain`, `shasum -a 256 docs/releases/phase0/*`, plus Python `json.load` over
the four gate reports and targeted reads of `decisions.md`, `plans/phase-plan-r4.md`,
`.cao-tasks/20261205-phase0-resume/e6-execution-result.md`, `plans/e6-verify-{mac,a37,completion}.md`,
`plans/review-r13{a,b}-e6-runbook-final.md`, `plans/phase1-gate-execution.md`.
