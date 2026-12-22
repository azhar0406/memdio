# Phase 6 — C5 (audit-trail scribe) execution checklist — session 24 (FIX)

**Date:** 2026-12-17 ~07:10Z · **Branch:** `phase5-parity` @ `64fae9b`.
**Mode:** READ-ONLY. No move, source/link edit, or Git-mutating command was run; this checklist is
the only file written. It revises `plans/phase6-c5-execution-checklist-s24.md` to satisfy all five
required changes in `plans/review-phase6-c5-execution-checklist-s24-findings.md`
(verdict CHANGES_REQUESTED). A change-to-change map is in **§8**.

**Inputs (latest, by mtime / authority):**
- `plans/review-phase6-c5-execution-checklist-s24-findings.md` (required changes 1–5 + Verification).
- `plans/phase6-c5-prep-s23.md` (“rev 2”, 76 KB) — **§8 manifest format v2 (exact grammar,
  fail-closed)** at lines **571–589**; §4 C1 rows (**375–402**); §5 contingent C2 row (**409–414**);
  §2 frozen manifest (**48–267**); §9 preflight JSON example (**600**).
- `plans/work-phase6-c5-contingency-audit-fix2-s24.md` (**APPROVED**) — §1 lifecycle table + V1–V7
  (**26–70**), §2 path ownership/remediation sequencing (**72–110**), §4 full baseline/contingencies
  (**155–183**), **§6 preconditions (201–215)**.
- `plans/review-phase6-c5-contingency-audit-fix2-s24.md` (APPROVED).
- `plans/phase6-c3-prep-s23.md` §2.1/§3/§4; `plans/phase6-execution-plan.md` (dirty, +15/−15,
  third-party, unattributed); `scripts/check_relative_links.py` (argparse at **208–226**,
  `--json` requires a value at **222**, JSON write at **257–270**, exit 2 on FAIL / 3 on usage error).

> **Status of record:** per the approved fix-2 audit, **C5 is BLOCKED**. Every step below is ordered
> and exact, but each gate that fails has a named stop/no-write disposition — nothing runs past a
> red gate. The absolute strict gate (`FAIL=0 WARN=0`, exit 0) is unchanged and is not satisfied by
> a baseline count, an exclusion, or `--json` emitted on exit 2.

---

## 0. Current live baseline (captured for this checklist)

- Checker (fresh, `--root . --strict --json /tmp/opencode/c5-baseline.json`, `.venv/bin/python`):
  `Scanned 926 Markdown files, 436 relative link(s).` → `OK=264 WARN=0 FAIL=172`, exit **2**;
  JSON parsed `fail=172, warn=0, broken=172, warnings=0`. The review independently observed
  `Scanned 922 …`, `OK=264 WARN=0 FAIL=172`, exit 2 — the scanned-file total drifts with concurrent
  edits while OK/WARN/FAIL and the 436-link total stay stable. Treat all counts as time-sensitive.
- 172 = **86** `../.cao-tasks/20261205-phase0-resume/*` failures under root `plans/` + **86**
  mirrors under the preserved `phase5-results/source-snapshot-s24/tree/plans/` snapshot; the
  `phase3-wheel极matrix.md` typo (`plans/phase3-linux-targets.md:320`) is counted within these.
  Earlier `OK=132 WARN=0 FAIL=86` is a historical pre-snapshot baseline, not the gate.
- Tree (point-in-time): top-level `plans/*.md` = ~392; C3 candidate count (regen §2.1, read-only)
  ~380; `plans/archive/` holds exactly 1 file `CONSOLIDATION-SUMMARY.md` (2453 B, sha256
  `10cb8d4b3617bb5abfdf13abd7c64f2563b59b86d73e41af759c20d489c41922`, **untracked**, 12 catalogue
  rows + Flag-4 rename note). `plans/reference-manifest.txt` is absent.
- Every baseline figure above is **diagnostic**, not authorization to proceed past the gate.

---

## 1. Ordered execution gates (stop on any failure; record command + exit each)

