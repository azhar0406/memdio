# Work Plan — P5 C1 evidence check AZ (s26)

**Task:** Verify the size, SHA-256, and line count of `phase5-results/c1-goldens-check.txt` and quote

| Git | tracked, clean |

| Line | Content (byte-exact) |
|---:|---|
| **L30** | `                repo is pinned to 1.79.0 by memdio-rs/rust-toolchain.toml)` |
| **L31** | `Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check` |
| **L32** | `Working dir   : /home/node/work/memdio` |
| **L33** | `                Exit code     : 0  →  PASS` (arrow `→` = U+2192, 3-byte UTF-8) |
| **L34** | `==================================================================================` (80 `=` chars) |
| **L35** | `COMMAND OUTPUT` |

## 4. Conclusion
`phase5-results/c1-goldens-check.txt` is **51 lines / 3,003 B**, SHA-256
**`68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739`**, tracked, clean,
newline-terminated. **Lines 30–35** are quoted byte-exact above: the toolchain-pin note (L30),
the **`Exact command : uv run python memdio-rs/tests/gen_parity_goldens.py --check`** (L31, the
criterion-1 proof), the **`Working dir`** (L32), **`Exit code : 0 → PASS`** (L33, with the U+2192
arrow), the **80-`=` rule (L34)**, and the **`COMMAND OUTPUT`** header (L35). **0 discrepancies;
no file was modified; no command re-run.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark.*
