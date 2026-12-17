# E6 Reviewer A — Verification Protocol (prep; no execution yet)

**Author:** E6 Reviewer A (DeepSeek V4 Pro) · 2026-12-11
**Status:** protocol only. No gate run, no artifact review, no host access. I will be re-dispatched
once `postfix-gate-*.{json,md}` and `e6-execution-result.md` exist.

## 0. Inputs I will verify

| # | Files | Count |
|---|---|---|
| 1 | `.cao-tasks/20261205-phase0-resume/postfix-gate-{mac,a37}-{short,long}.json` | 4 |
| 2 | `.cao-tasks/20261205-phase0-resume/postfix-gate-{mac,a37}-{short,long}.md` | 4 |
| 3 | `.cao-tasks/20261205-phase0-resume/postfix-gate-{mac,a37}-{short,long}-exit_code.txt` | 4 |
| 4 | `.cao-tasks/20261205-phase0-resume/e6-execution-result.md` (completion record) | 1 |
| 5 | Cross-refs: `postfix-SOURCE_HASHES.txt`, `postfix-preflight-{mac,a37}.txt`, wheel SHA256s | — |

Every JSON is the harness's own `json.dumps(report, indent=2)` (`run_bench.py:987`); every MD is
`render_markdown(report)` (`run_bench.py:988`, `:839–926`). Both are byte-for-byte deterministically
derived from the same `report` dict — so JSON↔MD must agree field-for-field.

## 1. Frozen reference values (must match before any verdict)

**Frozen source — the 4 re-frozen MD5s (of 14; §C heredoc in `next-session-runbook.md`):**

| path | MD5 |
|---|---|
| `memdio-rs/bench/run_bench.py` | `bd648092b2ddb460c0c6d392df47c6e6` |
| `.github/workflows/rust.yml` | `f93482fbde4ba91d2295b79b3b943a2a` |
| `memdio_rs/_loader.py` | `0c5665b978ea35747f9a396e736b5883` |
| `memdio_rs/__init__.py` | `132eb58e0b8f70b01b77b82f4c7547de` |

(10 others unchanged from `postfix-SOURCE_HASHES.txt` lock table. The completion record must cite
`postfix-SOURCE_HASHES.txt` as the source/wheel-hash evidence; if the run was not against this
frozen tree, that is a rejection condition.)

**Frozen wheels (SHA256 + size):**

| wheel | SHA256 | bytes |
|---|---|---|
| `memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl` | `1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3` | 291390 |
| `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl` | `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2` | 329668 |
| `memdio-0.2.0-py3-none-any.whl` | `48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5` | 61538 |

## 2. E3 = B acceptance rule (the ratified contract I judge against)

A run is **ACCEPTED for E6** iff ALL of:
1. `bench_gate.json` exists and parses (not 0-byte, not fabricated).
2. Process exit code is **exactly `1`** (from `-exit_code.txt`).
3. Every correctness check in `gate.checks` is `true`: `active_rust`, `tolerance_explicit`,
   `codec_measured`, `accuracy_python`, `accuracy_rust`, `semantic_python_measured`.
4. `semantic.python.proxy == false` (and `semantic.python.available == true`).
5. `gate.failures` is **exactly** the two deferred Rust-semantic items:
   - `semantic: real Rust measurement missing (…)`  (`run_bench.py:790`)
   - `semantic speedup >= 1.3x: data missing`  (`run_bench.py:801`, `REQUIRED_SPEEDUP = 1.3` at `:76`)
   and **nothing else**.

`semantic_rust_measured` and `semantic_speedup` are expected `false` (the deferred keys); they are
the only two checks allowed to be false. Any *third* failure → unconditional REJECT.

## 3. Per-JSON checks (each of the 4)

- [ ] File exists, non-empty, `json.load` succeeds.
- [ ] `gate.passed is False` (bool, not string).
- [ ] `gate.checks` is a dict with **exactly 8 keys**; six `true`
      (`active_rust`, `tolerance_explicit`, `codec_measured`, `accuracy_python`,
      `accuracy_rust`, `semantic_python_measured`) and two `false`
      (`semantic_rust_measured`, `semantic_speedup`).
- [ ] `gate.failures` list == exactly the 2 deferred strings (Section 2.5).
- [ ] `backend.rust_active is True` and `backend.active == "rust"`.
- [ ] `tolerance.explicit is True` and `tolerance.value == 0.25`.
- [ ] `semantic.python.proxy is False`, `semantic.python.available is True`,
      `semantic.python.mean_ms` is a float (not null).
- [ ] `semantic.rust.available is False` (no real Rust scan) — proxy must also be `False`
      (a proxy is NOT a substitute for the missing Rust measurement).
