# WORK — P5 C12 version facts (session 26, read-only)

**Task:** record the rustc/cargo/toolchain versions found in the C12 evidence files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark, test or build. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Canonical record — `phase5-results/c12-rust-verification-loop.txt` (107 lines, 6,875 B, sha256 `743c2444…`)

From its `VERSIONS` block (`:39–47`) and toolchain contract (`:6–17`):

| Tool | Version |
|---|---|
| rustc | `1.85.0 (4d91de4e4 2025-02-17)` |
| cargo | `1.85.0 (d73d2caf9 2024-12-31)` |
| rustfmt | `1.8.0-stable (4d91de4e48 2025-02-17)` |
| clippy | `0.1.85 (4d91de4e48 2025-02-17)` |
| cargo-machete | `0.10.1` |
| cargo-deny | `0.22.3` |
| maturin | `1.16.0` |
| rustup (installer) | `1.29.3` |

Toolchain contract, as recorded and as verified live:

- `memdio-rs/rust-toolchain.toml`: `channel = "1.85.0"`, `profile = "minimal"`, `components = ["rustfmt", "cargo", "clippy"]` (sha256 `c5d4a3a3…43b9bd`, matching the record's input hash at `:29`).
- `memdio-rs/Cargo.toml`: `rust-version = "1.85"`.
- `.github/workflows/rust.yml:42,103` and `parity.yml:50`: `toolchain: "1.85.0"` (was 1.79.0).
- Authority: supervisor vote `v1797491336` = A, recorded in `decisions.md:190` and `:205–206`.

## 2. Previous record — `phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (23,812 B)

- rustc `1.100.1 (20ddd0171 2026-11-25)` (`:36`)
- cargo `1.100.1 (3acc79c0c 2026-11-05)` (`:37`)
- Toolchain: `stable` (rust-toolchain.toml bumped from 1.79.0 to stable for pyo3 0.29.0) (`:7–8`)

## 3. Stale root transcript — `phase5-results/c12-raw-versions.txt` (835 B, "not to be used" per INDEX.md)

- rustc `1.79.0 (129f3b996 2024-06-10)`
- cargo `1.79.0 (ffa9cf99a 2024-06-03)`
- rustfmt `1.7.0-stable (129f3b9 2024-06-10)`
- clippy: not installed for `1.79.0` (exit 1)
- cargo-machete: no such command (exit 101)
- cargo-deny: no such command (exit 101)

This is the old 1.79.0 pin state; it must not be cited as current.

## 4. Live check at this capture

| Where | rustc | cargo |
|---|---|---|
| Repo root (no `rust-toolchain.toml` override) | `1.100.1 (20ddd0171 2026-11-25)` | `1.100.1 (3acc79c0c 2026-11-05)` |
| Inside `memdio-rs/` (pinned by `rust-toolchain.toml`) | `1.85.0 (4d91de4e4 2025-02-17)` | `1.85.0 (d73d2caf9 2024-12-31)` |

The `memdio-rs/` versions match the canonical record exactly. The root-directory default (`stable` = 1.100.1) is the host default and is not the project's build toolchain.

## 5. Defects / notes

1. **Contradiction with `plans/work-p5-c12-files-s26.md`:** that note says clippy/machete/deny were "BLOCKED (tools not installed on the capture host)". The canonical record lists clippy `0.1.85`, cargo-machete `0.10.1`, cargo-deny `0.22.3` installed and all five steps exit 0. Only the stale `c12-raw-versions.txt` (1.79.0) shows missing tools. `phase5-results/INDEX.md:22` carries the stale "BLOCKED" wording.
2. Three distinct toolchain states exist in the evidence set (1.79.0 stale / 1.100.1 pre-fix / 1.85.0 canonical); always name the file when quoting a version.
3. The MSRV pin is exact (`1.85.0`), not `stable`; a build outside `memdio-rs/` does not pick it up.

## 6. Commands used (read-only)

```bash
sed -n '1,50p;100,107p' phase5-results/c12-rust-verification-loop.txt
grep -n -i 'rustc|cargo |toolchain|rustup' phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt
cat phase5-results/c12-raw-versions.txt
cat memdio-rs/rust-toolchain.toml
grep -n 'rust-version' memdio-rs/Cargo.toml
grep -n 'toolchain' .github/workflows/rust.yml .github/workflows/parity.yml
rustc --version; cargo --version                       # repo root
cd memdio-rs && rustc --version && cargo --version     # pinned
grep -n 'v1797491336' decisions.md
```

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c12-versions-facts-s26.md` | created (this report) |
