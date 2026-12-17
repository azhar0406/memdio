# Phase 6 — Relative-link baseline (session 23)

**Date:** 2026-12-17 (baseline first observed 2026-12-16, re-run confirmed 2026-12-17) · **Branch:** `phase5-parity` @ `64fae9b`.
**Mode:** READ-ONLY classification. **No git mutating commands were run** (no `mv`/`add`/`commit`/`checkout`/`restore`); no source file was edited. **Owns:** this file only.
**Status:** the 86-row inventory below remains the measured baseline, but the absolute zero-broken gate is **blocked** today. No checker exclusion, source-retirement pass, repoint, or move is approved or performed by this document. Any target-side checker exclusion is an **unapproved policy exception** requiring an explicit owner decision and an independent omitted-findings inventory (§1.1, §7, §8). The earlier narrow-exclusion wording is withdrawn (see §10).
**Command run (verbatim):**

```bash
python3 scripts/check_relative_links.py --root . --strict
```

**Observed result:** `Scanned 392 Markdown files, 218 relative link(s).` / `OK=132  WARN=0  FAIL=86` / exit **2**. Re-runs on 2026-12-16 and 2026-12-17 (including the independent review's `336`-file run and this baseline's `392`-file run) give the same `OK=132 WARN=0 FAIL=86`; the scanned-file count drifts as concurrent agents change the `*.md` set (306 → 317 → 319 → 322 → 336 → 392), while `OK`, `WARN`, `FAIL` and the 218 link total stay stable. All 86 §2–§4 rows were re-parsed from the latest strict run and match the live `path:line target -> resolved` findings **row for row** (A=64, B=21, C=1; no missing or extra rows).

---

## 0. Method

1. Ran the strict checker twice; parsed each `BROKEN:` line of the form `path:line kind target -> resolved`.
2. All 86 failures were parsed and assigned to exactly one of three mutually-exclusive categories (§1).
3. Category membership is based on the **link target**, not the source file: the same source file can contain links from more than one category.

---

## 1. Classification summary

| category | definition | count | disposition | owner (file set) |
|---|---|---:|---|---|
| **A — missing `.cao-tasks` artifacts** | Links to session/orchestration **record** docs under `.cao-tasks/20261205-phase0-resume/` (runbooks, result/handoff narratives, checklists, addenda, audits). The directory is absent from this working tree/index and from the local refs checked; only `.cao-tasks/verification/` survives here (see §4.1 for the limits of that check). | **64** | **Blocked; no disposition approved.** No surviving copy was found in the sources checked on 2026-12-17; other backups/clones/hosts were not searched. Two unapproved alternatives require a plan-owner decision before use: (1) absolute-gate route — retire/banner/repair at source under an explicitly approved C3 content scope; or (2) checker policy exception — an exact identity-scoped exception under §1.1 (requires named owner and independent omitted-findings inventory). Do not apply an exclusion to `.cao-tasks/` as a whole. | C3 (source route) / C6 (exception route) — both unapproved; decision required |
| **B — generated / unavailable** | Machine/CI/gate **outputs** under the same absent directory: hash manifests, gate JSON, CI status, macOS CI results, wheel-artifact directory. Never part of the tracked doc set, so absent from a clean checkout. | **21** | No counterpart located for 19 in the sources checked on 2026-12-17 → same unapproved alternatives as A. For **2** (`postfix-gate-a37-short.json`), a frozen archived copy at `docs/releases/phase0/postfix-gate-a37-short.json` exists and matches recorded provenance (verified in §4); a conditional/optional repoint is proposed for C3 only if its scope is approved. Source-retirement vs exception remains a plan-owner decision. | C6 (exception route, 19) + C3 (2 candidate repoints, unapproved) |
| **C — actual project link** | A real in-repo target reached through a wrong path. One glyph typo: `phase3-wheel极matrix.md` at `plans/phase3-linux-targets.md:320`; the real file `plans/phase3-wheel-matrix.md` exists. | **1** | One-line source edit proposed (requires approved C3 content scope): `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md` (drop the stray `极`, restore the hyphen). | C3 (`plans/phase3-linux-targets.md`) |
| **Total** | | **86** | | |

**Note on the hierarchy:** categories A and B together are the **85** links into `.cao-tasks/20261205-phase0-resume/` (the single root cause: a deleted, untracked session tree). They are split by target *nature* so the disposition differs — narrative records (A) vs machine outputs (B). Category C is the only failure caused by a bad link in a tracked project file.

### 1.1 Unapproved checker exclusion — rejected segment rule and required exception contract

Any target-side exclusion that removes these findings from the checker is an **unapproved policy exception**, not "the strict gate unchanged": the links are still broken and the gate's meaning changes from zero-broken to zero-unexempted. The CLI (`--strict`, `--json`) can stay unchanged while the gate semantics change. Until the named repository owner/maintainer makes an explicit authorization decision, the absolute gate (`--strict`, exit 0 only with `FAIL=0 WARN=0`, no suppressed findings) remains **blocked at `FAIL=86`**.

