# Re-review R2 — Agent37 Phase 4 repeat runner

**Review date:** 2026-12-12
**Reviewer:** independent second review (subagent), read-only
**File:** `memdio-rs/bench/agent37_repeat_runner.sh`
**sha256 verified at start and end of review:** `48d7003288f76f9421a8b7953eae2b8416ca7328c478969534f3937714d4ea5e`
**Prior review:** `plans/review-phase4-a37-runner-20261212.md` (B1–B4)
**Verdict: APPROVED**

No blocking findings. Four non-blocking residual risks and the gate's availability handling are recorded in §4. I did **not** modify the runner, create/delete an instance, use credentials, or run a benchmark. All test code and fixtures live under `/tmp/r2-a37/`. The only repository file written is this report.

> Note: an earlier, stale `r2` draft was already present at this path. Its line references do not match this sha (e.g. it cites `runner:602` as a `cat-file` check, but line 602 is the Step-5 header; `runner:611` is `git checkout`, not the HEAD assertion). I overwrote it with this independently verified review. `shellcheck` is not installed on this host; validation used `bash -n` plus the stub harness below.

---

## 1. Requirement table (against the current sha)

| Item | Verdict | Evidence (runner line refs) and verification |
|---|---|---|
| **B1** create response parser: `201 {json}` one line **and** status-line+body | **PASS** | Capture: 515–516. Raw response kept out-of-band in a `chmod 600` file, not echoed: 517–523. Parser regex `\s*(\d{3})\s*(.*)\Z` with `re.S` accepts both `201 {json}` and `201\n{json}`: 531–536. Status must be 200/201: 537–539. |
| **B1** id capture conservative; `CREATED`/`TRACKED` correct | **PASS** | Candidate order `id → instance.id → instance.instance_id → data.id → data.instance_id → instance_id → uuid`: 548–559. 2xx-without-id aborts with `CREATED=1` and a recovery instruction naming `a37.py list` + delete-by-id: 567–570, 560–561. Non-2xx does not set `CREATED`: 571–574. `CREATED=1` on success: 575; `TRACKED=1` only after `track add` succeeds: 578–581. |
| **B1** EXIT trap deletes an untracked instance; track-add failure aborts and deletes | **PASS** | `track add` failure `die`s (578–580) with `CREATED=1`/`TRACKED=0`; cleanup deletes whenever `CREATED=1` and an id exists (374–381) and skips `track done` when `TRACKED=0` (387–394). Stub: track-add failure → `rc=1`, `CREATED=1`, recovery trap would delete `inst-777` (§3). |
| **B2** missing / non-integer `exit_code`/`exitCode` is a hard failure | **PASS** | `aexec_try` requires HTTP 200 (174–177), a JSON object (184–186), an `exit_code`/`exitCode` key (187–192), `int()` coercion (193–197), and `ec != 0` → fail (205–207). Stub: missing, `"abc"`, `500`, non-JSON, array, and nonzero all fail (§3). A numeric string `"0"` is accepted (benign; it is integer-valued). |
| **B2** remote exec/pull contract documented | **PASS** | Header 36–44: `a37.py exec` prints status line then indent=1 JSON; the pull helper reports neither status nor exit code, so pulls are gated by `test -f` + sha256. Matches `a37.py:112–115` and `pull_a37_file.py:5–6`. |
| **B2** `apull` cannot pass on empty/mismatched pull | **PASS** | `test -f` under an exit-code-gated exec (247); helper failure → `die` (248–249); `[ -s ]` rejects empty (250); sha256 compare (251–254). Stub: empty → `rc=1`; wrong sha → `rc=1`; helper failure → `rc=1`; match → `rc=0` (§3). |
| **B3** gate aborts on non-PASS status, `wrong_fraction > tolerance`, `decode_errors > 0`, `known_divergences`, `rounds_valid < 5` or `!= rounds_requested` | **PASS** | 268–270 (`status == COMPLETE`), 277–289 (per-side `status == PASS`, `decode_errors_total == 0`, numeric `wrong_fraction_max <= tolerance + 1e-9`), 290–291 (`known_divergences` empty), 292–297 (`rounds_valid >= 5`, `== rounds_requested`). Stub: every negative fixture aborts `rc=3`, valid `rc=0` (§3). |
| **B3** gate runs both remotely and locally | **PASS** | Remote: `parity_check_remote` 323–326, called per cell at 718. Local on the pulled copy: `parity_check_local` 320–322, called at 761–762. I executed the exact remote-quoting construction and the gate against a real harness summary: both PASS (§3). |
| **B3** field names match `run_repeats.py::aggregate` / `postfix-parity-v1` | **PASS** | `_accuracy_block` emits `tolerance`, `python`/`rust` (`status`, `wrong_fraction_max`, `decode_errors_total`), `known_divergences` (run_repeats.py:434–473); `_workload_block` emits `rounds_valid`/`rounds_requested`/`accuracy` (541–627); `status` (702–715); summary filename `postfix-parity-{host}.json` (1124); timing names `postfix-timing-{host}-{wl}-rNN.json` (1182, 1750–1751); manifest append (1108–1149). A real `run_repeats.py --dry-run` summary passed the gate unchanged (§3). |
| **B3** per-cell completeness gate | **PASS** | Every `r01..rNN` timing file present/non-empty, timing count ≥ rounds, `postfix-parity-summary.md` + `postfix-MANIFEST.txt` present/non-empty, manifest lines ≥ `rounds+2`: 298–314. Stub: missing r05 and short manifest both abort (§3). |
| **B4** cleanup fail-closed and idempotent | **PASS** | Single-run guard + `trap - EXIT INT TERM`: 330–334; trap installed at 435. Stub: preset `CLEANUP_DONE=1` returns 0 with no commands; SIGTERM ran cleanup exactly once with `rc=143` (§3). |
| **B4** kill/wait/verify remote processes before `rm -rf` | **PASS** | Reads pid files, `kill -TERM` (338–345), waits up to 60 s on `pgrep` (346–354), `pkill -KILL` fallback (351–353), `rm -rf` only in the “no process remains” branch (355–363), and re-checks each path (361–363). Stub: leftover process → `CLEANUP_FAIL` and `rc=1` (§3). |
| **B4** no `|| true` on critical paths; delete verified by 404; `track done` required; `cleanup check` must be CLEAN | **PASS** | `|| true` appears only on best-effort `cat`/`kill`/`pkill`/`chmod`/interruptible `sleep`: 342, 344, 352, 523, 699 — never on delete/verify/track/check. Delete then `get` must match `404*` (374–404); `track done` failure → `rc=1` (387–394); `cleanup check` must end in `CLEAN` (412–431). Stub: get 200 → `rc=1`; track-done failure → `rc=1`; DIRTY → `rc=1`; happy → `rc=0` (§3). |
| **B4** SIGTERM behavior | **PASS** | Interruptible `sleep 120 & wait $! || true` (698–700); SIGTERM at the wait reached cleanup, exit `143`, one cleanup run, and `SHOULD-NOT-PRINT` was never emitted (§3). |
| Portable md5 | **PASS** | `md5_stdin` (152–162), used at 474–475; `md5sum` preferred, `md5 -q` fallback, `127` if neither. Stub: matches `md5 -q` on this host (§3). |
| Timestamped PULL_DIR refusing non-empty target | **PASS** | Default `phase4-a37-artifacts-$(date +%Y%m%dT%H%M%S)` (108); non-empty target refused before `mkdir`/pull (744–747). Stub: empty → pass; populated → `die` (§3). |
| SIGPIPE removal | **PASS** | Step-4 poll uses a bash regex, no pipe into `grep`/`head` (592–599); `wait_cell` uses `aexec` + `case` (687–702). |
| Preserved pin / public clone / per-cell out / honest `not_controlled` | **PASS** | Local pin+md5: 472–478; clone cat-file → checkout → HEAD → harness md5: 605–619; re-check before each launch (666) and before bundling (733). Public clone default (95, 607). Per-cell `--out "$PWD/results/$wl"` (674–683, 728–729). `not_controlled` remains an honest harness limitation (run_repeats.py:686–694); the runner does not fabricate it. |

