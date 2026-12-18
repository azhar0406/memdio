# P5-C12-L1-20-BY-S26 — verbatim L1–L20 of c12-rust-verification-loop.txt

**Task:** Quote lines 1–20 of `phase5-results/c12-rust-verification-loop.txt` verbatim
(byte-exact).
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan,
index, or decision file was edited; no Git mutation; no network; no benchmark. The C12
verification-loop commands were **not** re-executed (no `cargo`/`maturin` build, no
`cargo test`, no `rustup`).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (live re-measure)

| Field | Value |
|---|---|
| Path | `phase5-results/c12-rust-verification-loop.txt` |
| **Lines (`wc -l`)** | **107** |
| **Bytes (`wc -c`)** | **6,875 B** |
| **SHA-256** | `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` |
| SHA-256 (16-prefix) | `743c2444edc7f215` |
| Git | tracked, clean |
| Final byte | `0x0a` (newline — **NL-terminated**; 107 `\n` bytes = 107 physical lines) |
| Non-ASCII in L1–L20 | **1 em-dash** (U+2014 `—`) on **L1**; L2–L20 are pure ASCII |
| Trailing-space lines in L1–L20 | **none** |

The file is 107 lines; **L1–L20** is the **20-line leading window** (starts L1, ends L20 —
neither the file end). The window is the **entire leading `#`-comment header** of the C12
verification loop: the title, the repo/branch/HEAD + dirty-worktree note, the working-directory
line, the **TOOLCHAIN CONTRACT** block (L6–L17), and the opening of the **DEPENDENCY SNAPSHOT**
block (L19–L20). Every line is a `#`-comment except the two **blank-`#`** separator lines (L5,
L18, which are a `#` with no trailing text). L1 is the only non-ASCII line (1 em-dash); L2–L20
are pure ASCII. No line has trailing whitespace.

## 2. Lines 1–20 verbatim (byte-exact)

| Line | Content (byte-exact) | Non-ASCII |
|---:|---|---|
| **L1** | `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24, toolchain fix)` | 1 em-dash `—` |
| **L2** | `# Repo: /home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e` | none |
| **L3** | `#        (dirty worktree: MSRV pin, lock and test-source edits; no commit/push/tag)` | none |
| **L4** | `# Working directory for cargo steps: /home/node/work/memdio/memdio-rs` | none |
| **L5** | `#` | none |
| **L6** | `# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor vote v1797491336 = A)` | none |
| **L7** | `#   memdio-rs/rust-toolchain.toml: channel = "1.85.0" (exact pin, not "stable"),` | none |
| **L8** | `#     profile = "minimal", components = ["rustfmt", "cargo", "clippy"].` | none |
| **L9** | `#   memdio-rs/Cargo.toml: package.rust-version = "1.85" (MSRV contract, matches pin).` | none |
| **L10** | `#   .github/workflows/rust.yml lines 42 and 103: toolchain "1.79.0" -> "1.85.0".` | none |
| **L11** | `#   .github/workflows/parity.yml line 50: toolchain "1.79.0" -> "1.85.0".` | none |
| **L12** | `#   No other workflow content touched (red-leg / junit / logging edits preserved).` | none |
| **L13** | `#   Reason: pyo3 0.29 (fixes RUSTSEC-2026-0176/0177) declares rust-version = 1.83;` | none |
| **L14** | `#   decisions.md records "Decision: A" for v1797491336.` | none |
| **L15** | `#   No RUSTC_WRAPPER set/unset; kache left configured as-is.` | none |
| **L16** | `#   Local toolchain installed with: rustup toolchain install 1.85.0 \` | none |
| **L17** | `#     --profile minimal --component rustfmt,clippy   (rustup 1.29.3)` | none |
| **L18** | `#` | none |
| **L19** | `# DEPENDENCY SNAPSHOT (resolved this run)` | none |
| **L20** | `#   pyo3, pyo3-build-config, pyo3-ffi, pyo3-macros, pyo3-macros-backend = 0.29.3` | none |

Every line is newline-terminated (each carries a trailing `$` in the `cat -A` capture). L5 and
L18 are the two **blank-`#`** separator lines (a lone `#`, no trailing text) that divide the
header into sub-blocks. The **nested** items (L7–L17, L20) use a 2-space (or 4-space, for the
`--profile` continuation on L17) indent under their section header.

## 3. Line-level reading

### 3.1 L1–L4 — title + repo/branch/HEAD + working directory

