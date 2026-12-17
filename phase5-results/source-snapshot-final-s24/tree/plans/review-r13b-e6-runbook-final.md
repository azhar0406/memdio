# Review R13b — E6 execution runbook (second independent review, reviewer B)

**Verdict:** APPROVED
**Reviewer B (independent; different focus from reviewer A / r13a)** · 2026-12-11
**Subject:** `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` vs
`memdio-rs/bench/run_bench.py` and the secret-free helpers in `.cao-tasks/20261205-phase0-resume/`.
**Focus (not covered by r13a):** bash command validity, exact CLI flag names/defaults, output
paths, and cleanup/rollback failure branches.

## Baseline recorded (sha256 + bytes)

| File | Bytes | SHA256 |
|---|---|---|
| `.cao-tasks/20261205-phase0-resume/e6-execution-runbook.md` | **26,340** | `63b6de32c2c44b2b45841bba3d0b549c17d4b2270a90c15e57909b3f11efd7dd` |
| `memdio-rs/bench/run_bench.py` | 45,081 | `4d1573b1557cffc49689f04b996996507476c74ed5d21e5587e487f110c29913` |

(byte-identical to r13a's baseline; harness frozen.)

## 1. Bash command validity — PASS

`bash -n` on all **8** fenced `bash` blocks: all PASS.

| Block | Lines | `bash -n` |
|---|---|---|
| S2 Mac transfer | 23–31 | PASS |
| S2 Mac workspace | 35–48 | PASS |
| S3 A37 create/upload (incl. `up()`) | 52–81 | PASS |
| S3 A37 workspace | 85–98 | PASS |
| Mac gate | 112–127 | PASS |
| Mac exit-2 fallback | 131–134 | PASS |
| A37 gate | 142–157 | PASS |
| Pull/archive | 165–182 | PASS |

The `up()` helper (lines 64–74) uses bash-only constructs (`local`, process substitution
`< <(fold …)`) — valid under bash; `fold -w 48000` works on both BSD (operator host) and GNU fold;
`printf '%s' '$chunk'` is safe because base64 contains no quotes/`%`; newline stripping by
`read -r` is harmless since `base64 -d` ignores whitespace.

## 2. Exact CLI flag names / defaults — PASS

Runbook passes `--roundtrips`, `--semantic-memories`, `--out-dir` — all valid
(`run_bench.py:931,934,937`). `--semantic-top-k` is deliberately omitted → default `5`
(`:936`), matching checklist §4. `MEMDIO_ACCURACY_TOLERANCE=0.25` (`:115,145`) → `parse_tolerance`
returns `explicit: True` (`:674–687`); the ambient `MEMDIO_BENCH_ROUNTRIPS` default cannot alter
runs because `--roundtrips` is passed explicitly (`:931–933`). `unset MEMDIO_USE_RUST` is correct
hygiene — `_load_backend` sets/pops and restores it per call (`:162–187`).

## 3. Output paths — PASS

`--out-dir results/postfix-<host>-<workload>` is CWD-relative; both gate blocks run "From `$WORK`"
(`:110,:140`), so output lands at `$WORK/results/<run>/bench_gate.{json,md}` (`run_bench.py:983–988`).
`exit_code.txt` is a runbook-side artifact (`tee`, `:121,:126,:151,:156`), correctly separate from
the harness outputs. Pull paths (`:171,:178`) and archive names `postfix-gate-<host>-<workload>.*`
(`:172–173,:179–180`) match the required artifact set (`:190–193`) exactly. Helper interfaces match
usage: `pull_mac_file.py <path>` (1 arg), `pull_a37_file.py <iid> <path>` (2 args),
`mac_scp.py <local> <remote>` (2), `mac_ssh.py '<cmd>'` (1), `a37.py create --name …` / `exec IID -- …`.

## 4. Cleanup / rollback failure branches — PASS (with non-blocking notes)

Present and correctly ordered: staging mismatch → stop, no host touch (`:17`); transfer/upload
mismatch → re-transfer once, then stop (`:33,:83`); stale `$WORK` → fail-closed abort (`:39,:88`);
exit-`2`/crash (no out-dir) → executable `mkdir -p` + re-`tee` fallback, mark FAILED, no fabrication
(`:129–136,:159`); no-report pull → mark FAILED (`:184`); `qolohnofwe` excluded from deletion
(`:233,:100`); `DELETE → {"deleted":true}` AND `GET → 404`, `$E6_ID` absent from list `data`
(not `data:[]`) (`:232`).

## Non-blocking findings (robustness only; none affects correctness)

1. **Helper scripts do not propagate exit codes (medium).** `mac_ssh.py`, `mac_scp.py` (and
   `a37.py`, `pull_mac_file.py`, `pull_a37_file.py`) print `__EXIT__=…`/status but always
   `exit 0`. So the `set -euo pipefail` at the top of the staging blocks (`:23,:35,:52,:85`) does
   **not** mechanically stop on a failed transfer/upload/exec. Detection is manual — the SHA256
   comparison (`:30,:79`), the "compare EVERY line" instruction (`:29`), and the JSON-parses check
   (`:184`) — plus `tar` (`:41,:90`), a direct command that *does* abort under `set -e`. Pre-existing
   helper limitation, not a runbook defect; the manual hash comparison remains the authoritative
   integrity gate.
2. **`cd $WORK` is implicit (low).** The gate blocks (`:112–127,:142–157`) assume `$PWD == $WORK`
   per the "From `$WORK`" instruction (`:110,:140`) but never `cd`; the relative
   `memdio-rs/bench/run_bench.py` and relative `--out-dir` both depend on it. Minor; documented.
3. **`IID`/`$E6_ID` manual extraction (low).** `a37.py create` (`:55`) returns JSON; the operator
   must read the instance id and set `IID`, enforced by `IID=${IID:?...}` (`:56`). A failed create
   does not abort under `set -e` (a37.py exits 0 on a non-200 status) — caught by the manual id
   capture and the `${IID:?}` guard.
4. **`~/memdio untouched` wording (low).** `:231` states `~/memdio` untouched, but `:46` installs
   pip deps into `/Users/qoneqttesting/memdio/.venv` (via `$PY` at `:38`). Almost certainly means
   the *source checkout* is untouched (the venv is runtime state), but the wording is loose.
5. **Cleanup checks are verification-only (low).** `:229–234` states what must hold (DELETE/GET
   results) but defines no explicit rollback if a check fails; it correctly delegates authority to
   `rebuild-readiness-checklist.md` §8.

## Blockers

None. Bash is syntactically valid end-to-end, CLI flags and output paths are exact against the
frozen harness, and every failure branch is present (prose/manual where the helpers don't
propagate exit codes). The runbook is ready to execute under the user-ratified E3 = B contract.
