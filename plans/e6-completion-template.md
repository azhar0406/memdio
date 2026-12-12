# E6 Completion Record — skeleton (fill after execution)

> **How to use this file.** This is the fill-in skeleton for the authoritative completion record
> `.cao-tasks/20261205-phase0-resume/e6-execution-result.md` required by the E6 runbook
> ("Completion record", `e6-execution-runbook.md:216-218`). Fill it from the two host result files
> (`e6-result-mac.md`, `e6-result-a37.md`) and the pulled archive artifacts. **Do not pre-fill
> results, do not relabel a raw harness FAIL as a PASS, and do not execute anything from this
> template.** Replace every `<...>` placeholder and every unchecked `[ ]` with the recorded evidence.
> Acceptance is governed by the two-level rule (`e6-execution-runbook.md:186-196`): the raw harness
> contract is recorded verbatim, and the Phase-0 E3 = B acceptance rule is applied separately.

---

## 0. Record metadata

| Field | Value |
|---|---|
| Record file | `.cao-tasks/20261205-phase0-resume/e6-execution-result.md` |
| Execution date (UTC) | `<YYYY-MM-DDThh:mm:ssZ>` |
| Operator / supervisor | `<terminal-id / model>` |
| Authorization: D-001 locale ruling | `<option (a) accepted run 2 LC_ALL=C / option (b) re-verified; decisions.md reference>` |
| Authorization: E6 go | `<explicit user go reference (message/decision id, UTC)>` |
| E3 contract | `E3 = B — explicit Phase-0 rescope (>=1.3x semantic gate deferred; correctness + proxy rejection enforced)` |
| Runbook used | `e6-execution-runbook.md` @ `<SHA256 / byte size>` |
| Source commit tested | `<git rev-parse HEAD>` (docs-only candidate SHA if different: `<...>`) |
| Harness | `memdio-rs/bench/run_bench.py` SHA256 `<...>`; `REQUIRED_SPEEDUP = 1.3` (`run_bench.py:76`) |
| Acceptance rule reference | `e6-execution-runbook.md:186-196` (two-level), `rebuild-readiness-checklist.md` §6 B3 / §7 L326–331 |

## 1. Provenance and input integrity (common)

| Item | Expected / recorded value | Verified? | Evidence |
|---|---|---|---|
| Staged tree MD5 gate | 18/18 rows match frozen manifest | `[ ]` yes / `[ ]` no | `<e5 §3 output / host staging log>` |
| Staged wheel SHA256 gate | 3/3 wheels match | `[ ]` yes / `[ ]` no | `<staging output>` |
| `postfix-SOURCE_HASHES.txt` | present; authoritative hash source | `[ ]` | `<path, size>` |
| Native cp312 macOS wheel SHA256 | `1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3` | `[ ]` | `<staging/on-host check>` |
| Native cp311 manylinux wheel SHA256 | `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2` | `[ ]` | `<staging/on-host check>` |
| Pure wheel SHA256 | `48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5` | `[ ]` | `<staging/on-host check>` |
| `e6src.tgz` SHA256 (staging) | `<sha256>` | `[ ]` | `<staging output>` |
| `e6src.tgz` SHA256 (on-host, each host) | `<sha256>` equals staging | `[ ]` | `<host shasum output>` |
| Preflight: Mac | `postfix-preflight-mac.txt` (7,826 B), 18/18 GREEN, 0 BLOCKED | `[ ]` | `<path>` |
| Preflight: Agent37 | `postfix-preflight-a37.txt` (13,596 B), 18/18 GREEN, 0 BLOCKED | `[ ]` | `<path>` |

> If any integrity item above is a mismatch, **stop**: do not record gate results. Report the
> mismatch and re-transfer/rebuild once, per `e6-execution-runbook.md:17,31,81`.

---

## 2. Per-run results — Mac Mini (cp312)

**Host / interpreter:** Mac Mini, `<uname -a / macOS version>`, `python --version` → `<3.12.x>`.
**Workspace:** `$WORK=/tmp/e6mac`; `PYTHONPATH=$WORK:$WORK/ext`; `MEMDIO_ACCURACY_TOLERANCE=0.25`.
**Preflight reference:** `postfix-preflight-mac.txt`; **running instance:** n/a (direct Mac host).

| Run | Workload (`--roundtrips` / `--semantic-memories`) | Out-dir | Exit code (`exit_code.txt`) | Report written & pulled | Raw `gate.passed` (verbatim) | Correctness checks all true | `semantic.python.proxy` | `gate.failures` (verbatim) | E3 = B acceptance verdict |
|---|---|---|---|---|---|---|---|---|---|
| mac-short | `20 / 20` | `results/postfix-mac-short` | `<0/1/2/other>` | `[ ]` json `[ ]` md | `<true/false>` | `<list or "all of: active_rust, tolerance_explicit, codec_measured, accuracy_python, accuracy_rust, semantic_python_measured">` | `<true/false>` | `<exact strings, one per line>` | `<ACCEPTED under E3=B / FAILED / INVALID (exit 2 etc.)>` |
| mac-long | `200 / 200` | `results/postfix-mac-long` | `<0/1/2/other>` | `[ ]` json `[ ]` md | `<true/false>` | `<...>` | `<true/false>` | `<...>` | `<...>` |