- **L1** — the **file title**: `# CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17
  (session 24, toolchain fix)`. **`CRITERION-12`** names the exit criterion this file proves.
  **`RUST VERIFICATION LOOP`** is the method (the **loop** of `cargo`/`maturin`/`cargo-machete`
  checks that the C12 evidence records). **`— REFRESHED 2026-12-17`** (1 em-dash `—`) marks this
  as a **refreshed** capture (the C12 loop was **re-run** on 2026-12-17, this is the
  **refreshed** version of the evidence). **`(session 24, toolchain fix)`** is the
  **lineage tag**: this refresh was done in **session 24 (s24)** and is specifically a
  **toolchain fix** refresh (the C12 refresh was driven by a toolchain/MSRV change, not by a
  source change — the `toolchain fix` qualifier is the **reason** for the refresh).
- **L2** — the **repo path** + **branch** + **HEAD**, packed on one line (this file's
  convention, distinct from the C3/C5/C7/C8 files that split these across L2–L5):
  `/home/node/work/memdio; branch phase5-parity; HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e`
  — the capture HEAD is **`64fae9b`** (the historical final-freeze HEAD, same as the C3
  final-freeze evidence, distinct from the current live HEAD `e1b9066`).
- **L3** — the **dirty-worktree note**: `(dirty worktree: MSRV pin, lock and test-source edits;
  no commit/push/tag)`. This is an **explicit** statement that the worktree was **dirty** at
  capture time — the specific uncommitted changes are the **MSRV pin** (`Cargo.toml`
  `rust-version = 1.85`), the **lock** (the `Cargo.lock` bump from the toolchain/dependency
  updates), and **test-source edits**. **`no commit/push/tag`** is the **no-git-mutation**
  assurance: the evidence was recorded without committing, pushing, or tagging — the dirty
  state is **intentional** and **reproducible from the snapshot** (the C12 loop's input-hash
  pins at L26–L37, in the L21–L44 window, are the **reproducible** pin of this dirty state).
- **L4** — the **working directory** for the `cargo` steps: `/home/node/work/memdio/memdio-rs`
  (the Rust crate directory, **not** the repo root — the `cargo` commands run from the
  `memdio-rs/` subdirectory, which is where `Cargo.toml`/`Cargo.lock`/`build.rs`/`rust-toolchain.toml`
  live).

### 3.2 L6–L17 — the **TOOLCHAIN CONTRACT** block

- **L6** — the **section header**: `# TOOLCHAIN CONTRACT (approved MSRV exception: supervisor
  vote v1797491336 = A)`. This block records the **toolchain contract** — the **approved MSRV
  exception** (a **supervisor vote**, `v1797491336`, whose **outcome was A** — the **A** is the
  vote option that was chosen; **`Decision: A`** on L14 confirms `decisions.md` records this
  vote as **A**). The **MSRV exception** is the **deviation** from the project's baseline MSRV
  (the baseline was **`1.79.0`** per L10/L11; the **exception** raises it to **`1.85.0`**).
- **L7–L8** — the **`rust-toolchain.toml`** pin: `channel = "1.85.0"` (an **exact pin**, not
  `stable` — the file explicitly pins to the **specific** version, not a floating channel) and
  `profile = "minimal"` with `components = ["rustfmt", "cargo", "clippy"]` (the **minimal
  profile** = only the 3 named components; no `rust-std`, no extra docs, etc.).
- **L9** — the **`Cargo.toml`** MSRV contract: `package.rust-version = "1.85"` (the **MSRV
  declaration** in the crate manifest, **matches** the `rust-toolchain.toml` pin — the two
  files are **consistent**: both say 1.85).
