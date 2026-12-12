CHANGES_REQUESTED

# Review — `plans/phase3-remote-runbook-mac.md` (D-7 Mac Mini build runbook)

**Reviewer:** independent read-only review, 2026-12-12
**Reviewed file:** `plans/phase3-remote-runbook-mac.md` (585 lines, unmodified by this review)
**Method:** read-only. No file edited, no SSH issued, no build run, no host contacted. Every check below
was done against the local checkout, the helper scripts in `.cao-tasks/20261205-phase0-resume/`, and the
archived E4/E6 evidence.

## Verdict

**CHANGES_REQUESTED** — four defects must be fixed before the supervisor may ask the user to authorize
execution (items 1–4). The document's authorization framing is correct and needs no change: it never
claims or implies a build is allowed, and it does not involve Agent37.

## What I verified independently and accept

These are the load-bearing facts; I recomputed the ones that are locally recomputable and they are exact.

- **Tarball hash and size** (`L176`–`L186`): `git archive --format=tar v0.2.0 | gzip -n | shasum -a 256`
  gives `9731fa04258d1d0fd9926159af14f9aff7399cac53cefd20dfe18af2d4015119`, 333518 bytes. Matches.
- **Tag/commit pin** (`L174`–`L175`): `v0.2.0^{commit}` is `b2467acacb42c05c4db637a75cd5ad9ef7b521b9`,
  annotated tag object `2e64101f8aee52457fc71c81962aa1258fa443c4`. Matches.
- **MD5 freeze table** (`L245`–`L255`): all eleven `git show v0.2.0:<path> | md5 -q` values reproduce
  byte-for-byte, including `_loader.py` `0c5665b9…` and `__init__.py` `132eb58e…` that `L233`–`L235`
  explains diverge from the E4 manifest. The divergence explanation is correct.
- **Wheel identity** (`L321`, `L335`): `memdio-rs/Cargo.toml` is `name = "memdio-rs"`, `version = "0.1.0"`,
  `[lib] name = "memdio_rs_native"`, `crate-type = ["cdylib", "rlib"]`; `lib.rs` `#[pymodule]` is
  `memdio_rs_native`. So `memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl` with one
  `memdio_rs_native/*.cpython-312-darwin.so` (`L368`–`L369`) is the right expectation.
- **Smoke API and 21120** (`L416`–`L419`, `L426`): `encode_to_signal_py` / `decode_from_signal_py` exist at
  `memdio-rs/src/lib.rs:633`/`:641`, and `21120` is corroborated by `e4-mac-leg-result.md:57` and
  `e4-host-validation-review.md:28`. The `L426`–`L428` caveat that a changed API needs a new receipt is
  the right guard.
- **Companion links** (`L25`–`L29`): all five targets exist on disk.
- **Evidence directory** (`L524`): `.cao-tasks/20261205-phase0-resume/phase3-mac-wheel-artifact/` does not
  exist yet, so the "fresh directory, never reuse E4/E6" rule at `L521` is satisfiable.
- **ABI policy** (`L45`–`L46`): one cell `cp312-cp312-macosx_11_0_arm64` agrees with
  `plans/phase3-wheel-matrix.md:12`; `L557` correctly says a green build proves one of eight CI cells, not
  the matrix.
- **No unauthorized build, no Agent37** (`L3`–`L6`, `L8`–`L17`, `L33`–`L37`, `L112`–`L115`, `L266`–`L268`,
  `L487`–`L488`, `L580`–`L585`): the gate is stated at every section boundary, `L10`–`L12` and `L583`–
  `L585` explicitly deny Agent37 creation, and the document contains no create/start/delete instance
  command, no benchmark, no gate run, and no CI dispatch. This part is clean and should be preserved
  verbatim through any edit.
- **`mac_scp.py` is push-only** (`L435`–`L438`): correct. `.cao-tasks/20261205-phase0-resume/mac_scp.py:34`
  is a single `spawn scp … $env(LOCAL) {user}@{host}:$env(REMOTE)`, password-only, with no direction flag.
  The §7 finding and the choice of key-based `cat` as the primary pull (`L442`–`L454`) are right.
- **`--compatibility` omitted** (`L319`–`L320`): correct for this cell. `--compatibility` governs the Linux
  manylinux/musllinux policy; on macOS the floor comes from `MACOSX_DEPLOYMENT_TARGET`, so the plain
  invocation matches the E4-verified macOS build (`e4-wheel-rebuild-runbook.md:131`) and differs
  deliberately from the Linux leg of that same runbook. See item 5 for the missing rationale.

## Blocking items

