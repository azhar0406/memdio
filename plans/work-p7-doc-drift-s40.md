# P7-2 — stale-claim / doc-drift sweeper: WORK REPORT

- **Status:** **DONE.** `scripts/doc_drift_sweep.py` is written and runs under the required exit-code
  contract; the corpus scans completely (census self-check holds), the isolated `--selftest` regression
  suite passes (73/73, rc 0), and the absolute strict gate is `rc 0` before and after. It found **51**
  claim-like lines (exit `rc 2`), all human-review candidates. All review r1 + r2 required changes are
  applied and demonstrated by the suite.
- **Authority:** closed vote **v1797794409 A** + approved **`plans/phase7-plan-s40.md` (rev 2, review r3
  APPROVED)**, chunk **P7-2** (stale-claim/doc-drift tooling).
- **Output files (only these two created by P7-2):** `scripts/doc_drift_sweep.py` (new) and this report
  (`plans/work-p7-doc-drift-s40.md`, new — regenerated after the review fixes). No tracked file was edited.
- **No source edits:** the sweeper is read-only over the corpus; it writes only the requested JSON to
  `/home/node/tmp/opencode/p7-drift-r3.json` (outside the repo).

## 0. Ownership-handoff note (P7-2 vs gated C7)

Per `plans/review-phase7-plan-s40.md` §4 (required change 3), `plans/phase6-c7-deferred-plan-fix-s27.md`
§6:109 names `scripts/doc_drift_sweep.py` as part of **C7's** file set. This chunk is **not** C7
execution:

- **P7-2 proceeds as independently approved, general Phase-7 preparatory tooling** under vote A — a
  planning/verification utility. It performs **no C7 gate resolution**, opens **no `docs/release/`**
  (that directory does not exist in the worktree), and touches **no C7-scoped output**.
- The sweeper's rules only *flag* claim-like lines for human re-verification; they do not judge, edit, or
  resolve anything. Reading C7's list into a tool is tooling, not ops-docs execution.
- **Deferral** of the script until C7 is unblocked was the reviewer's stated alternative; this disposition
  (approve the tooling now as general Phase-7 prep) is the one the plan author elected, per the plan §2.

## 1. Corpus and exclusions (exact)

Scanned (**12 files**):

- `README.md` (root)
- `docs/**/*.md` (10 files: `docs/README.md`, `docs/history/legacy-plans/{IMPLEMENTATION_PLAN,MVP_PLAN,memdio-complete-plan,progress-checklist}.md`, `docs/releases/phase0/{postfix-gate-a37-long,postfix-gate-a37-short,postfix-gate-mac-long,postfix-gate-mac-short,provenance}.md`)
- root `NEEDS_USER.md`

Excluded **and active** (guard rail, verified by the census cross-check): `plans/**`, `phase5-results/**`,
`tmp*`, `.pytest-tmp/**`. The repo **does** contain these under `plans/`, `tmp/`, `tmp_c4*.txt`,
`.pytest-tmp/` (root), and they are dropped — the `find` census (11) + `NEEDS_USER.md` (1) == 12 == files
scanned, which is exactly what proves the exclusions are applied. Exclusions are matched on the path
**relative to root**, so a checkout whose absolute location contains `tmp` (e.g. a CI temp dir `/tmp/...`)
is never falsely excluded, while repo-relative `docs/plans`, `docs/tmp`, `docs/.pytest-tmp` are dropped.

## 2. CLI and exit-code contract (fail-closed)

```
python3 scripts/doc_drift_sweep.py --root . --json /home/node/tmp/opencode/p7-drift-r3.json
python3 scripts/doc_drift_sweep.py --selftest --root .      # isolated regression suite
```

- **`--root`** (default `.`) — repository root to scan.
- **`--json <path>`** (optional) — write the findings report as JSON.
- **`--selftest`** — run the isolated in-memory regression suite and exit (builds fixtures under a temp
  dir; never touches the repo).

Exit codes:

| rc | meaning |
|---|---|
| **0** | complete scan, **no** stale claims |
| **2** | complete scan, **findings** listed in `--json` (and on stdout) |
| **1** | scan incomplete / failure — a required corpus member (README.md / docs/ / NEEDS_USER.md) missing, unreadable (binary) file, census mismatch, or JSON path unwritable |