> Each line = one step: command → expected result → **failure disposition**.
> **No-write rule:** "stop, do not write" means exit with no file created/modified **beyond the
> evidence log** (command, exit, UTC, branch/head, tree snapshot). In particular, a red gate
> authorizes **no** manifest emission, summary write, rewrite, move, stage, revert, or retry-edit
> unless the safe abort/recovery path in §7 explicitly permits it.

```
STEP 0  Read-only freeze check -------------------------------
        git status --short | head -40 ; git diff --numstat -- plans/ | head -20
        record branch/head/timestamp here (UTC), tool version, checker root.
        expected: note only; anything new vs step-0 record is drift to flag.
        FAIL: unexpected new diff on a C5-owned or frozen path -> stop, report supervisor.

STEP 1  [GATE A.1] 5 preconditions (approved audit fix-2 §6; ALL required) --
        1.1 corrected C5 plan with REAL RUNNABLE validators (V1–V7 with defined
            parsers, preflight/post-move ordering, fixture-test output covering
            missing source / missing destination / both-present / collision /
            hash / line-count / tracking drift / duplicate row / space-in-name /
            absent log / missing C2 decision / extra move / every rewrite class
            incl R4) exists and its test log is recorded.
        1.2 BOTH of the §2 preconditions, in durable reviewed records:
            (a) a signed summary path/ownership amendment (flat vs phase0/)
                naming the single governing path, its owner, flat-draft
                preservation, and C5's exact writable file set; AND
            (b) an explicit C5/C6 link-remediation OWNER and ORDER decision
                resolving the read-only-C6 vs C5-depends-on-C6 conflict
                (approved source-side route or identity-scoped exception only).
        1.3 refreshed DURABLE complete path inventory (see §2 inventory invariant):
            per-row tracking state, sha256, line count, quoted/NUL-safe names,
            reviewed disposition of every extra, covering C1 docs rows, C3
            plans rows, and conditional C2 rows — not only top-level plans/*.md.
        1.4 fresh FULL checker JSON + identity baseline: command, tool version,
            root, UTC, exit, stdout/stderr, and COMPLETE per-finding identities
            (source,line,kind,target,resolved,status) INCLUDING warnings and
            failures, with 86 root + 86 snapshot findings separately classified;
            PLUS a selected, AUTHORIZED remediation route (audit §4.1/§6.4).
            --json emitted on exit 2 is a diagnostic artifact, not a gate pass.
        1.5 recorded C2 user decisions (Q1 pointer, memdio-issues, perf table)
            exist and are reconciled to their references.
        expected: ALL five present and reviewed; note that 1.2 and 1.4 remain
        open today (§3 conflicts), so this gate is currently RED.
        FAIL (any missing): stop, do not write; report which precondition is absent.

STEP 2  [GATE A.2] Preflight — parse frozen table ------------------------
        run the tested parser on the approved prep table; verify row grammar
        (EXACT per §2: two-space fields, chunk, scope, ISO date, sha256, lines),
        IDs contiguous/unique, sources/destinations unique, scope in the §2
        vocabulary, destinations basename-preserving, source present with
        recorded hash+line-count, tracking state per row re-checked with quoted
        paths (the two space-containing rows are TRACKED), no target collision,
        protected paths (§94 set) untouched, no overlap with any LIVE file;
        cover C1 docs rows and conditional C2 rows as well as C3 plans rows.
        no manifest is required at this stage (post-move comparison is a later gate).
        FAIL: parse/stale/hash/line/tracking/protected/collision/decision
        missing -> stop before any mutation, request re-approval of the frozen set.

STEP 3  [EXEC] C1 → (C2 if decided) → C3 → C4 run ------------------------
        ONLY after STEP 1 is green (today it is not). Authorized owners move/edit
        only their approved rows (path-safe, quoted, no bulk/wildcard script);
        every operation logged to the durable per-file execution log (exact
        source, destination, pre-op tracked-state, op=git-mv|fs-mv as approved,
        timestamp, resulting state); filenames never renamed; move-not-delete
        (D-006); nothing staged implicitly. C5 validators never execute moves.
        FAIL (any op): stop; no improvisation, no staging, no continue; report.

STEP 4  [GATE C] Post-move, pre-sign-off ------------------------------
        expected-vs-actual: approved rows vs log vs filesystem mapping, both
        directions; tracked rows vs recorded Git rename state (`git diff
        --name-status -M -- plans/` = R100 only); untracked rows vs expected fs
        state; sources gone at old paths; every target present at its approved
        destination (plans/archive/<name> or docs/history/legacy-plans/<name>);
        byte-equality vs recorded hashes except individually approved rewrites;
        duplicate/extra/missing row rejected; no C1/C2 row silently omitted.
        expected: no unexplained difference, R-lines = tracked-row count only.
        FAIL: -> no sign-off; preserve evidence; report (no recovery edit here).

STEP 5  [GATE D.1] Manifest — emit AFTER log exists ----------------------
        write plans/reference-manifest.txt — one line per actual completed move,
        exact §2 grammar, ordered to match the logged moves. Then run the tested
        post-move validator: manifest lines vs approved rows vs execution log
        (three-way set compare, both directions) across ALL authorized chunks.
        The summary append (§5) uses the SAME rows.
        FAIL: any missing/extra/malformed line, or line/log disagreement ->
        ABORT per §7 (no in-place rewrite attempt); preserve log and evidence.

STEP 6  [GATE D.2] Summaries -------------------------------------------
        append the same rows to the governing summary path ONLY as named by the
        STEP 1.2(a) amendment (append-only; step-0 stub sha256 is the append-check
        input); preserve the flat stub byte-for-byte either way; never create
        plans/archive/phase0/ as a test.
        FAIL: any overwrite of stub bytes, wrong path, or new-dir creation ->
        ABORT per §7; do NOT "revert" by rewriting/removing files — stop and report.

STEP 7  [GATE D.3] Rewrite + link identities ---------------------------
        for every approved rewrite row: parse (source,line,kind,old,new); old
        link target present and count-exact; new target resolves from the
        POST-MOVE source path with checker semantics; full pre/post finding-
        identity diff (src,line,kind,target,resolved,status) — introduced,
        repaired, unchanged reported separately (counts alone are not evidence);
        new baseline: FAIL within the APPROVED remediation set, WARN = 0; no
        source edit outside approved rewrite set (byte-diff shows exactly those
        lines only). The label at plans/phase3-linux-targets.md:320 keeps its
        correct old basename in link TEXT — raw substring absence is not a check.
        FAIL: any unapproved diff / unresolved target / new failure beyond the
        authorized set -> no sign-off; ABORT per §7.

STEP 8  [GATE E] Absolute acceptance ------------------------------------
        .venv/bin/python scripts/check_relative_links.py --root . --strict \
          --json /tmp/opencode/c5-acceptance-<UTC>.json
        (the --json flag REQUIRES a path value; bare --json exits 3 on usage.)
        preserve stdout/stderr/exit + full finding identities to the evidence
        record; parse the JSON with jq/python and assert fail=0 AND warn=0 AND
        exit=0 (see §6). No skip/exclusion/count-delta counts as a pass.
        FAIL: any FAIL, WARN, nonzero exit, or JSON parse/usage error ->
        C5 acceptance BLOCKED; record identities; report which owner must remediate.
```

