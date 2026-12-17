# Phase 6 C5 execution checklist — revision 2 (session 24)

**Status: BLOCKED.** This read-only correction addresses `plans/review-phase6-c5-execution-checklist-fix-s24.md`
(CHANGES_REQUESTED). It supersedes the unsafe acceptance snippet, overlapping inventory partition, and
incomplete Git-state assertions in `plans/phase6-c5-execution-checklist-fix-s24.md`; it does not authorize
execution. No moves, source/link edits, staging, resets, commits, or other Git mutations were performed.

## 0. Blocking facts and source authority

The last cited checker run is diagnostic, not acceptance: `OK=264 WARN=0 FAIL=172`, exit 2. The review's
identity classification is **85** missing `.cao-tasks` targets plus **one typo** in the live `plans/`
tree, and the same 85+1 pattern in the preserved snapshot `phase5-results/source-snapshot-s24/tree/plans/`.
It is inaccurate to call these 86 `.cao-tasks` failures per tree. Counts and paths are time-sensitive;
capture a fresh full JSON/identity baseline at a future approved preflight.

**C1 is held, not executable.** The CHANGES_REQUESTED review reports a conflict between the prep's
`docs/history/` C1 sources and root-source paths in the governing execution-plan contract. In the files
read for this revision, `plans/phase6-execution-plan.md` §1c/§2 and §4 C1 rows, `plans/phase6-c5-prep-s23.md`
§4, and `plans/work-phase6-c1-readme-ref-inventory-fix-s24.md` §6 all show `docs/history/` sources to
`docs/history/legacy-plans/`; none of those inspected excerpts enumerates root-level source rows. This
does not disprove the review's cited conflict elsewhere, but its root-source contract could not be
located in those excerpts. Do not resolve the discrepancy by guessing or treating either listing as
execution authority. The authorized C1 owner and plan owner must identify and cite the authoritative
source for each of the four rows, reconcile every governing copy, verify source/destination/hash/line
records against a fresh inventory, and issue a reviewed amendment naming owner and writable set. Hold
all C1 rows and dependent manifest/sign-off until the cited conflict is resolved durably.

The flat-vs-phase0 summary path conflict, C5/C6 remediation ownership/order, and absolute strict gate
remain unresolved as documented in `plans/work-phase6-c5-contingency-audit-fix2-s24.md`. No summary,
manifest, rewrite, move, or checker-policy change is authorized by this checklist.

## 1. No-write gates and prerequisite order

Any future run starts from a fresh, read-only inventory and stops on the first failed gate. There is no
fallback, cleanup, staging, revert, or self-repair at a failure point. The acceptance program in §5 is a
testable requirement for a future approved run, not an instruction to run it now: current prerequisites
are known to be unmet, and no files may be written by this checklist task.

1. **Authority gate:** reconcile C1 source contract; resolve summary path/ownership and C5/C6 remediation
   owner/order; record C2 user decisions. Each amendment must be durable and reviewed. If any is missing,
   stop with C5 blocked.
2. **Validator gate:** provide actual runnable V1–V7 code, lifecycle-specific preflight/post-move inputs,
   and fixture results covering missing/changed sources, hash/line/tracking drift, collisions, spaces in
   paths, missing/extra rows/logs, C2 decisions, rewrite classes, and each fail branch. Undefined
   placeholders or a prose-only claim do not pass.
3. **Inventory gate:** generate the complete typed inventory and source/destination mapping in §2,
   including every approved C1/C2/C3 row, protected/live file, existing archive path, generated output,
   and all other paths. Review and approve every item. Refreshed hashes, line counts, tracking state and
   collisions must match immediately before any future operation.
4. **Baseline gate:** capture the full checker report and identity set using the exact checker version,
   root, UTC, command, stdout/stderr and exit. Classify root and snapshot findings separately, including
   warnings; select an authorized remediation route. A nonzero checker exit or nonzero findings is not
   acceptance even when diagnostic JSON was written.
