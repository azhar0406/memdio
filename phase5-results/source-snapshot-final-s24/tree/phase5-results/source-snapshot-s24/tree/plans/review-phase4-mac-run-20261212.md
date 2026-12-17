# P4-RV-MACRUNNER + ARTIFACTS — Phase 4 Mac runner and pulled-artifact review

Date: 2026-12-12 · Reviewer: R-MACRUNNER (independent) · Scope: `memdio-rs/bench/mac_repeat_runner.sh`
(390 lines, working tree == HEAD `ad91c42`) and the pulled tree `phase4-results/mac/`.
Method: full code read of every dispatch path; execution ONLY with `--dry-run` plus
authorization-refusal probes (no host contacted, no real run); artifact verification by
re-hashing and recomputing statistics from the pulled JSONs. No file was modified except
this review. English only. No commit/push.

## Verdict: CHANGES_REQUESTED

Part A (script fail-closed behaviour) is sound on the six core axes; the blocking items are
one script hardening gap that contradicts its own header, and three artifact-integrity /
provenance defects in the pulled tree. Numbered findings below carry file:line and a fix.

---

## Part A — script review (`memdio-rs/bench/mac_repeat_runner.sh`)

### A1. Authorization gate — PASS (verified by execution)
- Real mode refuses unless `PHASE4_AUTHORIZED=1` exactly (`:179`). Probed: unset → exit 1,
  `=0` → exit 1, `=true` → exit 1. No bypass: the gate precedes every remote dispatch
  (`rrun :103`, `rscript :112`, `push :125`, raw `ssh :344/:354`, cleanup `ssh :146`), and
  cleanup itself is gated on `DRY_RUN -eq 0 && STAGED -eq 1` (`:145`), so a refused run
  never touches the host.
- `--dry-run` executes nothing and contacts no host: every dispatch helper prints and
  returns 0 in dry-run (`:95–98`, `:104–107`, `:114–119`, `:127–132`); the pull block is
  inside `if [ "$DRY_RUN" -eq 0 ]` (`:343`); dry-run exits 0 at `:374` before the rc loop.
  Verified: dry-run output is 16 `+`-prefixed print lines and heredoc bodies only; no
  `p4r-local.*` dir created; no ssh/scp/git executed.

### A2. Pin integrity — PASS
- Resolved locally to a full SHA before any host contact (`:193–195`); harness presence at
  the pin checked locally (`:197`); `run_bench.py` md5 vs frozen pin checked locally (`:199–201`).
- On host: pin must exist in clone BEFORE checkout (`:233`, exit 2), HEAD == pin AFTER
  checkout (`:237–238`, exit 2), re-verified immediately before EACH cell launch
  (`:290`, exit 2), and again before bundling (`:342`). A moved HEAD aborts with exit 2,
  propagated by `set -euo pipefail` through the EXIT trap (`:142,:156`).

### A3. No secrets — PASS
- Clone URL is public HTTPS by default (`:56`); no credential is used or stored by the
  script. `ENV_TOKEN` appears only as an existence check (`:137`) and a redacted
  placeholder in dry-run print (`:130`). The password fallback helper `mac_scp.py` reads
  creds from the localhost env-server at runtime and redacts the password from output.
  No base64 of the tree anywhere; artifacts pulled by `ssh … cat` of a tar bundle, hashed
  on both sides (`:344–357`). Caveat: the header claim "does not accept a token in the
  URL" (`:28`) is not enforced — see finding 1.

### A4. Cleanup — PASS for the script's own paths, with two gaps (findings 4, 5)
- EXIT/INT/TERM trap (`:158`) removes all five fixed host paths
  `/tmp/p4r-{inbox,work,venv,logs,bundle.tar.gz}` (`:148`) and verifies each removal
  (`:149–151`), plus local `L_TMP` (`:155`), on success AND failure. Remote cleanup only
  runs if this invocation staged (`STAGED=1` after first remote write, `:213`).
