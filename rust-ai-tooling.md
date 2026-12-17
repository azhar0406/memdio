# Rust AI Tooling Guide

Follow these rules when working on this Rust project. Prefer MCP tools over raw shell commands whenever possible.

> **Project:** memdio · **Rust crate:** `memdio-rs/` (toolchain pinned to 1.85.0 via `rust-toolchain.toml`; approved MSRV exception to the former 1.79 pin, vote v1797491336 Decision A; pyo3 cdylib `memdio_rs_native`).
> **Parity rule:** Rust code ports the Python reference in `memdio_rs/` — ports are parity-verified (byte-identical where the Python defines the format), never approximate.
> MCP servers live in `opencode.json`; skills in `.agents/skills/`; kache config in `.cargo/config.toml`.

## Routing Table

| You need to… | Use |
|---|---|
| Understand / navigate / check code semantically | rust-analyzer MCP |
| Build, test, lint, format, add deps | rust-mcp |
| Research crates, compare, audit CVEs, read docs.rs | cratesio MCP |
| Write / edit Rust | `rust-best-practices` skill |
| Port Python → Rust | `rust-port` skill |
| Review Rust | `rust-review` skill |
| Scaffold, audit env, clean target, gates | ohmyrust |
| Fast builds | kache (automatic — verify with `stats`) |

## Ground Rules

- Prefer MCP tools over shell (`cargo`, `rust-analyzer` CLI, etc.). Reserve grep/rg for string literals and non-code files.
- Never modify or disable kache's wrapper configuration; never set/unset `RUSTC_WRAPPER`.
- Respect the pinned 1.85.0 toolchain (approved MSRV exception from 1.79, vote v1797491336 Decision A). Check MSRV before adding any dependency.
- Skills (BeautifulRust, ohmyrust) override default AI behavior — when in doubt, the skill applies.
- When porting from Python, parity with the reference implementation is mandatory.

## rust-analyzer MCP

- Run diagnostics before and after every edit; run `workspace_diagnostics` when a change could ripple.
- Navigate using `definition`, `references`, and `hover` instead of `grep` / `rg` — they respect types and visibility.
- Use the `rename` tool for renames. Never use `sed` or manual find-replace for symbols.
- If results look stale, call `set_workspace` pointing at `memdio-rs/` and retry.
- Single-file formatting: `rust_analyzer_format`; project-wide: rust-mcp `cargo-fmt`.

## rust-mcp (cargo tools)

Use the full verify loop before declaring any Rust change done:

1. `cargo check`
2. `cargo fmt`
3. `cargo clippy` (no fix flag — report)
4. `cargo test`
5. `cargo machete` (unused dependencies)
6. `cargo deny` (license / security) — when dependencies changed

All green in `memdio-rs/` or it's not done. Report results, don't paraphrase them away.

- Fix loop (auto-fix clippy + remove unused deps): **only with the user's code committed first.**
- Use `rustc-explain` for error codes (e.g. `E0308`) instead of guessing.
- Use `cargo-metadata` for the dependency graph — never hand-parse `Cargo.toml`/`Cargo.lock`.

## cratesio MCP

Before any `cargo add`:

1. Search the crate (`search_crates` / `get_alternatives`)
2. Check health (`get_crate_health`)
3. Run OSV audit (`audit_dependencies`)
4. Confirm MSRV ≤ 1.85 (the pinned toolchain; approved exception from 1.79) (`get_crate_version` / `get_release_timeline`)

Then `cargo add` → `cargo build` → `cargo test` → `cargo machete` (confirm it's actually used).

- Use docs.rs lookup (`get_crate_docs` / `search_docs` / `get_doc_item`) instead of guessing APIs.
- Upgrading a dependency: `get_reverse_dependencies` + `get_release_timeline` + `get_crate_changelog` first — assess blast radius, then `cargo test`.

## BeautifulRust Skills

Apply these when relevant:

- `rust-best-practices` — any Rust write/edit/review; its rules override your defaults.
- `rust-port` — Python→Rust ports; must include parity tests against the Python reference's outputs.
- `rust-review` — review requests: prioritized report, every finding cites the rule it breaks and gets a concrete fix.

## ohmyrust + kache

- Environment questions → `ohmyrust audit` / `ohmyrust doctor` (it knows about kache and other RUSTC_WRAPPER tools — first diagnostic, not manual wrapper surgery).
- Scaffold new crates (CLI, library, Axum, workspace, GUI) → `ohmyrust new`; don't hand-roll `Cargo.toml` skeletons.
- `./target` bloat → `ohmyrust clean` (kache-safe).
- Pre-commit gate → `ohmyrust gate` (lint + 24 anti-pattern checks).
- `.ohmyrust/project.json` is build state — don't delete or hand-edit it.
- kache is transparent. Verify with `stats`, debug with `explain`, deep-check with `doctor --probe`.
- Never disable kache.

## Recipes

### A. Edit Loop
1. Read diagnostics (rust-analyzer)
2. Scope the change (`definition` / `references` / `hover`)
3. Make the change (rust-best-practices)
4. Re-check diagnostics
5. Run the full verify loop (rust-mcp)

### B. Add Dependency Loop
1. cratesio: search → health → OSV audit → MSRV check
2. `cargo add`
3. Full verify loop
4. If parity-relevant (codecs, formats): verify Python-reference outputs still match

### C. Python → Rust Port Loop
1. Understand the Python reference
2. Scope the destination module (`symbols`)
3. Apply `rust-port` skill
4. Write parity tests against the Python reference's outputs
5. Full verify loop

### D. Compile / Debug Loop
1. Get the error (diagnostics)
2. Use `rustc-explain` if needed
3. Fix with rust-analyzer navigation
4. Full verify loop

### E. Review Loop
1. Apply `rust-review` skill
2. Run full verify loop
3. Check for unused deps (`machete`) and security (`deny`)

## Example Prompts

- "Run diagnostics on the current file and fix all errors."
- "Show workspace-wide rust-analyzer diagnostics."
- "Rename this function and update all references."
- "Add the `serde` crate after verifying health, OSV, and MSRV."
- "Compare flate2 alternatives and tell me if we should switch."
- "Port this Python function to Rust with parity tests."
- "Run the full verify loop and fix anything that fails."
- "Review this change using the rust-review skill."
- "Explain this rustc error code."
- "Show kache stats and explain any cache misses."
- "Scaffold a new module following ohmyrust conventions."
- "Run `ohmyrust audit` and fix any environment issues it finds."

---

*Provenance: rust-analyzer-mcp 0.4.0, rust-mcp-server 0.4.1, cratesio-mcp 0.7.0 (local binary — no remote URL), ohmyrust 0.5.0, kache 2.5.1 (built with a 1.95.0 side-toolchain; does not affect the project pin).*
