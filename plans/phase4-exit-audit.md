# Phase 4 exit audit — R4 (re-run against the CURRENT tree)

**Audit snapshot:** tree audited at local commit `cdf908d` (parent `7aa7bee`, branch `phase4-repeats`) **plus the working tree**, audited 2026-12-12. Commit `cdf908d` exists only locally — it is **not pushed** to any upstream and **not merged**. Supersedes the R4 audit. Every row re-verified by direct command execution or file read at snapshot time.

**Tooling:** `.venv/bin/python` (Python 3.14.6), pytest 9.1.1, ruff 0.15.20.

**Verdict definitions:** **PASS** = demonstrated by present, internally consistent evidence. **PARTIAL** = evidence present but an open finding or pending step remains (cited). **FAIL** = evidence contradicts the requirement. **PENDING** = required artifact/action does not exist yet.

## Requirement table (task items a–g)

| Requirement | Verdict | Evidence | Note |
|---|---|---|---|
| (a) Harness present + md5 pin | PASS | `memdio-rs/bench/run_bench.py` present; `md5 -q` = `bd648092b2ddb460c0c6d392df47c6e6`, matching the documented pin. `run_repeats.py` sha256 = `771cd858bfc664bb98e4582da323f9f9089b865c0918051bce325f7753d1a97b`, matching its recorded pin. | Pins verified 2026-12-12 via `md5 -q memdio-rs/bench/run_bench.py` and `shasum -a 256 memdio-rs/bench/run_repeats.py`. |
| (b) `.venv/bin/python -m pytest memdio-rs/bench -q` | FAIL | Collection interrupted: `ERROR memdio-rs/bench/test_compose_parity.py` — `SyntaxError: ':' expected after dictionary key` at `memdio-rs/bench/compose_parity.py:347` (`as_ratio=ratio,` instead of `"as_ratio": ratio,`). 1 error during collection, 0 tests ran. | `compose_parity.py` is modified (git status `M`) and syntactically broken in the current tree. |
| (c) ruff clean | FAIL | `.venv/bin/python -m ruff check memdio-rs/bench/` → 2 errors, both `invalid-syntax` at `compose_parity.py:347` (`as_ratio=ratio,`). | Not clean until the syntax error is fixed. Source not edited by this audit. |
| (d) Mac per-cell artifacts + MANIFESTs | PARTIAL | `phase4-results/mac/results/short/` and `.../long/` each contain 5 timing JSONs, 1 parity JSON, 1 parity summary.md, 1 postfix-MANIFEST.txt, and 5 raw-*/ dirs. Short manifest verifies CLEAN (verify_manifest exit 0, 7 OK). Long manifest records paths `results/<file>` (no `long/` component) though files live at `results/long/<file>`; verify_manifest exit 2 (0 OK / 7 FAIL). `RELOCATION.md` records the relocation and re-verifies 7/7 sha256+size matches. | Long-manifest pre-relocation path caveat: paths differ because the long cell ran at 12:03 (pre per-cell out-dir fix) and short at 12:21 (post fix). Hashes are intact; only path layout is stale. |
| (e) Four fixes verdicts | (see sub-table) | claims r2 APPROVED; compose r4 APPROVED; stats-spec r3 APPROVED; manifest r2 PENDING. | Detail below. |
| (f) Agent37 cell NOT RUN | FAIL (hard blocker) | `phase4-results/a37/` does not exist. `status.md` Session 8b: hard blocker unchanged — the runner clones pinned commit `ad91c42` from the PUBLIC GitHub repo, but `ad91c42` exists only locally (`phase4-repeats` has no upstream / no authorized `git push` yet). Plus runner B2/B3 fixes and a second CHANGES_REQUESTED→APPROVED review (A37 runner fresh review is CHANGES_REQUESTED: raw-mode `aexec` skips remote exit-code check and defaults missing `exit_code` to 0) before launch. | One instance user-approved; cell cannot launch until blocker cleared. |
| (g) Mac speedup numbers reproduce exactly | PASS | `phase4-results/stats-recompute-mac.md`: every metric in both cells recomputes bitwise-identical (delta 0.0) to `postfix-parity-mac.json` using `run_repeats` pure functions; both cells STABLE. | Verified 2026-12-12; no benchmark run, no artifact/source edited. |

### (e) Four fixes — verdicts

