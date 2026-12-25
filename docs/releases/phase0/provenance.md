# Phase 0 E6 provenance and evidence checksums

Date: 2026-12-11
Scope: Phase 0 gate evidence for the `memdio 0.2.0` release candidate.
Contract: **E3 = B**, user-ratified (decisions D-007). The raw harness contract is preserved verbatim (exit 0 iff `gate.passed == true`); acceptance is the two-level rule: report written, exit exactly 1, all six correctness checks true, `semantic.python.proxy == false`, and `gate.failures` limited to the two deferred Rust-semantic items.

## Tested source and harness
- Source revision tested: `62096dd` (branch `phase0-ci-verify`), root commit of the candidate.
- Harness: `memdio-rs/bench/run_bench.py`, MD5 `bd648092b2ddb460c0c6d392df47c6e6`.
- CI at the tested Rust tip: GitHub Actions Rust workflow **12/12 green** at `6f7ba48`; the Python (pytest) workflow is **known red** at that tip (pre-existing dependency/API issues) and is not claimed green by this release.

## Hosts
- Mac Mini (macOS arm64), interpreter `Python 3.12.13`, venv at the existing checkout; workspace `/tmp/e6mac*` (removed after runs).
- Agent37 (Debian 12, glibc 2.36, x86_64), interpreter `Python 3.11.2`, isolated instance (created for the run, deleted afterwards).

## Staging integrity
- 18/18 gated-path MD5s matched the frozen manifest; 3/3 rebuilt-wheel SHA256s matched.
- Wheels (release assets, hashes verified on the operator host and on the hosts):
  - `memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl` — 291,390 B — `1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3`
  - `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl` — 329,668 B — `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2`
  - `memdio-0.2.0-py3-none-any.whl` — 61,538 B — `48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5`

## Runs (4/4 accepted under E3 = B)

| Run | Exit | gate.passed | Required checks | Deferred failures |
|---|---|---|---|---|
| mac-short (20/20) | 1 | false | 6/6 true | 2 (Rust semantic missing; speedup data missing) |
| mac-long (200/200) | 1 | false | 6/6 true | 2 (same) |
| a37-short (20/20) | 1 | false | 6/6 true | 2 (same) |
| a37-long (200/200) | 1 | false | 6/6 true | 2 (same) |

All runs used explicit `MEMDIO_ACCURACY_TOLERANCE=0.25`, `MEMDIO_USE_RUST` unset, proxy variables unset, and the Rust backend active. (Correction 2026-12-23: "Rust backend active" here came from the benchmark harness, which sets `MEMDIO_USE_RUST=1` around a direct `import memdio_rs._loader` and also imports `memdio_rs_native` directly; the `memdio` application opt-in is not wired into the CLI codec path.) `semantic.python.proxy = false` in every run. No run exited 2, no report is missing, and no run is relabeled as a raw PASS. (2026-12-25 addendum: the "not wired" statement above describes the 2026-12-22 benchmark run set and is no longer the current code state — as of the s71-era wire-in `MEMDIO_USE_RUST` is wired into memdio's MC3M codec path (signal encode and decode only, self-checked); see the `MEMDIO_USE_RUST` section of README.md and the "Rust opt-in wired into the MC3M codec path" section under Unreleased in CHANGELOG.md.)

## Archived files and checksums
| File | Bytes | SHA256 |
|---|---|---|
| postfix-gate-mac-short.json | 2491 | bae307fe3434030b7f306762c8092d42c1697e3b8e3d6634a5bfebb629c9b7ba |
| postfix-gate-mac-short.md | 2339 | 55442093d06d751f0b43a9e2552cfe5929477c7147caa2abec6f067e9ec83915 |
| postfix-gate-mac-long.json | 2491 | 616a8f9d8b86343ad36b2f067d0d1a353a08a703f47e6aade5e85c9c98fdc448 |
| postfix-gate-mac-long.md | 2340 | afc63db7ec2116912e40df47c135a428114f1b0ecc4f87398b7cdafb4353d72b |
| postfix-gate-a37-short.json | 2497 | bf7375d31ac459b057c8d94ecf1c0087c2a8723c09012c0e70a631d86714c826 |
| postfix-gate-a37-short.md | 2354 | 4dc5bca7f5878743ed34bcf538368c3b892fc820d26ca06bc1026706ed9468a3 |
| postfix-gate-a37-long.json | 2501 | c7826e2f8f5c86d723c73d89aaf19a929939526bef8215904ea814d75c1acb54 |
| postfix-gate-a37-long.md | 2356 | 33939d072b70e97497ce17c805de751d6bc09d5b77387a4c7bf64c02022e8304 |

## Cleanup evidence
- Mac: workspaces `/tmp/e6mac` and `/tmp/e6mac2`, transfer inboxes `/tmp/e6inbox` and `/tmp/e6inbox2`, and the operator staging dirs were removed; absence verified. No `run_bench` process remained; the existing checkout was not modified.
- Agent37: no benchmark process remained; instance deleted (`DELETE` -> `{"deleted":true}`, `GET` -> HTTP 404, instance list empty). No other instance was touched.
- Credentials were read at run time from the localhost env-server and never printed or persisted. No secrets are contained in this archive.

## Disclosed caveats
- Timing fields in the four reports are descriptive single-run values; they do not establish run-to-run variance and are not a speedup claim. Replication requires >= 5 alternating repeats with median/IQR (out of scope for Phase 0).
- The Rust semantic path is unimplemented in the frozen source, so the raw full gate cannot reach `gate.passed == true`; E3 = B is the user-approved Phase 0 contract.
- The first Mac archive was lost to a bad re-pull (zero-byte overwrite) and was re-materialized by an equivalent recovery run on the same frozen source; the hashes above are the recovered files. The Agent37 archive is the original pull.
- Python CI is red at the tested tip and is tracked as Phase 2 work; this release does not claim it green.