---

## 2. Method

- Verified the sha256 at the start and end of the review (unchanged).
- `bash -n` → rc 0. `shellcheck` unavailable on this host.
- `--dry-run --rev HEAD --rounds 5 --workload short` from `/tmp` → rc 0, 41 lines, no API contact.
- Stub harness under `/tmp/r2-a37/`: byte-identical code blocks extracted by line range from the runner (`create_parser.py` 526–561, `parity_gate.py` 260–318, `aexec_try_fn.sh` 166–209, `apull_fn.sh` 240–255, `cleanup_fn.sh` 327–434, `create_flow_body.sh` 515–581, `md5_fn.sh` 153–162, `pulldir_guard.sh` 744–747), driven by fake `a37.py`, `pull_a37_file.py`, and `cao-ctl`.
- Cross-checked the gate against a genuine `run_repeats.py --dry-run` summary (rounds 5, host a37, workload short) and against the real `_accuracy_block`/`_workload_block` field names.
- Checked the remote gate's single-quoted embedding by reconstructing the exact `aexec` command string and executing it.

---

## 3. Recorded stub outputs

### 3.1 Create parser (B1)

```
201 one-line id               rc=0 out=inst-123
status-line + body            rc=0 out=inst-456
201 data.id                   rc=0 out=inst-789
201 instance.id               rc=0 out=inst-abc
201 uuid                      rc=0 out=u-1
201 no id                     rc=4  FAIL: create 2xx response has no instance id
201 empty body                rc=4  FAIL: create 2xx response has no instance id
500 error                     rc=1  FAIL: create HTTP status 500 (body: {"error":"boom"})
no status line                rc=1  FAIL: create output has no leading HTTP status
200 + array body              rc=4  FAIL: create body is not a JSON object
multiple ids (request first)  rc=0  out=req-1        <-- see N4
200 with id                   rc=0  out=i-200
```

