# Work C12 — Criterion-12 Rust Verification Audit

- Repository: `/home/node/work/memdio`
- Branch: `phase5-parity`
- Crate: `/home/node/work/memdio/memdio-rs`
- Date: 2026-12-16
- Scope: read-only audit. No tracked source file was modified.
- Full captured loop output: `/home/node/work/memdio/phase5-results/c12-rust-verification-loop.txt`
  (raw per-command captures also kept in `phase5-results/c12-raw-*.txt`)

## 1. Loop results

| # | Command (run from `memdio-rs/`) | Exit | Result |
|---|---|---|---|
| 1 | `cargo fmt --check` | 0 | PASS — no formatting diffs |
| 2 | `cargo clippy --all-targets -- -D warnings` | 1 | BLOCKED/FAIL — `cargo-clippy` is not installed for the pinned 1.79.0 toolchain |
| 3 | `cargo test --locked` | 0 | PASS — 115 tests passed, 0 failed (29 + 72 + 5 + 8 + 1), with 3 lib warnings + 53 test warnings |
| 4 | `cargo machete` | 101 | BLOCKED/FAIL — `error: no such command: machete` (not installed) |
| 5 | `cargo deny check` | 101 | BLOCKED/FAIL — `error: no such command: deny` (not installed) |

Tool versions:
- `rustc 1.79.0 (129f3b996 2024-06-10)`
- `cargo 1.79.0 (ffa9cf99a 2024-06-03)`
- `rustfmt 1.7.0-stable (129f3b9 2024-06-10)`
- `cargo clippy --version` → exit 1: `error: 'cargo-clippy' is not installed for the toolchain '1.79.0-x86_64-unknown-linux-gnu'.`
- `cargo machete --version` → exit 101: `error: no such command: machete`
- `cargo deny --version` → exit 101: `error: no such command: deny`

Environment notes:
- `rust-toolchain.toml` pins 1.79.0; it is the active toolchain.
- Installed components for 1.79.0: cargo, rust-std, rustc, rustfmt. **No clippy component.**
- `stable` toolchain has clippy installed, but it was deliberately NOT used because the project guide requires respecting the 1.79 toolchain pin; the criterion loop was not silently re-pointed to stable.
- `~/.cargo/bin` contains no `cargo-machete` or `cargo-deny` binaries; `cargo --list` has neither command.
- No heavy toolchains/components/packages were installed. `deny.toml` / `.deny.toml` is absent from both `memdio-rs/` and the repo root, which is an additional prerequisite for `cargo deny check`.

## 2. Exact blocker errors (verbatim)

`cargo clippy --all-targets -- -D warnings`:
```
error: 'cargo-clippy' is not installed for the toolchain '1.79.0-x86_64-unknown-linux-gnu'.
help: run `rustup component add --toolchain 1.79.0-x86_64-unknown-linux-gnu clippy` to install it
```
exit code: 1

`cargo machete`:
```
error: no such command: `machete`

	View all installed commands with `cargo --list`
	Find a package to install `machete` with `cargo search cargo-machete`
```
exit code: 101

`cargo deny check`:
```
error: no such command: `deny`

	Did you mean `bench`?

	View all installed commands with `cargo --list`
	Find a package to install `deny` with `cargo search cargo-deny`
```
exit code: 101

## 3. Compiler warnings (would fail `-D warnings` once clippy is installed)

Captured from `cargo test --locked` (`[warn(unused)]`, `[warn(dead_code)]`, `[warn(non_snake_case)]`).
No source edits were made in this task.

### 3.1 `memdio-rs` lib — 3 warnings

1. **`src/dsp.rs:35:48`** — `warning: unused import: MC3M_CHANNELS`
   - Current: `use crate::multichannel::{mc3m_bytes_to_slots, MC3M_CHANNELS};`
   - Minimal fix: drop `MC3M_CHANNELS` from the import:
     `use crate::multichannel::mc3m_bytes_to_slots;`
   - Note: `MC3M_CHANNELS` appears nowhere else in `dsp.rs` (grep returns only line 35).

2. **`src/lib.rs:451:13`** — `warning: variable does not need to be mutable`
   - Current: `let mut ang = -2.0 * std::f64::consts::PI / len as f64;`
   - Minimal fix: `let ang = -2.0 * std::f64::consts::PI / len as f64;` (remove `mut`).
   - Note: `ang` is only read on lines 452–453 (`ang.cos()`, `ang.sin()`).

3. **`src/lib.rs:487:9`** — `warning: unused variable: n`
   - Current: `let n = segment.len();` inside `decode_segment` (starts line 483); only referenced in the comment on line 488.
   - Minimal fix: delete line 487 and optionally reword the comment to avoid the bare `n` (e.g. "exactly `segment.len()` samples"). `n` is not used in the function body.