The earlier proposal to match the adjacent segments `.cao-tasks` / `20261205-phase0-resume` anywhere in the resolved path is **withdrawn/rejected**: it would also exempt newly introduced misspellings inside the historical tree, paths with the same segment sequence elsewhere, and paths outside the intended root. A negative control for `.cao-tasks/verification/` alone does not detect those cases.

If an exception is ever authorized, all of the following are mandatory:
- **Exact identities, not path patterns.** Exempt only an explicit reviewed list of the 85 known findings' identities `(source path, line, kind, target)`, including the approved pre/post-move source path and target mapping derived from an approved explicit move manifest. New, altered, retargeted, duplicated, or line-shifted findings must still FAIL; the category-C typo is never exempt.
- **Anchored real root.** A target must resolve to `<repo-root>/.cao-tasks/20261205-phase0-resume/...` under the intended resolved root using the checker's resolution semantics (relative to source, fragments/queries stripped). Lookalike directories (e.g. `.cao-tasks/20261205-phase0-resume-old/`, `plans/.cao-tasks/...`), nested copies, `..` escapes, outside-root paths and symlink escapes must not match. Existing targets remain `OK`, not exempt.
- **Independent omitted-findings inventory.** Exempt findings stay independently visible and countable (e.g. appended JSON `exemptions[]`/`skipped[]` entries with source path, line, kind, target, resolved path and approval reference). They are not counted as `OK`, repaired, or silently dropped; approved identities that are not observed (omissions) are reported separately.
- **Strict mode and exit semantics unchanged for real breakage.** `--strict` remains mandatory: exit 0 only for a clean tree under the chosen policy, exit 2 for any unexempted broken link or any warning under strict, exit 3 for invocation errors. No warning downgrade. A simulated exclusion or count drop is **not** proof that any target was repaired.
- **Required test matrix before adoption:** existing target resolves OK; a newly introduced typo inside `.cao-tasks/20261205-phase0-resume/` still FAILs; lookalike directories, nested/outside-root paths, `..` escapes and symlink escapes still FAIL; clean/broken/warning-only/invocation-error strict-mode controls behave as above. Enforcement must also prove the omitted-findings inventory matches the approved identity list exactly.

---

## 2. Category A — missing `.cao-tasks` session artifacts (64 links)

| source file | line | target | note |
|---|---:|---|---|
| `plans/e6-verify-completion.md` | 3 | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 14 | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 14 | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 23 | `../.cao-tasks/20261205-phase0-resume/e6-step3-mac-gate-result.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 23 | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 37 | `../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 37 | `../.cao-tasks/20261205-phase0-resume/e6-step2-mac-transfer-result.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 37 | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 37 | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 41 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 42 | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 43 | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 44 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 48 | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 50 | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 51 | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 52 | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 53 | `../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 57 | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 57 | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 59 | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 59 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 60 | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 60 | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 61 | `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 65 | `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` | session record (gone; gitignored, untracked) |
| `plans/e6-verify-completion.md` | 65 | `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` | session record (gone; gitignored, untracked) |
| `plans/e6-acceptance-checklist.md` | 3 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-acceptance-checklist.md` | 8 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-acceptance-checklist.md` | 8 | `../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-acceptance-checklist.md` | 9 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-acceptance-checklist.md` | 10 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-acceptance-checklist.md` | 15 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-acceptance-checklist.md` | 40 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-acceptance-checklist.md` | 51 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/e6-acceptance-checklist.md` | 55 | `../.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md` | session record (gone; gitignored, untracked) |
| `plans/phase3-linux-targets.md` | 374 | `../.cao-tasks/20261205-phase0-resume/e4-execution-result.md` | session record (gone; gitignored, untracked) |
| `plans/phase3-linux-targets.md` | 375 | `../.cao-tasks/20261205-phase0-resume/e4-a37-leg-result.md` | session record (gone; gitignored, untracked) |
| `plans/phase3-wheel-matrix.md` | 15 | `../.cao-tasks/20261205-phase0-resume/e4-execution-result.md` | session record (gone; gitignored, untracked) |
| `plans/phase3-wheel-matrix.md` | 38 | `../.cao-tasks/20261205-phase0-resume/manifest-addendum-20261211.md` | session record (gone; gitignored, untracked) |
| `plans/phase3-wheel-matrix.md` | 50 | `../.cao-tasks/20261205-phase0-resume/distribution-followup-result.md` | session record (gone; gitignored, untracked) |
| `plans/phase3-wheel-matrix.md` | 57 | `../.cao-tasks/20261205-phase0-resume/distribution-followup-result.md` | session record (gone; gitignored, untracked) |
| `plans/phase3-wheel-matrix.md` | 57 | `../.cao-tasks/20261205-phase0-resume/e4-execution-result.md` | session record (gone; gitignored, untracked) |
| `plans/phase3-remote-runbook-mac.md` | 27 | `../.cao-tasks/20261205-phase0-resume/e4-wheel-rebuild-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 14 | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 18 | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 19 | `../.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 19 | `../.cao-tasks/20261205-phase0-resume/e6-readiness-recheck-20261211.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 19 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 20 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 20 | `../.cao-tasks/20261205-phase0-resume/manifest-addendum-20261211.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 25 | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 25 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 26 | `../.cao-tasks/20261205-phase0-resume/final-release-state-audit.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 51 | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 51 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 55 | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 57 | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 61 | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 61 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 62 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 63 | `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 67 | `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | session record (gone; gitignored, untracked) |
| `plans/release-cut-workflow.md` | 67 | `../.cao-tasks/20261205-phase0-resume/e6-readiness-recheck-20261211.md` | session record (gone; gitignored, untracked) |

---

## 3. Category B — generated / unavailable outputs (21 links)

| source file | line | target | note |
|---|---:|---|---|
| `plans/e6-verify-completion.md` | 43 | `../.cao-tasks/20261205-phase0-resume/postfix-gate-a37-short.json` | candidate repoint pending approval → `docs/releases/phase0/` (frozen) |
| `plans/e6-verify-completion.md` | 52 | `../.cao-tasks/20261205-phase0-resume/postfix-gate-a37-short.json` | candidate repoint pending approval → `docs/releases/phase0/` (frozen) |
| `plans/phase3-abi3-decision.md` | 3 | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | generated hash manifest |
| `plans/phase3-abi3-decision.md` | 73 | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | generated hash manifest |
| `plans/phase3-abi3-decision.md` | 127 | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | generated hash manifest |
| `plans/phase3-linux-targets.md` | 376 | `../.cao-tasks/20261205-phase0-resume/postfix-linux-wheel-artifact/` | generated wheel-artifact directory |
| `plans/phase3-wheel-matrix.md` | 15 | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | generated hash manifest |
| `plans/phase3-wheel-matrix.md` | 19 | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | generated hash manifest |
| `plans/phase3-wheel-matrix.md` | 25 | `../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` | generated CI status report |
| `plans/phase3-wheel-matrix.md` | 25 | `../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` | generated macOS CI run result |
| `plans/phase3-wheel-matrix.md` | 32 | `../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` | generated macOS CI run result |
| `plans/phase3-wheel-matrix.md` | 34 | `../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` | generated macOS CI run result |
| `plans/phase3-wheel-matrix.md` | 38 | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | generated hash manifest |
| `plans/phase3-wheel-matrix.md` | 46 | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | generated hash manifest |
| `plans/phase3-wheel-matrix.md` | 61 | `../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` | generated macOS CI run result |
| `plans/phase3-remote-runbook-mac.md` | 29 | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | generated hash manifest |
| `plans/release-cut-workflow.md` | 14 | `../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` | generated CI status report |
| `plans/release-cut-workflow.md` | 20 | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | generated hash manifest |
| `plans/release-cut-workflow.md` | 21 | `../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` | generated CI status report |
| `plans/release-cut-workflow.md` | 55 | `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | generated hash manifest |
| `plans/release-cut-workflow.md` | 67 | `../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` | generated CI status report |

