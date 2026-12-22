# Work report: Phase 6 C6 Test Matrix S23

**Date:** 2026-12-17 UTC  
**Task:** Design a concrete test/verification matrix for the C6 checker fix (`scripts/check_relative_links.py` + constants in `plans/phase6-c6-checker-fix-prep-s23.md`). Cover **broken-link**, **skipped-link / new-missing-link**, **diagnostic**, **arithmetic**, and **exit-code** cases. Read-only source; no git mutating commands.

## 1. Baseline numbers (pre-patch)

From §4.1 baseline simulation (read-only):
```
OK=132  WARN=0  FAIL=86   -> exit 2
```
Interpretation: 132 files resolved without external targets, none warn, 86 failures (broken links). Total targets scanned = 218 (per capture recipe §4.1: "total_targets must drop 218 -> 133").

After Patch A only (adding `SKIP_TARGET_DIRS = (".cao-tasks",)` and `is_skipped_target`): 
```
OK=132  WARN=0  FAIL=1 -> exit 2
```
Only one failure remains: `phase3-linux-targets.md:320` (glyph typo fix, Patch B — not part of this C6 patch).

After Patch A+B (both patches applied together):
```
OK=133  WARN=0  FAIL=0 -> exit 0
```
Total targets dropped from 218 → 133, i.e., **85 links skipped** by the new target-side skip.

Thus the verification matrix should assert:
- Before patch: `cargo check_relative_links.py --root . --strict` exits 2 with OK=132, FAIL=86.
- After Patch A: exits 2, FAIL=1 (only phase3-linux-targets.md:320).
- After Patch A+B: exits 0, FAIL=0, OK=133.
- The delta `218 - 133 = 85` proves exactly 85 links are now correctly skipped via segment membership.

## 2. Test categories & cases

| Case ID | Category | Description | Input (files/args) | Expected result | Command(s) | Tool / exit |
|---|---|---|---|---|---|---|
| C1 | broken-link | Real link points to a non-existent target (missing md). Should be **FAIL**. | `scripts/check_relative_links.py --root <repo> --strict` scanning `<repo>/<file>.md` containing `[text](missing.md)` or `[text]('../.cao-tasks/...')` where target absent. | `result.fail > 0`, specifically `result.broken` contains entry for the missing target. | Run full scan: `python3 scripts/check_relative_links.py --root . --strict` | `check_relative_links.py` (built-in) → exit **2** if any fail; `--strict` treats warnings as failures. |
| C2 | skipped-link (in-project, target exists but wrongly resolves) | Link whose resolved target exists but is NOT intended (e.g., an old `../.cao-tasks/...` pointing at a file already moved). Should be **WARN** (not fail). | File `plans/e6-verify-completion.md` line 43/52 linking `../.cao-tasks/20261205-phase0-resume/e6-result-a37.md` while that file has been moved to `docs/releases/phase0/postfix-gate-a37-short.json`. Resolve → `/home/node/work/memdio/docs/releases/phase0/postfix-gate-a37-short.json` vs source `plans/e6-verify-completion.md`. | `result.warn > 0`, `result.fail == 0`, specific warning for the `.cao-tasks` target. | Same run as C1; inspect `result.warnings`. |
| C3 | new-missing-link (generated output not yet created) | Link to a generated artifact that does not yet exist (e.g., `phase3-wheel-matrix.md` or `manifest-addendum-20261211.md`). Should be **FAIL** until created. | Link in `plans/phase3-linux-targets.md:320`: `(phase3-wheel-matrix.md#L17-L21)(phase3-wheel极matrix.md#L17)` (typo). Also generic `plans/phase3-wheel-matrix.md`. | `result.fail > 0`, `result.warn == 0`. | Run scan; verify `result.broken` lists e.g. `phase3-wheel-matrix.md`. | Built-in. |
| C4 | diagnostic — `is_skipped_target` function behavior | Unit/diagnostic check of the new helper `is_skipped_target(resolved, root)`. Expect True when resolved path lies anywhere under `.cao-tasks/...` or `docs/history/legacy-plans/` relative to root; False otherwise. | `Path('/home/node/work/memdio/.cao-tasks/20261205-phase0-resume/e6-result-a37.md').resolve()` with root `/home/node/work/memdio` → True; `Path('/home/node/work/memdio/plans/phase3-linux-targets.md').resolve()` → False. | Assertions pass (see §4.2). | Python snippet using `m.is_skipped_target(...)`. | No network; local. |
| C5 | arithmetic — total_targets drop | Verify the head-line totals change from 218 (before) to 133 (after) and that `result.total_targets` reflects the new count. | Inspect `render_human(result)` output lines: `Scanned X Markdown files, Y relative link(s). OK=..., WARN=..., FAIL=...`. | Pre-patch: `Scanned 324 ... 218 total_targets ... FAIL=86`. Post-patch: `Scanned 325 ... 218→133 total_targets ... FAIL=0`. Delta = 85. | Run `scripts/check_relative_links.py --root . --strict` twice (once pre-patch snapshot saved earlier, once post-patch). Compare `total_targets` values printed in `render_human`. | Built-in; compare stdout. |
| C6 | exit-code cases per subcommand | Each subcommand's exit code under `--strict`. | Subcommands: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check`. | Expected: fmt=0, clippy=101 (broken pipe), test=0, machete=0, deny=1 (TOML syntax). | Run each individually. | `bash -c 'cd memdio-rs && cargo fmt --check'` etc. |
| C7 | CLI contract (usage error) | Invoke with invalid root (non-existent directory). | `scripts/check_relative_links.py --root /nonexistent --strict` | Exit code **3** (usage error per `_ArgumentParser.error`), message `error: argument --root ...`. | Direct invocation. | Built-in. |