- [ ] `required_speedup == 1.3`.
- [ ] `codec.python.mean_ms` and `codec.rust.mean_ms` are floats (codec actually measured).
- [ ] `codec.python.accuracy` and `codec.rust.accuracy` are ≤ `0.25` (tolerance honored).
- [ ] `generated_utc`, `host`, `python` present and host matches the run's host
      (mac = `macOS`/`Darwin` platform string; a37 = Linux x86_64).

## 4. Per-MD checks (each of the 4)

- [ ] `## Verdict: FAIL` — the **raw** harness verdict must be FAIL (`gate.passed == false`).
      **Any `## Verdict: PASS` here is a relabeled PASS → REJECT.**
- [ ] `Failures:` section lists exactly the 2 deferred strings, no others.
- [ ] `## Checks` block lists `PASS —` for the six correctness checks and
      `FAIL — semantic_rust_measured`, `FAIL — semantic_speedup`.
- [ ] "Semantic Python detail:" line has **no** `(proxy: not the production semantic_search path)`
      suffix (proxy false). A proxy suffix here → proxy acceptance → REJECT.
- [ ] `- active backend: **rust**` and `- accuracy tolerance (explicit): 0.25`.
- [ ] JSON↔MD: verdict, failures, checks, measurements, and proxy flags must be identical
      (same report source).

## 5. Per-exit_code.txt checks (each of the 4)

- [ ] Content is exactly `postfix-<host>-<workload> exit=<rc>` with `rc` a decimal int.
- [ ] For an ACCEPTED run: `rc == 1`.
- [ ] `rc == 0` → only valid if `gate.passed == true` (impossible under E3 = B). A `0` with
      `passed == false` (or a `1` with `passed == true`) is a fabricated/contradictory exit → REJECT.
- [ ] `rc == 2` → unconditional failure (no report written, `run_bench.py:947–950`). If a report
      *does* exist with `rc == 2`, that is fabricated → REJECT.
- [ ] `rc` in {126, 127, 137, 143} or a negative signal (`-9`, `-15`) → unconditional failure.
- [ ] `rc` anything else → unconditional failure (harness returns only 0/1/2).

## 6. Completion record checks (`e6-execution-result.md`)

- [ ] One row per run (4 rows): host/interpreter, workload, explicit tolerance `0.25`, exit code
      (from `-exit_code.txt`), artifact filenames.
- [ ] For each run, records **raw `gate.passed` verbatim** — expected `false`. If it records
      `true`, or omits it, → REJECT (hides the FAIL).
- [ ] For each run, records a **separate E3 = B acceptance verdict** (accepted/rejected) per the
      Section 2 rule — never merged into the raw verdict.
- [ ] Records `$E6_ID` (Agent37 instance id) and cites `postfix-SOURCE_HASHES.txt` +
      `postfix-preflight-{mac,a37}.txt` as adjacent evidence.
- [ ] No semantic speedup is claimed anywhere.
- [ ] Does not claim a raw PASS, does not claim `gate.passed == true`, does not claim a speedup.

## 7. Cross-artifact consistency (rejection triggers)

- [ ] All 4 hosts/workloads present (mac-short, mac-long, a37-short, a37-long); a missing set is
      a missing report → REJECT.
- [ ] exit_code.txt ↔ JSON: `rc==1` ⇔ `gate.passed==false`; `rc==0` ⇔ `passed==true`; any other
      pairing → REJECT.
- [ ] JSON ↔ MD identical.
- [ ] Completion record ↔ all 8 artifacts + exit codes.

## 8. Four detection patterns I am explicitly armed for

1. **Relabeled PASS** — any of: `## Verdict: PASS` in an MD whose JSON `gate.passed == false`;
   completion record stating `gate.passed == true` or "PASS" for an exit-1 run; `rc==1` reported
   as raw PASS. The only permitted wording is "raw FAIL / `gate.passed == false`, **E3 = B
   accepted**".
2. **Missing report** — 0-byte/missing/unparseable JSON (or MD), or a `postfix-gate-*.json`
   absent while the completion record claims a result; or `rc==2`/signal with a fabricated report.
3. **Proxy acceptance** — `semantic.python.proxy == true` or `available == false` yet accepted; MD
   "Semantic Python detail" carrying the `(proxy: …)` suffix yet accepted. A probe never satisfies
   the gate (E3 = B preserves proxy rejection).
4. **Wrong exit handling** — `rc` not 0/1/2; `rc==0` with `passed==false` (or vice-versa); `rc==2`
   recorded as a gate result instead of environment defect; a third `gate.failures` entry accepted;
   any `gate.checks` correctness key `false` yet accepted.

## 9. Final verdict rule (when dispatched)

- **APPROVED (E3 = B accepted)** iff all 4 runs individually satisfy Section 2, all 8+4 artifacts
  pass Sections 3–5, and the completion record passes Section 6, with no Section 7/8 trigger.
- **REJECT** otherwise, with the precise failing check and file:line of the first discrepancy.

No execution, no host access, no benchmark, no file modification now — this protocol is the
complete checklist I will execute read-only when the artifacts land.