5. **Preflight gate:** compare exact current filesystem and Git index/worktree state against the reviewed
   baseline and inventory. Any unrelated staged work, changed affected path, duplicate/unclassified
   path, destination collision, or source-contract discrepancy stops the run. Do not alter unrelated
   work to make preflight pass.

## 2. Mechanically checkable inventory model (no overlapping sets)

The old partition was wrong because `ARCHIVE_PRESENT` included all `docs/history/**`, including C1
sources. Replace it with a path-role model whose universe explicitly includes inputs and generated
outputs. Construct NUL-safe path sets; operate on exact strings, never whitespace-split lists.

Let `CURRENT_FILESYSTEM` be the set of all current filesystem leaf entries (regular files and symlinks;
directory existence/ownership is recorded as parent-state metadata) under the approved repository root
at the read-only freeze. Let `U0 = CURRENT_FILESYSTEM ∪ MOVE_DST ∪ RESERVED_OUTPUT`, where `MOVE_DST`
and `RESERVED_OUTPUT` include approved absent paths as well as any unexpectedly present paths. Include
every declared non-move output path (`plans/reference-manifest.txt`, the single authorized summary path, any
approved README creations, checker JSON/stdout/stderr/identity report, and operation log). A currently
present move destination is a collision and blocks execution; it is still assigned only the
`MOVE_DST` role for the inventory equation and its existence is recorded as the collision fact. Generated
evidence paths are reserved as absent-or-existing state, never ignored. Exclude `.git/` internals from
filesystem paths but inventory relevant Git index entries separately. Include the source snapshot tree in
U0 and classify it as immutable content.

For each approved move row create a typed record `(chunk, source, destination, pre_hash, pre_lines,
pre_tracked, op_kind)`. Define:

- `MOVE_SRC` = the unique approved source paths (all C1/C2/C3 rows actually authorized).
- `MOVE_DST` = the unique approved destination paths (all C1/C2/C3 rows actually authorized).
- `LIVE` = current protected/active paths whose bytes and path membership must remain unchanged,
  excluding exact members of `MOVE_SRC` and `MOVE_DST`.
- `ARCHIVE_EXISTING` = current archive/history paths retained in place, excluding exact members of
  `MOVE_SRC` and `MOVE_DST`. It includes the existing flat summary draft and any pre-existing files
  under `plans/archive/**`, `docs/history/**` or other approved archive roots; the flat draft remains
  byte-preserved.
- `RESERVED_OUTPUT` = authorized generated non-move output paths. If any required output is already
  present, record current bytes/owner and stop for explicit disposition; do not overwrite it.
- `OTHER` = every remaining path in U0, each with an explicit reviewed disposition (immutable,
  deferred, or other named owner); no path may be silently omitted.

Assign roles by exact approved move record first (`MOVE_SRC`/`MOVE_DST`); only then assign retained
`LIVE` or `ARCHIVE_EXISTING`; then `RESERVED_OUTPUT`; remaining paths become `OTHER`. Reject duplicates
or source/destination intersections before this precedence pass; never fix overlap by choosing one row.

**Disjoint path-role invariant at freeze:**

```text
MOVE_SRC, MOVE_DST, LIVE, ARCHIVE_EXISTING, RESERVED_OUTPUT, OTHER are pairwise disjoint
MOVE_SRC ∪ MOVE_DST ∪ LIVE ∪ ARCHIVE_EXISTING ∪ RESERVED_OUTPUT ∪ OTHER = U0
MOVE_SRC ∩ MOVE_DST = ∅; MOVE_DST has no duplicates; MOVE_DST ∩ CURRENT_FILESYSTEM = ∅
    for an executable inventory (any currently present destination is reported as a collision and blocks)
every MOVE_SRC has exactly one MOVE_DST and one owner-approved row; every MOVE_DST maps back to exactly one source
```

This resolves source precedence: `MOVE_SRC` is classified as a move source, never as archive-present or
live; absent destinations have the `MOVE_DST` role rather than falling into `OTHER`. A path can have only
one role. A directory parent may contain paths with different roles, but directory membership is not
itself used to assign file roles. Validate that the approved source and destination sets are individually
unique and mutually disjoint before evaluating existing-path collisions.

