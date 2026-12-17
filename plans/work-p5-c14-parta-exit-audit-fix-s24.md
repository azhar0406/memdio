# P5 C14 Part A — exit/assertion audit FIX (s24)

**Task:** address the single required change in
`plans/review-p5-c14-parta-exit-audit-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c14-parta-exit-audit-s24.md`.

**Measured (UTC):** `2026-12-17T08:58:53Z` · **Branch / HEAD:** `phase5-parity` @
`c53a224015aa183161aeaf70db6a567ad420819e`.

**Mode:** READ-ONLY. Only this plan file was added to the repository. No fixture, source,
evidence, checklist, or Git file was modified; no benchmark, no network, no Git-mutating
command. The demonstration snippet writes only to scratch `/tmp/opencode`.

---

## 0. Review change and closure

The review found one inconsistency in the prior audit: the prose claimed a durable,
approved evidence destination and an artifact surviving both PASS and FAIL paths, while the
snippet actually redirected stdout to `/tmp/opencode/c14_cli.json`, assigned an unused
`EVIDENCE` variable, and hard-coded the same scratch path in the JSON verifier.

| Review required change | Disposition in this fix |
|---|---|
| **1. Make the proposed evidence destination match the durability claim: either wire one explicitly approved durable destination through redirect/write and verifier, or label strictly as scratch-only fail-closed demonstration and remove durable-evidence claims. Keep PASS/failure exit behavior as implemented.** | **Closed in §2–§4.** This fix takes the second option. All durable-evidence claims are removed; the snippet and prose are explicitly labeled **scratch-only fail-closed demonstration**. The unused `EVIDENCE` variable is deleted, the redirect, diagnostic message, and JSON verifier all consistently use the single hard-coded scratch path `/tmp/opencode/c14_cli.json`, and the PASS/failure exit behavior (`sys.exit(1)` when `fail` is nonempty) is unchanged. |

The underlying Part A finding and fix remain as previously verified: the original
`plans/work-p5-c14-repro-recheck-s24.md` §1 script computes `verdict: PASS|FAIL` but lacks a
nonzero exit for a failing verdict, so `PART_A_EXIT=$?` can report `0` despite `FAIL`. The
proposed `sys.exit(1)` closes that assertion-to-process-status gap; this fix only corrects
the evidence-path claim.

---

## 1. Original defect — unchanged and verified

- `plans/work-p5-c14-repro-recheck-s24.md` §1 (lines 24–80) builds `fail = []`, appends on each
  mismatch, sets `"verdict": "PASS" if not fail else "FAIL"`, prints the JSON, and ends without
  `sys.exit(1)` (even though `sys` is imported).
- A Python script reaching its final `print` exits 0 regardless of the JSON verdict, so a
  failing run would still yield `PART_A_EXIT=0` at line 59. The exit code is decoupled from the
  assertions.
- The live criterion-14 CLI values remain correct: `--help` exits 0; `aggregate` exits 2 with
  `run_repeats.py: error: unrecognized arguments: aggregate`; the option set matches the
  expected list plus `--help`.

---

## 2. Corrected scratch-only status (removes durable claims)

The prior audit's statements that the snippet would write to "a durable, approved path", that
"the artifact survives both PASS and FAIL", and that "evidence is written on both paths" are
withdrawn as durability claims. The actual behavior is:

- The destination is the hard-coded **scratch** path `/tmp/opencode/c14_cli.json`.
- It is written via stdout redirection before `sys.exit(1)`, so a JSON diagnostic exists on
  both the real PASS and controlled FAIL paths, **but it is scratch-only and not durable
  evidence**. It is not committed, not approved as evidence, and may be cleaned at any time.
- The JSON verifier reads the same hard-coded scratch path, so redirect, verifier, and error
  message agree on one destination.
- The previously unused `EVIDENCE = "/tmp/opencode/c14_cli.json"` assignment is removed so the
  snippet cannot be read as declaring a separate durable destination.

If durable evidence is later required for criterion 14, an explicitly approved durable
destination must be wired through both the redirect/write and the verifier (and separately
reviewed); this document makes no such claim and does not write one.

---

## 3. Corrected fixed snippet (scratch-only, fail-closed)

Changes vs the original: (a) `sys.exit(1)` when `fail` is nonempty, so the process status
reflects the assertions; (b) comments/messages identify `/tmp/opencode/c14_cli.json` strictly as
scratch; (c) the unused `EVIDENCE` variable is removed; (d) the JSON verifier reads the same
hard-coded scratch path. Assertion logic and expected values are unchanged.