---

## 2. Manifest format — `plans/reference-manifest.txt` (prep §8 exact grammar)

- One line per **actual completed move** (post-op, from the log — never projected); order matches
  the logged move order; no headers, comments or blank lines; trailing newline; ASCII.
- **Grammar (exact; tested parser rejects anything else):**

  ```
  plans/<file> -> plans/archive/<file>  chunk=C3  scope=<tag>  date=<YYYY-MM-DD>  sha256=<64 hex>  lines=<n>
  docs/history/<file> -> docs/history/legacy-plans/<file>  chunk=C1  scope=legacy-roadmap  date=<YYYY-MM-DD>  sha256=<64 hex>  lines=<n>
  memdio-issues.md -> docs/history/memdio-issues.md  chunk=C2  scope=tracker  date=<YYYY-MM-DD>  sha256=<64 hex>  lines=<n>
  ```
  (the `chunk=C2` line is emitted **only** if C2-b option B is approved; see prep §5.)

- Fields are separated by **exactly two spaces**; ` -> ` by exactly one space each side.
  `<file>` matches `[A-Za-z0-9._ -]+\.md`; destination basename **must equal** source basename;
  no `*`, `?`, `[`, `]`, glob, directory or empty field.
- `chunk` ∈ {`C1`, `C3`}, plus `C2` only after the C2-b option-B decision.
  `scope` ∈ {`review`, `evidence`, `analysis`, `verification`, `gates`, `phase-plans`,
  `phase-specific`, `workflows`, `addenda`, `work`, `legacy-roadmap`, `tracker`}.
