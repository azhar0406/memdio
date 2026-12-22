# E6 Verify — Mac Mini leg (reviewer A, protocol applied)

**Verdict:** APPROVED — E3 = B accepted for both Mac runs (short + long).
**Reviewer:** E6 Reviewer A (DeepSeek V4 Pro) · 2026-12-11
**Inputs verified:** `postfix-gate-mac-{short,long}.{json,md,txt}` (exit evidence),
`e6-result-mac.md`, and `e6-execution-result.md` §2 (completion record). Under
`.cao-tasks/20261205-phase0-resume/`.

## Tamper check (sha256 = completion-record attestation)

All six pulled artifacts hash identically to `e6-result-mac.md`'s table — no post-hoc edit:

| File | Bytes | sha256 (computed) | match |
|---|---|---|---|
| postfix-gate-mac-short.json | 2490 | `da78dcbc…157c` | ✓ |
| postfix-gate-mac-short.md | 2339 | `652c6f7c…2b3f` | ✓ |
| postfix-gate-mac-short.txt | 25 | `f1eb1877…6c7f` | ✓ |
| postfix-gate-mac-long.json | 2488 | `4fe526c4…6ab3` | ✓ |
| postfix-gate-mac-long.md | 2340 | `4efbb978…63f5` | ✓ |
| postfix-gate-mac-long.txt | 24 | `fa7ecf42…7c4e` | ✓ |

## Checklist (protocol §2–§8)

| Check | short | long |
|---|---|---|
| JSON parses, non-empty | ✓ | ✓ |
| exit evidence `exit=1` | `postfix-mac-short exit=1` | `postfix-mac-long exit=1` |
| `gate.passed == false` (raw) | ✓ | ✓ |
| 6 correctness checks `true` | ✓ | ✓ |
| `semantic_rust_measured` + `semantic_speedup` `false` | ✓ | ✓ |
| `gate.failures` == exactly the 2 deferred strings | ✓ | ✓ |
| `backend.active=="rust"`, `rust_active:true` | ✓ | ✓ |
| `tolerance.explicit:true`, `value:0.25` | ✓ | ✓ |
| `semantic.python.proxy:false`, `available:true` | ✓ | ✓ |
| `semantic.rust.available:false`, `proxy:false` | ✓ | ✓ |
| `required_speedup:1.3` | ✓ | ✓ |
| codec `mean_ms` floats, `wrong_fraction:0.0` ≤ 0.25 | ✓ | ✓ |
| MD `## Verdict: FAIL` (no relabeled PASS) | ✓ | ✓ |
| MD `Failures:` == exactly 2; `Checks` 6 PASS + 2 FAIL | ✓ | ✓ |
| MD "Semantic Python detail: measured" (no proxy suffix) | ✓ | ✓ |
| JSON ↔ MD consistent | ✓ | ✓ |

Host `macOS-26.5-arm64-arm-64bit`, Python `3.12.13` (cp312). Deferred failures byte-exact vs
`run_bench.py:790`/`:801`.

## Detection patterns — all clear

1. **Relabeled PASS — none.** Both MDs are `## Verdict: FAIL`; completion record §2 records raw
   `gate.passed == false` and issues a **separate** E3 = B "ACCEPTED" verdict. §5's "E6 = PASSED
   under the E3 = B gate contract" is explicitly qualified — "raw full-gate PASS remains
   unavailable until a real Rust semantic path exists" — the runbook's own two-level framing, not a
   relabel.
2. **Missing report — none.** All four `bench_gate.{json,md}` present, parse, hash-match.
3. **Proxy acceptance — none.** `semantic.python.proxy == false`, `available == true`; MD carries no
   `(proxy:…)` suffix.
4. **Wrong exit handling — none.** exit exactly `1`; `rc==1` ⇔ `gate.passed==false`; no third
   failure; no exit-2/crash.

## Staging / provenance integrity (cross-check)

- cp312 wheel sha256 `1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3` = frozen
  manifest value (`postfix-SOURCE_HASHES.txt`). ✓
- pure py3 wheel `48e58543…3df5` = frozen value. ✓
- 18/18 gated-path MD5s verified (`plans/e6-staging-integrity.md`, PASS); HEAD-pin waiver for
  `62096dd` applied; tarball `a8a63a53…e7e4` (135,834 B) verified on-host. ✓
- Harness frozen: `run_bench.py` MD5 `bd648092b2ddb460c0c6d392df47c6e6` (completion record §1). ✓

## Cleanup evidence

- `rm -rf /tmp/e6mac` → `ls /tmp/e6mac` = "No such file or directory" ✓
- No `run_bench` process remains (`ps`/`pgrep` empty) ✓
- `~/memdio` git checkout untouched ✓
- No credentials printed or persisted ✓

## Deviations (non-blocking, documented)

1. **Pull + cleanup by supervisor.** `e6-result-mac.md` records that the artifact pull and cleanup
   were executed by the supervisor after the assigned worker stopped responding; the two runs
   themselves were executed by the worker under the frozen runbook. Artifacts are independently
   hash-verified here, so no integrity impact.
2. **Exit-evidence filename.** `postfix-gate-mac-<run>.txt` (archive naming choice; the runbook's
   `-exit_code.txt` suffix is elided). Content unambiguous (`postfix-mac-<run> exit=1`).

## Bottom line

Both Mac runs satisfy the user-ratified E3 = B acceptance rule: raw `gate.passed == false` for the
two deferred Rust-semantic items only, all six correctness checks true, Python semantic real
(proxy:false), codec accuracy perfect, explicit tolerance 0.25, active Rust backend, exit exactly 1,
full hash-match against the frozen wheels, and complete cleanup evidence. **APPROVED.**
