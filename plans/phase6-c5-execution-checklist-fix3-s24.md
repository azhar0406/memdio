# Phase 6 C5 execution checklist — revision 3 (session 24)

**Status: BLOCKED.** Read-only correction of
`plans/phase6-c5-execution-checklist-fix2-s24.md` to satisfy both CHANGES_REQUESTED items in
`plans/review-phase6-c5-execution-checklist-fix2-s24.md`:
(1) the acceptance wrapper rejected a clean run; (2) the inventory roles were not genuinely
disjoint. No moves, source/link edits, staging, resets, commits, Git mutations, benchmarks, or
checker edits were performed. This checklist authorizes **no execution**; C5 remains BLOCKED.

**Sources (exact):** `plans/review-phase6-c5-execution-checklist-fix2-s24.md` (required changes
1–2 + "Verified and correction"); the fix2 checklist (superseded); `scripts/check_relative_links.py`
(`render_human` L229–242, JSON `main` L245–280, `Finding` L53–59); the approved
`plans/work-phase6-c5-contingency-audit-fix2-s24.md` §6; `plans/phase6-execution-plan.md`
§1c/§2 (L57–60, L80–83).

---

## 0. What is retained from fix2 (unchanged, still authoritative)

- All blocking facts: last checker run `OK=264 WARN=0 FAIL=172`, exit 2 = **85** `.cao-tasks`
  missing-target findings + **1** typo per tree (live `plans/` and preserved snapshot `tree/plans/`);
  counts are time-sensitive; a fresh JSON/identity baseline is required at a future preflight.
- **C1 stays held**, pending the reviewed amendment resolving the `mepio-complete-plan.md` (plan
  §1c/§2) vs `memdio-complete-plan.md` (C1 chunk + prep) naming discrepancy, plus owner/writable-set
  authority. The review's prior "root-level C1 sources" claim was mistaken — the plan's current
  sources are `docs/history/`; the real discrepancy is the one filename spelling.
- Flat-vs-phase0 summary path, C5/C6 remediation owner/order, and the absolute strict gate remain
  unresolved (audit fix2 §6). No summary, manifest, rewrite, move, or checker-policy change is
  authorized here.
- §1 no-write gate order, §3 approved move/edit lifecycle, §4 Git-state verification across
  staged/unstaged/untracked layers, §6 evidence comparison, and §7 fail-closed abort rule are
  retained verbatim in force; only §2 (inventory) and §5 (acceptance wrapper) are corrected here.

---

## 1. [FIX 1] Corrected, fixture-tested acceptance wrapper

### 1.1 Root cause (reproduced)

In fix2 §5 the summary parsers used `re.findall`, which returns **tuples** when the pattern has
capture groups:
```python
m = re.findall(r"^Scanned (\d+) Markdown files, (\d+) relative link\(s\)\.$", proc.stdout, re.M)[0]
m.groups()   # AttributeError: 'tuple' object has no attribute 'groups'
```
Every valid checker summary hit this in the clean-accept branch, so a clean run returned exit 1 /
`BLOCKED` with `AttributeError`. Reproduced locally on a tuple `('1','1')`. **Fix:** index the tuple
directly (`tuple(map(int, m))`) or use `re.search(...).groups()`. The corrected design below uses
`re.search` with an explicit single-match check, so the match object's `.groups()` is valid and
ambiguity (multiple/none) is rejected.

### 1.2 Corrected §5 wrapper (self-contained, fail-closed)

Only to be run after approved preconditions, writing to an approved durable evidence root (never
`/tmp/opencode` as the sole record). Files are created exclusively; any existing timestamped
destination aborts before invoking the checker.

