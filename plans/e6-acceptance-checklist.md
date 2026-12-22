# E6 acceptance checklist

Apply this checklist to the four archived runs under the recorded E3 = B rescope. Each accepted run has **raw gate FAIL** (`exit=1`, `gate.passed=false`) and **E3 = B accepted**. Report E6 accepted only when all four runs independently meet the rule. Record integrity and cleanup evidence in the completion record. `Approved E6 runbook` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#artifacts-and-pass-criteria`, transient session artifact)

## Staging and integrity evidence

- [ ] The start record shows E1/B1 approval, E4 rebuilt wheel hashes and sizes, green E5 preflight for both hosts, and the recorded E3 = B decision. Keep `postfix-SOURCE_HASHES.txt`, `postfix-preflight-mac.txt`, and `postfix-preflight-a37.txt` alongside the E6 result set.
- [ ] Operator staging used a fresh `/tmp/e6stage`, the frozen rsync subset, all 18 source MD5 rows, all three wheel SHA256s against E5 §2.1, and a recorded SHA256 for `e6src.tgz`. The E5 HEAD pin is waived for E6. A stale staging directory or any gated hash mismatch stops staging before transfer. `E6 §S1` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#s1-operator-side-staging-once-common-to-both-hosts`, transient session artifact) · `E5 frozen hashes` (`../.cao-tasks/20261205-phase0-resume/e5-preflight-runbook.md#21-wheel-sha256s-recorded-at-e4-re-verified-2026-12-10`, transient session artifact)
- [ ] **Mac Mini:** `/tmp/e6inbox` transfer SHA256 output matches the staging values for `e6src.tgz`, the `cp312` macOS arm64 native wheel, and the shared pure-Python wheel. Evidence shows fresh `/tmp/e6mac`, the native wheel extracted into `ext`, and dependency imports passing under `/Users/qoneqttesting/memdio/.venv/bin/python` (3.12). `E6 §S2` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#s2-mac-mini-transfer--workspace-setup`, transient session artifact)
- [ ] **Agent37:** creation evidence identifies the fresh `e6-gate` instance as `$E6_ID` (`$IID`). Record `python3.11`, x86_64, and glibc ≥ 2.34. Verify `/tmp/e6inbox` transfer SHA256s for `e6src.tgz`, the `cp311` manylinux x86_64 native wheel, and the shared pure-Python wheel, and confirm the chunk upload left no base64 residue. Evidence shows fresh `/home/node/e6a37`, native wheel extraction into `ext`, and dependency imports passing under `python3.11`. `E6 §S3` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#s3-agent37-fresh-instance--upload--workspace-setup`, transient session artifact)
- [ ] For each host, the three transfer hashes matched before unpacking. If the first transfer mismatched, evidence shows one re-transfer and a full matching comparison. A second mismatch stops that host. Both runs on a host must be attributable to that verified workspace and its matching SHA256 evidence.

## Match each run to its evidence

Use the archive stem and run ID from each table row. The archive directory is `.cao-tasks/20261205-phase0-resume/`. Each row requires `<stem>.json`, `<stem>.md`, and `<stem>-exit_code.txt`, pulled from that row's `results/<run-id>/bench_gate.json`, `bench_gate.md`, and `exit_code.txt` before cleanup. `Pull and archive` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#pull-and-archive-operator--before-any-host-cleanup-cr-3`, transient session artifact)

| Host / Python | Workload | Round trips / semantic memories | Run ID | Archive stem | Expected exit file line |
|---|---|---:|---|---|---|
| Mac Mini / 3.12 | Short | 20 / 20 | `postfix-mac-short` | `postfix-gate-mac-short` | `postfix-mac-short exit=1` |
| Mac Mini / 3.12 | Long | 200 / 200 | `postfix-mac-long` | `postfix-gate-mac-long` | `postfix-mac-long exit=1` |
| Agent37 `$E6_ID` / 3.11 | Short | 20 / 20 | `postfix-a37-short` | `postfix-gate-a37-short` | `postfix-a37-short exit=1` |
| Agent37 `$E6_ID` / 3.11 | Long | 200 / 200 | `postfix-a37-long` | `postfix-gate-a37-long` | `postfix-a37-long exit=1` |

- [ ] For each row, the three files are present and nonempty, JSON parses, and the archived exit file has exactly the expected run ID and captured process exit code. Use the harness process exit captured by `rc=0; … || rc=$?`. The detached launcher `.rc`, the return from `tee`, and the pull helper status are separate evidence.
- [ ] Match the launch evidence to the approved interpreter, host, workspace and per-run output directory. Verify short precedes long on each host, proxy variables were unset, `PYTHONPATH` points to `$WORK:$WORK/ext`, and `MEMDIO_ACCURACY_TOLERANCE=0.25` was explicit. Cross-check JSON `host`, `python`, and `semantic.python.n_memories` against the row. Verify `--roundtrips` from the launch command or log because `main` does not record the flag in JSON. The default `semantic.python.top_k` is `5`.
- [ ] Check SHA256 evidence for the staging inputs linked to the row. The approved runbook requires no per-report `.sha256` sidecar. If an archive digest was captured, compare it to the matching artifact and retain the original exit-code file.