**Archived artifact filenames (must exist, pulled before cleanup):**

- `[ ]` `postfix-gate-mac-short.json`
- `[ ]` `postfix-gate-mac-short.md`
- `[ ]` `postfix-gate-mac-short-exit_code.txt`
- `[ ]` `postfix-gate-mac-long.json`
- `[ ]` `postfix-gate-mac-long.md`
- `[ ]` `postfix-gate-mac-long-exit_code.txt`

**Raw report excerpts (copy verbatim, do not paraphrase):**

| Field | mac-short | mac-long |
|---|---|---|
| `generated_utc` | `<...>` | `<...>` |
| `python` | `<...>` | `<...>` |
| `backend.active` | `<...>` | `<...>` |
| `tolerance` (`explicit` / `value`) | `<...>` | `<...>` |
| `gate.checks` | `<json object>` | `<json object>` |
| `gate.failures` | `<json array>` | `<json array>` |
| `gate.passed` | `<...>` | `<...>` |

**Mac staging integrity (from `e6-result-mac.md`):**

| Check | Result | Evidence |
|---|---|---|
| 18/18 staged-tree MD5 match | `<PASS/FAIL>` | `<log lines>` |
| 3/3 wheel SHA256 match | `<PASS/FAIL>` | `<log lines>` |
| `e6src.tgz` SHA256 on-host == staging | `<PASS/FAIL>` | `<shasum line>` |
| Wheel import / backend `rust` active | `<PASS/FAIL>` | `<check line>` |
| Dependency bootstrap (`numpy scipy soundfile reedsolo fastembed sqliteai-vector`) | `<PASS/FAIL>` | `<import check>` |

**Mac cleanup evidence (checklist §8):**

| Cleanup confirmation | Evidence | Status |
|---|---|---|
| `$WORK` (`/tmp/e6mac`) removed; `ls "$WORK"` fails | `<command + output>` | `[ ]` |
| `/tmp/e6inbox` uploaded bundles removed | `<command + output>` | `[ ]` |
| No `run_bench` process remains | `<command + output>` | `[ ]` |
| `~/memdio` git checkout untouched (venv may be shared) | `<git status / note>` | `[ ]` |
| Local `/tmp/e6stage` removed after pull | `<command + output>` | `[ ]` |

---

## 3. Per-run results — Agent37 (cp311, isolated instance)

**Host / interpreter:** Agent37 instance `$E6_ID=<instance id>` / name `<a37 name>`, image `<image digest / platform>`,
`python3.11 --version` → `<3.11.x>`, glibc `<...>`.
**Workspace:** `$WORK=/home/node/e6a37`; `PYTHONPATH=$PWD:$PWD/ext`; `MEMDIO_ACCURACY_TOLERANCE=0.25`.
**Preflight reference:** `postfix-preflight-a37.txt`.

| Run | Workload (`--roundtrips` / `--semantic-memories`) | Out-dir | Exit code (`exit_code.txt`) | Report written & pulled | Raw `gate.passed` (verbatim) | Correctness checks all true | `semantic.python.proxy` | `gate.failures` (verbatim) | E3 = B acceptance verdict |
|---|---|---|---|---|---|---|---|---|---|
| a37-short | `20 / 20` | `results/postfix-a37-short` | `<0/1/2/other>` | `[ ]` json `[ ]` md | `<true/false>` | `<list or "all of: active_rust, tolerance_explicit, codec_measured, accuracy_python, accuracy_rust, semantic_python_measured">` | `<true/false>` | `<exact strings, one per line>` | `<ACCEPTED under E3=B / FAILED / INVALID (exit 2 etc.)>` |
| a37-long | `200 / 200` | `results/postfix-a37-long` | `<0/1/2/other>` | `[ ]` json `[ ]` md | `<true/false>` | `<...>` | `<true/false>` | `<...>` | `<...>` |

**Archived artifact filenames (must exist, pulled before cleanup):**

- `[ ]` `postfix-gate-a37-short.json`
- `[ ]` `postfix-gate-a37-short.md`
- `[ ]` `postfix-gate-a37-short-exit_code.txt`
- `[ ]` `postfix-gate-a37-long.json`
- `[ ]` `postfix-gate-a37-long.md`
- `[ ]` `postfix-gate-a37-long-exit_code.txt`

**Raw report excerpts (copy verbatim, do not paraphrase):**

| Field | a37-short | a37-long |
|---|---|---|
| `generated_utc` | `<...>` | `<...>` |
| `python` | `<...>` | `<...>` |
| `backend.active` | `<...>` | `<...>` |
| `tolerance` (`explicit` / `value`) | `<...>` | `<...>` |
| `gate.checks` | `<json object>` | `<json object>` |
| `gate.failures` | `<json array>` | `<json array>` |
| `gate.passed` | `<...>` | `<...>` |