The census self-check is printed every run:
`scanned count == find README.md docs -name '*.md' | wc -l + 1 (NEEDS_USER.md)`. When the shell `find` is
available it is cross-checked against the in-process glob and run with `cwd=root` (so the census is taken
against the scanned root, never the caller's directory); a disagreement there is treated as `rc 1`.

## 3. Review fixes applied (reviews r1 + r2, both CHANGES_REQUESTED → resolved)

Every required change across both review rounds is resolved and demonstrated by the
`--selftest` suite (73/73 assertions pass). Prior findings are CLOSED: DRIFT-HASH-PIN repair
(r1), and the `tmp*`/named-exclusion + census repair (r1) — both unchanged and still passing.
The two changes required by **r2** (`plans/review-p7-doc-drift-s40-r2.md`) are documented below
alongside the re-stated r1 fixes that r2 re-examined.

1. **DRIFT-HASH-PIN was dead (r1, now closed).** The original regex used a zero-width lookahead
   separator (`(?=[:=]| is )`), which never consumed the `:`/`=`/space, so the hex class began on
   the separator and never matched. **Fixed** to a consuming dual-format separator
   `(?:\s*(?:is\s+)?|[:=])\s*[`'\"]?` — now matches `HEAD=abc`, `HEAD:abc`, `HEAD is abc`, `commit abc`,
   `sha abc`, `rev:abc`, `hash abc`, quote-wrapped 6-/40-hex, etc. Selftest: 10 positives + 5 negatives
   all PASS.
2. **`find_corpus_count` must distinguish *unavailable* from *failed* (r2 required change 1).** It
   originally returned `None` for both cases. Two bugs were fixed: (a) it did `int(out.stdout.strip())`
   on the *multi-line* `find` output (a file list, not a `wc` count) → `ValueError` → `None`; **fixed**
   to count the emitted lines. (b) it masked `find`'s own failure behind a `wc` pipe; **fixed** to run
   `find` directly (no pipe). A new **sentinel** `FIND_FAILED` is returned when `find` was *selected* on
   PATH but still exited non-zero, timed out, or errored — deliberately distinct from `None`, which now
   means only **genuine unavailability** (missing from PATH) and is the sole case permitted to fall back
   to the in-process glob. `main` treats them differently: on `FIND_FAILED` it sets `scan_complete=false`,
   `census_ok=false`, `find_status="failed"`, and emits requested failure JSON (rc 1); only `None`
   permits the glob fallback. **Selftest proof:** a synthetic `find` exiting **42** yields rc 1,
   `scan_complete: False`, `census_ok: False`, `find_status: "failed"`, JSON written; a separate
   `find` exiting 0 but emitting too few paths correctly still yields rc 1 with `census_ok: False`,
   `find_status: "succeeded"` (mismatch behaviour retained). The census self-check **stdout** for a
   failed `find` no longer claims a glob fallback (r2 required change 2): the human-readable expectation
   line now reads `find failed (status=failed); census failed, no fallback used` — failing closed rather
   than implying the glob produced a count. **Selftest proof:** the exit-42 fixture asserts both
   `scan_complete: False`/`find_status: "failed"` in JSON and a stdout line containing `no fallback used`
   and NOT containing `glob fallback`.
3. **`tmp*` exclusion / census was broken (r1, now closed).** `_find_exclusion_args` AND-ed the four
   `-path` conditions (`-path ... -path ...`), so `-prune` never matched (no file is in all four dirs at
   once) and the `-path '*/tmp*/*'` test matched the file but not its parent directory, letting `find`
   descend. **Fixed** to the canonical `\( <-name exclusions> \) -prune -o -name '*.md' -print` idiom,
   matching exclusions by **basename** (`-name tmp*`, `-name plans`, …) so the directory is pruned and
   its contents are never descended or counted. Selftest: `docs/tmp`, `docs/tmp-scratch`, `docs/tmp_c4_0`,
   and `docs/{plans,phase5-results,.pytest-tmp,tmp-x}` all excluded with `census_ok: True`, rc 0.
4. **Required-members fail-closed + truthful failure JSON (r2 required change 2).** Missing any of
   `README.md`, `docs/`, `NEEDS_USER.md` (and a missing root, or an empty corpus) now returns **rc 1**
   (scan incomplete), never a clean/empty `rc 0`. Crucially, the report is now **constructed and written**
   for every early fail-closed return when a `--json` path was requested and is writable — carrying
   `exit_code=1`, `scan_complete=false`, `census_ok=false`, and an `error` message. Previously these
   returns returned before writing any JSON, so there was no object on which `scan_complete=false` held.
   **Selftest proof:** all three missing members → rc 1 **and** a JSON file that exists with
   `scan_complete=false`, `exit_code=1`, `census_ok=false`, `error` present. The `--json` flag is
   genuinely **optional**: the same missing-member and missing-root failures with **no** `--json` still
   return rc 1 and print the `ERROR: ...` message to stderr, with no `TypeError` (no crash when no
   output path was requested) — asserted by dedicated no-`--json` fixtures.
5. **Scope / task-created artifact.** Running the module (`import`, `py_compile`) created
   `scripts/__pycache__`, which contradicted the two-file scope claim. It was created **by testing, not by
   running the script** (`python3 scripts/doc_drift_sweep.py` produces no bytecode cache) and was **removed**;
   the sweeper never scans or writes it (it only reads `.md` files under `README.md` / `docs/` /
   `NEEDS_USER.md`). The two-file scope (`scripts/doc_drift_sweep.py` + this report) holds truthfully.

## 4. Command run (UTC / exit codes)

```
2026-12-20T20:54:45Z  python3 scripts/doc_drift_sweep.py --selftest --root .
   -> rc=0   73/73 assertions PASS   (exit-code contract, exact-corpus fail-closed, tmp*/census,
             DRIFT-HASH-PIN +/-, other-rule positives, invalid-UTF8, unwritable-JSON, missing-root,
             missing-member JSON, and the two failed-`find` paths from r2)

2026-12-20T20:54:45Z  python3 scripts/check_relative_links.py --root . --strict     # BEFORE gate
   -> rc=0  OK=556  WARN=0  FAIL=0

2026-12-20T20:54:47Z  python3 scripts/doc_drift_sweep.py --root . \
      --json /home/node/tmp/opencode/p7-drift-r3.json
   -> rc=2   scanned: 12 files  expected: 12  census_ok: True  scan_complete: True
              find_status: succeeded  find_shell_count: 11
              stale-claim findings: 51   (by rule: DRIFT-STATUS=29, DRIFT-BENCH=16, DRIFT-COUNT=5, DRIFT-HASH-PIN=1)

2026-12-20T20:54:47Z  python3 scripts/check_relative_links.py --root . --strict     # AFTER gate
   -> rc=0  OK=556  WARN=0  FAIL=0

2026-12-20T20:54:50Z  git diff --check   -> rc=0 (clean)
```

JSON (`/home/node/tmp/opencode/p7-drift-r3.json`): `exit_code=2`, `scan_complete=true`,
`census.census_ok=true`, `census.find_status="succeeded"`, `summary.has_stale_claims=true`,
`total_findings=51`,
`by_rule={DRIFT-STATUS:29, DRIFT-BENCH:16, DRIFT-COUNT:5, DRIFT-HASH-PIN:1}`.

## 5. Contract edge-cases (all demonstrated)

| Input | Expected | Got |
|---|---:|---:|
| real corpus (`--root .`) | rc 2, findings in JSON | **rc 2**, 51 findings, census 12==12, `scan_complete: True`, `find_status: succeeded` |
| clean temp corpus (no claim-like lines) | rc 0, `census_ok: True` | **rc 0**, census_ok True |
| `docs/tmp/bad.md` (claim-like, excluded) | not scanned → rc 0, census holds | **rc 0**, scanned=3, census_ok True |
| missing `README.md` / `docs/` / `NEEDS_USER.md` | rc 1 (scan failure) | **rc 1**, `scan_complete: False`, failure JSON written (`exit_code=1`, `census_ok=false`, `error` present) |
| missing `--root /nope/nope` | rc 1 | **rc 1**, `scan_complete: False`, failure JSON written |
| invalid UTF-8 file | rc 1 | **rc 1**, `scan_complete: False` |
| unwritable `--json` path | rc 1 | **rc 1**, `ERROR: cannot write JSON output` |
| `find` exits 42 (selected but failed) | rc 1, **not** false-clean | **rc 1**, `scan_complete: False`, `census_ok: False`, `find_status: "failed"`, JSON written |
| `find` exits 0, too few paths | rc 1, census mismatch | **rc 1**, `scan_complete: False`, `census_ok: False`, `find_status: "succeeded"` |

## 6. Findings summary (representative, current corpus)

51 claim-like lines across all 12 scanned files (all human-review candidates). Distribution by file:
`memdio-complete-plan.md` 16, `README.md` 10, `NEEDS_USER.md` 8, `provenance.md` 5,
`progress-checklist.md` 4, `MVP_PLAN.md` 2, plus one each in `docs/README.md`, `IMPLEMENTATION_PLAN.md`,
and the four `postfix-gate-*.md` release notes.

- **DRIFT-STATUS (29):** definitive state tokens — `README.md:2 "Provenance (host …"`,
  `docs/.../memdio-complete-plan.md # AudioMemory: Complete Production Implementation Guide`,
  `progress-checklist.md ### ✅ Completed`, and `NEEDS_USER.md:6 ## Phase 6 — complete`.
- **DRIFT-BENCH (16):** measured timings / UNVERIFIED flag — `README.md:20 > **UNVERIFIED — needs Phase 4
  benchmark data confirmed.**`, per-operation timings (`Store 67ms`, `1 MB`, `64 MB mmap`),
  `memdio-complete-plan.md "**Sub-100ms retrieval** … (design goal, not measured)", and the four
  `postfix-gate-*.md` informational ms readings.
- **DRIFT-COUNT (5):** pinned counts — `README.md "500 questions across 6 task types"`, `README.md
  "full n=500 run"`, and similar.
- **DRIFT-HASH-PIN (1):** `NEEDS_USER.md:4 "HEAD is \`8b052b2\` and is pushed to origin/phase6-archive"` — a
  genuine pinned git SHA (drift-prone as history moves), added by the P7-3 status sync.
- **DRIFT-HASH-MANIFEST** and **DRIFT-VERSION-PIN** matched 0 — the corpus contains no 64-hex content
  hashes or `X.Y.Z` version pins, so those categories are reported clean (not silently skipped).

**Finding-count note (r2 §Finding-count drift):** the count is **51**, not the 49/50 seen in the r1 review
and the pre-fix re-run. The reviewer's r2 snapshots explain the drift: 49 before the hash-rule repair,
50 after the repair (DRIFT-HASH-PIN=1), and 51 on the current corpus after the P7-3 status sync added one
more `DRIFT-STATUS` token in `NEEDS_USER.md`. This is genuine corpus drift, **not** nondeterminism — the
rules are deterministic and the sweep re-scans the same files every run. The report uses its own fresh
count and UTC, per r2.

## 7. Acceptance vs outcome

- **Exit-code contract holds:** rc 0 (clean corpus), rc 2 (this corpus, 51 findings), rc 1 (missing member
  / missing root / unreadable / unwritable / failed `find`) all demonstrated, including the false-clean
  cases the reviewer flagged (missing members, missing root, and a `find` exiting 42).
- **Census self-check holds:** `scanned 12 == find README.md docs -name '*.md' (11) + 1 (NEEDS_USER)`;
  `census_ok: True`, `scan_complete: True`; exclusions (`plans/**`, `phase5-results/**`, `tmp*`,
  `.pytest-tmp/**`) active and verified by the cross-check.
- **`--selftest` 73/73 PASS, rc 0** — covers the exit-code contract, exact-corpus fail-closed, `tmp*`
  exclusion/census consistency, DRIFT-HASH-PIN +/- plus the other rule positives, invalid-UTF8,
  unwritable-JSON, missing-root, missing-member failure JSON, and both r2 failed-`find` paths.
- **Strict gate `rc 0` before and after** (`OK=556 WARN=0 FAIL=0`); **no source edits** (no tracked file
  modified; `scripts/__pycache__` created by testing was removed).
- **`git diff --check` rc 0.**
- **Only `scripts/doc_drift_sweep.py` + this report changed by this stream.** Other `??`/`M` entries under
  `plans/`/`phase5-results/`/`tmp*` are **pre-existing from earlier rounds and are not attributed to P7-2**.

## 8. Commands (replayable)

```
python3 scripts/doc_drift_sweep.py --root . --json /home/node/tmp/opencode/p7-drift-r3.json
python3 scripts/doc_drift_sweep.py --selftest --root .
python3 scripts/check_relative_links.py --root . --strict
find README.md docs -name '*.md' | wc -l        # -> 11 ; +1 NEEDS_USER = 12 = scanned
git diff --check
```