### 3.2 Create → track control flow (B1)

```
-- create ok, track ok       rc=0  calls: track add agent37 inst-777 ...
                                 TRAP: would delete id=[inst-777] CREATED=1
-- create ok, track FAILS    rc=1  ERROR: cao-ctl track add failed for inst-777; aborting — the EXIT trap deletes the instance
                                 TRAP: would delete id=[inst-777] CREATED=1
-- create 201 no id          rc=1  ERROR: ... raw response kept at .../p4r-create-response.PID.json — run 'a37.py list' and delete that instance by id
                                 TRAP: would delete id=[] CREATED=1
-- create 500                rc=1  ERROR: a37 create did not return a usable instance
                                 TRAP: would delete id=[] CREATED=0
-- create 200 array          rc=1  (2xx, no id) CREATED=1, recovery message
```

### 3.3 `aexec_try` (B2)

```
ok           rc=0 out=hello
ok_str_ec    rc=0 out=hello          (exit_code "0" accepted via int())
missing      rc=1 FAIL: exec response carries no exit_code/exitCode; refusing to treat a missing exit code as success
nonint       rc=1 FAIL: exec exit_code is not an integer: 'abc'
nonzero      rc=1 remote stderr: guard tripped / FAIL: remote exit_code=2
http500      rc=1 FAIL: exec HTTP status '500'
notjson      rc=1 FAIL: exec response is not JSON
array        rc=1 FAIL: exec response is not a JSON object
output_key   rc=0 out=via-output
```

### 3.4 `apull` (B2)

```
match          rc=0 size=10
wrong_sha      rc=1 ERROR: pull hash mismatch for /remote/bundle
empty          rc=1 ERROR: pull produced an empty file: /remote/bundle
empty_nosha    rc=1 ERROR: pull produced an empty file: /remote/bundle
pull_fail      rc=1 ERROR: pull failed: /remote/bundle
```

