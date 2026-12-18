# P5-C8-RED-TAIL-LINES-AW-S26 — Lines 620–634 (verbatim) of `c8-red-leg-scratch-venv.txt`

**Task:** Quote lines 620–634 of `phase5-results/c8-red-leg-scratch-venv.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`cat -A` (whitespace markers), and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **634 lines / 35,134 bytes**, SHA-256 `c2c29cfb…97a46`, tracked and clean (HEAD blob
`5e45c44f…`). Lines 620–634 are the file's final 15 lines; line 634 is a trailing blank line. This window is
the run's return-code summary (`neg_rc=0`, `green_rc=0`), the `grep_PASS` evidence lines proving the red legs
fail for the expected reasons, and the `forbidden_ABSENT` lines confirming none of the green/negative
artifacts leaked red-leg markers.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Size (bytes) | 35,134 |
| Lines (`wc -l`) | 634 |
| SHA-256 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` |
| Git blob | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` |
| Tracked / clean | yes / 0 changes |

## Lines 620–634 (verbatim)

```
neg_rc=0
green_rc=0
grep_PASS red-full.log :: NativeExtensionRequired
grep_PASS red-full.log :: compiled memdio_rs_native extension not found
grep_PASS red-full.log :: ERROR at setup of test_zlib_stream_c0_c5
grep_PASS red-single.log :: NativeExtensionRequired
grep_PASS red-single.log :: compiled memdio_rs_native extension not found
grep_PASS red-single.log :: ERROR at setup of test_zlib_stream_c0_c5
grep_PASS neg.log :: skipped
grep_PASS green.log :: 11 passed
forbidden_ABSENT red-full.log
forbidden_ABSENT red-single.log
forbidden_ABSENT neg.log
forbidden_ABSENT green.log

```

Note: the last line (634) is a trailing blank line (the `cat -A` output shows no content and no trailing
whitespace on it).

## Interpretation

- **Lines 620–621** — `neg_rc=0` and `green_rc=0`: the negative and green legs returned success exit codes.
- **Lines 622–629** — `grep_PASS` evidence: the red-full and red-single logs contain the expected failure
  markers (`NativeExtensionRequired`, "compiled memdio_rs_native extension not found", and
  "ERROR at setup of test_zlib_stream_c0_c5"); the neg.log shows "skipped" and green.log shows "11 passed".
- **Lines 630–633** — `forbidden_ABSENT`: none of the red-full, red-single, neg, or green logs contain the
  forbidden red-leg markers.
- **Line 634** — trailing blank line.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 620–634 of `c8-red-leg-scratch-venv.txt` (35,134 B / 634 L, tracked and clean, blob `5e45c44f…`) are
quoted verbatim above. This tail window shows the return-code summary (`neg_rc=0`, `green_rc=0`), the
`grep_PASS` evidence that the red legs fail for the expected reasons (missing native extension / setup error,
neg skipped, green 11 passed), and the `forbidden_ABSENT` lines confirming no forbidden markers leaked into
any artifact — followed by a trailing blank line (634).