1. **`L357` + `L412`: the Python fallback writes into `~/memdio/.venv`, which `L429` and `L571` forbid.**
   §6 sets `PY=/tmp/macp3venv/bin/python; [ -x "$PY" ] || PY="$HOME/memdio/.venv/bin/python"` (`L357`) and
   then runs `pip install --no-deps --force-reinstall "$W"` (`L412`). If §5 Step 2 failed and the fallback
   is in force, that install mutates the existing checkout venv — the exact act that stop condition 9
   (`L571`) says must halt the run, and that the note at `L429` ("`~/memdio/.venv` is untouched") promises
   does not happen. In §5 Step 3 the same fallback is harmless (build only, no install); in §6 it is not.
   Fix: restrict the fallback to a path outside the checkout (`/tmp/macp3venv2`, or
   `python -m venv --without-pip` + `PYTHONPATH` import), or make §6 Step 5 re-create a throwaway venv and
   `exit 1` if it cannot, and delete the `~/memdio/.venv` alternative from `L357` entirely.

2. **`L104`–`L108`, `L209`–`L210`, `L466`–`L468`: the documented helper timeouts are wrong, and the wrong
   number is used to justify the transport choice.** Three distinct caps are conflated:
   - `mac_ssh.py` has `subprocess.run(..., timeout=600)` (`mac_ssh.py:53`) but its expect script sets
     `set timeout 40` (`mac_ssh.py:35`). `L104` cites only the 600 s figure. The 40 s per-response timeout is
     the operative limit: a command that produces no output for 40 s returns `TIMEOUT` / exit 124 long
     before 600 s. That is more likely to bite a quiet `pip install` or a `cargo` step than the total cap,
     and `L102`–`L103` tells the reader to treat that exit as failure without saying where it comes from.
   - `mac_scp.py:51` is `timeout=320` but its expect script is `set timeout 300` (`mac_scp.py:33`), so the
     effective cap is 300 s, not the "320 s cap" at `L210`.
   - `pull_mac_file.py:3` passes its own `timeout=120` to the `mac_ssh.py` subprocess, so the §7 fallback
     pull is capped at **120 s**, not the "`mac_ssh.py` caps at 600 s" stated at `L468`. 389 KB of base64
     should fit in 120 s, but the sentence as written misstates the bound that governs the step.
   Fix: cite each cap from the file that actually imposes it (`mac_ssh.py:35`/`:53`, `mac_scp.py:33`/`:51`,
   `pull_mac_file.py:3`), and add the 40 s silence rule to §2.2 — it is the reason §2.2's "build leg uses
   key-based SSH" conclusion is right, and the reader should see it rather than infer it.

3. **`L493`–`L496`: cleanup leaves remote files that §6 creates.** §6 writes `/tmp/p3-macp3-lipo.txt`
   (`L385`) and `/tmp/p3-macp3-otool-l.txt` (`L389`) on the Mac Mini. §8 removes five paths and then loops
   over those same five to prove removal; the two §6 files are neither in the `rm` nor in the loop, yet
   `L506` claims "all five paths removed" as full cleanup and `L551` records cleanup as verified. Add both
   paths to `L493` and to the `for d in …` at `L494`, or state explicitly that they are retained and say
   why. (The local `/tmp/p3-mac-*.log` handling at `L507`–`L508` is fine.)

4. **`L39`: the HEAD claim is stale.** The document states "Local `HEAD` is `ceced5f`
   (`v0.2.0-3-gceced5f`)" and reasons from "the three post-tag commits". Local HEAD is now `be77161`,
   `v0.2.0-5-gbe77161` — five commits since the tag. The substantive claim still holds for the *native*
   build inputs (`git diff --name-only v0.2.0..HEAD` touches `memdio-rs/bench/test_run_bench.py` and
   `pyproject.toml`, exactly as `L40`–`L42` says, plus `.github/workflows/rust.yml`, which is irrelevant
   here), so this is an accuracy defect, not a correctness one — but it is the paragraph that justifies
   "build inputs are identical", and a reviewer who checks it will find it false and distrust the rest.
   Fix: drop the hard-coded HEAD/commit count, or restate it as "HEAD is whatever the operator has; what
   matters is that `v0.2.0..HEAD` touches no `memdio-rs/` source under the freeze table at `L245`–`L255`",
   and keep the recompute instruction at `L42`–`L44`.

## Non-blocking items

5. **`L319`–`L323`: the `--compatibility` rationale is missing and `MACOSX_DEPLOYMENT_TARGET` is unpinned.**
   Omitting `--compatibility` is correct, but the document only says so by way of "unchanged from E4". State
   the reason (the flag selects the Linux manylinux/musllinux policy; the macOS floor is the deployment
   target, which for `aarch64-apple-darwin` defaults to 11.0), and pin it: add
   `export MACOSX_DEPLOYMENT_TARGET=11.0` to the `L308`–`L316` block and record the value in `receipt.md`
   (`L544`). Otherwise the minos 11.0 assertion at `L392` depends on the host's Xcode default, which stop
   condition 6 (`L568`) will catch but cannot explain.