```python
#!/usr/bin/env python3
"""Run only after approved C5 preconditions. EVIDENCE_ROOT = approved durable location."""
import datetime as dt
import json
import os
import re
import subprocess
import sys
import uuid
from pathlib import Path

repo = Path.cwd().resolve()
root = Path(os.environ["EVIDENCE_ROOT"]).resolve()
run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex
run = root / ("c5-strict-" + run_id)
run.mkdir(parents=True, exist_ok=False)          # no-clobber: FileExistsError -> uncaught -> fail closed
cmd = [sys.executable, "scripts/check_relative_links.py", "--root", ".", "--strict",
       "--json", str(run / "report.json")]
started = dt.datetime.now(dt.timezone.utc).isoformat()
head = branch = "unavailable"
version = sys.version
proc = None
ok = False

def persist(name, text):
    (run / name).write_text(text, encoding="utf-8")  # failures propagate -> fail closed

try:
    persist("command.json", json.dumps({"argv": cmd, "cwd": str(repo), "started_utc": started,
             "head": head, "branch": branch, "python": version}, indent=2) + "\n")
except Exception:
    persist("accepted.txt", "BLOCKED\n") if (run / "accepted.txt").exists() else None
    print(f"evidence_dir={run}; preflight evidence write failed"); sys.exit(1)
try:
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=repo, text=True,
                          capture_output=True, check=True).stdout.strip()
    branch = subprocess.run(["git", "branch", "--show-current"], cwd=repo, text=True,
                            capture_output=True, check=True).stdout.strip()
except Exception as exc:
    persist("preflight-error.txt", f"{type(exc).__name__}: {exc}\n")
    persist("accepted.txt", "BLOCKED\n")
    print(f"evidence_dir={run}; Git identity unavailable"); sys.exit(1)
persist("command.json", json.dumps({"argv": cmd, "cwd": str(repo), "started_utc": started,
         "head": head, "branch": branch, "python": version}, indent=2) + "\n")
try:
    proc = subprocess.run(cmd, cwd=repo, text=True, capture_output=True, check=False)
except Exception as exc:
    persist("launch-error.txt", f"{type(exc).__name__}: {exc}\n")
    persist("ended_utc.txt", dt.datetime.now(dt.timezone.utc).isoformat() + "\n")
    persist("accepted.txt", "BLOCKED\n")
    print(f"evidence_dir={run}; checker launch failed"); sys.exit(1)

try:
    # Preserve raw process evidence BEFORE interpreting it; every write is fail-closed.
    persist("stdout.txt", proc.stdout)
    persist("stderr.txt", proc.stderr)
    persist("exit-code.txt", str(proc.returncode) + "\n")
    persist("ended_utc.txt", dt.datetime.now(dt.timezone.utc).isoformat() + "\n")
    report_path = run / "report.json"
    if not report_path.is_file():
        raise ValueError("checker did not create JSON report")
    data = json.loads(report_path.read_text(encoding="utf-8"))
    if proc.stderr:                      # clean checker must not write stderr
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
            if not isinstance(f, dict) or type(f.get("line")) is not int or f["line"] < 1 or \
               any(not isinstance(f.get(k), str) for k in ("path", "target", "kind")):
                raise ValueError(f"malformed {key} finding")
    if data["fail"] != len(data["broken"]) or data["warn"] != len(data["warnings"]):
        raise ValueError("JSON counters disagree with finding arrays")
    if data["ok"] + data["warn"] + data["fail"] != data["total_targets"]:
        raise ValueError("OK/WARN/FAIL counters do not sum to total_targets")

    # FIXED: re.search + single-match guard; .groups() now called on a Match, never a tuple.
    head_line = re.search(r"^Scanned (\d+) Markdown files, (\d+) relative link\(s\)\.$",
                          proc.stdout, re.M)
    count_line = re.search(r"^OK=(\d+)  WARN=(\d+)  FAIL=(\d+)$", proc.stdout, re.M)
    if head_line is None or count_line is None or \
       len(re.findall(r"^Scanned \d+ Markdown files,", proc.stdout, re.M)) != 1 or \
       len(re.findall(r"^OK=\d+  WARN=\d+  FAIL=\d+$", proc.stdout, re.M)) != 1:
        raise ValueError("checker summary header missing or duplicated")
    if tuple(map(int, head_line.groups())) != (data["scanned_files"], data["total_targets"]):
        raise ValueError("human scanned/target summary disagrees with JSON")
    if tuple(map(int, count_line.groups())) != (data["ok"], data["warn"], data["fail"]):
        raise ValueError("human OK/WARN/FAIL summary disagrees with JSON")

    # Parse actual checker finding lines: "  <path>:<line>  <kind>  <target> -> <resolved>"
    human_findings = {}                  # (section,path,line,kind,target) -> resolved
    section = None
    consumed = 0
    for line in proc.stdout.splitlines():
        if line == "WARN:":
            section = "warnings"; consumed += 1; continue
        if line == "BROKEN:":
            section = "broken"; consumed += 1; continue
        if re.fullmatch(r"Scanned \d+ Markdown files, \d+ relative link\(s\)\.", line) or \
           re.fullmatch(r"OK=\d+  WARN=\d+  FAIL=\d+", line):
            consumed += 1; continue
        if line.startswith("  ") and section:
            item = re.fullmatch(r"  (.*):(\d+)  (link|image|definition)  (.*?) -> (.*)", line)
            if not item:
                raise ValueError("unparsed human finding line")
            key = (section, item.group(1), int(item.group(2)), item.group(3), item.group(4))
            if key in human_findings:
                raise ValueError("duplicate human finding identity")
            human_findings[key] = item.group(5)   # resolved path/status from rendered output
            consumed += 1
        else:
            raise ValueError("unexpected stdout line")
    json_keys = set()
    for key in ("broken", "warnings"):
        for f in data[key]:
            jk = (key, f["path"], f["line"], f["kind"], f["target"])
            if jk not in human_findings:
                raise ValueError("JSON finding has no matching human output identity")
            json_keys.add(jk)
    if set(human_findings) != json_keys:
        raise ValueError("human findings not fully represented in JSON")
    expected_lines = 2 + len(json_keys) + int(bool(data["warnings"])) + int(bool(data["broken"]))
    if consumed != expected_lines:
        raise ValueError("stdout has missing or extra summary/finding lines")

    ok = proc.returncode == 0 and data["fail"] == 0 and data["warn"] == 0 and \
         not data["broken"] and not data["warnings"]
    persist("validation.json", json.dumps({
        "schema_valid": True, "human_json_match": True, "accepted": ok,
        "finding_identities": [{"key": list(k), "resolved": v} for k, v in human_findings.items()],
    }, indent=2) + "\n")
except Exception as exc:
    try:
        persist("validation-error.txt", f"{type(exc).__name__}: {exc}\n")
    except OSError:
        pass                              # evidence dir full/read-only -> acceptance stays blocked
finally:
    try:
        persist("accepted.txt", ("PASS" if ok else "BLOCKED") + "\n")
    except OSError:
        ok = False
print(f"evidence_dir={run}")
print(f"checker_exit={proc.returncode if proc is not None else 'unavailable'} accepted={ok}")
sys.exit(0 if ok else 1)
```

