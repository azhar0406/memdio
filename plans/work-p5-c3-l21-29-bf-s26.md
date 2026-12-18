# P5-C3-L21-29-BF-S26 — Lines 21–29 (verbatim) of `c3-native-python-byte-parity-final-s24.txt`

**Task:** Quote lines 21–29 of `phase5-results/c3-native-python-byte-parity-final-s24.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **73 lines / 5,516 bytes**, SHA-256 `7dbc44e7…ce75`, tracked and clean (HEAD blob
`c26f0384…`). Lines 21–29 (9 lines) are a block of `#`-prefixed build-metadata comments describing the native
extension (.so) that was built: its ELF identity, build ID, NEEDED shared libraries, count of undefined
cpython symbols, the exact `maturin develop` build command, working directory, UTC build window, build task
id, and the raw build-log path. The window is **pure ASCII**.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c3-native-python-byte-parity-final-s24.txt` |
| Size (bytes) | 5,516 |
| Lines (`wc -l`) | 73 |
| SHA-256 | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` |
| Git blob | `c26f0384ac698f46b40b2020ae26d190a78fc58f` |
| Tracked / clean | yes / 0 changes |

## Lines 21–29 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 21 | `#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6, with debug_info, not stripped` |
| 22 | `#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` |
| 23 | `#   dt_needed: 0x0000000000000001 (NEEDED)             Shared library: [libz.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libgcc_s.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libm.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [libc.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [ld-linux-x86-64.so.2]` |
| 24 | `#   undefined_cpython_symbols: 81` |
| 25 | `#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked` |
| 26 | `#   working_directory: memdio-rs (repo root /home/node/work/memdio)` |
| 27 | `#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z` |
| 28 | `#   build_task: P5-C12-TOOLCHAIN-FIX (s24)` |
| 29 | `#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log` |

Raw verbatim (no prefix):

```
#   elf_file: ELF 64-bit LSB shared object, x86-64, version 1 (SYSV), dynamically linked, BuildID[sha1]=142fc95a3dfc257c9e60c4d83a6d8b58426d1da6, with debug_info, not stripped
#   elf_build_id: Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6
#   dt_needed: 0x0000000000000001 (NEEDED)             Shared library: [libz.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libgcc_s.so.1]; 0x0000000000000001 (NEEDED)             Shared library: [libm.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [libc.so.6]; 0x0000000000000001 (NEEDED)             Shared library: [ld-linux-x86-64.so.2]
#   undefined_cpython_symbols: 81
#   exact_build_command: cd memdio-rs && VIRTUAL_ENV=/home/node/work/memdio/.venv ../.venv/bin/maturin develop --locked
#   working_directory: memdio-rs (repo root /home/node/work/memdio)
#   build_window_utc: 2026-12-17T07:47:29Z .. 2026-12-17T07:47:33Z
#   build_task: P5-C12-TOOLCHAIN-FIX (s24)
#   raw_build_log: phase5-results/c12-raw-final-s24-toolchain-fix/maturin-build.log
```

## Notes on the window

- **Lines 21–22** — ELF identity (`elf_file`) and build ID (`elf_build_id`); both carry the build
  `142fc95a3dfc257c9e60c4d83a6d8b58426d1da6`.
- **Line 23** — `dt_needed`: the NEEDED shared libraries `libz.so.1`, `libgcc_s.so.1`, `libm.so.6`,
  `libc.so.6`, `ld-linux-x86-64.so.2`.
- **Line 24** — `undefined_cpython_symbols: 81` (count of undefined CPython symbols in the extension).
- **Line 25** — the exact build command (a `cd memdio-rs && … maturin develop --locked`).
- **Line 26** — working directory (`memdio-rs`, repo root `/home/node/work/memdio`).
- **Line 27** — UTC build window (07:47:29Z .. 07:47:33Z, a 4-second build).
- **Line 28** — build task id (`P5-C12-TOOLCHAIN-FIX`, session s24).
- **Line 29** — path to the raw build log.

## Non-ASCII check

`sed -n '21,29p' c3-native-python-byte-parity-final-s24.txt | grep -P '[^\x00-\x7F]'` matched nothing — the
window is pure ASCII.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M memdio-issues.md`
and ` M status.md` (both present before this task and untouched by it). No file was created, moved, deleted,
or modified; no Git-mutating command was run; no benchmark was executed. The only new artifact is this
report.

## Conclusion

Lines 21–29 of `c3-native-python-byte-parity-final-s24.txt` (5,516 B / 73 L, tracked and clean, blob
`c26f0384…`) are quoted verbatim above. This 9-line block is the native-extension build-metadata comment
section: ELF identity and build ID, NEEDED libraries, 81 undefined cpython symbols, the exact maturin build
command, working directory, UTC build window, build-task id, and the raw build-log path. The window is pure
ASCII.