```bash
cd /home/node/work/memdio
.venv/bin/python - <<'PY' > /tmp/opencode/c14_cli.json
import json, re, subprocess, sys
BENCH = "memdio-rs/bench/run_repeats.py"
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
print(json.dumps(out, indent=2))   # scratch JSON only: /tmp/opencode/c14_cli.json
if fail:                           # FIX: exit reflects the assertions
    sys.exit(1)
PY
rc=$?
echo "PART_A_EXIT=$rc"
[ "$rc" -eq 0 ] || { echo 'PART_A FAILED — see scratch JSON at /tmp/opencode/c14_cli.json (scratch only)' >&2; exit 1; }
# Prefer also asserting the JSON verdict, not only the exit:
.venv/bin/python - <<'PY'
import json, sys
d = json.load(open("/tmp/opencode/c14_cli.json"))
sys.exit(0 if d.get("verdict") == "PASS" and not d.get("failures") else 1)
PY
```

**Why this is fail-closed:** the Python process exits 1 on any accumulated assertion failure, so
`PART_A_EXIT` is a real gate; the wrapper aborts on that status; and the final parser rejects a
JSON whose recorded verdict/failures contradict PASS. This is a fail-closed **scratch**
demonstration, not a durable-evidence write.

---

## 4. Validation performed (read-only; scratch under `/tmp/opencode`)

The exact corrected snippet in §3 was extracted and executed against the live
`run_repeats.py` at HEAD `c53a224`, then re-run with one synthetic failure injected in a copied
script (`fail.append("controlled synthetic failure")`):

| Run | Process status | `PART_A_EXIT` | JSON scratch output |
|---|---|---|---|
| Real PASS path | `0` | `0` | `verdict: PASS`, `failures: []`, `help_exit: 0`, `aggregate_exit: 2`, `aggregate_stderr_last: "run_repeats.py: error: unrecognized arguments: aggregate"` |
| Controlled FAIL path | `1` | `1` | `verdict: FAIL`, `failures: ["controlled synthetic failure"]`; wrapper prints `PART_A FAILED — see scratch JSON at /tmp/opencode/c14_cli.json (scratch only)` |

Both runs used the hard-coded scratch path `/tmp/opencode/c14_cli.json`. The live `--help`
option set was confirmed as
`--attestation --dry-run --gate-dir --help --host --out --rounds --seed --selftest --workdir --workload`,
matching the expected list plus `--help`. `run_repeats.py` is 76,024 B. No benchmark was run; no
fixture, source, or evidence file changed.

The scratch helper scripts used for these checks are:
`/tmp/opencode/c14_parta_exit_fix_literal_pass.sh` (real PASS) and
`/tmp/opencode/c14_parta_exit_fix_literal_fail.sh` (synthetic failure). Scratch output:
`/tmp/opencode/c14_cli.json`, `/tmp/opencode/c14_fix_pass_stdout.txt`,
`/tmp/opencode/c14_fix_pass_stderr.txt`, `/tmp/opencode/c14_fix_fail_stdout.txt`,
`/tmp/opencode/c14_fix_fail_stderr.txt`.

---

## 5. Paths recorded

| role | path |
|---|---|
| Prior audit under fix | `plans/work-p5-c14-parta-exit-audit-s24.md` |
| Governing review | `plans/review-p5-c14-parta-exit-audit-s24.md` (required change 1) |
| Claim under original audit | `plans/work-p5-c14-repro-recheck-s24.md` §1 (lines 24–80) |
| Original reviewer finding | `plans/review-p5-c14-repro-recheck-s24.md` — required change 2 (Part A exit) |
| Governing criterion | `plans/phase5-exit-criteria.md:18` (criterion 14 proof) |
| CLI under test | `memdio-rs/bench/run_repeats.py` (`--help` / `aggregate`; 76,024 B) |
| Scratch JSON (not durable evidence) | `/tmp/opencode/c14_cli.json` (written on PASS and FAIL) |
| Scratch fixed PASS script | `/tmp/opencode/c14_parta_exit_fix_literal_pass.sh` |
| Scratch fixed FAIL script | `/tmp/opencode/c14_parta_exit_fix_literal_fail.sh` |
| Criterion-14 evidence fixture (existing, not changed) | `phase5-results/c14-phase4-schema-fixture.json` (9,403 B; SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`) |

**Note — the SHA discrepancy in `plans/work-p5-rerun-checklist-s23.md` §7** is pre-existing and
out of scope; this fix changes no evidence or checklist record.

**Note — Part B (reviewer change 1 of the other review)** is out of scope and not fixed here.

---

## 6. Conclusion

- Required review change closed: the snippet's destination and durability language now match —
  strictly scratch-only `/tmp/opencode/c14_cli.json`, with no durable-evidence claim and no
  unused `EVIDENCE` variable.
- Verified fail-closed behavior retained: real PASS returns process status 0 / `PART_A_EXIT=0`;
  controlled assertion failure returns status 1 / `PART_A_EXIT=1`; the JSON verifier agrees.
- Original Part A defect analysis and live criterion-14 CLI values remain valid.
- Read-only: only this fix plan file was written; no benchmark or Git mutation.

---

*Prepared for P5-C14-PARTA-EXIT-AUDIT-FIX (s24).*