**Post-operation expected-state invariant:** derive the expected tree by applying only the approved
logged moves and individually authorized edits to the freeze inventory. For each move, source path absent,
destination present with basename preserved, and bytes equal to pre-move hash unless that exact file has
an approved rewrite; `LIVE`, `ARCHIVE_EXISTING`, and `OTHER` path membership/content unchanged except
explicit authorized actions; reserved outputs exactly match their approved creation records. Compare
full path sets and bytes in both directions, not just counts. Any missing, extra, duplicate or unexplained
path/content difference stops sign-off.

Inventory generator must emit sorted NUL-delimited path lists or a format that safely encodes arbitrary
path bytes, with a parser that rejects unsupported newline/tab characters if TSV is chosen. It must emit
one structured move row and role per path, validate the set equalities above, and emit a collision report
for all destinations. Do not use `wc -l` over `git status`, a top-level `plans/*.md` count, or a rename
count as a substitute.

## 3. Approved move and edit lifecycle

Only after all authority, validator, inventory, baseline and preflight gates pass may separately
authorized owners perform their scoped operations. The checklist/C5 validators do not perform moves.

- Before operations, capture `git status --porcelain=v2 -z`, `git diff --cached --name-status -z`,
  `git diff --name-status -z`, and a full NUL-safe filesystem inventory. Record the baseline index tree
  without invoking `git write-tree` (which may write a tree object): preserve `git ls-files --stage -z`
  output and hash those exact bytes in the external evidence record. Also capture HEAD, branch, and
  path-level tracked status. Preserve raw command output. Do not use commands that refresh or update the
  index as part of this read-only inventory.
- Freeze an explicit allowed staged-delta set: only tracked moves by `git mv` and any specifically
  authorized staged actions. `git mv` stages a move by design; do not claim it is “unstaged” and do not
  prohibit all staging implicitly. No command may stage unrelated changes or make changes to pre-existing
  staged entries.
- Track untracked-file filesystem moves separately: an approved filesystem move does not create a Git
  rename record. Do not `git add` an untracked move unless separately authorized. Record its old/new path,
  pre-operation tracking state, hashes and resulting file state in the execution log.
- For content rewrites, record exact approved file/line/link identities and expected patch. They are
  distinct from rename rows; do not demand unconditional `R100` when an approved edit changes content.

## 4. Git-state verification across staged, unstaged and filesystem state

The initial Git/worktree state may already be dirty. Never assume an empty index and never infer success
from plain `git diff --name-status -M -- plans/`: that sees only unstaged tracked changes, filters out
`docs/` and root C2 paths, and does not show untracked filesystem moves.

At the read-only preflight, preserve and parse separately (NUL-delimited, all repository paths):

1. `git status --porcelain=v2 -z` (including staged, unstaged, and untracked records);
2. `git diff --cached --name-status -M -z --` (index vs HEAD);
3. `git diff --name-status -M -z --` (worktree vs index);
4. relevant tracked path list `git ls-files -z -- <approved roots>` and exact per-path
   `git ls-files --error-unmatch -- "$path"` result for every move source;
5. complete filesystem path/content inventory, including C1 docs sources and targets, C2 root source
   and target if authorized, C3 plans sources and targets, plus outputs.

Compare pre/post records to the captured baseline **as separate state layers**. For the index layer,
allow only the pre-approved staged delta; for the worktree layer, allow only approved unstaged edits and
filesystem changes; for untracked state, allow only logged approved moves/creations. `git mv` will appear
as staged rename status; validate that its source/destination and tracking state match the operation log.
Untracked source moves may appear only as disappearance/appearance in the filesystem set, not as Git
renames. Rename similarity/status (R100 or another score) is supporting detail, never the sole identity
check: independently verify old/new path, exact bytes/hash, and any separately approved rewrite diff.