- `date=<YYYY-MM-DD>` is an **ISO date** of the logged move (real execution date, never a draft
  date). `sha256=<64 hex>` is the pre-move content hash and `lines=<n>` the pre-move line count;
  both must reproduce the frozen prep table row exactly (`^sha256` and `^lines` in the file will
  change for rewrites only under approved, occurrence-aware edits).
- **Scope of rows:** all authorized chunks, not only C3 plans rows —
  - **C3** `plans/... → plans/archive/<basename>` (the 160 frozen C3 rows, prep §2);
  - **C1** `docs/history/... → docs/history/legacy-plans/<basename>` (four frozen rows, prep §4:
    `IMPLEMENTATION_PLAN.md` lines=67 / `325c190d…`, `MVP_PLAN.md` lines=77 / `0f373caa…`,
    `memdio-complete-plan.md` lines=1162 / `1990a375…`, `progress-checklist.md` lines=89 /
    `83f0301e…`);
  - **C2 (contingent)** `memdio-issues.md → docs/history/memdio-issues.md` lines=4 /
    `dacc93c8…`, **only** on C2-b option B.
- Creations (`docs/README.md`, `plans/README.md`) and edits are recorded in the summary, not here.

**Example lines (illustrative; real hashes/dates from the frozen table and the execution log):**
```
plans/action-items.md -> plans/archive/action-items.md  chunk=C3  scope=analysis  date=2026-12-18  sha256=aaaa...  lines=147
plans/review-r12-phase-plan-r4.md -> plans/archive/review-r12-phase-plan-r4.md  chunk=C3  scope=review  date=2026-12-18  sha256=bbbb...  lines=61
docs/history/MVP_PLAN.md -> docs/history/legacy-plans/MVP_PLAN.md  chunk=C1  scope=legacy-roadmap  date=2026-12-18  sha256=0f373caa7a106493fa759b26d51f15abfaaa7f1921962742f869cdf51556025b  lines=77
memdio-issues.md -> docs/history/memdio-issues.md  chunk=C2  scope=tracker  date=2026-12-18  sha256=dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f  lines=4
```

The summary append (§5 / STEP 6) reuses these rows verbatim in an appended section; no second
wording of the rows exists anywhere else. Any set or content change requires renewed prep review.

---

## 3. Inventory invariant and complete path scope (A.1.3)

The top-level `plans/*.md` partition from the original checklist
(`candidates ⊔ live-set ⊔ archive-present = full top-level plans/*.md`) is **insufficient and
ambiguous** — it mixes a generation-derived candidate set with live/archive membership and does
not define disjoint membership, C1 `docs/...` rows, conditional C2 rows, or non-top-level paths.
Replace it with the audit's **complete path inventory invariant** (audit §1/§4.1), captured durably
at STEP 1 and compared again at STEP 4:

- Define, as **disjoint, explicitly typed sets** over the *whole relevant tree* (not just
  `plans/*.md`):
  - `FROZEN_MOVES` = the approved prep rows: C3 `plans/...`, C1 `docs/history/...`, and — only if
    decided — C2 `memdio-issues.md`. Each carries `source`, `destination`, `chunk`, `scope`,
    `sha256`, `lines`, tracked-state, and a quoted/NUL-safe path representation.
  - `LIVE` = paths with `chunk ∈ {C1,C3}` that are protected/active controls and new review/work
    products (the §94 protected set plus newly added files) — never moved by this run.
  - `ARCHIVE_PRESENT` = files already under `plans/archive/` / `docs/history/` at step 0 (the flat
    `CONSOLIDATION-SUMMARY.md` draft, etc.).
  - `EXTRA` = every other path found, each with a reviewed disposition (classify, do not ignore).
