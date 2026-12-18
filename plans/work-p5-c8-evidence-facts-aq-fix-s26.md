# P5-C8-EVIDENCE-FACTS-AQ-S26 — Size / lines / SHA-256 and exit / verdict lines of both C8 evidence files

**Task:** Verify size, line count, SHA-256, and the exit / verdict lines of both criterion-8 evidence
files:
- `phase5-results/c8-native-green-run.txt`
- `phase5-results/c8-red-leg-scratch-venv.txt`
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `grep`, `sed`/`nl`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

Both files are tracked and clean, with size / line count / SHA-256 reproduced on disk:

| File | Lines | Bytes | SHA-256 | Git blob | Tracked / clean |
|---|---:|---:|---|---|:---:|
| `c8-native-green-run.txt` | 11 | 1,212 | `49e12730…d057f` | `441bd6c8…1b47` | yes / 0 |
| `c8-red-leg-scratch-venv.txt` | 634 | 35,134 | `c2c29cfb…97a46` | `5e45c44f…a8a16` | yes / 0 |

## Identity confirmation

| Measure | green-run | red-leg-scratch-venv |
|---|---:|---:|
| Lines (`wc -l`) | 11 | 634 |
| Bytes (`wc -c`) | 1,212 | 35,134 |
| SHA-256 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |

## Exit / verdict lines

### `c8-native-green-run.txt` (successful native run)

```
10: 81 passed in 38.12s
11: # exit: 0
```

- **Line 10** — pytest result summary: `81 passed in 38.12s` (all 81 tests green).
- **Line 11** — exit code comment: `# exit: 0`.

### `c8-red-leg-scratch-venv.txt` (red leg: native extension missing)

Exit lines:

```
14:setup exit              : 0 (venv rc=0, pip rc=0)
107:# exit: 1 (red_single_rc=1; nonzero as required)
421:# exit: 1 (red_full_rc=1; nonzero as required)
437:# exit: 0 (neg_rc=0; 1 skipped)
449:# exit: 0 (green_rc=0; 11 passed)
```

Pass-summary lines:

```
448:11 passed in 3.59s
615:11 passed in 3.59s
```

Final run return codes and grep/forbidden checks (lines 616–633):

```
616:repo .venv find_extension -> /home/node/work/memdio/.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
617:locator_probe_rc=0
618:red_full_rc=1
619:red_single_rc=1
620:neg_rc=0
621:green_rc=0
622:grep_PASS red-full.log :: NativeExtensionRequired
623:grep_PASS red-full.log :: compiled memdio_rs_native extension not found
624:grep_PASS red-full.log :: ERROR at setup of test_zlib_stream_c0_c5
625:grep_PASS red-single.log :: NativeExtensionRequired
626:grep_PASS red-single.log :: compiled memdio_rs_native extension not found
627:grep_PASS red-single.log :: ERROR at setup of test_zlib_stream_c0_c5
628:grep_PASS neg.log :: skipped
629:grep_PASS green.log :: 11 passed
630:forbidden_ABSENT red-full.log
631:forbidden_ABSENT red-single.log
632:forbidden_ABSENT neg.log
633:forbidden_ABSENT green.log
```

The red leg behaves as required: `red_full_rc=1` and `red_single_rc=1` (nonzero, proving the missing
extension is a hard failure under the required flag), while `neg_rc=0` (1 skipped) and `green_rc=0` (11
passed) hold. The `forbidden_ABSENT` lines confirm none of the green/negative artifacts leaked the red-leg
markers.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Both C8 evidence files are tracked and clean with reproducible identity:
`c8-native-green-run.txt` is **11 lines / 1,212 B** (SHA-256 `49e12730…d057f`, blob `441bd6c8…`);
`c8-red-leg-scratch-venv.txt` is **634 lines / 35,134 B** (SHA-256 `c2c29cfb…97a46`, blob `5e45c44f…`).
Their exit / verdict lines are quoted verbatim above. The green run exits `0` with 81 passed; the red leg
exits nonzero for the red runs (`red_single_rc=1`, `red_full_rc=1`) and zero for neg/green, with the final
run's return codes and forbidden-absence checks all matching the required behavior.
