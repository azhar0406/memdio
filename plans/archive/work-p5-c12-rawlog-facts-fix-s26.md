# P5-C12 Raw-Log Facts Verify — FIX (s26)

**Task:** Address the two required changes in `plans/review-work-p5-c12-rawlog-facts-s26.md` against `plans/work-p5-c12-rawlog-facts-s26.md`, and write the revised report here.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no test, build or benchmark. Only this report written.
**Capture:** 2026-12-17T14:14:38Z UTC; root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, branch `phase5-parity`).

## 1. RC1 — canonical raw logs vs stale diagnostics

**The six root `c12-raw-*.txt` files are NOT the canonical run's raw logs.** `phase5-results/INDEX.md:28–35` lists all six under "Stale / deprecated files (to be removed or ignored)" with "not to be used" for each. They are historical diagnostics only.

**Canonical record:** `phase5-results/c12-rust-verification-loop.txt` (107 lines, 6,875 B, SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`), ending at line 107 with `# C12-VERDICT=PASS`. Lines 99–100 link the raw directory `phase5-results/c12-raw-final-s24-fix2/`.

**The linked directory, verified live (12 files expected by the link plus ledger):**

| File | Present | Size |
|---|:---:|---:|
| `fmt.log` | yes | 0 B |
| `clippy.log` | yes | 137 B |
| `test.log` | yes | 6,549 B |
| `machete.log` | yes | 139 B |
| `deny.log` | yes | 638 B |
| `maturin-develop.log` | yes | 459 B |
| `pytest-native-parity.log` | yes | 793 B |
| `results.tsv` | yes | 352 B |
| (plus `versions.txt`, `input-hashes.txt`, `native-provenance.txt`, `start_utc.txt`, `end_utc.txt`) | yes | — |

**`results.tsv` exits (all 0):**

| Row | Window (UTC) | Exit |
|---|---|---:|
| fmt | 07:46:04–05Z | 0 |
| clippy | 07:46:05–07Z | 0 |
| test | 07:46:07–08Z | 0 |
| machete | 07:46:08Z | 0 |
| deny | 07:46:08–09Z | 0 |
| maturin | 07:46:09–10Z | 0 |
| pytest | 07:46:10–11Z | 0 |

So: **the five Rust loop steps (fmt, clippy, test, machete, deny) all exit 0, and the two supplementary steps (maturin develop, pytest native parity) also exit 0**, matching the canonical record's header (`:62–69`).

**Local PASS vs approval:** the record documents a **local PASS** (`C12-VERDICT=PASS`, all exits 0). It is **not** criterion-level approval: the approvals of record are partial (`plans/review-p5-c12-evidence-header-check-fix2-s24.md`, `plans/review-work-p5-c12-replayability-check-fix-s24.md`), and `plans/work-p5-c12-status-s25.md` §5 records that C12 is not approved. Also `INDEX.md:22` (row 12, "PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED) … tools not installed") is stale relative to this record.

The corrected, approved audit is `plans/work-p5-c12-raw-log-audit-fix-s25.md:147–190`.

## 2. Historical diagnostics (kept, separately labelled)

The six root files are complete as captures, with these individual exits:

| File | Recorded exits |
|---|---|
| `c12-raw-fmt.txt` | 0 (L66) |
| `c12-raw-clippy.txt` | 1 (L5) |
| `c12-raw-test.txt` | 0 (L642, with result tail) |
| `c12-raw-machete-deny.txt` | 101, 101 (L7, L17) |
| `c12-raw-versions.txt` | 0, 0, 0, 1, 101, 101 (L10,14,20,28) |
| `c12-raw-extra.txt` | 0, 0, 0 (L11, L14, L38) |

## 3. RC2 — unavailable-tool findings, scoped

From the stale `c12-raw-versions.txt` (toolchain 1.79.0 at that capture):

- `cargo clippy --version` → exit 1 with `error: 'cargo-clippy' is not installed for the toolchain '1.79.0-x86_64-unknown-linux-gnu'.` This says clippy is not installed **for toolchain 1.79.0**, not that clippy is absent from the host.
- `cargo machete --version` → exit 101 with Cargo's `error: no such command: 'machete'`. That is Cargo's message, not proof of host-wide absence.
- `cargo deny --version` → exit 101 with `error: no such command: 'deny'`. Same.

Counter-evidence recorded in `c12-raw-extra.txt`: `rustup component list --installed` includes `clippy-x86_64-unknown-linux-gnu` (exit 0); `command -v cargo-machete cargo-deny cargo-clippy` resolves `/root/.cargo/bin/cargo-clippy` (exit 0); `~/.cargo/bin` contains `cargo-clippy` and `clippy-driver`. And the canonical run's `versions.txt` records `clippy 0.1.85`, `cargo-machete 0.10.1` (the bare `0.10.1` line), `cargo-deny 0.22.3`, `maturin 1.16.0` on 1.85.0. So clippy exists; machete and deny were recorded as Cargo "no such command" in that old transcript (a PATH/install state at that time), and the canonical run used them successfully.

## 4. Verdict

Both review items are applied. The canonical C12 run is `c12-raw-final-s24-fix2/` (7 named logs + `results.tsv`; 5 Rust steps and 2 supplementary steps all exit 0; local PASS, not approval). The six root files are stale diagnostics, kept separately. Tool unavailability is scoped: clippy was missing only for toolchain 1.79.0, and machete/deny were Cargo "no such command" messages, not proof of host-wide absence.
