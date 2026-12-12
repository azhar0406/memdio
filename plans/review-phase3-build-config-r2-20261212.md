APPROVED

# Review (re-verification) — plans/phase3-build-config-audit.md (task R-2e, 2026-12-12)

**Re-verified file (read-only, not modified):** `plans/phase3-build-config-audit.md` (41,109 B, SHA-256 `dcecb45e…a0eeb`; 250 lines). This re-verification checks the ten findings from `review-phase3-build-config-20261212.md` against the updated audit. No source edits, no builds, no remote access. One file written: this review.

## Finding disposition

| # | Prior finding (R-2b) | Status | Evidence of closure (verified) |
|---|---|---|---|
| 1 | "compiles cleanly" / E4 proof unsupported (L8) | **CLOSED** | Verdict (L19) now cites E4 wheels (`postfix-SOURCE_HASHES.txt:77–84`, `e4-execution-result.md:13–14`), maturin 1.16.0, Rust 1.79.0 pin, and `cargo metadata` (§10.1). No longer an unsupported assertion. |
| 2 | Claims outside the stated basis without citation (L3–5, 10–15) | **CLOSED** | §10.5 item 1 adds a citation for every previously uncited claim; item 2 deletes/replaces unsupported claims. Scope header (§4) lists the full basis. |
| 3 | "no PEP 517 build path" too absolute (L10, 92–109) | **CLOSED** | The behavioral claim "`pip wheel …` / `python -m build` cannot build" was removed (§10.5 item 2) and replaced by the structural fact "no PEP 517 backend is declared for the native crate" (B1, L105–106). `grep` confirms the absolute claim survives only in the revision-log note describing its removal. |
| 4 | Metadata fix not justified; frozen-set assertion uncited (L94–109) | **CLOSED** | §0 records the release matrix (7 artifacts, per-minor); B1 (L116) grounds `requires-python = ">=3.11"` in `pyproject.toml:14`; B1 note names the manifest re-freeze target (B2 → `postfix-SOURCE_HASHES.txt:34–38`). |
| 5 | PyO3 feature conclusion partly supported; link-behavior uncited (L47–52) | **CLOSED** | §3 now cites registry source lines: `extension-module = ["pyo3-ffi/extension-module"]` (pyo3 `Cargo.toml:125`), `auto-initialize = []` (empty, `:110`), `compile_error!` grep (§10.1 item 2), plus `build.rs` line citations (§5). I re-verified these registry lines independently: they are correct. |
| 6 | "all 3.11–3.14 cells supported" under-evidenced (L51–52) | **CLOSED** | §3 attributes support to PyO3 0.26.0 release notes ("solidifies support for Python 3.14", cited via `phase3-abi3-decision.md:29`) and marks cp314 CI-buildability-only (§0), separating advertised from project-validated coverage. |
| 7 | clippy finding is a process requirement, not a build blocker (B5) | **CLOSED** | §4 (L70) and B5 (L146) now state "wheel builds themselves don't need clippy" / "zero effect on wheel content"; B5 framed as verify-loop requirement per `rust-ai-tooling.md:44`. |
| 8 | Stale criterion/lockfile claims not aligned to cited lines (L40–45, 132–135) | **CLOSED** | §2 (L56) and §10.4 P1 give the empirical probe: `cargo +nightly-2023-09-30 metadata --locked --offline` → exit 101 "lock file version 4 requires -Znext-lockfile-bump"; lock lines cited (`Cargo.lock:143–144` clap_lex 0.7.7). |
| 9 | ABI3/per-minor conclusion should cite the decision (L51, 151) | **CLOSED** | §3 (L64) and §8 (L168) now cite `phase3-abi3-decision.md:3` as the policy source. I verified that file exists and its line 3 records the per-minor release decision. |
| 10 | Hashes/artifact properties unreproducible (L112–127, 140–141, 163) | **CLOSED** | §10.1 item 4 (md5 -q) and §10.4 P1–P4 give the commands. I reproduced the three hashes independently — `lib.rs 2d4695c4…`, `Cargo.toml c3ab9fad…`, `build.rs 8ecf0a8e…`, `rust-toolchain.toml 922b98ce…` — all match; `memdio-rs/pyproject.toml` confirmed absent. |

## Independent spot-checks performed

- pyo3-0.26.0 registry `Cargo.toml`: `rust-version = "1.74"` (L14) ✓, `auto-initialize = []` (L110) ✓, `extension-module = ["pyo3-ffi/extension-module"]` (L125) ✓, abi3-py311…py314 (L66–88) ✓.
- `plans/phase3-abi3-decision.md:3` exists and records the per-minor (no-abi3) supervisor decision ✓.
- All cited plan/runbook/receipt files exist (`phase3-wheel-evidence-inventory.md`, `phase3-consistency-check.md`, `phase3-install-matrix-test-plan.md`, `phase3-remote-runbook-agent37.md`, `phase3-remote-runbook-mac.md`, `postfix-SOURCE_HASHES.txt`, `e4-execution-result.md`) ✓.

## Residual notes (non-blocking, carried for the record)

- **N1 (finding 1 nuance):** "compiles cleanly" leans on the E4 wheel receipts (real compile evidence) plus `cargo metadata`. `cargo metadata` resolves but does not compile; the E4 receipts carry the compilation claim. Adequate as-is, but the wording "verified via cargo metadata" slightly overstates that single command.
- **N2 (finding 6 nuance):** cp313-Linux still has no existing per-minor build/import receipt in the cited set; the audit's "all build cells supported" is correctly attributed to PyO3's advertised coverage, and cp313 remains a pending build (§0). Consistent; no change required.
- The audit's own B1–B8 findings (stale runbook hashes B2/B2a, unpinned maturin B3, mislabeled artifact B4, missing clippy B5, stale comments B6, version skew B7, rust.yml drift B8) are substantive and remain open as *fix targets* — they are the audit's output, not defects in the audit's method, and are outside this re-verification's scope (which is the ten R-2b findings).

## Verdict

**APPROVED.** All ten R-2b findings are closed: every previously uncited claim now carries a file:line or artifact-member citation, unsupported/behavioral claims were deleted or replaced with structural facts, the pyproject path ambiguity is resolved, the abi3/per-minor policy is cited to the decision document, and the hash/artifact claims are reproducible (I independently matched all four hashes). The audit now cleanly separates directly evidenced manifest facts from evidence-backed observations, satisfying the R-2b requirement.

## Non-actions

The reviewed file was not modified (SHA-256 recorded above). No build, install, benchmark, remote-host access, Agent37 activity, or credential use; git read-only. Exactly one file written: `plans/review-phase3-build-config-r2-20261212.md`.
