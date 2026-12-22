# P5-C1-L26-51-DS-S26 — Lines 26–51 (verbatim) of `c1-goldens-check.txt`

**Task:** Quote lines 26–51 of `phase5-results/c1-goldens-check.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **51 lines / 3,003 bytes**, SHA-256 `68f5344e…b739`, tracked and clean (HEAD blob
`4dea9ae1…`). Lines 26–51 (26 lines) are the **tail** of the criterion-1 golden-check evidence record.
Line 26 is the closing clause of the dirty-worktree explanation from the file's head (`… clean-HEAD
claim.`). Lines 27–33 are the run metadata block: line 27 the interpreter (`Python 3.11.2` carrying an
em dash — U+2014 before the interpreter path), line 28 the tool versions (`uv 0.13.5`), lines 29–30 a
wrapped parenthetical noting the Rust toolchain is not used by this command (crate side pinned to
1.79.0), line 31 the exact command (`uv run python memdio-rs/tests/gen_parity_goldens.py --check`),
line 32 the working directory, and line 33 the exit-code line (`Exit code : 0  →  PASS`, carrying an
arrow → U+2192 after the `0`). Line 34 is the `=` rule. Line 35 is the `COMMAND OUTPUT` header; lines
36–38 are the output region (`--check OK: no drift`, `EXIT=0`); line 39 a `-` rule. Line 40 is the
`GOLDEN FILES COMPARED BY --check` header; lines 41–45 enumerate the three compared golden files (with
wrapped/aligned parentheticals on lines 41–43 and 45); line 46 a `-` rule. Line 47 is the `NOTES`
header; lines 48–50 the two note bullets (one wrapped across 48–49, one single line on 50); and line 51
the closing `=` rule. The window is **not pure ASCII**: it carries an em dash (U+2014) on line 27 and an
arrow (U+2192) on line 33.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Size (bytes) | 3,003 |
| Lines (`wc -l`) | 51 |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| Git blob | `4dea9ae1ac7a85b49de786a116e95de40463f2fb` |
| Tracked / clean | yes / 0 changes |

## Size / line-count / hash confirmation

| Measure | Command | Result |
|---|---|---|
| Lines | `wc -l c1-goldens-check.txt` | 51 |
| Bytes | `wc -c c1-goldens-check.txt` | 3,003 |
| SHA-256 | `sha256sum c1-goldens-check.txt` | `68f5344e…b739` |

## Lines 26–51 (verbatim, with line numbers)

| Line | Content |
|---:|---|
| 26 | `                clean-HEAD claim.` |
| 27 | `Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python` |
| 28 | `Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2` |
| 29 | `                (Rust toolchain not used by this command; the crate side of the` |
| 30 | `                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)` |
| 31 | `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check` |
| 32 | `Working dir   : /home/node/work/memdio` |
| 33 | `Exit code     : 0  →  PASS` |
| 34 | `================================================================================` |
| 35 | `COMMAND OUTPUT` |
| 36 | `--------------------------------------------------------------------------------` |
| 37 | `--check OK: no drift` |
| 38 | `EXIT=0` |
| 39 | `--------------------------------------------------------------------------------` |
| 40 | `GOLDEN FILES COMPARED BY --check` |
| 41 | `  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata` |
| 42 | `                                             fields are excluded from the stable` |
| 43 | `                                             comparison, see stable_document())` |
| 44 | `  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)` |
| 45 | `  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)` |
| 46 | `--------------------------------------------------------------------------------` |
| 47 | `NOTES` |
| 48 | `  - Re-run in this session against the current source state; previous file` |
| 49 | `    (2026-12-16T18:47Z) is superseded by this one.` |
| 50 | `  - No repository source was edited to produce this evidence.` |
| 51 | `================================================================================` |

Raw verbatim (no prefix):

```
                clean-HEAD claim.
Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python
Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2
                (Rust toolchain not used by this command; the crate side of the
                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)
Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check
Working dir   : /home/node/work/memdio
Exit code     : 0  →  PASS
================================================================================
COMMAND OUTPUT
--------------------------------------------------------------------------------
--check OK: no drift
EXIT=0
--------------------------------------------------------------------------------
GOLDEN FILES COMPARED BY --check
  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata
                                             fields are excluded from the stable
                                             comparison, see stable_document())
  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)
  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)