**Agent37 staging integrity (from `e6-result-a37.md`):**

| Check | Result | Evidence |
|---|---|---|
| Fresh instance created; `$E6_ID` recorded | `<PASS/FAIL>` | `<a37.py create output>` |
| 18/18 staged-tree MD5 match on-host | `<PASS/FAIL>` | `<log lines>` |
| 3/3 wheel SHA256 match on-host | `<PASS/FAIL>` | `<log lines>` |
| `e6src.tgz` SHA256 on-host == staging | `<PASS/FAIL>` | `<sha256sum line>` |
| base64 chunk upload integrity / no `.b64` leftovers | `<PASS/FAIL>` | `<ls output>` |
| Dependency bootstrap (`pip install --break-system-packages …`) | `<PASS/FAIL>` | `<deps ok line>` |

**Agent37 cleanup evidence (checklist §8):**

| Cleanup confirmation | Evidence | Status |
|---|---|---|
| No E6 benchmark process remains | `<command + output>` | `[ ]` |
| `DELETE /v1/instances/$E6_ID` → `{"deleted":true}` | `<response body>` | `[ ]` |
| `GET /v1/instances/$E6_ID` → HTTP `404` | `<status code + body>` | `[ ]` |
| `GET /v1/instances` → `$E6_ID` absent from `data` | `<list excerpt>` | `[ ]` |
| C-capture `qolohnofwe` untouched / not deleted (out of scope) | `<note>` | `[ ]` |
| Local `/tmp/e6stage`, upload temp files removed | `<command + output>` | `[ ]` |
| No credentials printed or persisted; no external `curl`/`wget`/`nc` | `<secret scan / note>` | `[ ]` |
| Prior artifacts preserved; only new `postfix-*` files added | `<git status / ls>` | `[ ]` |

---

## 4. Cross-host acceptance summary

| Run | Host | Exit code | Raw `gate.passed` | Acceptance under E3 = B |
|---|---|---|---|---|
| mac-short | Mac Mini cp312 | `<...>` | `<...>` | `<ACCEPTED / FAILED>` |
| mac-long | Mac Mini cp312 | `<...>` | `<...>` | `<ACCEPTED / FAILED>` |
| a37-short | Agent37 cp311 | `<...>` | `<...>` | `<ACCEPTED / FAILED>` |
| a37-long | Agent37 cp311 | `<...>` | `<...>` | `<ACCEPTED / FAILED>` |

Accepted count: `<N>/4`.
Any run with exit `2`, a missing report, an unexpected non-zero code, an extra `gate.failures`
entry, `semantic.python.proxy == true`, or any correctness check not `true` → `<FAILED>`.

> **Two-level reminder.** The raw harness outcome under E3 = B is expected to be exit `1` /
> `gate.passed == false`; that raw FAIL is recorded verbatim and is **not** relabelled. "Accepted
> under E3 = B" is a separate contract verdict and does not convert the raw result into a PASS.
> No semantic speedup may be claimed (it was not measured).

## 5. Overall verdict

**E6 VERDICT: `<PASSED (accepted under E3 = B, 4/4) / FAILED (N/4 accepted) / INCOMPLETE (missing runs or evidence)>`**

| Verdict field | Value |
|---|---|
| Overall verdict line | `<E6 VERDICT: …>` |
| Runs accepted / required | `<N>/4` |
| Raw harness PASSes (exit 0 ∧ `gate.passed == true`) | `<N>/4` — expected `0/4` under E3 = B |
| Semantic speedup claimed? | `No (deferred by E3 = B; not measured)` |
| Timing caveat recorded | `Single-run timing is descriptive only; >=5 alternating repeats + median/IQR belongs to Phase 4` |
| Blocking defects / open items | `<none / list>` |
| Record author / date (UTC) | `<...>` |

**Attestation.** I confirm every number above is copied from the pulled artifacts and the two host
result files, that no raw FAIL was relabelled, that cleanup evidence is recorded, and that no
credentials are present in this record.

Signature: `<name / terminal id>` — `<UTC timestamp>`

---

### Mapping notes (for the filler)

- Runbook completion-record requirements: `e6-execution-runbook.md:216-218`.
- Two-level pass rule: `e6-execution-runbook.md:186-196`; non-zero exit codes `:198-212`.
- Articulated four artifacts: `e6-execution-runbook.md:177-184`.
- Cleanup obligations: `e6-execution-runbook.md:220-225` and
  `rebuild-readiness-checklist.md` §8 (`:335-347`).
- `$E6_ID` is the Agent37 instance id from staging (`e6-execution-runbook.md:98`).
- Source of each per-run value: `e6-result-mac.md` / `e6-result-a37.md` plus the corresponding
  `postfix-gate-<host>-<workload>.{json,md,exit_code.txt}` files.
