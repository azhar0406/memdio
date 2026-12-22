# P5-C1-EVIDENCE-CHECK-AZ-S26 — c1-goldens-check.txt size/sha/lines + verbatim L30–L35

**Task:** Verify the size, SHA-256, and line count of `phase5-results/c1-goldens-check.txt` and quote
lines 30–35 verbatim (byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
or decision file was edited; no Git mutation; no network; no benchmark. The C1 goldens-check command
was **not** re-executed.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check.txt` |
| **Lines (`wc -l`)** | **51** |
| **Bytes (`wc -c`)** | **3,003 B** |
| **SHA-256** | `68f5344e85b7760da6f4d4c4496ea1 c728fa246e222fdf6882d8e9fe26c5b739` |
| SHA-256 (16-prefix) | `68f5344e85b7760d` |
| Git | tracked, clean |
| mtime | 2026-12-17 03:xxZ |
| Final byte | `\n` (newline-terminated; 51 `\n` bytes = 51 physical lines) |

## 2. Lines 30–35 verbatim (byte-exact, `cat -A`)

| Line | Content (byte-exact) |
|---:|---|
| **L30** | `                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)` |
| **L31** | `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check` |
| **L32** | `Working dir   : /home/node/work/memdio` |
| **L33** | `                Exit code     : 0  →  PASS` (arrow `→` = U+2192, 3-byte UTF-8) |
| **L34** | `==============================================================================` (80 `=` chars) |
| **L35** | `COMMAND OUTPUT` |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` output).

### Line-level detail

- **L30** — the **last line of the "toolchain" note** block: the rationale that the repo is pinned
  to the **1.79.0** Rust toolchain by `memdio-rs/rust-toolchain.toml` (the `)` closes the note's
  opening paren). 16-space indent.
- **L31** — the **`Exact command :`** field: `uv run python memdio-rs/tests/gen_parity_goldens.py
  --check` — the criterion-1 golden-vector **check** command (via `uv run`), exactly the proof invoked
  for "Golden vectors are stable."
- **L32** — the **`Working dir :`** field: `/home/node/work/memdio` (the repo root).
- **L33** — the **`Exit code :`** field: `0` followed by a right-arrow `→` (U+2192) and `PASS` — i.e.
  **exit code 0 → PASS**. The arrow is the sole non-ASCII character on L33.
- **L34** — the **80-`=` rule** separating the header/command block from the `COMMAND OUTPUT` section.
- **L35** — the **`COMMAND OUTPUT`** section header (the captured stdout begins after this line).

## 3. Cross-check

- Identity (51 L / 3,003 B / sha `68f5344e…`) and the L30–L35 content are consistent with the earlier
  C1 tasks this session (the shared `c1-goldens-check.txt`, present identically in both the s24 and
  final-s24 manifests — the manifest-diff AB task recorded the same 3,003 B / `68f5344e…`).
  **Live re-measure confirms 0 drift.**
- L31's exact command (`gen_parity_goldens.py --check`) is the **criterion-1 proof** (Phase 5 exit
  criterion 1: "Golden vectors are stable… `gen_parity_goldens.py --check` exits 0, local-only"),
  and L33's `0 → PASS` is the matching **exit-code 0 / PASS** verdict for that run.
- The 80-`=` rule (L34) and the `COMMAND OUTPUT` header (L35) follow the same header/output-block
  layout as the other C*-evidence files (C2/C14).

## 4. Conclusion

`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 B**, SHA-256
**`68f5344e85b7760da6f4d4c4496ea1 c728fa246e222fdf6882d8e9fe26c5b739`**, tracked, clean,
newline-terminated. **Lines 30–35** are quoted byte-exact above: the toolchain-pin note (L30), the
**`Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check`** (L31, the
criterion-1 proof), the **`Working dir`** (L32), **`Exit code : 0 → PASS`** (L33, with the U+2192
arrow), the 80-`=` rule (L34), and the **`COMMAND OUTPUT`** header (L35). **0 discrepancies; no file
was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark; the C1 command was not re-executed.*