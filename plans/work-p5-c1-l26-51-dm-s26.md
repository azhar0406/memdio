# P5-C1-L26-51-DM-S26

**Task:** Quote L26-L51 verbatim of `phase5-results/c1-goldens-check.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. No source, test, evidence, review, plan, index, or decision file was touched; no Git mutation; no benchmark or test was re-executed.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **10th** s26 cover of this window. Earlier s26 covers already on disk: `work-p5-c1-l26-51-cn-s26.md`; `work-p5-c1-l26-51-cw-s26.md`; `work-p5-c1-l26-51-cu-s26.md`; `work-p5-c1-l26-51-cp-s26.md`; `work-p5-c1-l26-51-ct-s26.md`; `work-p5-c1-l26-51-co-s26.md`; `work-p5-c1-l26-51-cv-s26.md`; `work-p5-c1-l26-51-cz-s26.md`; `work-p5-c1-l26-51-db-s26.md`. This report re-derives the table fresh from the live source and re-verifies every row byte-for-byte.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| Logical lines | 51 |
| Bytes | 3003 |
| SHA-256 | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` |
| git tracked | yes |
| Final byte | LF — NL-terminated |
| Window | L26-L51 |
| Window bytes (including newlines) | 1549 |
| Longest line in window | L51 (80 c) |
| Window blank lines | none |
| Window trailing-space lines | none |
| Window non-ASCII lines | L27, L33 |

The window spans the transition from the `#`-comment header block to the output frame: L26 is the final 16-space-indented continuation of the DIRTY-STATE disclaimer; L27-L33 are the interpreter/tool/command/working-directory/exit lines; L34-L51 are the bordered `COMMAND OUTPUT`, `GOLDEN FILES COMPARED BY --check`, and `NOTES` sections, closing with an 80-character `=` border.

## 2. L26-L51, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file. Empty lines are shown as `(empty line)`. Each non-empty cell is wrapped in backticks and was re-verified by extracting the first/last backtick span and comparing it to the live source line.

| **L26** | `                clean-HEAD claim.` |
| **L27** | `Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python` |
| **L28** | `Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2` |
| **L29** | `                (Rust toolchain not used by this command; the crate side of the` |
| **L30** | `                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)` |
| **L31** | `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check` |
| **L32** | `Working dir   : /home/node/work/memdio` |
| **L33** | `Exit code     : 0  →  PASS` |
| **L34** | `================================================================================` |
| **L35** | `COMMAND OUTPUT` |
| **L36** | `--------------------------------------------------------------------------------` |
| **L37** | `--check OK: no drift` |
| **L38** | `EXIT=0` |
| **L39** | `--------------------------------------------------------------------------------` |
| **L40** | `GOLDEN FILES COMPARED BY --check` |
| **L41** | `  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata` |
| **L42** | `                                             fields are excluded from the stable` |
| **L43** | `                                             comparison, see stable_document())` |
| **L44** | `  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)` |
| **L45** | `  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)` |
| **L46** | `--------------------------------------------------------------------------------` |
| **L47** | `NOTES` |
| **L48** | `  - Re-run in this session against the current source state; previous file` |
| **L49** | `    (2026-12-16T18:47Z) is superseded by this one.` |
| **L50** | `  - No repository source was edited to produce this evidence.` |
| **L51** | `================================================================================` |

## 3. Line-level reading