- **Invariant:** for each source path, exactly one of `FROZEN_MOVES` (with its approved destination),
  `LIVE`, `ARCHIVE_PRESENT`, or `EXTRA` holds — no overlap, no unclassified path. At STEP 4 the
  filesystem must equal `FROZEN_MOVES` applied to STEP 1's inventory (sources absent at old paths,
  destinations present, basenames preserved, hashes/lines as frozen except approved rewrites),
  with `LIVE` unchanged and `ARCHIVE_PRESENT` byte-preserved.
- Include **non-top-level** paths explicitly: `docs/history/` sources/destinations, the snapshot
  tree's 86 mirrored findings (classified as snapshot, never silently excluded), and any
  `plans/archive/` destination. A `wc -l` of `git status | grep R` is never the inventory.

---

## 4. Unresolved conflicts carried into every run (named, not improvised)

1. **Summary path conflict — flat vs `phase0/`:** prep rev-2 §12 declares
   `plans/archive/phase0/CONSOLIDATION-SUMMARY.md` governing; the stub content, live tree, and
   execution-plan §4 C5 file-set row name the flat `plans/archive/CONSOLIDATION-SUMMARY.md`;
   exec-plan §2 rows 12/13 and §3 check 5 are split. The flat stub (sha256 in §0) is the file on
   disk and is **PRESERVED byte-for-byte** until the STEP 1.2(a) amendment. Until then C5 writes
   **neither** summary path and creates no directory as a test.
2. **Checker/link-fix owner + order conflict:** the plan says C5 waits on a fixed gate while C6
   depends on C5; the live gate is FAIL=172 (§0). The fix-2 audit §2.2 requires a named owner and
   ordering (approved source-side route or identity-scoped exception with independent
   omitted-finding inventory), not a broad `.cao-tasks` exclusion, WARN downgrade, or a call of
   `--json`-on-exit-2 as a pass. Until STEP 1.2(b) resolves it, GATE E stays absolute.
3. **Dirty third-party diff on `plans/phase6-execution-plan.md` (+15/−15, unattributed):** record it
   in every evidence file; do not revert; it does not by itself gate steps here, but any diff
   touching a C5-owned or frozen path triggers the STEP 0 stop.

---

## 5. Summary path (post-amendment) — exact rules

- File: whichever path the STEP 1.2(a) amendment names; flat stub preserved either way; append-only.
- Every manifest row appended verbatim under an added `## s24 C1/C2/C3 batch — <UTC>` heading (name
  the chunks actually logged), preceded by the op timestamp, branch/head, the step-0 stub sha256,
  and "appended by C5 (audit-trail), no rows rewritten".
- The existing 11-row catalogue + Flag-4 note are never rewritten; old rows are not edited.
- `plans/reference-manifest.txt`: the same rows; machine-readable manifest and human-readable
  summary are one wording, not two.

---

## 6. Reference-integrity gate (acceptance) — runnable command

The live checker's `--json` option **requires a path value** (`scripts/check_relative_links.py:222`);
a bare `--json` exits 3 with a usage error. Use a durable, timestamped path and parse it:

```bash
OUT=/tmp/opencode/c5-acceptance-$(date -u +%Y%m%dT%H%M%SZ).json
.venv/bin/python scripts/check_relative_links.py --root . --strict --json "$OUT" \
  >"$OUT.stdout" 2>"$OUT.stderr"
rc=$?
echo "exit=$rc"
jq '{scanned_files, ok, warn, fail,
     broken_count:(.broken|length), warnings_count:(.warnings|length)}' "$OUT"
```

**PASS (exactly):** `exit == 0` **AND** parsed JSON `fail == 0` **AND** `warn == 0` **AND**
`broken_count == 0` **AND** `warnings_count == 0`; pre/post identity diff (STEP 7) recorded.
Any usage error (rc 3), nonzero exit, `fail>0`, `warn>0`, or JSON disagreeing with the human output
means acceptance is **BLOCKED**. Evidence keeps stdout/stderr/exit, UTC, branch/head, both parsed
JSON and human output, and the complete finding-identity sets; the report names the failing step
(2/4/5/6/7/8) and the required next action.