Use repository-wide path scope. Include C1 `docs/history/**`, C2 root `memdio-issues.md` and its
destination when authorized, and C3 `plans/**` sources and destinations. Distinguish staged rename from
staged content edit and from unstaged rewrite. Match every allowed change in both directions; reject any
extra staged, unstaged, untracked, deleted, renamed or modified entry. If an unrelated staged change
exists at baseline, preserve it and stop pending owner attribution/explicit boundary approval—do not
stage, reset, restore, revert, stash, amend or otherwise mutate it. A changed baseline index or HEAD is a
stop and fresh reviewed preflight is required.

## 5. Self-contained fail-closed strict acceptance gate

This is the required design for a future approved execution after prerequisites are satisfied. It writes
durable evidence in an owner-approved repository evidence location, not `/tmp/opencode`. The destination
directory and retention policy must be approved before execution. Files are created exclusively (never
clobbered); if any timestamped destination exists, abort before invoking the checker and select a new
unique run ID through the approved wrapper.

The following Python wrapper outline is self-contained and fail-closed. It captures checker stdout,
stderr, exit code and JSON in a newly created durable run directory; validates schema/types and the JSON
finding arrays; compares human stdout summary and each finding identity to JSON; and returns nonzero unless
checker exit, counters and finding arrays are all zero. Any exception, missing/malformed report, mismatch,
unexpected diagnostic, or persistence failure leaves whatever evidence was successfully captured and
returns failure; it never converts a failing checker result to success.