--------------------------------------------------------------------------------
NOTES
  - Re-run in this session against the current source state; previous file
    (2026-12-16T18:47Z) is superseded by this one.
  - No repository source was edited to produce this evidence.
================================================================================
```

## Notes on the window

- **Line 26** — closing clause of a wrapped sentence ending `… clean-HEAD claim.`; indented 16 spaces.
- **Lines 27–33** — the run metadata block. The labels use aligned colons: `Interpreter` / `Tool
  versions` / `Exact command` / `Working dir` / `Exit code` are padded so their colons line up.
  - **Line 27** — the interpreter line; between `Python 3.11.2` and the absolute path sits a single
    em dash (—, U+2014, shown `M-bM-^@M-^T` under `cat -A`).
  - **Lines 29–30** — a two-line wrapped parenthetical (16-space indent) explaining the Rust toolchain
    is not used by this command, with the crate side pinned to `1.79.0` via
    `memdio-rs/rust-toolchain.toml`.
  - **Line 31** — the exact command: `uv run python memdio-rs/tests/gen_parity_goldens.py --check`.
  - **Line 33** — the exit-code line; between `0` and `PASS` sits a single right-arrow (→, U+2192,
    shown `M-bM-^FM-^R` under `cat -A`).
- **Line 34** — the `=` rule (80 `=`).
- **Lines 35–38** — the `COMMAND OUTPUT` region: the `-` rule (line 36), `--check OK: no drift`
  (line 37), and `EXIT=0` (line 38).
- **Line 39** — a `-` rule (80 `-`).
- **Lines 40–45** — the `GOLDEN FILES COMPARED BY --check` section. Line 41 lists
  `tests/parity_vectors/codec_vectors.json` with a parenthetical wrapped across lines 42–43 (the
  continuation lines are space-padded to align under the parenthetical start). Line 44 lists
  `tests/parity_vectors/signals.bin` with its parenthetical; line 45 lists
  `memdio-rs/tests/parity_goldens.rs` with its parenthetical.
- **Line 46** — a `-` rule.
- **Lines 47–50** — the `NOTES` header (line 47) and two bullets (lines 48–50); the first bullet is
  wrapped across lines 48–49, the second is a single line on 50.
- **Line 51** — the closing `=` rule (80 `=`).
- No line carries trailing whitespace (confirmed via `cat -A`; grep for `[ \t]+$` over the window
  returned nothing).

## Non-ASCII inventory (window L26–51)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH `—` | 27 |
| U+2192 | RIGHTWARDS ARROW `→` | 33 |

Under `cat -A` the em dash renders as the byte sequence `M-bM-^@M-^T` (UTF-8 E2 80 94) and the arrow as
`M-bM-^FM-^R` (UTF-8 E2 86 92). No other non-ASCII code point appears in the window.

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 26–51 of `c1-goldens-check.txt` (3,003 B / 51 L, tracked and clean, blob `4dea9ae1…`) are quoted
verbatim above. This 26-line window is the tail of the criterion-1 golden-check evidence: the run
metadata block (interpreter with em dash, tool versions, the two-line Rust-toolchain parenthetical, the
exact `uv run … gen_parity_goldens.py --check` command, working dir, and the exit-code line with an
arrow), the `COMMAND OUTPUT` region (`--check OK: no drift`, `EXIT=0`), the `GOLDEN FILES COMPARED BY
--check` section enumerating the three compared golden files, and the `NOTES` section. The window
carries two non-ASCII characters: an em dash (U+2014) on line 27 and an arrow (U+2192) on line 33.