### 3.5 Parity + completeness gate (B3)

```
valid                rc=0 parity+completeness PASS short
status_insufficient  rc=3 status='INSUFFICIENT_N'
decode_err           rc=3 accuracy.python.decode_errors_total=1
wf_over              rc=3 accuracy.python.wrong_fraction_max=0.9 > tolerance 0.25
known_div            rc=3 accuracy.known_divergences=1
rounds4              rc=3 rounds_valid=4
rounds_mismatch      rc=3 rounds_valid=5 != rounds_requested=7
rust_unavail         rc=0 PASS                    <-- see N1
missing_timing       rc=3 missing timing ...-r05.json; timing files=4 < rounds=5
short_manifest       rc=3 manifest lines=3 < 7
no_tolerance         rc=0 PASS                    <-- see N2
wrong_workload       rc=3 missing workloads.long; missing timing ...-r01..r05
```

Real harness summary compatibility:

```
$ python3 run_repeats.py --dry-run --host a37 --workload short --rounds 5 --out /tmp/r2-a37/rr-out
[dry-run] rounds_valid=5/5 status=COMPLETE
$ python3 parity_gate.py /tmp/r2-a37/rr-out/postfix-parity-a37.json short 5 a37
parity+completeness PASS short   rc=0
```

Remote-embedding reconstruction (exact `aexec` command string, `bash -c`):

```
parity+completeness PASS short (/tmp/r2-a37/remote-work/results/short/postfix-parity-a37.json)  rc=0
```

### 3.6 Cleanup (B4)

```
A happy path            rc=0  calls: delete, get, track done, cleanup check; get=404; CLEAN
B remote proc remains   rc=1  CLEANUP_FAIL: remote benchmark process still running
C remote cleanup failed rc=1  CLEANUP_FAIL: remote scratch/process cleanup failed
D get still 200         rc=1  CLEANUP_FAIL: inst-1 still reachable after delete; no track done
E track done fails      rc=1  CLEANUP_FAIL: cao-ctl track done failed
F cleanup check DIRTY   rc=1  CLEANUP_FAIL: cao-ctl cleanup check is not CLEAN (last line: DIRTY)
G delete cmd fails      rc=1  CLEANUP_FAIL: delete command failed; still verifies GET
H idempotent guard      rc=0  returned immediately, no commands
I untracked instance    rc=0  delete + get; "no track record ... skipping track done"; CLEAN
J reused (CREATED=0)    rc=0  no delete; only cleanup check
K --keep                rc=0  no delete; only cleanup check
```

SIGTERM during the interruptible wait (real trap + extracted cleanup):

```
exit_rc=143
term.marker lines=1          (cleanup entered exactly once)
calls: a37 delete inst-term, a37 get inst-term, cao-ctl track done ..., cao-ctl cleanup check
stdout: (empty — "SHOULD-NOT-PRINT" never ran)
stderr: ok: no benchmark process remains / ... returns 404 ... / CLEAN
```

### 3.7 Misc

```
md5_portable_ok              (md5_stdin == md5 -q)
PULL_DIR empty   -> GUARD_PASSED
PULL_DIR full    -> ERROR: pull dir already exists and is non-empty ... (rc=1)
COMPOSED_CLEAN_PASS          (create ok + aexec ok + real gate + md5 + apull)
```

---

## 4. New-risk analysis (non-blocking)

**N1 — Parity gate ignores Rust availability (accepts a Rust-less cell).** `accuracy.rust.status` is `PASS` and its metrics are initialized to zero when the backend is unavailable (`run_repeats.py:434–473`), and the gate never consults `workloads.<wl>.codec.rust.available` (only 277–289). My `rust_unavail` fixture passed. This is consistent with the schema doc's “skip unavailable backend” rule, and the runner hard-requires the native `.so`/wheel earlier (631–640), so a Rust-less cell is unlikely — but a run where Rust never actually executed could still pass the accuracy gate. If the protocol claims Rust parity for the cell, add `codec.rust.available == true`. Not blocking because it is schema-consistent and earlier stage guards exist.