Of the 21, the **2** `postfix-gate-a37-short.json` links at `plans/e6-verify-completion.md:43` and `:52` are **candidate repoints pending approved C3 scope**, not automatic edits. Read-only provenance check on 2026-12-17: `docs/releases/phase0/postfix-gate-a37-short.json` exists (2,497 B), its SHA-256 is `bf7375d31ac459b057c8d94ecf1c0087c2a8723c09012c0e70a631d86714c826`, matching the archived checksum table in `docs/releases/phase0/provenance.md` (archived in `336714b`, "docs(release): archive Phase 0 E6 evidence"); its content is the Agent37 short gate result and the two link contexts name `[Agent37 short JSON]`. The vanished `.cao-tasks` original bytes cannot be directly compared in this checkout, so identity to the expired link target rests on recorded provenance, not direct observation. Candidate path before the flat C3 leaf-move: `../docs/releases/phase0/postfix-gate-a37-short.json`; after it (if the approved manifest maps the file to `plans/archive/e6-verify-completion.md`): `../../docs/releases/phase0/postfix-gate-a37-short.json`. If the approved move manifest chooses another destination path, compute the relative path from that approved path. `docs/releases/phase0/` is frozen — do not edit it.

### 4.1 Evidence limits for absence/repoint claims

The "no surviving copy" statements in §1 were checked only against the current working tree (`.cao-tasks/` contains only `verification/`), the current Git index (`git ls-files .cao-tasks` = 0), and local ref history (`git log --all -- .cao-tasks` = no commits). A working-tree search found only the frozen `docs/releases/phase0/postfix-gate-a37-short.{json,md}` pair. This does **not** rule out backups, other clones, the Mac/Agent37 hosts, other refs not reachable/all, or external storage; no such sources were searched. Repointing the two links is therefore conditional on the recorded provenance check above and plan-owner approval, not a claim that the original artifacts were recovered. Likewise, a checker exception (if ever approved) suppresses reporting only; it does not prove any target was repaired.

---

## 4. Category C — actual project link (1 link)

| source file | line | target | note |
|---|---:|---|---|
| `plans/phase3-linux-targets.md` | 320 | `phase3-wheel极matrix.md` | real target exists: `plans/phase3-wheel-matrix.md` (glyph typo `极`) |

Exact line at `plans/phase3-linux-targets.md:320`:

