APPROVED

# Review r2 - re-verify of `plans/phase3-remote-runbook-mac.md` (D-7 Mac build runbook)

**Reviewer:** independent read-only review, 2026-12-12
**Revision reviewed:** 609 lines / 30,656 bytes (r1 was 585 lines / 28,825 bytes); runbook not modified by this review
**Method:** `git diff` against the r1 revision, then a line-by-line read of every changed region and of the sections it feeds. No SSH, no build, no host contacted, no file edited.

## Verdict

**APPROVED** - all four r1 blocking defects are closed and verified at the cited lines. No new defect opens a fail-open path. One editorial item (N1) must be reconciled before an authorized run, because as written its own gate would stop on the current checkout; it can only cause a spurious stop, never a wrong build.

## Per-defect status

| # | r1 defect | Status | Evidence in the revised runbook |
|---|---|---|---|
| 1 | §6 fallback installed the wheel into `~/memdio/.venv` | **CLOSED** | L365-373, L428, L445-446 |
| 2 | helper timeout facts wrong in three places | **CLOSED** | L105-113, ~L214-216, L455-456, L486-488 |
| 3 | §8 cleanup omitted the two §6 output files | **CLOSED** | L513-517, L528-530 |
| 4 | §0.2 stale HEAD claim (`ceced5f`, "three commits") | **CLOSED** (see N1) | L38-45 |

### 1. CLOSED - throwaway verification venv (was: mutation of `~/memdio/.venv`)
- L365-373: `PY=/tmp/macp3venv/bin/python`; if that is missing the block creates `/tmp/macp3verify` and exits `FAIL` if creation is impossible. `$HOME/memdio/.venv/bin/python` is now only the read-only base interpreter for `python -m venv`.
- L428: `pip install --no-deps --force-reinstall "$W"` can therefore only target a `/tmp` venv.
- L318-320: the §5 Step 3 fallback is explicitly annotated build-only ("running an existing interpreter to *build* writes nothing into the checkout"), which is true: `maturin build` writes only to `--out`.
- L445-446 restates the invariant, and stop condition 9 (L595) now matches what the scripts actually do.

### 2. CLOSED - helper timeouts
Re-checked every figure against the helper sources:
- L105-113: `mac_ssh.py` `set timeout 40` (`mac_ssh.py:35`) stated as the per-response limit with the `TIMEOUT`/124 consequence, plus `subprocess.run(..., timeout=600)` (`mac_ssh.py:53`). Correct, and the "therefore the build leg uses key-based SSH" conclusion is now grounded in the right number.
- ~L214-216: `mac_scp.py` expect `set timeout 300` (`:33`) and subprocess 320 (`:51`), effective per-response limit 300 s. Correct.
- L455-456: same pair restated in the §7 gap finding. Correct.
- L486-488: the §7 B pull is now attributed to `pull_mac_file.py:3` `timeout=120` plus the 40 s rule. Correct.

### 3. CLOSED - cleanup completeness
- L513-514 `rm -rf` and L515-517 verify loop now include `/tmp/macp3verify`, `/tmp/p3-macp3-lipo.txt` (written at L401) and `/tmp/p3-macp3-otool-l.txt` (written at L405). The five original paths are retained.
- L528-530 expected-output text names the added paths explicitly, and the local log glob is now `/tmp/p3-mac*.log`.

### 4. CLOSED - HEAD claim
- L38-45 no longer hard-codes HEAD or a commit count; the pin is the `v0.2.0` tag (`b2467aca`, tag object `2e64101`), and HEAD acceptability is now expressed as a diff rule. Correct in intent and durable across commits. The wording contradiction is N1.

## New items (none blocking on their own)

**N1 (editorial, reconcile before an authorized run) - L39-45 versus the freeze table at L251-261.**
- L40-44: "any later commit is acceptable as long as `git diff --name-only v0.2.0..HEAD` touches **no** path listed in the §4 Step 4 freeze table ... If that diff shows a freeze-table path, stop".
- The freeze table includes `pyproject.toml` (L261, `80d9c433...`), yet L42-43 says `pyproject.toml` "is not a native-wheel build input".
- Current HEAD `be77161` changes `pyproject.toml` (now `7cd82e22bb2b1d5a9c60e53700851e4e`) and `memdio-rs/bench/test_run_bench.py`. Neither is a build input of the wheel, and neither matters, because the tarball is cut from the tag at L176-186, not from HEAD. But read literally, the gate trips at L44 on the current checkout. L41's parenthetical "`memdio-rs/` sources" is also broader than the table (which lists `memdio-rs/bench/run_bench.py`, not `test_run_bench.py`).
- Suggested one-sentence fix: state that the gate exists only to catch a freeze-table path that would change the *tag's* build inputs, and treat `pyproject.toml` there as informational (it is in the table because it is inside the verified tarball). Impact: spurious stop only; direction is fail-closed.

**N2 (pre-existing, still open) - dangling §5.4 references.** L88, L113 and L517 cite "§5.4's detached fallback", but §5 contains Steps 1-4 only (L270-352) and no detached pattern is documented. As written, a password-auth build has no referenced procedure, which is the safe outcome, but the citation should be removed or the pattern added together with the `cao-ctl track add` registration it promises.

**N3 (informational) - L110-111 "key-based SSH has neither cap".** True of the helpers; the operator's own shell or tool timeout still bounds a long foreground build. One sentence would close it.

## r1 non-blocking items (unchanged, not required for this re-verify)

Still as written, all recorded in `review-phase3-runbook-mac-20261212.md`: no `MACOSX_DEPLOYMENT_TARGET` pin and no `--compatibility` rationale (~L327-331); the dead `echo "build finished, exit $?"` under `set -e` (L323); `grep -q 'arm64'` (L402); the minos awk covering only `LC_BUILD_VERSION` (L406); `git status --porcelain | head -5` under pipefail (L524); the undisclosed `StrictHostKeyChecking=no` in `mac_ssh.py:36` / `mac_scp.py:34`; the missing E4 size comparison in the receipt (L564-575); and the §1 preflight observations not folded into the executable §3 check block (L124-138).

## Unchanged guarantees re-checked

- No build authorization anywhere: L33-37, L117-120, L270-274, L507-508, L604-609.
- Agent37 appears only as a prohibition (L35-36, L607-608); no instance command exists in the file.
- Source pin, tarball hash `9731fa04...5119` / 333518 B and the eleven MD5 freeze values are untouched by this revision and were independently reproduced in r1.
- `MEMDIO_USE_RUST`/smoke assertions (L429-435) and the 21120 round-trip check are unchanged.
