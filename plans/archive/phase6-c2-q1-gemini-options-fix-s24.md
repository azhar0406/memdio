# Phase 6 C2 Q1 — GEMINI pointer options and reference disposition

**Session/date:** s24 / 2026-12-17  
**Status:** Planning/recommendation only. **No user ruling is evidenced by this document.**  
**Read-only boundary:** this revision changes no source files, pointer files, configuration, decisions, or Git state.  
**Supersedes:** the inventory, decision-status and implementation-scope claims in `plans/phase6-c2-q1-gemini-options-s24.md` that were rejected by `plans/review-phase6-c2-q1-gemini-options-s24.md`.

## 1. Decision status and present facts

### 1.1 Recommendation is not a ruling

**Recommendation for the user to consider: Option A — maintain strict single-pointer policy and record `GEMINI.md` as absent/already retired.** This is a recommendation only; it does not authorize any edit or establish that Q1 has been decided. The inspected `decisions.md`, `status.md` and prior Q1 option/recommendation documents contain no durable user ruling selecting A or B. The prior analysis in `plans/phase6-c2-disposition-analysis-s23.md` recommends A; a recommendation or a developer's status note is not the user's decision. Leave all Q1 decision/success checkboxes unchecked until a durable user ruling is recorded in the designated decision record with date, exact option, scope and authorizing owner.

At the 2026-12-17 inspection, both `GEMINI.md` and `AGENTS.md` were absent from the filesystem, untracked, and ignored (`.gitignore:199-200`). `git log --all --oneline -- GEMINI.md AGENTS.md` returned no lines in the inspected checkout. These are checkout/ref-scope facts, not proof about other clones, backups, unreachable objects or external policy. A check of `git check-ignore -v`, `git ls-files --error-unmatch`, `test -e`, and `git log` is recorded below as reproducible verification. The root currently has zero such pointer files. A no-op decision would record this observed absence; it would not create `AGENTS.md`, add a `GEMINI.md`, or on its own satisfy a consolidation criterion requiring one or two pointers.

### 1.2 Separate the already-absent pointer from any future writes

- **No pointer-file operation is needed on absent `GEMINI.md`.** Do not run `git rm`, prepend a banner, or claim a deletion occurred. Option A means retain absence and, after a user ruling, record that disposition.
- **Decision-record write:** separately authorized after a user ruling; record the exact option, date, scope and decision source in the approved decision location. This is a write even though the pointer action is a no-op.
- **Supersession writes:** the stale active instructions identified in §3 require explicit owner authorization and exact scoped edits. A decision record does not itself supersede their operative text. Until supersession is completed and verified, Q1 remains operationally blocked.
- **`.gitignore`:** no edit is automatically required. The current ignore entries for absent `GEMINI.md`/`AGENTS.md` may remain. Removing/changing an ignore rule is a separate, explicitly authorized policy action, not a prerequisite inferred from Option A.
- **Future pointer creation:** creating `AGENTS.md`, restoring/tracking `GEMINI.md`, or choosing a two-pointer policy is conditional on a separate explicit ruling and authorization. None is part of this recommendation or the no-op.

## 2. Timestamped exact tracked reference inventory

### 2.1 Scope, counts and reproduction