```
    ([phase3-wheel-matrix.md#L17-L21](phase3-wheel极matrix.md#L17)). Do not add cp314 to the
```

Fix: `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md`. This is the same repair already proposed as the C3 extension in `plans/phase6-c3-prep-s23.md` §3.4 (execution plan §8.5 Gap A).

---

## 5. Per-source-file rollup (all 86 failures live in 7 files)

| source file | total | A | B | C | owner |
|---|---:|---:|---:|---:|---|
| `plans/e6-verify-completion.md` | 29 | 27 | 2 | 0 | C3 (Plans librarian) |
| `plans/release-cut-workflow.md` | 25 | 20 | 5 | 0 | C3 (Plans librarian) |
| `plans/phase3-wheel-matrix.md` | 14 | 5 | 9 | 0 | C3 (Plans librarian) |
| `plans/e6-acceptance-checklist.md` | 9 | 9 | 0 | 0 | C3 (Plans librarian) |
| `plans/phase3-linux-targets.md` | 4 | 2 | 1 | 1 | C3 (Plans librarian) |
| `plans/phase3-abi3-decision.md` | 3 | 0 | 3 | 0 | C3 (Plans librarian) |
| `plans/phase3-remote-runbook-mac.md` | 2 | 1 | 1 | 0 | C3 (Plans librarian) |

No other file in the tree contributes a FAIL. All 7 source files are in the C3 leaf-move set (`plans/phase6-c3-prep-s23.md` §2.3), so C3 can touch them in one pass.

---

## 6. Distinct broken targets