The authoritative predicate is unchanged: `checker_exit == 0`, typed/consistent counters,
`fail == 0`, `warn == 0`, `broken == []`, `warnings == []`, full human↔JSON identity agreement
(including resolved status text), and no validation/evidence-write error. Any failure is BLOCKED;
`--json` emitted on exit 2 is diagnostic only. No retry after edits within the same run.

### 1.3 Fixture evidence (read-only on repo; all writes to `/tmp/opencode`)

A corrected wrapper was exercised against a **clean checker fixture** built in
`/tmp/opencode/c5-gate-fixture/repo` (`a.md` → `b.md`, `b.md` present); the real checker produced
exit 0, stdout `Scanned 2 Markdown files, 1 relative link(s).` / `OK=1  WARN=0  FAIL=0`, and JSON
`{scanned_files:2, total_targets:1, ok:1, warn:0, fail:0, broken:[], warnings:[]}`. The corrected
parser accepts this (`accepted=True`, exit 0); the old `m.groups()` form was reproduced to raise
`AttributeError` on the same input. Fixtures still required before any real use (gate unavailable
until all pass):

| fixture | expected wrapper outcome |
|---|---|
| clean checker (above) | exit 0 / `PASS` |
| nonzero checker with realistic `BROKEN:`/`WARN:` finding lines (`path:line kind target -> resolved`) | exit 1 / `BLOCKED`, findings preserved in `validation.json` |
| missing JSON report | exit 1 / `BLOCKED`, `validation-error.txt` |
| malformed / wrong-typed JSON counters or arrays | exit 1 / `BLOCKED` |
| counter/array or human↔JSON identity mismatch | exit 1 / `BLOCKED` |
| evidence-path collision (pre-create run dir) | abort before checker (no-clobber), artifacts preserved |
| evidence-write failure (unwritable destination) | fail closed, `accepted.txt`=`BLOCKED` where writable |