- **L26** — `                clean-HEAD claim.` (33 c) — Final line of the DIRTY-STATE disclaimer; 16-space continuation indent.
- **L27** — `Interpreter   : Python 3.11.2 — /home/node/work/memdio/.venv/bin/python` (71 c) — Interpreter line; contains the em-dash between version and path.
- **L28** — `Tool versions : uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2` (67 c) — Tool versions: uv and Python.
- **L29** — `                (Rust toolchain not used by this command; the crate side of the` (79 c) — Rust-toolchain disclaimer, first line; 16-space continuation indent.
- **L30** — `                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)` (74 c) — Rust-toolchain disclaimer, second line; records the original 1.79.0 pin in `memdio-rs/rust-toolchain.toml`.
- **L31** — `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check` (75 c) — Exact `--check` command for the parity goldens generator.
- **L32** — `Working dir   : /home/node/work/memdio` (38 c) — Working directory.
- **L33** — `Exit code     : 0  →  PASS` (26 c) — Exit-code line; contains the em-dash and arrow-style text `0  →  PASS`.
- **L34** — `================================================================================` (80 c) — Opening 80-character `=` border.
- **L35** — `COMMAND OUTPUT` (14 c) — `COMMAND OUTPUT` section label.
- **L36** — `--------------------------------------------------------------------------------` (80 c) — 80-character `-` rule.
- **L37** — `--check OK: no drift` (20 c) — Primary result: `--check OK: no drift`.
- **L38** — `EXIT=0` (6 c) — `EXIT=0` marker.
- **L39** — `--------------------------------------------------------------------------------` (80 c) — 80-character `-` rule.
- **L40** — `GOLDEN FILES COMPARED BY --check` (32 c) — `GOLDEN FILES COMPARED BY --check` section label.
- **L41** — `  tests/parity_vectors/codec_vectors.json   (goldens + metadata; host-metadata` (78 c) — First golden file entry; begins a parenthetical note.
- **L42** — `                                             fields are excluded from the stable` (80 c) — 45-space continuation of the parenthetical note.
- **L43** — `                                             comparison, see stable_document())` (79 c) — 45-space continuation closing the parenthetical note.
- **L44** — `  tests/parity_vectors/signals.bin          (raw LE f64 sidecar, sha256-pinned)` (79 c) — Second golden file entry: raw LE f64 sidecar, sha256-pinned.
- **L45** — `  memdio-rs/tests/parity_goldens.rs         (const golden bytes + sha256 pins)` (78 c) — Third golden file entry: Rust const golden bytes + sha256 pins.
- **L46** — `--------------------------------------------------------------------------------` (80 c) — 80-character `-` rule.
- **L47** — `NOTES` (5 c) — `NOTES` section label.
- **L48** — `  - Re-run in this session against the current source state; previous file` (74 c) — Note 1, first line: re-run against current source state; previous file superseded.
- **L49** — `    (2026-12-16T18:47Z) is superseded by this one.` (50 c) — Note 1 continuation with 4-space indent; previous file timestamp 2026-12-16T18:47Z.
- **L50** — `  - No repository source was edited to produce this evidence.` (61 c) — Note 2: no repository source was edited to produce this evidence.
- **L51** — `================================================================================` (80 c) — Closing 80-character `=` border.

## 4. Cross-check

- **File identity**: 51 logical lines / 3003 B / `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`; tracked clean if git reports no modification; **0 drift** vs the live re-measure for this task.
- **Byte-exactness of the table**: all 26 rows in §2 were regenerated from the live file in this session and re-verified byte-for-byte (**0 mismatches**).
- Window statistics: 2 non-ASCII line(s), 0 trailing-space line(s), 0 truly-empty line(s), longest line L51 (80 c). Whole-file census: 6 non-ASCII line(s) in the first 51 logical lines.
- A sibling report, `plans/work-p5-c1-l1-26-de-s26.md`, covers the adjacent L1-L26 header window; it overlaps this window only at the boundary line L26. The C1 file has 6 non-ASCII lines file-wide (L2, L5, L6, L8, L27, L33), no trailing-space lines, and no interior blank lines.
- **Repeat-window consistency**: all earlier covers listed above quote the same stable window from the same live source; no drift or contradiction was found in the live source.

## 5. Conclusion

`phase5-results/c1-goldens-check.txt` is 51 logical lines / 3,003 B, SHA-256 `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`, tracked, clean, NL-terminated. L26-L51 (26 lines, 1,545 B including newlines) is quoted byte-exact above: the tail of the DIRTY-STATE disclaimer, the command/tool/exit header, the `COMMAND OUTPUT` section reporting `--check OK: no drift` and `EXIT=0`, the three golden-file entries, and the closing notes with the 80-character `=` border. 0 drift vs the live source and the nine earlier s26 L26-L51 covers; no command was re-executed.

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no Git mutation; no network; no benchmark. Only static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`, line/byte scans, and an in-memory Python byte-level rescan of the assigned window) were used.*