At **2026-12-17T07:55:30Z**, case-sensitive `git grep -n 'GEMINI' -- ':!phase5-results/**'` in the current checkout returned **64 matching lines in 15 tracked paths**. This is the current tracked working-tree content (so a tracked file's existing local modifications are visible), excluding the snapshot subtree; it is not a historical count and must be refreshed before later execution. The file:line list below is the exact query result, classified by content role. A mention is not necessarily a Markdown target or an operative instruction.

Reproduce the count and raw inventory from the repository root:

```bash
date -u +%Y-%m-%dT%H:%M:%SZ
git grep -n 'GEMINI' -- ':!phase5-results/**'
git grep -n 'GEMINI' -- ':!phase5-results/**' | wc -l
git grep -n 'GEMINI' -- ':!phase5-results/**' \
  | cut -d: -f1 | sort -u | wc -l
```

`git grep` searches tracked paths only. It does not inventory untracked files, ignored files, or snapshot copies; those are separated in §4. It also does not establish link-target counts. Independent link-target extraction found **zero Markdown targets** for `GEMINI`, `AGENTS`, and `memdio-issues` in the inspected tree (review verification). Zero targets means only that link syntax was not found; it does **not** mean operative prose references are absent.

### 2.2 Classified complete path:line inventory

**Config (not prose):**

| Tracked path | Exact matching line(s) | Classification and Q1 consequence |
|---|---:|---|
| `.gitignore` | 200 | Ignore rule for `GEMINI.md`; non-prose config, presently consistent with absence. No change required by either option. Any rule change is a separate policy decision. |

**Active or still-operative planning instructions needing owner review/supersession if a Q1 ruling makes them stale:**

| Tracked path | Exact matching line(s) | Classification and Q1 consequence |
|---|---:|---|
| `plans/phase6-chunk-precheck.md` | 12, 24, 30 | Active precheck assertions that `GEMINI.md` exists / C2 edit-delete scope and that Q1 is pending. Lines 12 and 24 are factually stale against current absence; line 30 accurately indicates a user gate until decision is recorded. Owner must review exact assertions; do not silently rewrite. |
| `plans/phase6-docs-consolidation-plan.md` | 31, 101, 121, 123, 125, 150, 248, 249, 336, 381, 407, 420 | Mixed current plan, options, recommendation, open questions and success criteria. L150, L248-249, L407 and L420 explicitly leave the choice/open pointer criterion operative; L121/L123 preserve both options. L31 inventory and L101 rationale also require factual review. A ruling alone does not supersede these lines. Preserve historical context; scope any edits to exact active propositions, not every textual occurrence. |
| `plans/phase6-docs-merge-map.md` | 47, 200, 211 | L47 is an actionable merge-map row: delete **or** banner; for A it says update **16** references and identifies `phase6-docs-consolidation-plan.md` L31, L101, L121-L123. It is not “update 8” and the 16 is a stale/planned count, not the current Q1 tracked-reference count. L200 repeats the user gate; L211 records that scripted deletion violates it. The concrete L47 action text needs owner-authorized correction/supersession for the selected option, without changing unrelated rows. Zero Markdown links is not a reason to leave contradictory prose. |
| `plans/phase6-execution-plan.md` | 25, 50, 72, 85, 157, 158, 197 | L50/L85/L197 offer delete-or-banner; L157 places `GEMINI.md` in C2's writable set; L158 requires verification against the chosen disposition. L25 and L72 include current-tree/count statements requiring correction or explicit historical dating. Owner must reconcile scope and exact instructions after the ruling. |
| `plans/phase6-ops-docs.md` | 45, 105 | Current-state/closure prose says `GEMINI.md` remains among pointers and labels pointer dedup DONE. These are factual/current-state claims, not generic cross-references. They conflict with observed absence and require owner review and, if confirmed stale, authorized correction. The former plan's classification as merely general/no-action is withdrawn. |

**Dated history, audits, reviews, or append-only/status records: preserve as historical evidence unless their owner explicitly authorizes a corrective annotation; do not bulk-rewrite them to make the grep empty.** The lines may contain stale point-in-time assertions; retain the date/context and distinguish them from current policy.

| Tracked path | Exact matching line(s) | Classification |
|---|---:|---|
| `plans/phase-plan-r3.md` | 231 | Dated/historical phase-plan narrative; no Q1 implementation instruction. |
| `plans/phase6-consolidation-dryrun.md` | 13, 29, 44, 55, 56, 67 | Historical risk/dry-run analysis of possible deletion/banner. Preserve as the record of that analysis; do not use its old root-size/current-state claims as live facts. |
| `plans/phase6-stale-claims-20261212.md` | 5, 54, 55, 58, 59, 62, 66, 67, 70, 71, 74, 75 | Dated claim inventory and corrections. Historical evidence; its past-state wording is not automatically a current instruction. |
| `plans/review-phase-plan-r4-staleness-20261212.md` | 17, 75 | Dated review evidence. Preserve. |
| `plans/review-phase6-chunk-precheck-20261212.md` | 13 | Dated review of a prior precheck. Preserve. |
| `plans/review-phase6-consolidation-20261212.md` | 11, 25, 69, 73, 85 | Dated review/audit and approval-gate findings. Preserve; a historical “APPROVE” is not the missing Q1 ruling. |
| `plans/review-r9-phase-plan-r2.md` | 65 | Dated review narrative. Preserve. |
| `plans/untracked-inventory.md` | 4 | Dated inventory of ignored/untracked state. Preserve as capture-time evidence. |
| `status.md` | 284, 842, 847, 850, 869, 904, 909 | L284 and dated task log entries. Preserve append-only history. Status summaries/recommendations are not proof of an authorized Q1 user decision. |

This classification accounts for all 64 returned lines (1 config + 27 active/current-planning lines + 36 dated/history lines) across all 15 tracked paths. Line numbers are the observed checkout line numbers at capture time; refresh and reclassify after any authorized changes.

## 3. Actual supersession work and ownership gates

The former checklist's claim that the merge-map row should change “update 8 refs” to “update 0 refs” is withdrawn: L47 says **16**, and 8 is not the Q1 count. Nor does a zero-link result make L47's prose harmless. The specific stale/actionable propositions are:

1. `plans/phase6-docs-merge-map.md:47`: the executable alternatives (`git rm`/banner) treat a missing ignored path as if an operation could be applied, and the A branch directs “update 16 refs” at a line group whose present text still includes both options and open questions. After a user ruling, the authorized merge-map owner must replace this row with the chosen disposition's exact no-op/policy/supersession action, or clearly mark it superseded by a named decision record. Do **not** substitute zero for 16 as an unverified count and do not run either file operation on absent `GEMINI.md`.
2. `plans/phase6-docs-consolidation-plan.md:150,248-249,407,420`: open choice and success criteria still present Option A/Option B and a one-or-two-pointer completion condition. The plan owner must either preserve these as a dated historical plan while adding a clearly scoped, authorized supersession, or edit the exact active criteria after the ruling. Do not globally replace historical mentions.
3. `plans/phase6-execution-plan.md:50,85,157-158,197`: C2's alternatives and writable-set/verification instructions must be reconciled with the actual selected no-op and any authorized policy/supersession work. The plan owner must explicitly amend the C2 set/dependencies; do not treat this recommendation as authority to expand C2's fileset.
4. `plans/phase6-chunk-precheck.md:12,24,30` and `plans/phase6-ops-docs.md:45,105`: assigned owners must correct or supersede demonstrably stale current-state/closure assertions, with clear dated context. Do not assign unknown ownership: **owner unknown means blocked** until a designated owner accepts the exact path and patch.

The `phase6-docs-consolidation-plan.md` text describes **16 planned references** at the time of its proposal; current tracked query has 64 matching lines across 15 files, and grep does not reveal the historical scope/method that produced 16. Neither number should be mechanically substituted for the other. First review exact rows/lines and their semantics; authorize only the minimal updates needed to remove active contradictions. Keep dated review/status/history byte-exact unless their owner authorizes a dated correction.

## 4. Untracked working tree and snapshot copies (separate inventory)

At capture, `git ls-files --others --exclude-standard -z` found untracked, non-ignored material with GEMINI mentions outside snapshots as well as within snapshots. An exact content scan of these paths at the later **2026-12-17T07:52:37Z** capture found:

| Scope | Files with `GEMINI` | Matching lines | Literal occurrences | Treatment |
|---|---:|---:|---:|---|
| Untracked, non-snapshot files | 43 | 404 | 458 | Working notes, reviews, recommendations and other untracked records; not part of `git grep` tracked inventory. They have no assigned ownership by implication. Preserve unless an explicit owner authorizes action. |
| `phase5-results/source-snapshot-s24/tree/` | 42 | 243 | 275 | Immutable source-snapshot copy; preserve. |
| `phase5-results/source-snapshot-final-s24/tree/` | 99 | 708 | 805 | Final snapshot tree, including nested copied source snapshot; preserve. |
| Nested `...source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/` | 42 | 243 | 275 | The nested duplicate within the final snapshot; included in the 99-file final-tree total, not an additional top-level scope. |

Among the current non-snapshot untracked work, `plans/phase6-c2-q1-gemini-options-s24.md`, its review, Q1 disposition analyses, vote-prep/ruling briefs and related C2 working notes contain GEMINI text. They are records, not automatically source-edit assignments. The source-snapshot trees contain copies of the old options plan and merge map. Untracked `phase-plan-r4.md`, `phase-plan-r5.md`, and `review-r12-phase-plan-r4.md` copies were specifically checked and have **no** case-sensitive `GEMINI` match; they are not tracked cross-reference rows. Any snapshot change is out of scope and prohibited here.

Reproduce exact untracked and snapshot counts (arbitrary path bytes are decoded with replacement only for display; byte scan determines matches):

```bash
python3 - <<'PY'
import subprocess
from pathlib import Path

raw = subprocess.run(
    ['git', 'ls-files', '--others', '--exclude-standard', '-z'],
    check=True, stdout=subprocess.PIPE,
).stdout
groups = {'non-snapshot': [], 'snapshot-original': [], 'snapshot-final': []}
for item in raw.split(b'\0'):
    if not item:
        continue
    path = Path(item.decode('utf-8', 'surrogateescape'))
    try:
        if not path.is_file() or path.is_symlink():
            continue
        data = path.read_bytes()
    except OSError:
        raise SystemExit(f'cannot read untracked path: {path!s}')
    if b'GEMINI' not in data:
        continue
    name = str(path)
    group = ('snapshot-final' if name.startswith('phase5-results/source-snapshot-final-s24/')
             else 'snapshot-original' if name.startswith('phase5-results/source-snapshot-s24/')
             else 'non-snapshot')
    lines = [line for line in data.splitlines() if b'GEMINI' in line]
    groups[group].append((name, len(lines), data.count(b'GEMINI')))
for name, rows in groups.items():
    print(name, 'files=', len(rows), 'lines=', sum(r[1] for r in rows),
          'occurrences=', sum(r[2] for r in rows))
PY
```

These values include only non-ignored untracked files yielded by Git's command plus files currently readable at the stated roots. They are not a scan of ignored files, do not include tracked files, and are time-bound to **2026-12-17T07:52:37Z**. The original plan's script excluded all of `phase5-results`, so its “42 files include snapshot copies” claim was unsupported and is withdrawn.

## 5. Conditional implementation sequence (not authorized by this plan)

1. Obtain and record a durable user ruling: Option A (strict absence/no-op) or Option B (create a new banner pointer), including the user's exact scope. Until then stop; this plan recommends A but does not select it.
2. Have the designated decision-record owner record the ruling. This write is distinct from any pointer operation. Verify the record path and content identity before/after; do not assert success merely because a proposed options file exists.
3. Assign owners for each active path in §3 and approve exact patches, dependency order, and whether each historical/current-state line remains frozen or receives a dated supersession. Unknown owner or disputed scope blocks.
4. Apply only authorized edits to the decision record and named active instruction paths. Do not edit `.gitignore` unless the ruling separately requests a policy change. Option A does not create, track, or delete a pointer. Option B's creation/tracking/ignore policy is a separately approved operation with its own scope and consequences.
5. Verify the exact authorized diff against the approved patch; verify that dated history, snapshots, unrelated files and unrelated staged changes are unchanged. The expected postcondition is not “no GEMINI grep matches”; it is that no unsuperseded active instruction contradicts the recorded ruling while preserved historical references remain intact.

## 6. Verification and evidence requirements

### 6.1 Re-check pointer state and commit history without false success

Run from repo root and retain each exit code and output. A successful but empty `git log` is explicitly interpreted as “no matching commits in refs inspected,” not silently converted to success by `|| echo`:

```bash
set +e
test -e GEMINI.md; gemini_exists=$?
test -e AGENTS.md; agents_exists=$?
git ls-files --error-unmatch GEMINI.md >/dev/null 2>&1; gemini_tracked=$?
git ls-files --error-unmatch AGENTS.md >/dev/null 2>&1; agents_tracked=$?
git check-ignore -v GEMINI.md AGENTS.md; ignore_rc=$?
git log --all --oneline -- GEMINI.md AGENTS.md > /tmp/q1-pointer-history.txt 2>/tmp/q1-pointer-history.err
log_rc=$?
printf 'GEMINI_exists_rc=%s AGENTS_exists_rc=%s GEMINI_tracked_rc=%s AGENTS_tracked_rc=%s ignore_rc=%s log_rc=%s\n' \
  "$gemini_exists" "$agents_exists" "$gemini_tracked" "$agents_tracked" "$ignore_rc" "$log_rc"
if [ "$log_rc" -ne 0 ]; then cat /tmp/q1-pointer-history.err; exit 1; fi
if [ -s /tmp/q1-pointer-history.txt ]; then cat /tmp/q1-pointer-history.txt; else echo 'No matching commits in refs inspected'; fi
```

For the recorded absence facts, the expected `test`/`ls-files` status is 1, and `git check-ignore -v` must emit both rules; any difference requires refresh and blocks use of the old facts. The `/tmp` path above is a scratch demonstration only, not durable decision evidence. A future approved run must place evidence in its approved durable record location.

### 6.2 No-op/integrity proof requires content identity, not status alone

`git status` reports Git state but does not prove that file bytes were unchanged. Before and after any authorized Q1 action, capture (a) the full NUL-safe `git status --porcelain=v2 -z`, (b) `git diff --cached --binary --no-ext-diff`, (c) `git diff --binary --no-ext-diff`, (d) a complete NUL-safe path/content-identity manifest of tracked and non-ignored untracked files, including snapshot copies, and (e) `git ls-files --stage -z`. The following Python capture command writes an exclusive JSON manifest to an already-approved durable evidence directory; use a different `before`/`after` filename, check its exit and nonempty output, and never overwrite a prior capture:

```bash
set -eu
EVIDENCE_DIR=/approved/durable/evidence/path  # replace only with the approved location
LABEL=before                                  # use after for the post-state capture
OUT="$EVIDENCE_DIR/q1-$LABEL-$(date -u +%Y%m%dT%H%M%SZ).json"
test ! -e "$OUT" || { echo "refusing to overwrite $OUT" >&2; exit 1; }
python3 - "$OUT" <<'PY'
import hashlib, json, os, subprocess, sys
from pathlib import Path

out = Path(sys.argv[1])
if out.exists():
    raise SystemExit(f'refusing to overwrite {out}')
tracked = subprocess.run(['git','ls-files','-z'], check=True, stdout=subprocess.PIPE).stdout
untracked = subprocess.run(['git','ls-files','--others','--exclude-standard','-z'], check=True, stdout=subprocess.PIPE).stdout
paths = set(tracked.split(b'\0')) | set(untracked.split(b'\0'))
paths.discard(b'')
rows = []
for raw in sorted(paths):
    name = os.fsdecode(raw)
    path = Path(name)
    if path.is_symlink():
        target = os.readlink(os.fsencode(name))
        rows.append({'path': name, 'kind': 'symlink', 'target': target})
    elif path.is_file():
        digest = hashlib.sha256()
        with path.open('rb') as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b''):
                digest.update(block)
        rows.append({'path': name, 'kind': 'file', 'sha256': digest.hexdigest()})
    elif path.exists():
        rows.append({'path': name, 'kind': 'other'})
    else:
        rows.append({'path': name, 'kind': 'missing'})
payload = json.dumps(rows, ensure_ascii=True, sort_keys=True, indent=2) + '\n'
with out.open('x', encoding='utf-8') as stream:
    stream.write(payload)
print(f'captured_paths={len(rows)} manifest={out}')
PY
test -s "$OUT"
```

Capture command outputs/diffs to distinct non-clobbering evidence files as well and verify every required file exists and is nonempty (empty diff is expected only when recorded as such with a successful exit). After-state must match before-state for every non-allowlisted path and every untracked/ignored snapshot input. For allowlisted files, compare exact post-hash/bytes to the approved patch result. Compare path sets both ways; missing, extra or duplicate identities fail. Do not stage, reset, restore, stash, or amend to get a clean comparison. Existing staged changes are preserved and require owner attribution; stop if an unrelated staged path would make the approved boundary ambiguous.

For each changed file, compare the pre-action SHA-256 and after-action SHA-256, plus exact unified/binary patch, to the approved expected result. For files required to remain byte-exact, hashes and path membership must match. This applies especially to dated historical records and all snapshot copies. Report extra/missing paths and unapproved byte changes as failures even if `git status` appears clean for ignored/untracked material.

### 6.3 Refresh live strict-link checker as a time-bound result

The review cited an earlier live strict-checker result of **FAIL=172**; it is a capture-time observation, not the current result and not a Q1 decision. During this revision the same checker was run at 2026-12-17T07:52Z: `Scanned 1936 Markdown files, 872 relative link(s).`, `OK=528 WARN=0 FAIL=344`, exit **2**, 344 JSON `broken` entries. The growing snapshot tree changes scan population; never compare 172 and 344 without matching root/exclusion and timestamp. Q1 has zero verified Markdown targets, but this does not erase prose references or clear the repository-wide strict gate. Current acceptance remains blocked until the project's separately approved gate passes.

To reproduce a future observation, capture UTC, command, checker version, stdout, stderr, exit code and JSON at a durable approved location. Check the actual exit code, parse JSON, and verify its typed `fail`/`warn` counters and finding arrays; do not infer a pass from JSON existence or from a printed count. Use a single explicitly selected scan root/snapshot policy for before/after comparison.

## 7. Explicit non-goals and stop conditions

- This options plan does not enact A or B, alter pointer files, edit `.gitignore`, rewrite the merge map, update status/decisions, or resolve unknown ownership.
- Do not change the merge-map count to 0 based on link extraction; its tracked L47 says 16 and describes prose-reference work. Re-derive and scope the exact text remediation after decision.
- Do not treat an old recommendation, audit approval, status-log entry, or checked-box as a Q1 user ruling. The durable decision source must record an explicit user choice.
- Do not edit snapshot/history evidence to make the tracked or working-tree grep empty.
- Any changed path/content, mismatched inventory, missing authorization, unresolved owner, checker-root mismatch or unexpected Git state stops the future implementation for review. No implicit cleanup or retry.

---

*Prepared read-only in response to `plans/review-phase6-c2-q1-gemini-options-s24.md` (CHANGES_REQUESTED). No source edits were performed; only this revised options plan is intended as output.*