- The real run's log shows all five `removed:` lines and `ok: no repeat process`.
- Gaps: cleanup failure does not change the exit code (finding 4); a timed-out cell's
  detached harness is never killed (finding 5). Indirect create-only writes outside /tmp
  are listed under "Outside-/tmp impact" below.

### A5. Quoting / injection — one operator-input gap (finding 1), rest sound
- Trusted interpolations only: `PIN` (hex SHA from git), `HARNESS_MD5` (hex constant),
  `R_*` (fixed constants), `wl` (loop over `short|long`), `ROUNDS` (digits-only validated
  `:175`, floor ≥5 `:176`). All remote expansions are double-quoted; local helpers use
  `"$@"` / `%q`. Wheel glob and push dst are quoted (`:215–217`).
- `REPO_URL` is interpolated single-quoted into the remote heredoc (`:224`) with no
  validation: a URL containing `'` breaks out and would execute arbitrary commands on the
  host in real mode (demonstrated in dry-run print only). Operator-supplied, but it
  contradicts the header's safety claims. Finding 1.

### A6. Exit codes — PASS as documented, one contract gap (finding 4)
- 0 ok/dry-run; 1 usage/precondition (`die :90`); 2 integrity (remote heredoc exits 2 →
  ssh rc 2 → `set -e` → trap preserves rc); harness 3/4/5 read from host rc files and
  returned as-is (`:381–390`); missing rc file → `MISSING` → RC=1 (`:384`); vanished
  process → exit 1 (`:318`); timeout → exit 1 (`:321`); missing wheel dir → exit 1
  (`:216`, probed); missing runner at pin → exit 1 (`:198`); hash mismatch → exit 2
  (`:238,:244`) or exit 1 on pull mismatch (`:351,:357`). Header documents cleanup
  failure → exit 1, but the trap never sets it (finding 4).

### Outside-/tmp impact — explicit answer
**The script can never delete or overwrite anything on the Mac Mini outside /tmp.**
Every `rm` target is a fixed `/tmp/p4r-*` constant or the PID-suffixed local `L_TMP`
(`:148,:155,:226,:342`); there is no variable-driven remote deletion. `~/memdio/.venv` is
only READ as the venv base interpreter (`:248–249`); the throwaway venv, clone, logs,
attestation and bundle all live under /tmp. Indirect CREATE-only writes outside /tmp do
occur and are not cleaned: (a) `run_bench.py:550` `tempfile.mkdtemp(prefix="memdio-bench-semantic-")`
lands in the host TMPDIR (`/var/folders/…/T` on macOS) and is never removed (no `rmtree`
in `run_bench.py`); (b) fastembed model cache and pip cache under host TMPDIR /
`~/Library/Caches`. These create new cache/temp files; they never touch existing user
data. See finding 6.

---

## Part B — pulled artifacts (`phase4-results/mac/`)

Tree state reviewed: per-cell layout after decision A (vote v1797077669, 9-1):
`results/short/` (re-run 12:21Z), `results/long/` (original 12:03Z),
`archive-pre-rerun-20261212/` (original short timing JSONs + raw dirs + combined manifest),
top-level `.bench-host-ok.json` (re-run attestation), `COMMAND.txt`, `SHA256SUMS`,
`results/long/RELOCATION.md`.

### B1. What verifies clean
- **Timing JSON identity**: all 10 files' `host_alias`/`workload`/`round` match their
  filenames; all `valid:true`, `attempt:1`, `exit_code:1` (E3=B contract); each
  `gate_snapshot` is byte-identical to its `raw-*/bench_gate.json` (verbatim, no keys
  added/removed); raw gates all `passed:false` as expected under scope B.
- **Statistics recomputation** (from the 5 timing JSONs per cell, median + type-7 IQR):
  codec python/rust `median_ms`, IQR endpoints, `speedup_median` (ratio of medians),
  `speedup_median_of_rounds` (median of ratios), semantic python `median_ms` — ALL match
  the parity JSON to <1e-9 for both cells. The two speedup numbers are different
  statistics, both recorded (consistent with `phase4-results/speedup-discrepancy.md`).