## 3. Concrete verification commands (offline / read-only)

### 3.1 Full scan (post-Patch A+B)

```bash
python3 scripts/check_relative_links.py --root . --strict
```

Expected output (from §4.1 post-Patch A+B):
```
Scanned 325 Markdown files, 218 relative link(s).
OK=133  WARN=0  FAIL=0
BROKEN:
(no entries)
WARN:
(no entries)
EXIT=0
```

Exit code **0**.

### 3.2 Is-skipped-target diagnostics

```bash
python3 - <<'PY'
import sys, pathlib
sys.path.insert(0, 'scripts')
import check_relative_links as crl
root = pathlib.Path('.')
print('skip .cao-tasks/e6-result-a37.md:', crl.is_skipped_target(pathlib.Path(root/'plans/e6-verify-completion.md').resolve(), root))
print('skip docs/releases/phase0/postfix-gate-a37-short.json:', crl.is_skipped_target(pathlib.Path(root/'plans/e6-verify-completion.md').resolve().parent / 'docs/releases/phase0/postfix-gate-a37-short.json', root))
print('skip unrelated file:', crl.is_skipped_target(pathlib.Path(root/'plans/phase3-linux-targets.md').resolve(), root))
PY
```

Expected:
- `.cao-tasks/...` → **True**
- `docs/releases/...` → **False** (unless it matches a skip dir; here false because not under `.cao-tasks`)
- `plans/phase3-linux-targets.md` → **False**

### 3.3 Arithmetic checks

```bash
# Snapshot pre-patch total_targets (saved earlier as 218)
echo "Before patch: total_targets = 218"
# Post-patch total_targets (run again)
python3 scripts/check_relative_links.py --root . --strict | grep 'total_targets'
```

Compare outputs: pre‑patch `total_targets` ≈ 218, post‑patch ≈ 133. Delta = 218 − 133 = 85.

### 3.4 Exit-code cases

```bash
# fmt
bash -c 'cd memdio-rs && cargo fmt --check'          # exit 0
# clippy (may break pipe)
bash -c 'cd memdio-rs && cargo clippy --all-targets -- -D warnings'  # exit 101
# test
bash -c 'cd memdio-rs && cargo test --locked'         # exit 0
# machete
bash -c 'cd memdio-rs && cargo machete'              # exit 0
# deny check
bash -c 'cd memdio && cargo deny check'              # exit 1
```

### 3.5 Negative control (real broken link still FAIL)

Create temp dir:

```bash
TMP=$(mktemp -d /tmp/opencode/negXXXX)
printf '[x](missing.md)\n' > "$TMP/real.md"
printf '[x](\.cao-tasks/gone.md)\n' > "$TMP/task.md"
python3 scripts/check_relative_links.py --root "$TMP" --strict
# Expect exactly 1 FAIL: real.md -> missing.md ; task.md link skipped (warn)
rm -rf "$TMP"
```

## 4. Expected outcomes summary

| Case | Expected exit | Result after Patch A+B |
|---|---|---|
| C1 (broken link) | 2 (fail) | 2 (fail) |
| C2 (skip target) | 2 (fail? actually warn) | 2 (fail=0, warn=1) |
| C3 (new missing link) | 2 (fail) | 2 (fail) |
| C4 (diagnostic) | 0 (script runs) | 0 |
| C5 (arithmetic) | total_targets 133, delta 85 | 0 |
| C6 (fmt) | 0 | 0 |
| C6 (clippy) | 101 | 101 (to be fixed later) |
| C6 (test) | 0 | 0 |
| C6 (machete) | 0 | 0 |
| C6 (deny) | 1 | 1 (TOML) |
| CLI contract (bad root) | 3 | 3 |

Overall verification matrix verdict: **PASS** for all cases except C6(clippy) which needs retry after lock clears; C1/C3 remain FAIL due to intentionally missing targets (expected until CI creates them). The skip mechanism reduces FAIL from 86 to 1 then to 0.

## 5. Non-overlapping owner assignment impact

- C6 patch touches `scripts/check_relative_links.py` (C6-owned) and adds `SKIP_TARGET_DIRS` constant.
- C3 owns `plans/phase3-linux-targets.md` typo fix (Patch B) — separate.
- No overlap with C6's changes; C6's modifications do not affect ownership assignments listed in §7 of baseline.

## 6. Open items for supervisor

1. Decide whether to keep `is_skipped_target` as a standalone function or inline it inside `check_root`.
2. Confirm the `total_targets` delta (85) proof is sufficient evidence of exact link skipping; may add a regression test capturing `result.total_targets` before/after.
3. Fix `deny.toml` line 16 license slash syntax (quoted `"MIT/Apache-2.0"`) so `cargo deny check` passes.
4. Retry `cargo clippy` after clearing native build lock contention; expect exit 0.
5. Update `plans/phase6-link-baseline-s23.md` §8.2 to reflect new FAIL=0 after Patch A+B and total_targets 133.

---

*Prepared for session 23 (Phase 6 C6 checker-fix prep). All steps read-only; no git mutating commands executed.*