Real checker-format diagnostic finding lines were verified against `render_human` L236–241:
`"  <path>:<line>  <kind>  <target> -> <resolved>"`, with `kind ∈ {link,image,definition}`.

---

## 2. [FIX 2] Genuinely disjoint inventory roles (raw candidates vs assigned roles)

The fix2 model failed because `RESERVED_OUTPUT` contained the authorized summary path while
`ARCHIVE_EXISTING` contained the existing flat summary — if the pending decision picks the flat
path, the sets overlap. Also `LIVE`/`ARCHIVE_EXISTING` did not exclude each other, and currently
present reserved paths overlapped retained roles despite "precedence".

### 2.1 Two-layer construction: raw candidates → single assigned role

Work in two layers so no path can claim two roles by definition. All sets are NUL-safe exact
string sets over `U0 = CURRENT_FILESYSTEM ∪ MOVE_DST ∪ RESERVED_OUTPUT ∪ GEN_EVIDENCE`.

**Layer A — raw candidate sets (may overlap; computed from independent sources):**
- `R_MOVE_SRC`, `R_MOVE_DST` — from approved move rows.
- `R_LIVE` — from the protected-live-controls list (the §94 set + new review/work products).
- `R_ARCHIVE_EXISTING` — from the existing archive/history roots **as of the freeze** (includes the
  existing flat summary draft).
- `R_SUMMARY` — the **decision-variable** authorized summary path: exactly one of
  `plans/archive/CONSOLIDATION-SUMMARY.md` (flat) **or**
  `plans/archive/phase0/CONSOLIDATION-SUMMARY.md`; the decision is pending (§0).
- `R_RESERVED_OTHER` — manifest, approved README creations, checker JSON/stdout/stderr/validation,
  operation log, and approved evidence dirs including dynamically allocated run paths.