```python
#!/usr/bin/env python3
"""Run only after approved C5 preconditions. Set EVIDENCE_ROOT to the approved durable location."""
import datetime as dt
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import uuid

repo = Path.cwd().resolve()
root = Path(os.environ["EVIDENCE_ROOT"]).resolve()
run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex
run = root / ("c5-strict-" + run_id)
run.mkdir(parents=True, exist_ok=False)
cmd = [sys.executable, "scripts/check_relative_links.py", "--root", ".", "--strict", "--json", str(run / "report.json")]
started = dt.datetime.now(dt.timezone.utc).isoformat()
head = "unavailable"
branch = "unavailable"
version = sys.version
proc = None
try:
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=repo, text=True, capture_output=True, check=True).stdout.strip()
    branch = subprocess.run(["git", "branch", "--show-current"], cwd=repo, text=True, capture_output=True, check=True).stdout.strip()
except Exception as exc:
    (run / "preflight-error.txt").write_text(f"{type(exc).__name__}: {exc}\n", encoding="utf-8")
    (run / "accepted.txt").write_text("BLOCKED\n", encoding="ascii")
    print(f"evidence_dir={run}; Git identity unavailable")
    sys.exit(1)
(run / "command.json").write_text(json.dumps({"argv": cmd, "cwd": str(repo), "started_utc": started, "head": head, "branch": branch, "python": version}, indent=2) + "\n", encoding="utf-8")
try:
    proc = subprocess.run(cmd, cwd=repo, text=True, capture_output=True, check=False)
except Exception as exc:
    (run / "launch-error.txt").write_text(f"{type(exc).__name__}: {exc}\n", encoding="utf-8")
    (run / "ended_utc.txt").write_text(dt.datetime.now(dt.timezone.utc).isoformat() + "\n", encoding="utf-8")
    (run / "accepted.txt").write_text("BLOCKED\n", encoding="ascii")
    print(f"evidence_dir={run}; checker launch failed")
    sys.exit(1)
ok = False
try:
    # Preserve raw process evidence before interpreting it. If any write fails, fail closed.
    (run / "stdout.txt").write_text(proc.stdout, encoding="utf-8")
    (run / "stderr.txt").write_text(proc.stderr, encoding="utf-8")
    (run / "exit-code.txt").write_text(str(proc.returncode) + "\n", encoding="ascii")
    (run / "ended_utc.txt").write_text(dt.datetime.now(dt.timezone.utc).isoformat() + "\n", encoding="utf-8")
    report_path = run / "report.json"
    if not report_path.is_file():
        raise ValueError("checker did not create JSON report")
    data = json.loads(report_path.read_text(encoding="utf-8"))
    if proc.stderr:
        raise ValueError("checker wrote unexpected stderr")
    required_ints = ("scanned_files", "total_targets", "ok", "warn", "fail")
    if not isinstance(data, dict) or any(type(data.get(k)) is not int or data[k] < 0 for k in required_ints):
        raise ValueError("missing, non-integer, or negative report counters")
    if data.get("root") != str(repo):
        raise ValueError("JSON root differs from invocation root")
    for key in ("broken", "warnings"):
        if not isinstance(data.get(key), list):
            raise ValueError(f"{key} is not an array")
        for f in data[key]:
            if not isinstance(f, dict) or type(f.get("line")) is not int or f["line"] < 1 or any(not isinstance(f.get(k), str) for k in ("path", "target", "kind")):
                raise ValueError(f"malformed {key} finding")
    if data["fail"] != len(data["broken"]) or data["warn"] != len(data["warnings"]):
        raise ValueError("JSON counters disagree with finding arrays")
    if data["ok"] + data["warn"] + data["fail"] != data["total_targets"]:
        raise ValueError("OK/WARN/FAIL counters do not sum to total_targets")
    m_all = re.findall(r"^Scanned (\d+) Markdown files, (\d+) relative link\(s\)\.$", proc.stdout, re.M)
    c_all = re.findall(r"^OK=(\d+)  WARN=(\d+)  FAIL=(\d+)$", proc.stdout, re.M)
    m = m_all[0] if len(m_all) == 1 else None
    c = c_all[0] if len(c_all) == 1 else None
    if not m or not c or tuple(map(int, m.groups())) != (data["scanned_files"], data["total_targets"]) or tuple(map(int, c.groups())) != (data["ok"], data["warn"], data["fail"]):
        raise ValueError("human stdout summary disagrees with JSON")
    def identity(f):
        return (f["path"], f["line"], f["kind"], f["target"])
    human = set()
    section = None
    consumed = 0
    for line in proc.stdout.splitlines():
        if line.startswith("Scanned ") or re.fullmatch(r"OK=\d+  WARN=\d+  FAIL=\d+", line):
            consumed += 1; continue
        if line == "WARN:": section = "warnings"; consumed += 1; continue
        if line == "BROKEN:": section = "broken"; consumed += 1; continue
        if line.startswith("  ") and section:
            item = re.fullmatch(r"  (.*):(\d+)  ([^ ]+)  (.*) -> (.*)", line)
            if not item: raise ValueError("unparsed human finding line")
            target, resolved = item.group(4), item.group(5)
            human.add((section, item.group(1), int(item.group(2)), item.group(3), target, resolved))
            consumed += 1
        else:
            raise ValueError("unexpected stdout line")
    json_ids = set()
    human_remaining = set(human)
    for key in ("broken", "warnings"):
        for f in data[key]:
            matches = [row for row in human_remaining if row[0] == key and row[1:5] == (f['path'], f['line'], f['kind'], f['target'])]
            if len(matches) != 1:
                raise ValueError("finding does not match exactly one human output identity")
            row = matches[0]
            human_remaining.remove(row)
            json_ids.add((key, *identity(f), row[5]))
    json_finding_count = len(data["broken"]) + len(data["warnings"])
    if len(json_ids) != json_finding_count or len(human) != json_finding_count:
        raise ValueError("duplicate or unaccounted finding identities")
    if human_remaining:
        raise ValueError("human output has unrepresented findings")
    expected_lines = 2 + json_finding_count + int(bool(data["warnings"])) + int(bool(data["broken"]))
    if consumed != expected_lines:
        raise ValueError("stdout has missing or extra summary/finding lines")
    if human != json_ids:
        raise ValueError("human finding identities disagree with JSON")
    ok = proc.returncode == 0 and data["fail"] == 0 and data["warn"] == 0 and not data["broken"] and not data["warnings"]
    (run / "validation.json").write_text(json.dumps({"schema_valid": True, "human_json_match": True, "accepted": ok}, indent=2) + "\n", encoding="utf-8")
except Exception as exc:
    try:
        (run / "validation-error.txt").write_text(f"{type(exc).__name__}: {exc}\n", encoding="utf-8")
    except OSError:
        pass  # Evidence directory may be full/read-only; acceptance stays blocked.
finally:
    # Record final status even when validation fails; evidence artifacts remain durable.
    try:
        (run / "accepted.txt").write_text(("PASS" if ok else "BLOCKED") + "\n", encoding="ascii")
    except OSError:
        ok = False
print(f"evidence_dir={run}")
print(f"checker_exit={proc.returncode if proc is not None else 'unavailable'} accepted={ok}")
sys.exit(0 if ok else 1)
```

