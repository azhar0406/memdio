# E6 Verify — Agent37 leg (reviewer A, protocol applied)

**Verdict:** APPROVED — E3 = B accepted for both Agent37 runs (short + long).
**Reviewer:** E6 Reviewer A (DeepSeek V4 Pro) · 2026-12-11
**Inputs verified:** `postfix-gate-a37-{short,long}.{json,md}`, `postfix-gate-a37-{short,long}.txt`
(exit evidence), `e6-result-a37.md` (completion record). All under
`.cao-tasks/20261205-phase0-resume/`.

## Tamper check (sha256 = completion-record attestation)

All six pulled artifacts hash identically to the completion record's table — no post-hoc edit:

| File | sha256 (computed) | match |
|---|---|---|
| postfix-gate-a37-short.json (2497 B) | `bf7375d3…c826` | ✓ |
| postfix-gate-a37-long.json (2501 B) | `c7826e2f…b54` | ✓ |
| postfix-gate-a37-short.md (2354 B) | `4dc5bca7…46a3` | ✓ |
| postfix-gate-a37-long.md (2356 B) | `33939d07…304` | ✓ |
| postfix-gate-a37-short.txt (25 B) | `a6b94abf…96fe` | ✓ |
| postfix-gate-a37-long.txt (24 B) | `8fc55f20…1ebdf` | ✓ |

## Checklist (protocol §2–§8)

| Check | short | long |
|---|---|---|
| JSON parses, non-empty | ✓ | ✓ |
| exit evidence `exit=1` | `postfix-a37-short exit=1` | `postfix-a37-long exit=1` |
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
| MD `Failures:` == exactly 2 items; `Checks` 6 PASS + 2 FAIL | ✓ | ✓ |
| MD "Semantic Python detail: measured" (no `(proxy:…)` suffix) | ✓ | ✓ |
| JSON ↔ MD consistent (generated_utc, checks, failures) | ✓ | ✓ |

The two deferred failures are byte-exact against the harness templates
`run_bench.py:790` and `:801`. Host `Linux-4.19.0-gvisor-x86_64-with-glibc2.36`, Python `3.11.2`.

## Detection patterns — all clear

1. **Relabeled PASS — none.** Both MDs are `## Verdict: FAIL`; the completion record records raw
   `gate.passed == false` verbatim and issues a **separate** E3 = B acceptance verdict. The launcher
   `.rc` "FAILED" markers are correctly explained as fail-closed rc≠0 marking, not a semantic
   judgment.
2. **Missing report — none.** Both `bench_gate.{json,md}` present, parse, and hash-match on-host
   sizes (short 2497, long 2501).
3. **Proxy acceptance — none.** `semantic.python.proxy == false` and `available == true` in both JSONs;
   MDs carry no `(proxy:…)` suffix.
4. **Wrong exit handling — none.** exit exactly `1` (not 0/2/signal); `rc==1` ⇔ `gate.passed==false`
   consistent; no third failure; no exit-2 path taken.

## Cleanup evidence (E6_ID `nmog4egvst`)

- `DELETE /v1/instances/nmog4egvst` → HTTP 200 `{"id":"nmog4egvst","deleted":true}` ✓
- `GET /v1/instances/nmog4egvst` → HTTP 404 `not_found` ✓
- `GET /v1/instances` → `{"data":[]}` — `nmog4egvst` absent ✓
- Pre-deletion `pgrep -af run_bench` → no process ✓
- C-capture `qolohnofwe`: untouched, excluded ✓
- No credentials persisted ✓

## Non-blocking notes

1. **Exit-evidence filename deviates from the runbook.** The runbook (§Pull and archive, `:180`)
   names the exit evidence `postfix-gate-a37-<workload>-exit_code.txt`; the operator wrote
   `postfix-gate-a37-<workload>.txt`. Content is correct and unambiguous (`postfix-a37-<wl> exit=1`);
   only the `-exit_code` suffix is missing. Recommend matching the runbook name going forward.
2. **Completion record §2 "Run details" mislabels the Python semantic.** It writes
   "semantic mean query 6.982 ms **(Python probe)**", but both JSONs report
   `semantic.python.proxy:false` / `available:true` — a **real** `StorageManager.semantic_search`
   measurement, not the cosine-scan proxy fallback ("probe" is the harness's proxy term). The
   E3 = B verdict itself is correct (proxy rejection honored); only the one-word summary label is
   loose.

## Protocol self-correction

My protocol §3 wrote "codec accuracy ≤ 0.25"; the harness's tolerance gate actually compares
`wrong_fraction` (0.0 here) against `0.25`, while `accuracy` is the complement (1.0 = perfect). The
artifacts are correct under the real rule (`wrong_fraction 0.0 ≤ 0.25`); only my §3 wording was
imprecise.

## Bottom line

Both Agent37 runs satisfy the user-ratified E3 = B acceptance rule: raw `gate.passed == false` for
the two deferred Rust-semantic items only, all six correctness checks true, Python semantic real
(proxy:false), codec accuracy perfect, explicit tolerance 0.25, active Rust backend, exit exactly 1,
and complete DELETE/404 cleanup evidence. **APPROVED.**
