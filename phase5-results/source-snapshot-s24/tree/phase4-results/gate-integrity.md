# Phase 4 Gate Integrity — Phase 0 Frozen Gate JSONs + run_bench.py Pin

Date: 2026-12-12. Scope: read-only verification of the Phase 0 frozen gate artifacts and the harness pin. No gate JSON or harness file was modified.

## Hashes (computed 2026-12-12)

| File | sha256 | md5 | size (bytes) | Expected pin | Verdict |
|---|---|---|---|---|---|
| docs/releases/phase0/postfix-gate-mac-short.json | bae307fe3434030b7f306762c8092d42c1697e3b8e3d6634a5bfebb629c9b7ba | e90bb679615597781f961b0e2e8e4a6f | 2491 | sha256 pin (per snapshot) | MATCH |
| docs/releases/phase0/postfix-gate-mac-long.json | 616a8f9d8b86343ad36b2f067d0d1a353a08a703f47e6aade5e85c9c98fdc448 | 80dfd52fa3807eb3db4b25bd7b21595d | 2491 | sha256 pin (per snapshot) | MATCH |
| docs/releases/phase0/postfix-gate-a37-short.json | bf7375d31ac459b057c8d94ecf1c0087c2a8723c09012c0e70a631d86714c826 | fe328031e352e9a183bcfdcc9109faca | 2497 | sha256 pin (per snapshot) | MATCH |
| docs/releases/phase0/postfix-gate-a37-long.json | c7826e2f8f5c86d723c73d89aaf19a929939526bef8215904ea814d75c1acb54 | ad9602edf4be01e999cf04a7725195e8 | 2501 | sha256 pin (per snapshot) | MATCH |
| memdio-rs/bench/run_bench.py | 4d1573b1557cffc49689f04b996996507476c74ed5d21e5587e487f110c29913 | bd648092b2ddb460c0c6d392df47c6e6 | 45081 | md5 pin bd648092b2ddb460c0c6d392df47c6e6 | MATCH |

## Harness helper output (verbatim)

```
$ python3 -c 'import sys; sys.path.insert(0,"memdio-rs/bench"); import run_repeats as r; print(r.verify_run_bench_pin()); print(r.gate_integrity_snapshot("docs/releases/phase0"))'
None
{'artifacts': [{'file': 'docs/releases/phase0/postfix-gate-mac-short.json', 'bytes': 2491, 'sha256': 'bae307fe3434030b7f306762c8092d42c1697e3b8e3d6634a5bfebb629c9b7ba', 'gate_passed': False, 'exit_code': 1, 'matches_pin': True}, {'file': 'docs/releases/phase0/postfix-gate-mac-long.json', 'bytes': 2491, 'sha256': '616a8f9d8b86343ad36b2f067d0d1a353a08a703f47e6aade5e85c9c98fdc448', 'gate_passed': False, 'exit_code': 1, 'matches_pin': True}, {'file': 'docs/releases/phase0/postfix-gate-a37-short.json', 'bytes': 2497, 'sha256': 'bf7375d31ac459b057c8d94ecf1c0087c2a8723c09012c0e70a631d86714c826', 'gate_passed': False, 'exit_code': 1, 'matches_pin': True}, {'file': 'docs/releases/phase0/postfix-gate-a37-long.json', 'bytes': 2501, 'sha256': 'c7826e2f8f5c86d723c73d89aaf19a929939526bef8215904ea814d75c1acb54', 'gate_passed': False, 'exit_code': 1, 'matches_pin': True}], 'all_match': True}
```

Note: `verify_run_bench_pin()` returns `None` when the md5 pin matches (it only returns an error string on mismatch) — so the pin is verified, matching the documented `bd648092b2ddb460c0c6d392df47c6e6`.

## git state

`git log --oneline -5 -- docs/releases/phase0 memdio-rs/bench/run_bench.py`:

```
336714b docs(release): archive Phase 0 E6 evidence
6f7ba48 fix(lint): clean unused imports/assignments in new modules
16c6208 fix(bench): drop unused signal assignment
a015535 feat(bindings): add memdio_rs Rust crate + Python bindings, CI workflow, cross-language tests
```

`git status --short -- docs/releases/phase0 memdio-rs/bench/run_bench.py`: (empty — no uncommitted modifications)

## Verdict

PASS — all four frozen gate JSONs match their sha256 pins (`all_match: True`), run_bench.py matches its md5 pin exactly, and no uncommitted modifications exist on the pinned paths. `gate_passed: False` in the artifacts is the documented state (E6 exit code 1), not a hash/integrity failure.