The final authoritative outcome predicate is exactly: `checker_exit == 0`, every JSON counter has the
expected integer type, `fail == 0`, `warn == 0`, `broken == []`, `warnings == []`, counts agree with
stdout and findings (including resolved path/status text from the rendered output), and no validation or evidence-write error occurred. `--json` output accompanying
exit 2 is diagnostic only. If any condition fails, acceptance is BLOCKED; retain the evidence and report
the findings to the authorized owner. Do not retry after edits in the same run.

**Implementation note:** the code above is a gate specification and must be exercised against pass,
nonzero checker, missing JSON, malformed JSON, type/count mismatch, stdout mismatch, and evidence-path
collision fixtures before use. Any defect or untested branch means the gate is unavailable and STEP 1
fails. Durable storage and retention must be specified; `/tmp/opencode` is scratch and is not an
acceptable sole record.

## 6. Required pre/post evidence comparison

The acceptance evidence must include baseline and post-operation identity sets keyed by
`(source path, line, kind, target, resolved path/status)` for both warnings and failures. Preserve full
JSON, stdout, stderr, exit, UTC, command/tool version, repo root, branch/HEAD, plus the inventory and
staged/unstaged/untracked state artifacts. Report identities as repaired, introduced, and unchanged;
counts alone are insufficient. The checker JSON currently contains `(path,line,kind,target)` but not
resolved path/status; derive the resolved state using the same checker resolution semantics and record
the actual source/status in a separate full identity report. Snapshot-tree findings remain classified
separately and may not be silently dropped by changing scan root or exclusion.

After exact zero acceptance passes, re-run the inventory and Git-state comparisons (§2/§4). Compare all
C1/C2/C3 move sources/destinations and all reserved outputs; compare staged deltas, unstaged changes,
untracked paths and tracked status separately with the logged allowed set. Verify approved rewrites by
their exact parsed target/line changes and corresponding hashes, not by globally requiring `R100` or raw
string absence. Any extra/missing path, unapproved edit, unexplained status transition or new checker
finding means no sign-off.

## 7. Fail-closed abort rule

- Any unresolved authority, path collision, missing decision, stale hash/line/tracking status, malformed
  input/report, inventory overlap/omission, unrelated staged work, validator failure, checker warning or
  checker failure stops the run immediately.
- Capture diagnostic evidence to the approved durable location if authorized; if that location is
  unavailable, preserve output in the execution channel and remain blocked. Do not write a manifest,
  summary, replacement baseline, or source/link fix to make the gate green.
- Do not stage, reset, restore, stash, revert, delete or rewrite an artifact during abort. Leave partial
  output in place and suppressed from sign-off; only a separately reviewed restart may authorize its
  disposition.
- Record exact failing gate, command, exit, UTC, branch/HEAD, path identities, owner dependency and next
  decision. No implicit retry or substitution between `git mv` and filesystem move is allowed.

## 8. Review-response map

| Review correction | This revision |
|---|---|
| Fail-closed acceptance with typed counters, arrays, stdout agreement, preserved artifacts, no scratch-only evidence | §5–§6 |
| Non-overlapping complete inventory, explicit source precedence, generated outputs/destinations and invariant | §2 |
| Staged/unstaged/untracked Git state against known baseline; all paths/chunks; `git mv` semantics; no unrelated stage changes | §3–§4 |
| Correct 85+1 failure classification; hold C1 pending source/ownership amendment | §0 |
| Read-only boundary and no authorization | Header, §1, §7 |

---

*Prepared in response to `plans/review-phase6-c5-execution-checklist-fix-s24.md`. Read-only: no moves,
source/link edits, or Git mutations.*