Side assertions (run with the gate, from post-move checks): every moved source absent at old path
and present at target (basename exact, all authorized chunks); no LIVE file edited outside its
approved rewrite set (`git diff --name-status`); `plans/archive/*.md` + `docs/history/legacy-plans/`
counts equal step-0 counts + logged moves; stub sha256-prefix unchanged up to the appended section.
Counts alone are diagnostic; the identity set + verdict counts are the evidence.

---

## 7. Safe recovery / abort procedure (no contradictory write or revert)

The gates deliberately permit **no corrective edits at the point of failure**. To reconcile the
earlier contradictory instructions (STEP 5 "rewrite the manifest once", STEP 6 "revert", §1 "no
writes beyond evidence"), the single rule is:

- **Red gate or failed write → ABORT, do not self-repair.** Preserve the evidence (command, exit,
  UTC, branch/head, step-0 tree snapshot, all logs/JSON/stdout/stderr). Leave the partial artifact
  (manifest line, summary append, rewrite) **in place but suppressed from any sign-off** — do NOT
  rewrite it, do NOT "revert" it, do NOT delete a created file or directory, and do NOT retry with
  edited content. These are unauthorized edits under the approved audit (§4.2: all stops are
  no-write/no-move; "never perform an unauthorized edit to recover").
- A fix requires a **new, reviewed run** from STEP 0 after the specific precondition is satisfied
  in a durable record (amendment, owner/order decision, corrected validator, refreshed inventory,
  or approved remediation). If a partial artifact from the aborted run exists, the plan owner
  explicitly authorizes its removal/replacement as part of that reviewed restart — it is never
  done unilaterally by C5 at the failure point.
- **STEP 5/6/7 are therefore not authorized execution actions while §4 conflicts remain open.**
  With no STEP 1.2(a) summary amendment and no STEP 1.2(b) C5/C6 owner/order, D.1 (manifest emit),
  D.2 (summary append), and D.3 (rewrites) cannot be represented as approved writes; reaching them
  with STEP 1 red is itself a stop condition.

---

## 8. What stops this checklist / change map

**Stops:** the five unmet preconditions (§1 GATE A.1, notably 1.2(a)/1.2(b) and 1.4 still open), any
red gate (STEP 2–8), a path that is unclassified or overlapping across the §3 disjoint sets, a
hash/line/tracking drift vs step 0 on any affected path, an unattributable third-party diff touching
a C5-owned path, a second writer in-flight on the tree, or any attempt to self-repair at a failure
point — all stop the run with no writes, and command/exit/UTC/head/tree snapshot recorded.

| # | Required change (review finding) | Where fixed |
|---|---|---|
| 1 | Restore prep §8 exact manifest grammar (two-space fields, `chunk`, `scope`, ISO `date`, `sha256`, `lines`); cover C1/C2/C3 rows and frozen metadata | **§2** (grammar, scope, examples), §1 STEP 2/GATE D.1, §5 |
| 2 | Fix non-runnable `--json` command; verify parsed `fail=0`/`warn=0` + exit 0; preserve full output/findings | **§6** runnable command, §1 STEP 8, §0 |
| 3 | Carry all fix-2 §6 preconditions: signed summary amendment **and** C5/C6 owner/order; fresh full JSON/identity baseline **with snapshot findings/warnings** and authorized remediation route; keep absolute gate | §1 STEP 1.2(a)/(b), **§1 STEP 1.3/1.4**, §4, §6 |
| 4 | Resolve contradictory write/stop instructions (rewrite/revert vs no-write) with safe abort; D.1–D.3 not authorized until owner/order + amendment | **§7**, §1 STEP 5/6/7, §4 |
| 5 | Correct evidence/invariant scope: disjoint complete path inventory incl C1/docs and non-top-level paths; D.1 "one line per actual move" not C3-only | **§3**, §1 STEP 1.3/STEP 4/STEP 5, §2 scope |

---

*Prepared for session 24 (fix of the Phase 6 C5 execution checklist). Read-only: no moves, source
edits, or Git-mutating commands in this task.*