### 3.2 `tests/byte_parity.rs` — 53 warnings

4. **`tests/byte_parity.rs:34:5`** — `warning: field description is never read` (`dead_code`)
   - In `struct TestVector { ... description: &'static str, ... }`.
   - Minimal fix options:
     - rename field to `_description` (and any initializer key), or
     - add `#[allow(dead_code)]` on the field, or
     - actually assert/use the description in a test helper.
   - Recommended minimal: `#[allow(dead_code)]` above `description` if the field is intentional metadata for golden vector readability; otherwise rename.

5. **`tests/byte_parity.rs:463–488` and `611–636`** — 52 × `warning: function ... should have a snake case name` (`non_snake_case`)
   - Generated test functions via macros:
     - `s1_tests!` names: `s1_header_C0_EMPTY`, `s1_header_C1_A`, `s1_header_C1_B00`, `s1_header_C1_BFF`, `s1_header_C2_B222`, `s1_header_C2_B223`, `s1_header_C2_B224`, `s1_header_C2_B255`, `s1_header_C2_B446`, `s1_header_C2_B669`, `s1_header_C3_RAND64`, `s1_header_C3_RAND4096`, `s1_header_C4_ZERO_RUN`, `s1_header_C4_FF_RUN`, `s1_header_C4_ALTERNATING`, `s1_header_C4_ALLBYTE_X8`, `s1_header_C4_TWO_BLOCKS`, `s1_header_C4_FOUR_BLOCKS`, `s1_header_C5_MEMOIRE`, `s1_header_C5_CJK`, `s1_header_C5_EMOJI`, `s1_header_C5_COMBINING`, `s1_header_C5_RTL`, `s1_header_C5_EMBEDDED_NUL`, `s1_header_C5_U1F3B6`, `s1_header_C6_1MIB` (lines 463–488).
     - `s8_tests!` names: `s8_framed_C0_EMPTY`, `s8_framed_C1_A`, `s8_framed_C1_B00`, `s8_framed_C1_BFF`, `s8_framed_C2_B222`, `s8_framed_C2_B223`, `s8_framed_C2_B224`, `s8_framed_C2_B255`, `s8_framed_C2_B446`, `s8_framed_C2_B669`, `s8_framed_C3_RAND64`, `s8_framed_C3_RAND4096`, `s8_framed_C4_ZERO_RUN`, `s8_framed_C4_FF_RUN`, `s8_framed_C4_ALTERNATING`, `s8_framed_C4_ALLBYTE_X8`, `s8_framed_C4_TWO_BLOCKS`, `s8_framed_C4_FOUR_BLOCKS`, `s8_framed_C5_MEMOIRE`, `s8_framed_C5_CJK`, `s8_framed_C5_EMOJI`, `s8_framed_C5_COMBINING`, `s8_framed_C5_RTL`, `s8_framed_C5_EMBEDDED_NUL`, `s8_framed_C5_U1F3B6`, `s8_framed_C6_1MIB` (lines 611–636).
   - Minimal fix options:
     - add crate-level `#![allow(non_snake_case)]` at the top of `tests/byte_parity.rs` (keeps vector-derived scenario names and avoids renaming 52 macro-generated test names), or
     - rename the 52 macro identifiers/pairs to snake_case (e.g. `s1_header_c0_empty`) — more invasive, changes test names.
   - Recommended minimal: file-level `#![allow(non_snake_case)]` with a short comment that names mirror golden scenario IDs.
   - Note: this warning set only appears with `--all-targets` / test compilation; `cargo clippy --all-targets -- -D warnings` would fail on these once clippy is available unless fixed or explicitly allowed.

## 4. Minimal remediation plan (not executed — requires approval)

1. Add clippy to the pinned toolchain:
   `rustup component add --toolchain 1.79.0-x86_64-unknown-linux-gnu clippy`
   (report/approve first; not installed in this task).
2. Install cargo-machete and cargo-deny (or provide prebuilt binaries) — not installed in this task.
3. Add a repo `deny.toml` suitable for the crate's licenses/dependency policy before `cargo deny check`.
4. Commit the source fixes from §3 (3 lib warnings + test file warnings), then re-run the full loop:
   `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check`.

## 5. Conclusion

- `cargo fmt --check`: **PASS**
- `cargo test --locked`: **PASS** (115/115 tests, exit 0, but emits warnings)
- `cargo clippy --all-targets -- -D warnings`: **BLOCKED** (clippy missing for 1.79.0) — cannot certify clean; warnings documented above.
- `cargo machete`: **BLOCKED** (command missing)
- `cargo deny check`: **BLOCKED** (command missing; also no `deny.toml`)

Criterion-12 loop is **not fully green** in this environment until the missing tools are approved/installed and the listed warnings are fixed. No source edits were made per task instructions.
