# P5 C14 Part A — exit/assertion audit (s24)

**Task:** read the Part A claim in `plans/work-p5-c14-repro-recheck-s24.md`, list the exact
assertion/exit-code weakness described by the reviewer, propose a fixed fail-closed snippet, and
record the relevant paths.

**Mode:** READ-ONLY. No fixture, source, evidence, checklist, or Git file was modified. The fixed
snippet was exercised only against the live `run_repeats.py --help`/`aggregate` in read mode, with
all output under `/tmp/opencode`. No benchmark, no network, no Git-mutating command.

**Reviewer source:** `plans/review-p5-c14-repro-recheck-s24.md` — verdict CHANGES_REQUESTED,
"Required change 2: Make Part A's process exit reflect the assertions" (its required change 1
concerns Part B placeholder paths and is out of this task's scope; noted only in §5).

---

## 1. The Part A claim under audit

`plans/work-p5-c14-repro-recheck-s24.md` §1 (lines 24–80) reproduces Part A from
`plans/work-p5-c14-repro-fix2-s24.md` §Finding 1 (L53–96). It runs under the local
`.venv/bin/python`, invokes `run_repeats.py --help` and `run_repeats.py aggregate`, accumulates
mismatches in a `fail` list, emits a JSON object with `"verdict": "PASS" if not fail else "FAIL"`,
redirects stdout to `/tmp/opencode/c14_cli.json`, then prints `PART_A_EXIT=$?`. The doc's
"Measured live (this session, exit 0)" table reports all fields matching expectations and
`verdict: PASS`.

---

## 2. Exact assertion/exit-code weakness (reviewer's finding)

The embedded Python script **computes a verdict but never converts a failing verdict into a process
exit status**:

- `plans/work-p5-c14-repro-recheck-s24.md:37` — `fail = []`, appended to on each mismatch
  (`:38` help exit, `:39` missing options, `:41` unexpected options, `:42` aggregate accepted,
  `:44` aggregate rejection missing).
- `:48` — `"verdict": "PASS" if not fail else "FAIL"` — recorded in the JSON only.
- `:57` — `print(json.dumps(out, indent=2))` — the script's final statement.
- **No `sys.exit(1)` (or equivalent) anywhere in the script** despite `sys` being imported at `:31`.
- `:58` heredoc terminator `PY`; `:59` `echo "PART_A_EXIT=$?"` reads the Python process status.

Because a Python script that reaches its last statement exits 0 regardless of the `verdict` string,
a run in which one or more assertions fail would still print `verdict: FAIL` to the JSON while
`PART_A_EXIT=0`. The `echo` therefore cannot be trusted as a gate: **the exit code is decoupled from
the assertions**. The reviewer states it plainly: "the script accumulates failures and prints
`verdict: FAIL` when an assertion fails, but it never calls `sys.exit(1)` for that state. Therefore
the following `echo "PART_A_EXIT=$?"` can report 0 despite a failing verdict."

Two secondary consequences:
- The JSON redirect (`> /tmp/opencode/c14_cli.json`) captures only stdout; with no nonzero exit,
  downstream consumers that check `$?` would accept a FAIL verdict as success.
- The doc's "(this session, exit 0)" note is only meaningful because the live values happened to
  pass; it does not demonstrate the fail-closed property. A controlled failing assertion was not
  exercised in the original claim.

**Scope note:** the reviewer's independent checks confirm the **live values themselves are correct**
(`--help` rc 0; `aggregate` rc 2 with `unrecognized arguments: aggregate`; no missing/unexpected
options). The defect is the *gate*, not the criterion-14 result.

---

## 3. Proposed fixed fail-closed snippet (Part A)

Changes vs the original (marked `FIX`): (a) write the evidence JSON to a durable, approved path
explicitly, before exit, so the artifact survives both PASS and FAIL; (b) `sys.exit(1)` when
`fail` is nonempty. The assertion logic and expected values are unchanged.

```bash
cd /home/node/work/memdio
.venv/bin/python - <<'PY' > /tmp/opencode/c14_cli.json
import json, re, subprocess, sys
BENCH = "memdio-rs/bench/run_repeats.py"
EVIDENCE = "/tmp/opencode/c14_cli.json"      # FIX: replace with approved durable evidence path
expected = ["--host","--workload","--rounds","--seed","--gate-dir","--workdir",
            "--attestation","--out","--dry-run","--selftest"]
h = subprocess.run([sys.executable, BENCH, "--help"], capture_output=True, text=True)
a = subprocess.run([sys.executable, BENCH, "aggregate"], capture_output=True, text=True)
fail = []
if h.returncode != 0: fail.append("help exit %d" % h.returncode)
missing = [o for o in expected if o not in h.stdout]
if missing: fail.append("missing options %s" % missing)
present_opts = set(re.findall(r"^\s*(--[-A-Za-z]+)", h.stdout, re.M))
unexpected = [o for o in present_opts if o not in set(expected) | {"--help"}]
if unexpected: fail.append("unexpected options %s" % unexpected)
if a.returncode == 0: fail.append("aggregate accepted")
if "unrecognized arguments: aggregate" not in a.stdout + a.stderr:
    fail.append("aggregate missing expected rejection")
out = {
  "verdict": "PASS" if not fail else "FAIL",
  "failures": fail,
  "help_exit": h.returncode,
  "aggregate_exit": a.returncode,
  "aggregate_stderr_last": a.stderr.strip().splitlines()[-1] if a.stderr.strip() else "",
  "missing": missing, "unexpected": unexpected, "executable": sys.executable,
}
print(json.dumps(out, indent=2))                 # redirected to EVIDENCE
if fail:                                         # FIX: exit reflects the assertions
    sys.exit(1)
PY
rc=$?
echo "PART_A_EXIT=$rc"
[ "$rc" -eq 0 ] || { echo 'PART_A FAILED — see evidence JSON' >&2; exit 1; }
# Prefer also asserting the JSON verdict, not only the exit:
.venv/bin/python - <<'PY'
import json, sys
d = json.load(open("/tmp/opencode/c14_cli.json"))
sys.exit(0 if d.get("verdict") == "PASS" and not d.get("failures") else 1)
PY
```

**Why this is fail-closed:** the Python process now exits 1 on any accumulated failure, so
`PART_A_EXIT` is a real gate; the wrapper additionally aborts on that status; and a final check
parses the JSON so a mismatch between recorded verdict and failures cannot be silently accepted.
Evidence is written on both paths (stdout redirect occurs before `sys.exit`).

---

## 4. Validation performed (read-only; scratch under `/tmp/opencode`)

The fixed snippet's assertion core was exercised against the live `run_repeats.py`:

- **Real PASS path:** exit **0**; JSON `verdict: PASS`, `failures: []`, `help_exit: 0`,
  `aggregate_exit: 2`, `aggregate_stderr_last: "run_repeats.py: error: unrecognized arguments: aggregate"`.
  This matches the recheck doc's measured table exactly.
- **Controlled assertion-failure path** (one assertion forced to append a synthetic failure):
  exit **1**, JSON `verdict: FAIL`, `failures` non-empty. This demonstrates the fixed gate actually
  fails closed — the property the original script lacked.

The live `--help` option set was confirmed as
`--attestation --dry-run --gate-dir --help --host --out --rounds --seed --selftest --workdir --workload`,
matching the expected list plus `--help`. `run_repeats.py` is 76,024 B at
`memdio-rs/bench/run_repeats.py`. No benchmark was run; no fixture or source file changed.

---

## 5. Paths recorded

| role | path |
|---|---|
| Claim under audit (Part A §1) | `plans/work-p5-c14-repro-recheck-s24.md` (lines 24–80; script 29–60) |
| Reviewer finding | `plans/review-p5-c14-repro-recheck-s24.md` — required change 2 (Part A exit) |
| Prior approved report (source of Part A) | `plans/work-p5-c14-repro-fix2-s24.md` §Finding 1 (L53–96) |
| Governing criterion | `plans/phase5-exit-criteria.md:18` (criterion 14 proof) |
| CLI under test | `memdio-rs/bench/run_repeats.py` (`--help` / `aggregate`) |
| Original scratch output | `/tmp/opencode/c14_cli.json` (stdout redirect; scratch, not evidence) |
| Fixed snippet (scratch, this audit) | `/tmp/opencode/c14_parta_fixed.py`, `/tmp/opencode/c14_parta_fail.py` |
| Fixed run outputs (scratch) | `/tmp/opencode/c14_parta_out.txt`, `/tmp/opencode/c14_parta_fail_out.txt` |
| Criterion-14 evidence fixture | `phase5-results/c14-phase4-schema-fixture.json` (9,403 B; SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`) |
| Rerun checklist (SHA recorded there) | `plans/work-p5-rerun-checklist-s23.md` §7 L164–228 — recorded fixture SHA `1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7` (a separate known gap; not resolved here) |

**Note — the SHA discrepancy is pre-existing and out of scope:** the checklist's recorded SHA
(`1b37e275…`) differs from the current file (`8828a0f0…`), consistent with the reviewer's note that
checksum CLI coverage remains a separate known gap. This audit does not change either record.

**Note — Part B (reviewer change 1) out of scope:** the reviewer also found literal `".../r02.json"`
placeholder paths in Part B that crash with `FileNotFoundError`. This task targets Part A only; Part
B's defect is recorded here for completeness and is not fixed by this snippet.

---

## 6. Conclusion

The reviewer's Part A finding is confirmed: the embedded script records `verdict: FAIL` but lacks
`sys.exit(1)`, so `PART_A_EXIT=$?` can report 0 on a failing run — the exit code is not a gate. The
proposed snippet adds an explicit nonzero exit on any failure, writes evidence on both paths, and
adds a JSON-verdict check; validation showed exit 0 for the real PASS and exit 1 for a controlled
failure. The live criterion-14 CLI values remain correct; only the gate was defective. Read-only:
no fixture, source, evidence, checklist, or Git file was changed; no benchmark was run.

---

*Prepared for P5-C14-PARTA-EXIT-AUDIT (s24). Read-only audit; no benchmark.*