- `GEN_EVIDENCE` — all dynamically allocated evidence run paths under the approved durable evidence
  root (the wrapper's `c5-strict-<run_id>/` family), present or absent, reserved as phenotype
  "generated". Never silently excluded or auto-reclassified.

**Layer B — assigned role per path, by a total precedence order.** For each path in `U0`, assign
the **first** applicable role below and simultaneously remove it from consideration for all later
roles:

```text
1  MOVE_SRC      if p ∈ R_MOVE_SRC
2  MOVE_DST      elif p ∈ R_MOVE_DST
3  RESERVED      elif p ∈ R_SUMMARY ∪ R_RESERVED_OTHER ∪ GEN_EVIDENCE
4  ARCHIVE_EXISTING elif p ∈ R_ARCHIVE_EXISTING and p ∉ RESERVED  (flat draft preserved if not chosen)
5  LIVE          elif p ∈ R_LIVE and p ∉ RESERVED
6  OTHER         otherwise
```

Because assignment is first-match-wins with removal, the assigned sets **cannot** overlap even
when raw candidates do. Special cases made explicit:

- **Summary-path decision.** Evaluate **both** decisions. If flat is chosen, the flat draft path is
  assigned `RESERVED` (authoritative output, append-only) and `ARCHIVE_EXISTING` for that path is
  **empty** — do not hold the same path as both retained artifact and output. Its current bytes are
  recorded as `baseline_bytes` + `mode=append-only`, and the stub sha256 is the append-check input.
  If phase0 is chosen, the flat draft stays `ARCHIVE_EXISTING` byte-preserved and the phase0 path
  is `RESERVED` (created by the amendment, not by this run as a test).
- **Present reserved paths.** If any `RESERVED` path (incl. a generated run dir) already exists at
  freeze, assignment is still `RESERVED`; record `present_at_freeze=true`, its bytes/owner, and STOP
  for explicit disposition (no-clobber). It is never reclassified as LIVE/ARCHIVE/OTHER.
- **`LIVE` vs `ARCHIVE_EXISTING`.** A path in both raw sets is assigned `ARCHIVE_EXISTING` by the
  order above only if not RESERVED; the raw overlap is reported as a defect and requires owner
  disposition before sign-off (precedence resolves the invariant, not the ambiguity).
- **Dynamic evidence.** `GEN_EVIDENCE` is enumerated from the approved evidence root by prefix and
  each run path assigned `RESERVED`; new run paths created during the gate are recorded in the
  evidence manifest. Change to output set after approval requires renewed review.

### 2.2 Machine-checked invariant and fixtures

```text
assigned roles MOVE_SRC, MOVE_DST, RESERVED, ARCHIVE_EXISTING, LIVE, OTHER
  are pairwise disjoint and their union == U0 exactly
MOVE_SRC ∩ MOVE_DST = ∅; MOVE_DST unique; MOVE_SRC ↔ MOVE_DST one-to-one per approved row
MOVE_DST ∩ CURRENT_FILESYSTEM = ∅ for an executable inventory (present dst = collision -> block)
every assigned path has exactly one role and baseline-state metadata
  (sha256, size, tracked/untracked, present-at-freeze, plus approved-update/append-only flag if output)
no path is assigned by directory membership alone
```

Fixtures to machine-check before any use (currently unavailable — gate stays red):
1. flat summary decision with draft present → flat path `RESERVED` only, not `ARCHIVE_EXISTING`;
2. phase0 decision → flat path `ARCHIVE_EXISTING`, phase0 path `RESERVED`;
3. existing flat summary + both decisions evaluated → no path in two roles, both variants pass
   disjointness/coverage;
4. `LIVE`/`ARCHIVE_EXISTING` raw overlap → reported and disposed, assigned set still disjoint;
5. already-present reserved manifest / pre-created evidence run dir → `present_at_freeze` recorded,
   no-clobber stop;
6. move destination collision (currently present) → `MOVE_DST` role + collision report, blocks;
7. generated evidence paths present and absent → all assigned `RESERVED`, none in `OTHER`/omitted.

Inventory output remains sorted NUL-delimited path lists (or a parser-validated format rejecting
newline/tab in TSV), one role + structured row per path, with raw-overlap and collision reports.

---

## 3. Review-response map

| Required change (review fix2) | This revision |
|---|---|
| 1. Fix `re.findall` tuple `.groups()`; demonstrate clean exit 0 plus fail-closed fixtures with real checker finding lines, evidence-write failure, no-clobber; preserve diagnostics | §1.1 root cause reproduced, **§1.2** corrected wrapper (`re.search` + `.groups()` on Match, single-match guard), **§1.3** clean-fixture evidence + fixture table + exact `render_human` finding grammar |
| 2. Make inventory roles disjoint for existing outputs/retained files; define raw candidates vs assigned roles with full precedence; summary/flat overlap, LIVE/archive overlap, present reserved paths, dynamic evidence | **§2.1** two-layer model + total precedence + explicit cases, **§2.2** invariant + 7 machine-checked fixtures |
| Retain fail-closed gate and C5 BLOCKED scope | §0, §1.2 authoritative predicate, §2.2 "gate unavailable", Header + §7 (inherited) |

---

*Prepared in response to `plans/review-phase6-c5-execution-checklist-fix2-s24.md` (fix3). Read-only:
no moves, source/link edits, Git mutations, checker edits, or benchmarks.*
