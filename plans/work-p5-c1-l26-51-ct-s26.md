# P5-C1-L26-51-CT-S26 — Lines 26–51 (verbatim) of `c1-goldens-check.txt`

**Task:** Quote lines 26–51 of `phase5-results/c1-goldens-check.txt` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `nl`/`cat -A` (line numbers + whitespace markers),
`grep -P` (non-ASCII scan), and `git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **51 lines / 3,003 bytes**, SHA-256 `68f5344e…b739`, tracked and clean (HEAD blob
`4dea9ae1…`). Lines 26–51 (26 lines) are the **tail** of the golden-vectors evidence record, past the
earlier header. They comprise: the closing of the "Dirty state" note (line 26, a 16-space-indented
continuation ending in `clean-HEAD claim.`); the interpreter / tool-versions / exact-command / working-dir
/ exit-code metadata block (lines 27–33, with two wrapped lines for the tool-versions entry at 29–30);
the `=` rule (line 34); the COMMAND OUTPUT section (lines 35–38: title, `-` rule, `--check OK: no drift`,
`EXIT=0`, closing `-` rule); the GOLDEN FILES COMPARED BY --check section (lines 40–45: title, three
golden-file entries with parenthetical notes — the first entry's note wrapping across lines 41–43 with
continuation indent aligned under the parenthetical, and a `-` rule at 46); and the NOTES section
(lines 47–51: title, two bullet notes, and a closing `=` rule at 51). The window **contains non-ASCII**:
an em dash (—, U+2014) on line 27 and a rightwards arrow (→, U+2192) on line 33.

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

- **Line 26** — the closing 16-space-indented continuation of the "Dirty state" note (`…clean-HEAD
  claim.`).
- **Line 27** — the `Interpreter` line; the dash after `Python 3.11.2` is an em dash (U+2014, shown
  `M-bM-^@M-^T` under `cat -A`).
- **Line 28** — `Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2`.
- **Lines 29–30** — the wrapped continuation of the tool-versions entry (16-space indent), noting the
  crate side is pinned to 1.79.0.
- **Line 31** — `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check`.
- **Line 32** — `Working dir   : /home/node/work/memdio`.
- **Line 33** — `Exit code     : 0  →  PASS`; the arrow between `0` and `PASS` is a rightwards arrow
  (U+2192, shown `M-bM-^FM-^R` under `cat -A`).
- **Lines 34–38** — COMMAND OUTPUT section: `=` rule, title, `-` rule, `--check OK: no drift`, `EXIT=0`,
  and a closing `-` rule.
- **Lines 40–45** — GOLDEN FILES COMPARED BY --check: title and three golden-file entries with
  parenthetical notes. The first entry (`codec_vectors.json`) has a note that wraps across lines 41–43
  with continuation indentation aligned under the parenthetical (`fields are excluded from the stable
  comparison, see stable_document()`); the second (`signals.bin`) is a raw LE f64 sidecar sha256-pinned;
  the third (`parity_goldens.rs`) is const golden bytes + sha256 pins.
- **Line 46** — a `-` rule.
- **Lines 47–51** — NOTES section: title, two bullet notes (re-run against current source; previous
  file `2026-12-16T18:47Z` superseded; no repository source edited), and a closing `=` rule.
- The label colons on lines 27–32 align at the same column; wrapped continuation lines are indented 16
  spaces (29–30) or aligned under the parenthetical (42–43), and bullet continuations are indented 4
  spaces (49).

## Non-ASCII inventory (window L26–51)

| Code point | Name | Line |
|---|---|---|
| U+2014 | EM DASH `—` | 27 |
| U+2192 | RIGHTWARDS ARROW `→` | 33 |

Under `cat -A` the em dash renders as `M-bM-^@M-^T` (UTF-8 E2 80 94) and the rightwards arrow as
`M-bM-^FM-^R` (UTF-8 E2 86 92).

## Read-only confirmation

`git status --porcelain` shows only the pre-existing shared-worktree baseline changes ` M
memdio-issues.md` and ` M status.md` (both present before this task and untouched by it). No file was
created, moved, deleted, or modified; no Git-mutating command was run; no benchmark was executed. The
only new artifact is this report.

## Conclusion

Lines 26–51 of `c1-goldens-check.txt` (3,003 B / 51 L, tracked and clean, blob `4dea9ae1…`) are quoted
verbatim above. This 26-line window is the file's tail: the closing of the "Dirty state" note, the
interpreter/tool-versions/exact-command/working-dir/exit-code metadata block (with a wrapped
tool-versions continuation), the COMMAND OUTPUT section (`--check OK: no drift`, `EXIT=0`), the
GOLDEN FILES COMPARED BY --check section (three golden-file entries, the first with a two-line wrapped
note), and the NOTES section (supersession of the prior `2026-12-16T18:47Z` file; no repository source
edited). Non-ASCII in the window: em dash (U+2014, line 27) and rightwards arrow (U+2192, line 33).