| Fix | Verdict | Evidence |
|---|---|---|
| claims r2 | APPROVED | `plans/review-phase4-claims-tool-r2-20261212.md`: F1/F2 blockers fixed, 22/22 tests pass, ruff clean; F3 remains as low-risk design choice. |
| compose r4 | APPROVED | `plans/review-phase4-compose-parity-r4-20261212.md`: 30 tests, all passing; full suite at `cdf908d` = 2963 bench + 398 tests. |
| stats-spec r3 | APPROVED | `plans/review-phase4-stats-spec-r3-20261212.md`: finding 1 closed, released numbers match independent recomputation to 6 decimals. |
| manifest r2 | PENDING | `phase4-results/verification-manifest.md`: long manifest NOT-CLEAN (exit 2); fix is manifest path reconciliation (regenerate with `results/long/…` paths or accept `RELOCATION.md` as the exit bridge). Fresh independent APPROVED file does not exist yet. |

## Protocol §7 exit criteria (re-verdicted)

| # | Criterion | Verdict | Evidence |
|---|---|---|---|
| 1 | Harness md5 pin matches | PASS | `bd648092b2ddb460c0c6d392df47c6e6` verified. |
| 2 | Gate JSON integrity hashes | PASS | All four frozen gate JSONs match documented sha256 (verification.md). |
| 3 | Manifest hashes and byte sizes | PARTIAL | Short 7/7 match; long 7/7 match by content hash per RELOCATION.md, but verify_manifest exit 2 due to stale `results/<file>` paths lacking `long/` component. |
| 4 | Ten timing JSON schemas + required blocks | PASS | All parse as `postfix-timing-v1`; valid: true (verification.md). |
| 5 | Filename host/workload/round matching | PASS | All 10 timing JSONs match (verification.md). |

## Residual findings register

- Long MANIFEST path reconciliation (O2): regenerate long manifest with `results/long/…` paths (authorized artifact edit) or accept `RELOCATION.md` as exit bridge. Tool verification NOT-CLEAN until then; hashes intact.
- Supervisor rulings on disclosed deviations: O4 order-control, O8 5-round floor vs 7 target, F3a/b/c claims-tool design-choice gaps (accept-with-disclosure vs fix).
- Documentation reconciliation + hygiene: verification.md FAIL row vs NOT-A-BUG finding (FE-2 residual); scrub secret-like token (N1); restore rewritten record file (N2).
- Authorized commit of working-tree fixes and untracked evidence (N3).
- Composed cross-host summary (depends on Agent37 cell; compose tooling APPROVED and ready).

## What blocks Phase 4 exit

1. **Agent37 short+long cells NOT RUN (hard blocker).** The runner clones pinned commit `ad91c42` from the PUBLIC GitHub repo, but `ad91c42` exists only locally (`phase4-repeats` has no upstream; no authorized `git push` yet). Running the cell also requires runner B2/B3 fixes and a second CHANGES_REQUESTED→APPROVED review before launch (A37 runner fresh review is CHANGES_REQUESTED). One instance is user-approved; nothing can run until the push/review path clears.
2. **Long MANIFEST path reconciliation (O2).** verify_manifest exit 2 because the long manifest records `results/<file>` paths while files live at `results/long/<file>`; `RELOCATION.md` is the hash bridge but tool verification remains NOT-CLEAN until the manifest is regenerated or `RELOCATION.md` is accepted as the exit bridge.
3. **Manifest-tooling r2 re-review verdict pending.** Fixes are in-tree and green; the fresh independent APPROVED file does not exist yet.
4. **Supervisor rulings on disclosed deviations** (O4, O8, F3a/b/c) and documentation/hygiene (N1–N3) remain open.
5. **pytest/ruff currently red** due to the `compose_parity.py:347` syntax error in the working tree; must be fixed for a green test suite before exit.

## Audit method (reproducible)

```sh
git rev-parse --short HEAD                                  # 7aa7bee
md5 -q memdio-rs/bench/run_bench.py                         # bd648092b2ddb460c0c6d392df47c6e6
shasum -a 256 memdio-rs/bench/run_repeats.py                # 771cd858…d1a97b
.venv/bin/python -m pytest memdio-rs/bench -q               # FAIL: compose_parity.py:347 SyntaxError
.venv/bin/python -m ruff check memdio-rs/bench              # FAIL: 2 errors at compose_parity.py:347
.venv/bin/python memdio-rs/bench/verify_manifest.py --manifest phase4-results/mac/results/short/postfix-MANIFEST.txt --root phase4-results/mac   # exit 0 (CLEAN)
.venv/bin/python memdio-rs/bench/verify_manifest.py --manifest phase4-results/mac/results/long/postfix-MANIFEST.txt --root phase4-results/mac   # exit 2 (NOT-CLEAN, paths)
# long-manifest hash bridge: re-hash results/long/<name> for each manifest row -> 7/7 sha256+size match (RELOCATION.md)
```

No source or test file was edited, no benchmark was run, and no commit was made by this audit.