6. **`L315`: `echo "build finished, exit $?"` can never report a failure.** The block is under
   `set -euo pipefail` (`L309`), so a non-zero `maturin` aborts before the echo and the line always prints
   `exit 0`. Replace with a `trap 'echo "build failed rc=$?"' EXIT` or move the capture to `rc=$?` before
   any other command. As written it manufactures a green-looking line in the log, which is the opposite of
   the fail-closed posture the rest of the document maintains.

7. **`L386`: `grep -q 'arm64'` both violates the document's own rule and under-checks the binary.** `L575`–
   `L576` forbids `grep -q`; it is safe here only because the input is a file rather than a pipe, so the
   rule is being applied inconsistently rather than the script being wrong. More importantly, `grep -q
   'arm64'` passes a universal binary that also carries `x86_64`. Assert `Non-fat file` in the `lipo -info`
   output and the absence of `x86_64` instead.

8. **`L390`: the minos extraction only understands `LC_BUILD_VERSION`.** A binary carrying the older
   `LC_VERSION_MIN_MACOSX` yields an empty `MINOS` and fails at `L392` with
   "deployment floor is not 11.0", which misdiagnoses a working extension module. Add a second awk pass for
   `LC_VERSION_MIN_MACOSX`, or make the failure message distinguish "no min-version load command found"
   from "floor is not 11.0".

9. **`L405` and `L502` are minor violations of the `L575`–`L578` shell-safety rules.** `nm -u "$SO" | grep -c
   'Py'` is protected by `|| true` so it is correct, but `git status --porcelain | head -5` at `L502` is a
   pipe into `head` inside a `pipefail` block. Use `git status --porcelain | sed -n '1,5p'` or capture to a
   variable first. Low risk (the exit status is not consumed), but the document sets the rule and should keep
   it.

10. **`L53`/`L78` hardcode the host, while `L96`–`L99` reads it from the env-server; `L89`–`L108` does not
    disclose that the helpers disable host-key checking.** The key-based path embeds a literal user and
    address, so a host move silently validates against nothing. And `mac_ssh.py:36` and `mac_scp.py:34` both
    pass `-o StrictHostKeyChecking=no`, which directly contradicts the posture §2.1 takes at `L85` ("keep
    `StrictHostKeyChecking` at its default"). §2.2 should say the fallback trades host-key verification
    away, so the operator is choosing that consciously, and the primary path should read the host from the
    same source the helper does.

11. **`L448`: the pull does not separate stderr.** `ssh … "cat $REMOTE" > "$LOCAL"` lets a remote shell
    warning land on the operator's terminal, which is fine, but any future redirect change would corrupt the
    wheel. Add `2>/tmp/p3-mac-pull.err` and check it, so the byte-exactness claim at `L452` rests on more
    than the hash comparison.

12. **`L546`–`L549`: add an E4 comparison to the receipt.** `plans/phase3-wheel-matrix.md:43` records the E4
    macOS wheel as 291390 bytes, `1b9f8aba…`. The toolchain is pinned to the same 1.79.0 and maturin to the
    same 1.16.0, so a byte difference is a meaningful signal (linker, SDK, deployment target) even though it
    is not a failure. Recording `built size vs E4 291390` costs one line and turns a curiosity into
    evidence.

13. **`L49`–`L67`: the §1 observations are unverifiable under a read-only mandate and should be re-run as a
    step, not trusted as background.** The reviewer cannot check "`KEY_OK`" or "153 Gi free" without SSH,
    and by the time an authorized run starts they may have drifted. §3's check block (`L119`–`L134`) covers
    toolchain and Python but not the free-space floor, the stale-workspace check (`L65`), or the running-
    process check (`L66`). Fold those three into the §3 check block so the preflight is executable rather
    than historical.

## Authorization check (explicit)

The document does not authorize a build anywhere and does not weaken the user gate. `L33`–`L37` requires
explicit user approval of external-machine access, source SHA and target cell; `L112`–`L115` marks the
bootstrap block as host-mutating and equally gated; `L266`–`L268` marks §5 documentation-only; `L487`–
`L488` gates §8; `L580`–`L585` enumerates the non-actions taken while writing. Agent37 appears only as a
prohibition (`L10`–`L12`, `L36`–`L37`, `L583`–`L585`) and no instance command exists in the file. Items
1–4 above are technical defects in a contingent procedure, not authorization leaks; fixing them does not
change the gate.

## Not done by this review

No source or plan file edited. No SSH to any host. No build, no `git archive` staged to a shared path, no
process started, no secret read or printed. `memdio` was queried and updated; the notes above were written
from local git objects and the archived evidence only.