- **Short MANIFEST**: 7/7 rows hash+size OK; `verify_manifest.py --root phase4-results/mac`
  exits 0.
- **Summary numbers**: every Results-table row (n, total_ops, median) and the Speedup line
  match the parity JSON at the renderer's `%.6g` precision (`run_repeats.py:1537`). No
  overstatement: `semantic_1_3x` WITHDRAWN_SCOPE_B (D-007), `codec_speedup`
  `assertable:false`, gate values labelled descriptive single-run, order deviation
  disclosed, n=5 stated per row.
- **SHA256SUMS**: all 37 listed files verify OK (coverage gap: finding 8).
- **Gate integrity**: four gate JSON sha256s and `run_bench.py` md5 match the frozen pins
  (`phase4-results/gate-integrity.md`, re-confirmed in runner log and every timing JSON).
- **Archive**: the 14-line pre-rerun combined manifest matches the archived short timing
  files and the long files (12/14 rows; the 2 short summary rows reference the overwritten
  originals — historical collision damage, superseded by the authorized re-run under
  decision A; the original short aggregate/summary are unrecoverable, noted not blocked).
- **Rounds**: 5 requested / 5 valid per cell meets the protocol floor (≥5);
  `claim_eligible:true` is correct. `instance_nonce:null` for mac is protocol-correct
  (`phase4-repeat-protocol.md:567`).

### B2. Blocking artifact defects
- **Long MANIFEST fails automated verification** (finding 2): paths lack the `long/`
  component; `verify_manifest.py` exits 2, 7/7 "missing file". `RELOCATION.md` documents
  the mapping and re-verifies hashes by hand, but the committed manifest is still
  machine-unverifiable, and the long parity JSON's `artifacts[]` carries the same stale
  paths.
- **Wheel provenance does not match the frozen pins and is mislabeled** (finding 3):
  the run used `884b3881…` (native) / `5d08acd3…` (pure); `postfix-SOURCE_HASHES.txt` pins
  `1b9f8aba…` / `48e58543…`. The pure wheel is the `dist/` BUILT-UNVERIFIED build that
  `plans/phase3-wheel-evidence-inventory.md:82,123` explicitly warns must not be conflated
  with the release pure wheel; it is never imported on the host (PYTHONPATH=$WORK:$WORK/ext
  imports the cloned source), so `environment.wheel_sha256.memdio` identifies bytes that
  never executed. `COMMAND.txt` calls these "frozen wheels" — they are not the frozen ones.

---

## Numbered findings (blocking unless marked minor)

1. **[BLOCKING] `mac_repeat_runner.sh:224` (+`:65,:167`) — `REPO_URL` interpolated into
   the remote heredoc unvalidated.** A single quote in `--repo-url`/`PHASE4_REPO_URL`
   breaks out of `REPO_URL='…'` and executes arbitrary commands on the host in real mode;
   a token-bearing URL is also accepted despite the header claim at `:27–28`.
   Fix: validate before staging — require `https://` (or `git@`-free public https), reject
   any `'`, `"`, backtick, `$`, whitespace, and `@` userinfo; e.g.
   `case "$REPO_URL" in https://github.com/*) ;; *) die "repo URL must be public https GitHub URL";; esac`
   plus a metacharacter reject. Pass the URL via `bash -s` argv or env instead of heredoc
   interpolation if arbitrary URLs must stay supported.

2. **[BLOCKING] `phase4-results/mac/results/long/postfix-MANIFEST.txt:1–7` and
   `results/long/postfix-parity-mac.json` `artifacts[]` — stale pre-relocation paths.**
   `verify_manifest.py --manifest …/long/postfix-MANIFEST.txt --root phase4-results/mac`
   exits 2 (7/7 missing). Fix without touching measured bytes: add a machine-readable
   relocation map (e.g. `RELOCATION.json` old→new path pairs) and teach `verify_manifest.py`
   a `--relocation` option, OR re-run the long cell under the fixed runner so it emits
   `results/long/…` paths natively (preferred: one session, one attestation, native
   manifest). Until then the long cell cannot pass the automated manifest gate.