**N2 — Missing `tolerance` disables the `wrong_fraction` comparison.** `tol = acc.get("tolerance")`; if it is absent/non-numeric the `elif isinstance(tol, ...)` at 287 is skipped, so a high `wrong_fraction_max` with `status == PASS` passes (my `no_tolerance` fixture). Real `aggregate()` always emits a numeric tolerance (466), so this is a corrupted/partial-artifact risk; the strict reading would fail when tolerance is not numeric.

**N3 — Missing `rounds_requested` skips the equality check.** 296 only compares when `rr` is an `int`; otherwise a `rounds_valid >= 5` summary passes. Real `aggregate()` always emits `rounds_requested` (607), and the per-cell timing-file count (298–305) is a backstop against under-counted cells, so this is low risk.

**N4 — Create-id precedence can capture a non-instance id.** The parser takes top-level `d["id"]` before `instance.id`/`data.id` (548–559). My “multiple ids” fixture returned `req-1`. Existing `plans/phase3-remote-runbook-agent37.md:122` also uses `["id"]`, so the live API most likely returns the instance id directly; however, if a future response adds a request/job id at top level, the runner would track and later delete the wrong resource. Without a live create (not permitted here) this cannot be confirmed. Suggest preferring `instance.id`/`data.id`, or validating the captured id against `a37.py get` before tracking.

**N5 — Remote process verification depends on `pgrep`/`pkill`.** If either is absent, `pgrep ... >/dev/null 2>&1 || break` treats “command not found” as “no process”, then `rm -rf`s the workdir (346–360). The instance is deleted immediately afterwards, so the orphan window is small, but the “verify” step is then a false pass. Also, pid files are trusted; on a `--instance-id` reuse run a stale/reused PID could be `kill`ed. Recommend checking `command -v pgrep` and failing closed if absent.

**N6 — Reuse mode can kill another operator's benchmark.** With `--instance-id` (not recommended), cleanup will `pkill -KILL` any `run_repeats.py`/`run_bench.py` on that instance (351–353). This is intended on a dedicated instance but hazardous on a shared one. Documented, so non-blocking.

**N7 — `--keep`/reuse weaken the CLEAN requirement.** When `KEEP=1` or `CREATED=0`, a non-CLEAN `cleanup check` is only a warning and the exit stays 0 (418–419). Intentional per the comment; noted so it is not mistaken for a fail-closed path.

**N8 — 2xx-without-id leaks an instance.** `CREATED=1` is set with an empty `INSTANCE_ID` (567–570); cleanup gates deletion on a non-empty id (374), so the instance cannot be auto-deleted. The die message names the evidence file and the manual `a37.py list` recovery, so this is the best possible behavior without an id.

**N9 — Cleanup rc overwrite.** On a cleanup failure `rc=1` replaces an original harness `3/4/5` (367, 371, 381, 390, 401, 422). Diagnostics are still emitted; only the numeric code is flattened. Cosmetic.

**N10 — `cleanup check` parsing is last-line-strict.** `${out##*$'\n'}` + whitespace strip (415–417); a future trailing blank line would fail closed (safe, but a false abort). Acceptable.

No trap recursion, no double cleanup, and no critical path uses `|| true`; the SIGTERM test confirms the guard and prompt exit.

---

## 5. Scope statement

I did **not** modify `memdio-rs/bench/agent37_repeat_runner.sh` (sha256 `48d7003288f76f9421a8b7953eae2b8416ca7328c478969534f3937714d4ea5e`, unchanged from start to end of this review). I did not create or delete an Agent37 instance, did not use credentials, and did not run a benchmark. All test artifacts are under `/tmp/r2-a37/`; the only repository file written is this report.