| target (relative to source dir) | links | category |
|---|---:|---|
| `../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | 17 | A |
| `../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt` | 10 | B |
| `../.cao-tasks/20261205-phase0-resume/HANDOFF-2026-12-11-supervisor-restart.md` | 8 | A |
| `../.cao-tasks/20261205-phase0-resume/e6-result-mac.md` | 7 | A |
| `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` | 7 | A |
| `../.cao-tasks/20261205-phase0-resume/e6-execution-result.md` | 6 | A |
| `../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md` | 4 | B |
| `../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md` | 4 | B |
| `../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md` | 3 | A |
| `../.cao-tasks/20261205-phase0-resume/e4-execution-result.md` | 3 | A |
| `../.cao-tasks/20261205-phase0-resume/postfix-gate-a37-short.json` | 2 | B |
| `../.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md` | 2 | A |
| `../.cao-tasks/20261205-phase0-resume/manifest-addendum-20261211.md` | 2 | A |
| `../.cao-tasks/20261205-phase0-resume/distribution-followup-result.md` | 2 | A |
| `../.cao-tasks/20261205-phase0-resume/e6-readiness-recheck-20261211.md` | 2 | A |
| `../.cao-tasks/20261205-phase0-resume/e6-step3-mac-gate-result.md` | 1 | A |
| `../.cao-tasks/20261205-phase0-resume/e6-step2-mac-transfer-result.md` | 1 | A |
| `phase3-wheel极matrix.md` | 1 | C |
| `../.cao-tasks/20261205-phase0-resume/e4-a37-leg-result.md` | 1 | A |
| `../.cao-tasks/20261205-phase0-resume/postfix-linux-wheel-artifact/` | 1 | B |
| `../.cao-tasks/20261205-phase0-resume/e4-wheel-rebuild-runbook.md` | 1 | A |
| `../.cao-tasks/20261205-phase0-resume/final-release-state-audit.md` | 1 | A |

---

## 7. Non-overlapping owner assignment

Ownership is by **disjoint file set**, so no two agents edit the same file:

| owner | files owned (disjoint) | categories / links handled | action | verification gate |
|---|---|---|---|---|
| **C3 — Plans librarian** | The 7 `plans/*.md` files in §5 **only if** an explicit per-file move/content scope is approved; the C3 prep snapshot is not itself an approved manifest (see `plans/review-phase6-c3-prep-s23.md`). | **C** (1): proposed typo fix at `phase3-linux-targets.md:320`. **B-repoint** (2): proposed `e6-verify-completion.md:43,52` → frozen JSON, **only after** approved scope and verification that the frozen content matches provenance. **A + remaining B** (83): proposed banner/retire link edits at source during an approved leaf-move pass. All three are **unapproved**; no source edit is authorized by this document. | One content pass per source file if approved. | Do not use this row as authorization; see §8 fail-closed checks. **Absolute zero-broken gate remains blocked** at `FAIL=86` until plan-owner decision and approved edits. |
| **C6 — Verification engineer** | `scripts/check_relative_links.py` **only** (different path from every C3 file). | **A** (64) + **B-non-repointable** (19): 83 links. | **No exclusion is approved.** Any target-side exception is an **unapproved policy exception**, not the existing zero-broken gate. If later explicitly authorized by the named repository owner/maintainer, it must be bounded to exact approved finding identities `(source path, line, kind, target)` plus approved pre/post-move mapping, anchored to `<repo-root>/.cao-tasks/20261205-phase0-resume/...`, keep new/altered links failing, and report omitted findings independently. The rejected segment-sequence filter (`.cao-tasks` / `20261205-phase0-resume` anywhere) must **not** be implemented; no WARN downgrade. If authorization is refused, the source-retirement alternative under C3 applies instead. | Strict catch: no exception may be counted as target repair. If an authorized identity-scoped exception exists, strict exits 0 only cleanly or with an `exemptions[]` inventory exactly matching the approved list (and nonzero/failing omissions); no approval here means current strict must exit 2 with `FAIL=86`. |
| **C5 — Audit-trail scribe** | **Pending plan-owner reconciliation:** candidate files `plans/reference-manifest.txt` and the consolidation summary (`plans/archive/CONSOLIDATION-SUMMARY.md` per some plans vs `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` per `plans/phase6-execution-plan.md:140`); C5 assignment itself is not settled against the C3/C5 prep reviews. | Move manifest (one line per move) + link audit separated; classification rows belong only in the summary if/when reconciled and approved. | **Do not execute from this document.** Preserve the principle that `plans/reference-manifest.txt` contains **only move rows**, not classification rows; however the full schema remains **pending plan-owner reconciliation**: the execution plan (`:140`) requires **every actual move**, including C1/C2 moves where applicable, not C3-only rows; the record must derive from an **approved explicit move manifest** and actual move dates, not an assumed C3 set or static `date=2026-12-16`. The untracked summary stub is **not asserted** to already contain actual C3 move rows. Summary location and owner/chunk assignment are open until reconciled. | Blocked pending reconciliation: manifest must list every actual approved move (including C1/C2 as applicable) with actual schema/date; summary location resolved; no link-audit rows in manifest; no claim the untracked summary already has C3 move rows. |
| C1 / C2 / C4 / C7 | None of the 7 source files, the checker, or the manifest. | N/A | No action — deliberately excluded to keep ownership disjoint. | N/A |

**Disjointness (conditional on approved scope):** C3's candidate set is `{plans/e6-verify-completion.md, plans/release-cut-workflow.md, plans/phase3-wheel-matrix.md, plans/e6-acceptance-checklist.md, plans/phase3-linux-targets.md, plans/phase3-abi3-decision.md, plans/phase3-remote-runbook-mac.md}`; C6's candidate set is `{scripts/check_relative_links.py}`; C5's set is **pending plan-owner reconciliation** (candidate manifest/summary paths above, with summary location and ownership unresolved). None of the candidate sets share a path, but disjointness is not an approval.

**Sequencing:** nothing here authorizes execution. **Reconcile the alternatives and ownership before use:** (a) source-retirement/banner edits at source (C3, only under approved content/move scope) versus (b) an identity-scoped checker exception (C6, only under explicit policy authorization plus independent omitted-findings inventory); these are **alternatives requiring plan-owner selection**, not parallel assumptions. C5 records the approved outcome afterwards; its manifest/summary ownership, summary path (`plans/archive/CONSOLIDATION-SUMMARY.md` vs `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`) and full move schema (all actual moves, including C1/C2 as applicable, from an approved explicit move manifest with actual dates) must be reconciled first. No segment-sequence exclusion, no static C3-only manifest assumption.

---

## 8. Fail-closed verification commands (run from repo root)

The previous command block was withdrawn: it did not capture/assert expected exit codes, so an
expected negative-control exit 2 could be masked by a following successful `git status`, and
expected-empty greps exit 1 under `set -e`. The executable script below captures every status,
stops on the first mismatch, compares **finding identities** against the plan's §2–§4 tables before
execution and against the approved inventory after any authorized exception, and handles the actual
approved pre/post-move paths via `APPROVED_E6_PATH` / `APPROVED_LINUX_PATH` rather than assuming
`plans/` or `plans/archive/` paths. It is read-only except its temporary scratch directory; it runs
no Git-mutating command.

```bash
#!/usr/bin/env bash
# MODE=before: current blocked baseline must be strict rc=2, fail=86, warn=0 and
#              identity multiset equal to §2-§4 tables.
# MODE=after : only after approved fixes/moves; strict rc=0, fail=0, warn=0, plus
#              typo/repoint/provenance checks at APPROVED_E6_PATH/APPROVED_LINUX_PATH.
# Optional APPROVED_EXCEPTIONS_FILE: only if a policy exception was explicitly
# authorized; requires checker JSON exemptions[] matching it exactly.
set -euo pipefail
MODE="${MODE:-before}"
PLAN="plans/phase6-link-baseline-s23.md"
[ -f scripts/check_relative_links.py ] || { echo "run from repo root"; exit 1; }
TMP=$(mktemp -d /tmp/opencode/linkverify.XXXXXX)
trap 'rm -rf "$TMP"' EXIT

if [ "$MODE" = before ]; then EXP_RC=2; EXP_FAIL=86; EXP_WARN=0
elif [ "$MODE" = after ]; then EXP_RC=0; EXP_FAIL=0; EXP_WARN=0
else echo "FAIL: MODE must be before or after"; exit 1; fi
set +e
python3 scripts/check_relative_links.py --root . --strict --json "$TMP/strict.json" >"$TMP/strict.out" 2> "$TMP/strict.err"
rc=$?
set -e
echo "strict rc=$rc"
[ "$rc" -eq "$EXP_RC" ] || { echo "FAIL: expected strict rc=$EXP_RC got $rc"; cat "$TMP/strict.out" "$TMP/strict.err"; exit 1; }
python3 - "$TMP/strict.json" "$PLAN" "$PWD" "$EXP_FAIL" "$EXP_WARN" <<'PY'
import json, os, re, sys
report, plan_path, root, exp_fail, exp_warn = sys.argv[1], sys.argv[2], os.path.realpath(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
d = json.load(open(report))
assert d["warn"] == exp_warn, ("warn", d["warn"], exp_warn)
assert d["fail"] == exp_fail, ("fail", d["fail"], exp_fail)
assert len(d["broken"]) == exp_fail and len(d["warnings"]) == exp_warn
if exp_fail:
    txt = open(plan_path, encoding="utf-8").read()
    sec = txt[txt.index("## 2. Category A"):txt.index("## 5. Per-source-file")]
    rows = []
    for line in sec.splitlines():
        m = re.match(r"\|\s*`([^`]+)`\s*\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|", line)
        if m:
            rows.append((m.group(1), int(m.group(2)), m.group(3)))
    ids = [(os.path.relpath(f["path"], root), f["line"], f["target"]) for f in d["broken"]]
    assert len(rows) == exp_fail, ("plan rows", len(rows), exp_fail)
    assert sorted(ids) == sorted(rows), ("identity multiset mismatch", sorted(set(ids) ^ set(rows))[:10])
    print(f"identity multiset matches plan tables: {len(ids)} findings")
else:
    if os.environ.get("APPROVED_EXCEPTIONS_FILE"):
        ex = d.get("exemptions")
        assert isinstance(ex, list), "authorized exception requires independent exemptions[] inventory"
        approved = json.load(open(os.environ["APPROVED_EXCEPTIONS_FILE"]))
        def key(x, absolute=False):
            p = os.path.relpath(x["path"], root) if absolute else x["path"]
            return (p, int(x["line"]), x["kind"], x["target"])
        got = [key(x, True) for x in ex]
        want = [key(x) for x in approved]
        assert sorted(got) == sorted(want), "exemptions mismatch or omissions"
        assert not d["broken"], "unexempted failures remain"
        print(f"exemptions inventory matches approved list: {len(got)}")
    else:
        assert not d.get("exemptions"), "exemptions[] present without an approved exception decision"
PY

if [ "$MODE" = before ]; then
  E6_MD="plans/e6-verify-completion.md"; LINUX_MD="plans/phase3-linux-targets.md"
else
  : "${APPROVED_E6_PATH:?set from approved explicit move manifest}"
  : "${APPROVED_LINUX_PATH:?set from approved explicit move manifest}"
  E6_MD="$APPROVED_E6_PATH"; LINUX_MD="$APPROVED_LINUX_PATH"
fi
[ -f "$E6_MD" ] || { echo "FAIL: missing $E6_MD"; exit 1; }
[ -f "$LINUX_MD" ] || { echo "FAIL: missing $LINUX_MD"; exit 1; }
if [ "$MODE" = before ]; then
  grep -q 'phase3-wheel极matrix.md#L17' "$LINUX_MD" || { echo "FAIL: baseline typo not found in $LINUX_MD"; exit 1; }
else
  if grep -n 'phase3-wheel极matrix' "$LINUX_MD"; then echo "FAIL: typo still present"; exit 1; fi
  grep -q '](phase3-wheel-matrix.md#L17)' "$LINUX_MD" || { echo "FAIL: corrected link missing"; exit 1; }
  ART="docs/releases/phase0/postfix-gate-a37-short.json"
  [ -f "$ART" ] || { echo "FAIL: frozen artifact missing"; exit 1; }
  ACTUAL_SHA=$(sha256sum "$ART" | awk '{print $1}')
  [ "$ACTUAL_SHA" = "bf7375d31ac459b057c8d94ecf1c0087c2a8723c09012c0e70a631d86714c826" ] || { echo "FAIL: provenance hash mismatch: $ACTUAL_SHA"; exit 1; }
  E6_DIR=$(cd "$(dirname "$E6_MD")" && pwd)
  REL=$(python3 -c 'import os,sys; print(os.path.relpath(sys.argv[1], sys.argv[2]))' "$PWD/$ART" "$E6_DIR")
  python3 - "$E6_MD" "$REL" <<'PY'
import sys
text = open(sys.argv[1], encoding="utf-8").read()
needle = "](" + sys.argv[2] + ")"
n = text.count(needle)
assert n == 2, f"expected 2 repointed links to {needle}, found {n}"
assert "](" + "../.cao-tasks/20261205-phase0-resume/postfix-gate-a37-short.json)" not in text, "old broken target remains"
print(f"repoints verified: {n} -> {sys.argv[2]}")
PY
fi

run_case() { # label root expected_rc expected_fail expected_warn [no-strict]
  local label="$1" root="$2" exp_rc="$3" exp_fail="$4" exp_warn="$5" flag="${6:-strict}"
  local json="$TMP/case.json"; rm -f "$json"
  local args=(--root "$root" --json "$json")
  [ "$flag" = strict ] && args+=(--strict)
  set +e
  python3 scripts/check_relative_links.py "${args[@]}" >"$TMP/case.out" 2> "$TMP/case.err"
  local rc=$?
  set -e
  if [ "$rc" -ne "$exp_rc" ]; then echo "FAIL $label: rc=$rc expected $exp_rc"; cat "$TMP/case.out" "$TMP/case.err"; exit 1; fi
  if [ "$exp_rc" -ne 3 ]; then
    python3 - "$json" "$exp_fail" "$exp_warn" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
assert d["fail"] == int(sys.argv[2]), (d["fail"], sys.argv[2])
assert d["warn"] == int(sys.argv[3]), (d["warn"], sys.argv[3])
PY
  fi
  echo "PASS $label (rc=$rc fail=$exp_fail warn=$exp_warn)"
}

mkdir -p "$TMP/clean"; printf 'ok\n' > "$TMP/clean/ok.md"; printf '[ok](ok.md)\n' > "$TMP/clean/link.md"
run_case clean "$TMP/clean" 0 0 0
mkdir -p "$TMP/clean/.cao-tasks/20261205-phase0-resume"; printf 'ok\n' > "$TMP/clean/.cao-tasks/20261205-phase0-resume/exists.md"
printf '[x](.cao-tasks/20261205-phase0-resume/exists.md)\n' > "$TMP/clean/link.md"
run_case existing-target "$TMP/clean" 0 0 0
mkdir -p "$TMP/historical"; printf '[x](.cao-tasks/20261205-phase0-resume/new-typo.md)\n' > "$TMP/historical/link.md"
run_case new-typo-in-historical-tree "$TMP/historical" 2 1 0
mkdir -p "$TMP/lookalike"; printf '[x](.cao-tasks/20261205-phase0-resume-old/gone.md)\n' > "$TMP/lookalike/link.md"
run_case lookalike-dir "$TMP/lookalike" 2 1 0
mkdir -p "$TMP/nested"; printf '[x](sub/.cao-tasks/20261205-phase0-resume/gone.md)\n' > "$TMP/nested/link.md"
run_case nested-copy "$TMP/nested" 2 1 0
mkdir -p "$TMP/outside-root/root" "$TMP/outside-root/outside/.cao-tasks/20261205-phase0-resume"
printf '[x](../../outside/.cao-tasks/20261205-phase0-resume/gone.md)\n' > "$TMP/outside-root/root/link.md"
run_case outside-root "$TMP/outside-root/root" 2 1 0
mkdir -p "$TMP/dotdot/root/sub" "$TMP/dotdot/outside/.cao-tasks/20261205-phase0-resume"
printf '[x](sub/../../outside/.cao-tasks/20261205-phase0-resume/gone.md)\n' > "$TMP/dotdot/root/link.md"
run_case dotdot-escape "$TMP/dotdot/root" 2 1 0
mkdir -p "$TMP/symlink/root" "$TMP/symlink/target/.cao-tasks/20261205-phase0-resume"
ln -s "$TMP/symlink/target" "$TMP/symlink/root/linkdir"
printf '[x](linkdir/.cao-tasks/20261205-phase0-resume/gone.md)\n' > "$TMP/symlink/root/link.md"
run_case symlink-escape "$TMP/symlink/root" 2 1 0
mkdir -p "$TMP/verification"; printf '[x](.cao-tasks/verification/missing.md)\n' > "$TMP/verification/link.md"
run_case verification-still-fails "$TMP/verification" 2 1 0
mkdir -p "$TMP/warning"; printf '[x](docs/history/legacy-plans/missing.md)\n' > "$TMP/warning/link.md"
run_case warning-only-strict "$TMP/warning" 2 0 1
run_case warning-only-nonstrict "$TMP/warning" 0 0 1 no-strict
run_case invocation-error "$TMP/does-not-exist" 3 0 0
echo "ALL CHECKS PASSED (MODE=$MODE)"
```

**Tested 2026-12-17 (read-only, `MODE=before`):** strict rc=2, 86 identities matched §2–§4
row-for-row, all 12 matrix controls passed (`clean`, `existing-target`, `new-typo-in-historical-tree`,
`lookalike-dir`, `nested-copy`, `outside-root`, `dotdot-escape`, `symlink-escape`,
`verification-still-fails`, `warning-only-strict`, `warning-only-nonstrict`, `invocation-error`).
No source, checker, or Git state was modified; the script only wrote under its `/tmp/opencode` temp
directory. A simulated exclusion/count drop is **not** proof a target was repaired.

**No approval implied:** `MODE=after` must be run only after the plan-owner approves the selected
route (source retirement/repoint vs identity-scoped checker exception) and an explicit move
manifest. If a checker exception is authorized, the script additionally requires an independent
`exemptions[]` inventory matching approved identities exactly; silently dropping findings fails.

---

## 9. Grounding

- `scripts/check_relative_links.py` (SKIP_DIRS at L29, `WARN_DIR_SEGMENTS` at L33, `--strict`/`--json` CLI at L221–L224, human renderer at L231–L241) — read only.
- `plans/phase6-execution-plan.md` §8.2–§8.6 (baseline 324/236/231/5 at 2026-12-12, Gap A/B, C6 checker-config ownership).
- `plans/phase6-readiness-s23.md` §6 (SKIP_DIRS already contains `.cao-tasks`; bare `venv/` absent).
- `plans/phase6-dryrun-path-audit.md` §1.1 / §2.3 (`.cao-tasks/` gitignored, `20261205-phase0-resume/` gone; `docs/releases/phase0/` intact/frozen).
- `plans/phase6-c3-prep-s23.md` §3 (checker baseline FAIL=86; 57 resolving `../` links; C3 typo extension).
- Live-tree reads on 2026-12-17: checker output (86 parsed BROKEN rows), `find .cao-tasks`, `ls docs/releases/phase0/`.
- `plans/review-phase6-link-baseline-s23.md` (CHANGES_REQUESTED, items 1–2) and `plans/review-phase6-link-baseline-fix-s23.md` (CHANGES_REQUESTED, items 1–4) — remediation applied in §10 (first-round narrow-segment proposal withdrawn; absolute gate still blocked).
- `plans/phase6-execution-plan.md` §4 (C5 manifest/audit requirements at `:140,:175–176`) and C1/C2 move scopes; `plans/phase6-c3-prep-s23.md` §4; `plans/phase6-c5-prep-s23.md`; `plans/review-phase6-c3-prep-s23.md`; `plans/review-phase6-c5-prep-s23.md` — used to identify pending manifest/summary reconciliation in §7.

---

## 10. Remediation of review required changes (fix-1 and fix-2)

`plans/review-phase6-link-baseline-s23.md` verified the 86-row inventory and disjoint split, and
required two contract corrections (narrow skip/strict semantics; C5 manifest schema). Fix-1 applied
those but introduced the overbroad segment rule and verification/ownership errors identified by
`plans/review-phase6-link-baseline-fix-s23.md`. **This fix-2 replaces those claims; the earlier
claim in `plans/work-phase6-link-baseline-fix-s23.md:75–77` that both blockers were fully resolved is
incorrect and is not repeated here.** Only this plan document and the new fix-2 work report are
edited.

| review item | before (fix-1) | after (this fix-2, in this doc) |
|---|---|---|
| **1 — exclusion weakens gate** | §1/§7 called segment exclusion an unchanged strict gate with exit 0; §10 claimed both contract corrections applied | §0 status/§1/§1.1/§7: any target-side exclusion is an **unapproved policy exception** requiring explicit named-owner decision and independent omitted-findings inventory; the absolute zero-broken gate (`FAIL=86`) remains **blocked**; no WARN downgrade. |
| **2 — bound exception & root** | matched `.cao-tasks`/`20261205-phase0-resume` anywhere; negative control only `.cao-tasks/verification/` | §1.1/§7: segment-anywhere filter **withdrawn/rejected**; if authorized, exact approved finding identities `(source,line,kind,target)` + approved pre/post-move mapping, anchored to `<repo-root>/.cao-tasks/20261205-phase0-resume/`, lookalike/nested/outside-root/`..`/symlink escapes fail, omissions reported; §8 tests all cases. |
| **3 — fail-closed verification & claims** | §8 block did not assert exit codes; check `git status` could mask rc; post-move comment used pre-move path; repoint/no-surviving-bytes overclaimed | §8 rewritten as tested executable script: captures/asserts strict rc and identity multiset before/after, supports actual approved pre/post-move paths via env, fails on expected-empty grep, verifies repoint path+provenance hash+occurrence count; §1/§4.1 qualify absence and repoint provenance to sources actually checked; no simulated exclusion counted as repair. |
| **4 — ownership/audit reconciliation** | C5 fixed to C3-only static-date rows, assumed flat summary path, asserted stub already has C3 move rows; alternatives treated as parallel | §7 C3/C6/C5: manifest stays free of classification rows, but full move schema (all actual moves incl. C1/C2, approved explicit manifest, actual dates), summary location (`plans/archive/CONSOLIDATION-SUMMARY.md` vs `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`), C5 assignment and stub contents are **pending plan-owner reconciliation**; source-retirement vs checker-exception alternatives require selection and ownership before use. |

**Consequence for `plans/phase6-c6-checker-fix-prep-s23.md`:** its drafted broad
`SKIP_TARGET_DIRS = (".cao-tasks",)` constant and any segment-sequence replacement must **not** be
applied; a checker change requires explicit plan-owner authorization under §1.1. That prep document
is not edited by this fix; the correction is recorded here and in
`plans/work-phase6-link-baseline-fix2-s23.md` for the owning chunk.

**Measured status unchanged:** the current strict run still gives `OK=132 WARN=0 FAIL=86`, exit 2,
with A=64 / B=21 / C=1 and zero identity drift at the time checked (scan file count is
time-sensitive, e.g. 399 review run vs 409 in this fix's offline check). No source or checker edit
and no move was performed by this document.

---

*Prepared for session 23 (Phase 6 link baseline). Review remediation applied 2026-12-17. Read-only source; no git mutating commands executed.*
