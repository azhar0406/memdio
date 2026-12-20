# P5-C12-EVIDENCE-FACTS-SH-S26 — live verification of the C12 Rust verification-loop evidence

**Capture:** 2026-12-18T05:31:37Z (UTC, s26) · repo `/home/node/work/memdio` · branch `phase5-parity`
· HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Mode:** read-only — only this report file written; no source/plan/review/evidence edits, no Git
mutation, no build/test/benchmark, no re-run of any recorded cargo/maturin/pytest command, no network
call.
**Baseline tracked changes** (untouched): ` M decisions.md`, ` M memdio-issues.md`, ` M status.md`.
**Tooling note:** `memdio search` returned "database is locked" at capture time; checks used
read-only shell tools.

## 1. Requested identity — VERIFIED live

Target: **`phase5-results/c12-rust-verification-loop.txt`**:

| Property | Requested | Live at 05:31:37Z | Verdict |
|---|---|---|---|
| bytes | 6,875 B | `stat -c %s` = **6875**; Python `len(bytes)` = **6875**; `git cat-file -s HEAD:<path>` = **6875** | **VERIFIED** |
| lines | 107 | `wc -l` = **107**; LF count = **107**; Python `splitlines()` = **107**; CR count = **0**; ends with LF | **VERIFIED** |
| sha256 | `743c2444…` | **`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`**; live file == `git show HEAD:<path>` | **VERIFIED** |
| Git | tracked, clean | `git status --porcelain <path>` empty; index mode **100644** (blob `4bc8a784…ffee`); `git diff --stat HEAD -- <path>` empty; last touching commit `dfdef82` | **VERIFIED** |
| mtime | frozen | **2026-12-17 07:46:33Z** (`457714646` ns) | frozen |

**Snapshot nuance:**

- final-s24 snapshot copy `source-snapshot-final-s24/tree/phase5-results/c12-rust-verification-loop.txt`
  is identical: 6,875 B / sha `743c2444…6fe79`; final-s24 `manifest.json` L2743–2748 lists `size:
  6875`, `sha256: 743c2444…6fe79`, `mode: 0o644`, `origin: untracked`.
- The older `source-snapshot-s24/` copy (and the nested `source-snapshot-final-s24/tree/phase5-results/
  source-snapshot-s24/…` copy) holds an **earlier, different** artifact: 10,917 B / sha
  `656002ca1a00ef21b3f1552791bbbf23ac63033c8a2f6592f65c71a31af76dc2`, per s24 `manifest.json`
  L2484–2489. It predates this refreshed toolchain-fix record.
- Related sibling (not requested): `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` 23,812 B /
  531 lines / sha `d32760b8…946e0`, also tracked.

## 2. Content — VERIFIED markers (107 lines, 0 CR)

- L1 `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)`; L2–L4
  repo, branch, recorded HEAD `64fae9be…`, dirty-worktree note, cargo cwd `/home/node/work/memdio/memdio-rs`.
- L6–L17 toolchain contract (approved MSRV exception: supervisor vote `v1797491336 = A`; rust-toolchain.toml
  channel `1.85.0`, Cargo.toml rust-version `1.85`, workflow pins `1.79.0 -> 1.85.0`; reason pyo3 0.29
  requires rust-version 1.83; decisions.md "Decision: A"; rustup 1.29.3).
- L19–L23 dependency snapshot: pyo3 family 0.29.3; serde_json 1.0.154 -> 1.0.157; serde 1.0.229 ->
  1.0.230; Cargo.lock sha256 `d424815f…ea95`.
- L25–L37 input hashes (Cargo.toml, Cargo.lock, build.rs, rust-toolchain.toml, lib.rs, dsp.rs,
  multichannel.rs, byte_parity.rs, dsp_parity_and_ecc.rs, deny.toml, rust.yml, parity.yml).
- L39–L46 versions: rustc/cargo 1.85.0, rustfmt 1.8.0-stable, clippy 0.1.85, cargo-machete 0.10.1,
  cargo-deny 0.22.3, maturin 1.16.0; L48–L51 host Linux `a7yr9xquq7` (protected, data only) / Debian
  12 bookworm.
- L53–L60 commands (from `memdio-rs/`, pinned 1.85.0): `cargo fmt --check`, `cargo clippy --all-targets
  -- -D warnings`, `cargo test --locked`, `cargo machete`, `cargo deny check`, then
  `../.venv/bin/maturin develop --locked`, then `MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m
  pytest -q tests/test_native_python_byte_parity.py`.
- L62–L69 results (UTC window, exit code): fmt / clippy / test / machete / deny / maturin / pytest
  **all `exit 0`** (07:46:04Z–07:46:11Z).
- L71–L83 output detail: fmt clean; clippy `0 warnings, 0 errors`; tests 29 + 72 + 5 + 8 + 1 + 0 + 0
  passed, 0 failed (115 passed); machete "didn't find any unused dependencies"; deny `advisories ok,
  bans ok, licenses ok, sources ok` (3 non-fatal license-not-encountered warnings).
- L85–L90 native binding rebuilt: `.so` sha256 `d70bd1e9…fd6a5`, size_bytes=9188200, build_id
  `142fc95a…`, wheel `memdio_rs-0.1.0-cp311-cp311-linux_x86_64.whl` (maturin 1.16.0).
- L92–L93 Python/native parity `11 passed in 1.38s (exit 0)`; L95–L97 source note
  `flat_slots()` rewritten from unstable slice::as_chunks to chunks_exact(4); L99–L102 raw logs and
  previous canonical file reference; L104 evidence generated `2026-12-17T07:46:29Z`; L105–L106 local
  Debian 12 scope, not CI evidence (criterion 13); L107 terminal **`# C12-VERDICT=PASS`**.

## 3. Adjacent observation (read-only, not edited)

`phase5-results/INDEX.md` L22 says c12 is **"PRESENT (fmt/test PASS, clippy/machete/deny
BLOCKED)"** with "tools not installed"; L46 and L52 repeat that c12 is not green (fmt/clippy/machete/
deny missing); L5 says c12 is untracked. Those lines are stale relative to the live artifact: `git
ls-files` shows it tracked (mode 100644, commit `dfdef82`) and the record shows tool versions
installed, all seven steps exit 0 (including clippy, machete, deny), 115 tests passed, and
`C12-VERDICT=PASS`. Flagged only; no file edited.

## 4. Limits

Verifies the stored artifact (identity, Git state, snapshot copies/manifests, content markers); does
not re-execute any recorded command or extend the recorded single-host scope (recorded HEAD
`64fae9be`; current checkout `e1b9066`).

## Verdict

**VERIFIED.** `phase5-results/c12-rust-verification-loop.txt` is live at **6,875 B / 107 LF lines**
(0 CR, fully terminated), sha256
**`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`** (prefix `743c2444`), equal to
its HEAD blob and final-s24 snapshot copy, tracked mode 100644 and clean, mtime 2026-12-17 07:46:33Z;
content records all seven steps exit 0, 115 tests passed, 11 parity tests passed, and
`C12-VERDICT=PASS` (older s24 snapshot copy is a different 10,917 B artifact).