- **L10–L11** — the **CI workflow edits** (the **two** workflow files that needed the toolchain
  bumped): `rust.yml` lines **42 and 103** (two lines in one file — the **two** occurrences of
  the toolchain in `rust.yml`) and `parity.yml` line **50** (one line in the parity workflow).
  Both **from `1.79.0` to `1.85.0`** (the `->` is the file's change-notation: **old → new**).
- **L12** — the **scope-confirmation**: `No other workflow content touched (red-leg / junit /
  logging edits preserved).` — only the **toolchain lines** were changed; the **red-leg**
  (the C8 red leg), **junit** (the JUnit XML test-report output), and **logging** edits in the
  workflows were **preserved** (not touched by the toolchain bump).
- **L13** — the **reason** for the bump: `Reason: pyo3 0.29 (fixes RUSTSEC-2026-0176/0177)
  declares rust-version = 1.83;` — the **root cause** is **`pyo3 0.29`** (the Rust-Python
  binding), which **fixes** two RUSTSEC advisories (**RUSTSEC-2026-0176** and **-0177**) and
  **declares** a **`rust-version = 1.83`** MSRV. (The project's MSRV was **`1.79.0`**, which is
  **below** pyo3 0.29's required **`1.83`** — so the toolchain had to be bumped **at least** to
  1.83 to use pyo3 0.29. The project chose **`1.85.0`** (above 1.83), giving margin.)
- **L14** — the **decision record**: `decisions.md records "Decision: A" for v1797491336.` —
  the **`decisions.md`** file (the project's decision log) has the **vote** `v1797491336`
  recorded as **`Decision: A`** (the **A** option was the approved outcome).
- **L15** — the **environment-confirmation**: `No RUSTC_WRAPPER set/unset; kache left
  configured as-is.` — the **`RUSTC_WRAPPER`** environment variable was **neither set nor
  unset** (i.e., the build was **not** wrapped by a custom `RUSTC_WRAPPER` — the toolchain
  runs **directly**), and **`kache`** (a Rust build-cache tool, if configured) was **left as
  is** (not reset, not reconfigured). This is the **no-hidden-environment-change**
  assurance (the build used the **plain** toolchain, no wrapper, no cache reset).
- **L16–L17** — the **local install command** (the exact `rustup` command that installed the
  1.85.0 toolchain on the local host): `rustup toolchain install 1.85.0 \` (L16, the backslash
  is the **line continuation** in the shell) + `--profile minimal --component rustfmt,clippy`
  (L17, the 3 components: `rustfmt`, `clippy`, and implicitly `cargo` — the `--component
  rustfmt,clippy` is 2 components + the base `cargo` that `rustup toolchain install` includes
  by default = the 3 named in the `rust-toolchain.toml` `components = ["rustfmt", "cargo",
  "clippy"]` list). **`(rustup 1.29.3)`** is the **`rustup` version** that performed the
  install (the **`rustup`** tool version, distinct from the **`rustc`/`cargo`/`rustfmt`/
  `clippy` versions recorded at L40–L44 in the L21–L44 window: rustc 1.85.0, cargo 1.85.0,
  rustfmt 1.8.0-stable, clippy 0.1.85 — all from the **1.85.0** toolchain, installed by
  **rustup 1.29.3**).

### 3.3 L19–L20 — the opening of the **DEPENDENCY SNAPSHOT** block

- **L19** — the **section header**: `# DEPENDENCY SNAPSHOT (resolved this run)`. The **`resolved
  this run`** qualifier marks this as the **dependency versions resolved by the build in this
  run** (not the declared versions in `Cargo.toml`, but the **actual** versions the build
  resolved — the **resolved** graph, captured by the C12 loop's input-hash pins).
- **L20** — the **first line** of the dependency snapshot: `pyo3, pyo3-build-config, pyo3-ffi,
  pyo3-macros, pyo3-macros-backend = 0.29.3` — the **`pyo3` family** (5 crates: `pyo3` itself,
  `pyo3-build-config`, `pyo3-ffi`, `pyo3-macros`, `pyo3-macros-backend`) all resolved to
  **`0.29.3`**. This is the **top-level** dependency in the snapshot (the **`pyo3`** binding
  that drove the toolchain bump, per L13). The **remaining** dependency-snapshot lines (the
  `serde_json` 1.0.154→1.0.157 bump, the `serde`/`serde_core`/`serde_derive` 1.0.229→1.0.230
  yank-bump, the `Cargo.lock` snapshot sha) lie in the **L21–L23** region, just beyond this
  window (recorded by the earlier C12-L21-44-BU task).

## 4. Cross-check

- **File identity** (107 L / 6,875 B / sha `743c2444…`) matches the earlier C12 tasks this
  session:
  - `work-p5-c12-mid-lines-ax-s26.md` (quoted **L71–L107**) — **0 drift**;
  - `work-p5-c12-l45-90-bb-s26.md` (quoted **L45–L90**) — **0 drift**;
  - `work-p5-c12-l45-70-bh-s26.md` (quoted **L45–L70**) — **0 drift**;
  - `work-p5-c12-l21-44-bu-s26.md` (quoted **L21–L44** — the **immediately following** 24-line
    window, which continues the dependency-snapshot from L20 to L44) — **0 drift**; **L20** of
    this window is the **last** line of the window and **L21** of the BU window is the **first**
    line of the next window (the `serde_json 1.0.154 -> 1.0.157` bump) — the **L20/L21 boundary**
    is the **seam** between the pyo3-family snapshot line (L20) and the serde-family snapshot
    line (L21), and the two windows are **consecutive** (L1–L20 + L21–L44 = L1–L44 of the file,
    with no gap, no overlap).
- The **`64fae9b` HEAD** (L2) is **consistent** with the **final-freeze** capture lineage (the
  same historical HEAD as the C3 final-freeze evidence, not the current live HEAD `e1b9066`).
- The **`session 24, toolchain fix`** tag (L1) is **consistent** with the s24 evidence lineage
  (this is the **s24-cycle** C12 evidence, specifically a **toolchain-fix** refresh).
- The **`1.85.0`** toolchain pin (L7) is **consistent** with the **VERSIONS** block at
  L40–L44 in the L21–L44 window (rustc 1.85.0, cargo 1.85.0, rustfmt 1.8.0-stable, clippy
  0.1.85 — all from the **1.85.0** toolchain).
- The **`RUSTSEC-2026-0176/0177`** (L13) is **consistent** with the **`RUSTSEC-2026-0649/-0650/
  -0659`** on L21 (in the L21–L44 window) — the **C12 refresh** addressed **both** the pyo3
  RUSTSECs (the toolchain-bump reason) **and** the serde/serde_json RUSTSECs (the dependency-bump
  reason, at L21).
- The **`v1797491336 = A`** vote (L6, L14) is the **supervisor vote** that **approved** the
  MSRV exception — this is a **criterion-12** governance record (the toolchain contract is
  **approved**, not just asserted; the vote id `v1797491336` and the **`Decision: A`** in
  `decisions.md` are the **audit trail** for the approval).

## 5. Conclusion

`phase5-results/c12-rust-verification-loop.txt` is **107 lines / 6,875 B**, SHA-256
**`743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79`**, tracked, clean,
newline-terminated (107 `\n` bytes = 107 physical lines), **1 em-dash on L1** (U+2014 `—`),
**L2–L20 pure ASCII**, and **no trailing whitespace**. **Lines 1–20** (the **20-line leading
window** = the **entire leading `#`-comment header** of the C12 loop) are quoted byte-exact above:
the **title** (L1, `CRITERION-12 RUST VERIFICATION LOOP — REFRESHED 2026-12-17 (session 24,
toolchain fix)` with 1 em-dash), the **repo/branch/HEAD** on one line (L2, `64fae9b`), the
**dirty-worktree note** (L3, MSRV pin + lock + test-source edits, no commit/push/tag), the
**working directory** for cargo (L4, `memdio-rs/`), the **TOOLCHAIN CONTRACT** block (L6–L17:
the **approved MSRV exception** via **supervisor vote `v1797491336 = A`** — the `rust-toolchain.
toml` `channel = "1.85.0"` exact pin + `profile = "minimal"` + `components = ["rustfmt", "cargo",
"clippy"]`, the `Cargo.toml` `package.rust-version = "1.85"` MSRV contract, the **two CI
workflow edits** `1.79.0 -> 1.85.0` in `rust.yml` (lines 42, 103) and `parity.yml` (line 50), the
**`pyo3 0.29` RUSTSEC-2026-0176/0177** rationale (the toolchain-bump root cause), the **`Decision:
A`** in `decisions.md`, the **no-RUSTC-wrapper / kache-as-is** environment confirmation, and the
**`rustup toolchain install 1.85.0 --profile minimal --component rustfmt,clippy (rustup
1.29.3)`** local-install command), and the opening of the **DEPENDENCY SNAPSHOT** block (L19–L20:
the header + the **`pyo3` family 5-crate = 0.29.3** line). **0 drift** vs the earlier C12-L21-44-BU
task (L20 is the seam; L1–L20 + L21–L44 = L1–L44 of the file, consecutive, no gap/overlap) and the
C12-L45-70-BH / L45-90-BB / mid-lines-AX tasks (all 0 drift). **0 discrepancies; no file was
modified; no C12 command was re-executed.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark; the C12 verification-loop commands (`cargo`, `maturin`, `cargo-machete`, `rustup`)
were not re-executed. Only static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`,
`sed | cat -A`) were used.*