## Apply the E3 = B rule to each row

- [ ] Verify exit exactly `1` from the run's own `exit_code.txt` and JSON `gate.passed` is the boolean `false`. The companion Markdown has `## Verdict: FAIL` and the same two failures as JSON.
- [ ] Verify every required `gate.checks` value is the JSON boolean `true`: `active_rust`, `tolerance_explicit`, `codec_measured`, `accuracy_python`, `accuracy_rust`, and `semantic_python_measured`. Verify `semantic_rust_measured` and `semantic_speedup` are both `false`, with `semantic.speedup` equal to `null`.
- [ ] Cross-check the raw inputs behind those checks. `backend.active` is `rust` and `backend.rust_active` is `true`. `tolerance.explicit` is `true` and `tolerance.value` is numeric `0.25`. Both `codec.python` and `codec.rust` have measured `mean_ms` and `wrong_fraction` at most `0.25 + 1e-9`, matching `evaluate_gate`'s numeric comparison. `semantic.python.available` is `true`, `semantic.python.mean_ms` is present and non-null, and `semantic.python.proxy` is explicitly `false`.
- [ ] Require exactly two entries in `gate.failures`, one of each below. The suffix of the first entry comes from `semantic.rust.reason`. The first line below is the literal expected output from the frozen harness when the native Rust semantic scan is absent. A different reason warrants checking the source, wheel, and original report before acceptance.

  ```text
  semantic: real Rust measurement missing (no Rust semantic scan exposed yet (crate implements codec only; a cosine_scan_top_k entry would be measured here))
  semantic speedup >= 1.3x: data missing
  ```

[Harness `evaluate_gate`, Markdown rendering, and `main`](../memdio-rs/bench/run_bench.py#L696) · `Approved non-zero exit rules` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#non-zero-exit-codes-cr-5`, transient session artifact)

## How to detect a false or relabeled PASS

- [ ] Check the exit-code sidecar first. Raw full-gate PASS requires exit `0` **and** `gate.passed=true` in the original JSON. Even that combination is unexpected under the frozen E3 = B procedure and does not meet this acceptance rule. Exit `1` paired with raw PASS in JSON, Markdown, logs, or the completion record is inconsistent. Keep the raw `false` and the E3 = B verdict as separate record fields.
- [ ] A missing, empty or malformed report fails for any exit. Exit `2` from backend loading or argument parsing, exit `1` from a traceback or incomplete process, and all other exit codes including command failures or signal exits (`126`, `127`, `137`, `143`, negative signal codes) fail. Inspect stdout/stderr and the run-specific completion evidence. An exit-only fallback file records a failed attempt and supplies no gate report.
- [ ] Compare the paired JSON and Markdown to the pull paths, invocation and timestamps. Investigate stale files, duplicated reports, a mismatched host or workload, or an output directory reused before the earlier run was archived. Markdown emits per-check `PASS` lines even when the raw verdict is `FAIL`. Require the document verdict and the full `gate` block to agree with the process exit.
- [ ] Reject a missing or false correctness check, a Python proxy, a different tolerance, any extra failure, or a substituted standalone codec/probe latency. An E3 = B acceptance claim carries no Rust semantic speedup claim. The four single-run timings are descriptive.

## Complete the record and verify cleanup

- [ ] Write the supervisor's result to `.cao-tasks/20261205-phase0-resume/e6-execution-result.md`. For each row record host/interpreter, workload, explicit tolerance, actual exit code, archive filenames, raw `gate.passed` verbatim, and the distinct E3 = B acceptance verdict. Record `$E6_ID` and reference the source MD5, tarball and wheel SHA256, and host preflight evidence. Record failed or incomplete rows as such. `Completion record` (`../.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md#completion-record`, transient session artifact)
- [ ] Verify all four report pairs and all four exit files were pulled and archived before host cleanup. Verify the existing artifacts were preserved and no credentials were printed or persisted.
- [ ] **Mac Mini:** `/tmp/e6mac` and `/tmp/e6inbox` removed, `ls "$WORK"` fails for the E6 workspace, no `run_bench` process remains, and `~/memdio` remains untouched by cleanup.
- [ ] **Agent37:** no E6 benchmark process remains. Verify deletion of the recorded `$E6_ID` with `DELETE /v1/instances/$E6_ID` returning `{"deleted":true}` and `GET /v1/instances/$E6_ID` returning HTTP `404`. If the collection endpoint is checked, verify only that `$E6_ID` is absent from `data`. `qolohnofwe` may remain pending user approval for its deletion.
- [ ] Verify operator staging and temporary extract/upload files were removed, including `/tmp/e6stage`. `Authoritative cleanup checklist §8` (`../.cao-tasks/20261205-phase0-resume/rebuild-readiness-checklist.md#8-cleanup-confirmations-after-each-hosts-runs`, transient session artifact)