3. **[BLOCKING] Wheel pin enforcement absent + provenance mislabel.**
   `mac_repeat_runner.sh:214–219,:257–265` pushes whatever wheels are in `PHASE4_WHEEL_DIR`
   and only PRINTS `shasum` (`:260`); no comparison to the frozen pins anywhere in the
   script (contrast `agent37_repeat_runner.sh:97–98,:295–298,:376–377` which hardcodes and
   verifies both pins locally and on host). The harness cross-check
   (`run_repeats.py:1006–1024,:1056–1064`) is silently skipped because
   `postfix-SOURCE_HASHES.txt` is gitignored and never staged into the clone. Result: the
   authorized run executed with non-frozen wheels and recorded
   `wheel_sha256.memdio=5d08acd3…` for a pure wheel that was never imported (executed
   Python = clone at `ba45d23`, which includes the `0c4d921` recall fix absent from that
   wheel). Mitigating facts verified: the native wheel was rebuilt from Rust sources whose
   MD5s match the freeze pins at `ba45d23`, and the measured Python paths
   (`store`, `semantic_search`, `_embed`, `_get_embedder`, `multichannel.py`) are
   byte-identical to the freeze — so the measurements themselves are not invalidated, but
   the provenance record is wrong and the integrity gate failed open.
   Fix: (a) hardcode the two frozen sha256 pins in the mac runner and verify locally before
   push AND on host after push (mirror the a37 runner), dying on mismatch; (b) stage
   `postfix-SOURCE_HASHES.txt` into `$WORK` so the harness VC-8 cross-check is evaluable;
   (c) for the already-pulled tree, either re-run both cells with the frozen wheels
   (`postfix-mac-wheel-artifact/` + `postfix-pure-wheel-artifact/`, hashes verified present
   locally) or record a USER decision authorizing the rebuilt-wheel substitution and
   correct `COMMAND.txt`'s "frozen wheels" wording plus the `wheel_sha256.memdio`
   provenance note (executed Python = pinned clone, not the staged pure wheel).

4. **[minor] `mac_repeat_runner.sh:146–156` — cleanup failure does not yield exit 1.**
   Header `:50` promises "1 … cleanup failure"; the trap echoes `CLEANUP_FAIL:` but keeps
   the original rc (`|| true`, `exit "$rc"`). Fix: capture the remote cleanup output, and
   if any `CLEANUP_FAIL` line appears and rc==0, exit 1 (never mask a non-zero original rc).

5. **[minor] `mac_repeat_runner.sh:311–325,:148` — timeout/failure leaves the detached
   harness running.** `wait_cell` dies on timeout but nothing kills the pid in
   `$R_LOGS/repeats-mac-$wl.pid`; cleanup then `rm -rf`s its workdir, and a later run's
   staging `rm -rf "$WORK"` (`:226`) can race an orphan. Fix: on timeout/GONE_NO_RC, send
   `kill` (then `kill -9` after grace) to the recorded pid over ssh before cleanup, and
   have cleanup refuse to remove `p4r-work` while `pgrep run_repeats` matches (report instead).

6. **[minor] Host temp leakage outside /tmp: `run_bench.py:550` mkdtemp dirs are never
   removed** (no `rmtree`; `finally` only closes the store), landing in macOS host TMPDIR
   (`/var/folders/…/T`), plus fastembed/pip caches. Create-only, never deletes/overwrites
   user data, but contradicts the spirit of "removes every path it created". Fix: set
   `TMPDIR=/tmp/p4r-logs/tmp` (created/removed by the runner) for the harness launch so
   all temp lands under the cleaned /tmp tree, and/or add `shutil.rmtree(tmp)` in
   `run_bench.py`'s finally (harness change — needs its own review gate).

7. **[minor] `mac_repeat_runner.sh:138` + `mac_scp.py:57–58` — password-push fallback
   reports false success.** `mac_scp.py` prints `__EXIT__=<ec>` but always exits 0; the
   runner does not parse it, so a failed scp under `set -e` looks successful. Downstream
   checks (native-wheel presence `:262`, harness `WHEEL_SET_MISSING`) still fail closed,
   so this is not a safety hole. Fix: `sys.exit(p.returncode)` in `mac_scp.py` (helper
   change) or parse `__EXIT__` in `push()`. Also note the helper's
   `StrictHostKeyChecking=no` (MITM surface on password auth) — prefer key auth, which the
   runner already tries first.

8. **[minor] `phase4-results/mac/SHA256SUMS` covers only 37 of 56 files.** Uncovered:
   `.bench-host-ok.json` (both current and archived), `COMMAND.txt`, and all 18 archive
   files (`results/long/RELOCATION.md` was added at 19:28 and verifies OK). The
   attestation is the session-binding evidence and should be hashed. Fix: regenerate
   SHA256SUMS over the whole tree (excluding SHA256SUMS itself).

9. **[minor] `mac_repeat_runner.sh:291` unsets 6 proxy vars but not `NO_PROXY`/`no_proxy`.**
   The harness `PROXY_VARS` (`run_repeats.py:128–131`) includes `NO_PROXY`; if set on the
   host, preflight aborts (fail-closed, correct) but the runner's unset list is incomplete
   relative to protocol §4.4. Fix: add `NO_PROXY no_proxy` to the unset line.

## Non-blocking observations
- Two sessions in one tree: long cell ran under attestation nonce `ce26e5c1…` (12:01Z,
  preserved only in `archive-pre-rerun-20261212/.bench-host-ok.json`), short re-run under
  `a07687b3…` (12:21Z, top-level). Same host, pin, wheels, interpreter. `COMMAND.txt`
  documents the split; acceptable under decision A, but a native long re-run (finding 2)
  would restore one-session-one-attestation cleanliness.
- Summary numeric rows carry n per row and host+wheel in the Header, not per statement;
  the downstream claims tool (`results_to_claims.py`, see `claimstool-fix.md`) emits
  n+host+wheel per claim, satisfying the exit-audit attribution rule at the claim layer.
- `PHASE4_TIMEOUT` is not validated as an integer (`:68,:321`); a non-numeric value makes
  `[ "$waited" -lt … ]` error out under `set -e` (fail-closed, ugly). Optional hardening.
- Wheels are pushed before the clone/pin checks (`:214–219` precedes `:221`); a pin failure
  still cleans the inbox via the trap. Acceptable; ordering could move push after staging.

## Evidence commands (all read-only or --dry-run)
- `bash -n mac_repeat_runner.sh` → OK; dry-runs (`--workload both|short`, bad wheel dir,
  refusal variants) → expected exits 0/1, no host contact, no local temp left.
- `verify_manifest.py` short → exit 0 (7 OK); long → exit 2 (7 missing).
- `shasum -a 256 -c SHA256SUMS` → 37/37 OK.
- Python recomputation of medians/IQR/speedups from timing JSONs → all match parity JSONs;
  `gate_snapshot == raw bench_gate.json` for all 10 rounds.
- Freeze-pin comparison: Rust source MD5s at `ba45d23` match `postfix-SOURCE_HASHES.txt`;
  measured Python functions byte-identical to freeze; wheel hashes differ from pins.

**Bottom line:** the runner is fail-closed on authorization, pin integrity, secrets, and
its own /tmp cleanup, and it cannot delete or overwrite anything outside /tmp on the Mac.
Fix findings 1–3 (URL validation, long-manifest verifiability, wheel-pin enforcement +
provenance correction) before the next real run; minors 4–9 are hardening/hygiene.