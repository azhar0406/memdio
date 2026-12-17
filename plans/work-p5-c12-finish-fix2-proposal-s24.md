# P5 C12 finish — fix proposal, session 24 (read-only)

**Task:** read `plans/work-p5-c12-finish-s24.md` (the report reviewed by
`plans/review-p5-c12-finish-s24.md`) and `plans/review-p5-c12-finish-s24.md`
(CHANGES_REQUESTED, three RCs), and draft a proposal that answers the now-stale RC1 (Rust 1.79
requirement superseded by the approved 1.85.0 pin) and every remaining CR item, with exact evidence
references.
**Note on the second review:** the task names `plans/work-p5-c12-finish-fix-s24.md`; **that file does
not exist** — not on disk, not in `git log --all`, not in `git ls-files plans/`. What exists is
`plans/review-p5-c12-finish-fix-s24.md`, and it reviews `plans/work-p5-rerun-checklist-fix2-s24.md`
(a different assignment, as its own "Verified" note at `:13` says). That mis-targeting is itself one
of the residual items in §6 (R3); it is not evidence that the C12 fixes are missing.
**Mode:** READ-ONLY. This file is the only write. No source, workflow, lock, plan, decision or
evidence file was edited; no build, test, `cargo`, `maturin`, pytest or benchmark was run; no Git
mutation.
**Capture:** 2026-12-17T10:13–10:15Z · branch `phase5-parity` · HEAD `df57c105` · re-read of 12
input hashes and the installed `.so`.

---

## 0. Answer in one table

| Item | Status | Decisive evidence |
|---|---|---|
| **RC1** — "honor the 1.79 requirement, or obtain explicit authorization for an MSRV change" | **SUPERSEDED — authorization exists** (vote `v1797491336` Decision A, 7 A vs 2 C) | `decisions.md:190–203` (vote), `:205–…` (exception record); `rust-ai-tooling.md:5,26,62`; `memdio-rs/rust-toolchain.toml:18`; `memdio-rs/Cargo.toml:8`; `.github/workflows/parity.yml:50`; `.github/workflows/rust.yml:42,103` |
| **RC2** — immutable run provenance + dependency/security reconciliation | **RESOLVED in evidence; one documentary lag** | `phase5-results/c12-rust-verification-loop.txt:19–37` (lock sha `d424815f…`, 12 input hashes), `:39–53` (versions), `:99–105` (non-clobber layout); pre/post hash files byte-identical; commit `dfdef82` carries the same blobs as HEAD |
| **RC3** — parity against the rebuilt binding at the reviewed snapshot | **RESOLVED** | `phase5-results/c12-raw-final-s24-toolchain-fix/native-provenance.txt` (sha `d70bd1e9…`, Build ID, ABI cp311), `results.tsv:6` pytest 11 passed exit 0, rebuild window 07:47:29–33Z on rustc 1.85.0 |
| Residual: report text still says `stable`/1.100.1/0.29.0 | **OPEN (documentary)** | `plans/work-p5-c12-finish-s24.md:29,32–33,49–54,92` — see R2 |
| Residual: criterion-12 *literal* chained command not captured on 1.85.0 | **OPEN (one command)** | criterion text `plans/phase5-exit-criteria.md:14`; captures hold per-step rows only — see R1 |
| Residual: missing `work-p5-c12-finish-fix-s24.md` | **OPEN (naming)** | `git log --all -- plans/work-p5-c12-finish-fix-s24.md` → empty — see R3 |
| Residual: stale 1.79 assertions in operative docs | **OPEN (owner-scoped edits)** | §5 list |
| CI green on the 1.85 pins | **OUT OF SCOPE for C12** | criterion 12 is "**Local-only**" (`plans/phase5-exit-criteria.md:14`); CI is criterion 13 |

Nothing below promotes C12 by itself: this is a proposal and the §6 items still have owners.

---

## 1. RC1 — the 1.79 requirement is superseded, in writing, by the project owner

### 1.1 The authority chain

1. **The governing decision.** `decisions.md:190` opens
   `## v1797491336 2026-12-17: Phase 5 C12 toolchain/MSRV conflict. pyo3 0.29 (needed to fix
   RUSTSEC-2026-0176/0177) requires rustc 1.83 but rust-toolchain.toml pinned 1.79 (project guide
   says respect 1.79 pin)`. The vote block runs `:191–201` (options `A|B|C`; nine recorded ballots,
   **7 A vs 2 C**, and the recorded reason adds "one deleted voter abstains"), and `decisions.md:202`
   reads **`Decision: A`**
   with the reason at `:203`.
2. **The standing exception.** `decisions.md:205` —
   `## Phase 5 C12 MSRV exception (approved 2026-12-17; vote v1797491336 Decision A)` — pins the
   project to **Rust 1.85.0** across `rust-toolchain.toml`, `Cargo.toml` and both workflows.
3. **The guide no longer asks for 1.79.** `rust-ai-tooling.md:5` —
   "toolchain pinned to 1.85.0 via `rust-toolchain.toml`; approved MSRV exception to the former 1.79
   pin, vote v1797491336 Decision A"; `:26` — "Respect the pinned 1.85.0 toolchain (approved MSRV
   exception from 1.79, vote v1797491336 Decision A)"; `:62` — "Confirm MSRV ≤ 1.85 (the pinned
   toolchain; approved exception from 1.79)".

So the exact condition the review offered as the alternative — *"obtain an explicit change to the
project's 1.79/MSRV requirement, use a reproducible pinned supported compiler, and update every
CI/toolchain/build contract"* (`plans/review-p5-c12-finish-s24.md:5`) — has been met, not
side-stepped: the change is explicit, recorded, voted and reflected in the guide, the pin, the crate
MSRV and both workflows.

### 1.2 The pins, as they stand now (read at 10:13Z)

| Contract | Evidence | Value |
|---|---|---|
| Toolchain pin | `memdio-rs/rust-toolchain.toml:18` | `channel = "1.85.0"` — **exact, not `stable`** (`:15–16`: "Keep this channel exact (not \"stable\")") |
| Rationale in-file | `memdio-rs/rust-toolchain.toml:8–13` | "Approved MSRV exception (supervisor vote v1797491336, 2026-12-17, option A): pyo3 0.29 … declares `rust-version = 1.83` … pins 1.85.0 here and in both CI workflows" |
| Crate MSRV | `memdio-rs/Cargo.toml:8` | `rust-version = "1.85"` (comment at `:7` cites pyo3's 1.83 floor) |
| Parity workflow | `.github/workflows/parity.yml:50` | `toolchain: "1.85.0"` |
| Rust workflow | `.github/workflows/rust.yml:42` and `:103` | `toolchain: "1.85.0"` (both jobs) |
| Actual compiler used | `phase5-results/c12-rust-verification-loop.txt:39–44` | `rustc 1.85.0 (4d91de4e4 2025-02-17)`, `cargo 1.85.0`, clippy `0.1.85`, rustfmt `1.8.0-stable` |
| Dependency floor that forced it | `phase5-results/c12-rust-verification-loop.txt:20–22` | pyo3 `0.29.3`; `serde_json 1.0.154 → 1.0.157` (RUSTSEC-2026-0649/-0650/-0659) |

**The `@stable` trap, addressed explicitly.** Both workflows still say
`uses: dtolnay/rust-toolchain@stable` (`parity.yml:48`, `rust.yml:40,101`). That token is the *action
version*, not the compiler: the authoritative selection is the `toolchain:` **input** (`"1.85.0"`),
and `rust-toolchain.toml:18` pins the same exact channel so local cargo/rustup auto-selects it. The
review-of-fix's sentence "the current `memdio-rs/rust-toolchain.toml:16` still says floating
`stable`" (`plans/review-p5-c12-finish-fix-s24.md:7`) matches neither line nor content today: `:16`
is a comment ("Update this file and both workflows together if the pin changes") and `:18` is the
exact pin.

### 1.3 Why no action remains under RC1

RC1 offered two branches: keep 1.79 (impossible with the advisory fix — pyo3 0.29 declares
`rust-version = 1.83`, so 1.79 cannot build the graph) or authorize a pinned supported compiler and
update every contract. Branch 2 is complete, and its result is green
(`phase5-results/c12-rust-verification-loop.txt:62–76`, all five steps exit 0 on 1.85.0). The stale
1.79 text that remains is in documentation that was not part of the "contract" set — §5 lists it by
file and line for disposition.

---

## 2. RC2 — immutable provenance, dependency and security reconciliation

RC2 asked to "freeze/preserve the exact approved source, lock, policy/config, and toolchain contents,
record their hashes before/after, reconcile versions against the required advisory floor, and rerun
all five required steps including `cargo deny check` with fresh non-clobber evidence"
(`plans/review-p5-c12-finish-s24.md:9`).

### 2.1 Frozen inputs, hashed before and after

`phase5-results/c12-rust-verification-loop.txt:25–37` lists 12 sha256 values "taken immediately
before the checks; re-checked unchanged after". **All 12 still match the live files at 10:13Z**:

| File | sha256 (loop `:26–37`) | Live at 10:13Z |
|---|---|---|
| `memdio-rs/Cargo.toml` | `326053e5…` | ✅ match |
| `memdio-rs/Cargo.lock` | `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` | ✅ match |
| `memdio-rs/build.rs` | `deab561b…` | ✅ match |
| `memdio-rs/rust-toolchain.toml` | `c5d4a3a3…` | ✅ match |
| `memdio-rs/src/lib.rs` | `d6708630…` | ✅ match |
| `memdio-rs/src/dsp.rs` | `114e732a…` | ✅ match |
| `memdio-rs/src/multichannel.rs` | `bfa3b2f1…` | ✅ match |
| `memdio-rs/tests/byte_parity.rs` | `9bfab806…` | ✅ match |
| `memdio-rs/tests/dsp_parity_and_ecc.rs` | `36d90286…` | ✅ match |
| `deny.toml` | `65fe7562…` | ✅ match |
| `.github/workflows/rust.yml` | `0653bce5…` | ✅ match |
| `.github/workflows/parity.yml` | `1f46e543…` | ✅ match |

Independent pre/post captures exist as `phase5-results/c12-raw-final-s24-toolchain-fix/input-hashes-pre.txt`
and `input-hashes-post.txt` (1,358 B each); a byte comparison at 10:14Z reports **IDENTICAL**.

### 2.2 Attribution to a commit, not only to a worktree

The loop's header honestly says the capture ran on a dirty worktree (`:2–3`). Since then the same
bytes were committed: `git log` shows `dfdef82` (2026-12-17 08:28:07Z, "wip(s24): preserve session
24 work, final snapshot evidence and phase6 prep plans") as the commit touching
`memdio-rs/rust-toolchain.toml`, and the **HEAD blobs equal the live files** for `Cargo.lock`
(`d424815f…`), `rust-toolchain.toml` (`c5d4a3a3…`) and `Cargo.toml` (`326053e5…`). The frozen state
is therefore identifiable by content hash **and** by commit, while `git status --porcelain --
memdio-rs .github/workflows` is empty (no pending edits).

### 2.3 Version drift the review saw — and why it is closed

| Version | Review-time claim (`plans/review-p5-c12-finish-s24.md:9`) | Loop snapshot | Live lock at 10:13Z |
|---|---|---|---|
| pyo3 family | evidence said 0.29.0; live 0.29.3 | 0.29.3 (`:20`) | 0.29.3 |
| serde_json | evidence said 1.0.157; live 1.0.154 | 1.0.157 (`:21`) | 1.0.157 |
| serde / serde_core / serde_derive | — | 1.0.230 (unyanked; `:22`) | 1.0.230 |

The 04:36 report ("0.29.0") is a **historical** claim about the 04:35 run and is explicitly retained
as such (`phase5-results/c12-rust-verification-loop-pre-toolchain-fix-s24.txt`, 23,812 B, mtime
07:44:35Z, listed at loop `:101–103`). The refreshed canonical file states 0.29.3 and carries the
lock digest, so the "do not attribute that older PASS to the current state" objection is answered by
scope-separated evidence rather than by re-labelling history.

### 2.4 Security results (fresh, on the frozen snapshot)

`phase5-results/c12-raw-final-s24-toolchain-fix/results.tsv:5` — `deny 2026-12-17T07:47:45Z …
07:47:46Z 0 cargo deny check`; `deny.log` tail: **`advisories ok, bans ok, licenses ok, sources
ok`**, with three non-fatal "unmatched license allowance" notes (0BSD, Unlicense, Zlib) that the
loop records at `:81–83`. Advisory closures: RUSTSEC-2026-0176/-0177 (pyo3 0.29) and
RUSTSEC-2026-0649/-0650/-0659 (serde_json 1.0.157), as stated at loop `:8–10` and `:21`. No gate
weakening: `deny.toml` hash `65fe7562…` is in the input set and unchanged.

---

## 3. RC3 — parity proven against the rebuilt binding

RC3 asked to build the extension from the frozen snapshot and selected interpreter, record binary
hash/ABI/build provenance, and rerun the native-required parity tests
(`plans/review-p5-c12-finish-s24.md:11`).

| Requirement | Evidence |
|---|---|
| Rebuild from the frozen snapshot | `phase5-results/c12-raw-final-s24-toolchain-fix/build_start_utc.txt` = `07:47:29Z`, `build_end_utc.txt` = `07:47:33Z`, `maturin-build.rc` = `0`; `maturin-build.log` shows "Found CPython 3.11 at /home/node/work/memdio/.venv/bin/python", "Found pyo3 bindings", "Compiling memdio-rs v0.1.0" |
| Binary hash | `native-provenance.txt`: `sha256=d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, `size_bytes=9188200`; the installed `.so` still has that hash at 10:14Z |
| Build identity | `Build ID: 142fc95a3dfc257c9e60c4d83a6d8b58426d1da6` (readelf `-n`), ELF x86-64 shared object |
| ABI / interpreter | `python_version=3.11.2`, `EXT_SUFFIX=.cpython-311-x86_64-linux-gnu.so`, `SOABI=cpython-311-x86_64-linux-gnu`, `python_executable=.venv/bin/python`; 81 undefined CPython symbols (extension-module convention preserved) |
| Required tests | `results.tsv:6` — `pytest_native … 07:47:46Z … 07:47:48Z 0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_native_python_byte_parity.p…`; `pytest_native.log`: `11 passed in 1.32s` |
| Rebuild determinism | the earlier 07:46 `maturin develop` capture (`c12-raw-final-s24-fix2/native-provenance.txt`) records the **same** sha `d70bd1e9…` and the same Build ID, so two independent builds produced identical bytes |
| Binding built on the pinned toolchain | `native-provenance.txt`: `rustc=rustc 1.85.0`, `cargo=cargo 1.85.0`; lock hash `d424815f…` recorded in the same file |

"This is not inferred from Rust-only logs": the native test file is the Python/native byte-parity
suite, run with `MEMDIO_PARITY_REQUIRE=1` against the freshly installed extension, and the frozen
snapshot manifest used elsewhere (`b3944c7e…`) records the same `.so` digest — the cross-check work in
`plans/work-p5-c11-test-evidence-s24.md:175` (G5) treats exactly this command/count as the c8 green
requirement.

---

## 4. How the evidence meets criterion 12, and the one literal gap

Criterion 12 (`plans/phase5-exit-criteria.md:14`) is:

> `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test
> --locked && cargo machete && cargo deny check)` exits 0. **Local-only.**

What exists on 1.85.0: each of the five steps captured separately with start/end UTC and exit 0
(`c12-raw-final-s24-toolchain-fix/results.tsv:1–5`; also `c12-raw-final-s24-fix2/results.tsv:1–5`),
plus the full output logs. Since `&&` short-circuits, all-five-zero entails chain exit 0 — but the
**literal chained command has not been captured on 1.85.0** (the only recorded literal chain is the
pre-fix 1.100.1 run, `c12-rust-verification-loop-pre-toolchain-fix-s24.txt:44`). This is R1 in §6:
one command closes it.

---

## 5. Residual stale 1.79 assertions (documentation, not contracts)

These still assert the former pin as current. They are **not** the toolchain/CI/build contract that
RC1 named, but they will keep generating the same objection until dispositioned. Historical session
reports (`plans/work-*`, `plans/review-*`), `status.md` entries and `decisions.md`'s own vote record
are correctly historical and should **not** be rewritten.

| File:line | Assertion | Proposed disposition |
|---|---|---|
| `plans/phase-plan-r5.md:245` | "pinned toolchain (MSRV 1.79.0 per `rust-toolchain.toml`)" | amend to 1.85.0 with a one-line pointer to `decisions.md:205`, or mark r5 superseded (r4/r5 are revision snapshots of the phase plan) |
| `plans/phase-plan-r4.md:238` | same sentence | same as r5 (already flagged by `plans/work-p6-c7-fix4-inherited-gate-check-s24.md:29`) |
| `plans/phase5-local-run-matrix.md:21,33,520` | "Rust toolchain **1.79.0** … expect: cargo 1.79.0" | amend: 1.85.0, `cargo 1.85.0`; it is an operative run matrix |
| `plans/phase5-rust-parity-plan.md:337` | "Rust verify loop at 1.79" | amend to 1.85.0 |
| `plans/phase3-linux-targets.md:28,59,75,291,335` | "Pinned Rust toolchain 1.79.0"; `rustup … --default-toolchain 1.79.0`; "rustc 1.79.0" build-job check | amend the pin references; the 1.79 bootstrap commands must become 1.85.0 |
| `plans/phase3-abi3-decision.md:50` | "pins 1.79.0 MSRV; PyO3 0.26 requires 1.74+" | amend (also stale on PyO3: now 0.29) |
| `plans/phase3-remote-runbook-agent37.md:36,186,189–190,202,247` | Linux bootstrap "pinned Rust 1.79.0" + PATH exports | amend to 1.85.0 — operative runbook |
| `plans/phase3-remote-runbook-mac.md:58,141–142,150–157` | "`rustc 1.79.0` … `rustup default 1.79.0`" expected output | amend to 1.85.0 — operative runbook |
| `plans/phase6-ops-docs.md:238` | "1.79 pin respected" | amend to "1.85.0 pin (approved MSRV exception)" |
| `phase5-report.md:32` | "NOT installed for the pinned 1.79.0 toolchain" | historical status report; either leave or add a superseded line pointing at the 07:46 evidence |
| `plans/phase3-build-config-audit.md` (16 refs), `plans/work-c12-audit.md` (11) | audit captures of the 1.79 era | leave as historical records |

Bounded rule for the amendment set: touch only files whose genre is **operative** (phase plan
revisions in force, runbooks, run matrix, parity plan, ops-docs, Linux target matrix, abi3 decision);
leave every dated work/review report, `status.md`, `decisions.md` and evidence file untouched.

---

## 6. Residual items and exact closing actions

| ID | Item | Closing action (exact) | Owner scope |
|---|---|---|---|
| **R1** | Literal criterion-12 chain not captured on 1.85.0 | From `/home/node/work/memdio`: record `(cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check); echo "chain_exit=$?"` into a new non-clobber file (suggest `phase5-results/c12-raw-final-s24-toolchain-fix/chain.log` + `chain_meta.txt` with start/end UTC, HEAD, and re-hashed inputs), keeping `c12-rust-verification-loop.txt` as canonical | C12 implementation owner |
| **R2** | `plans/work-p5-c12-finish-s24.md` still states toolchain `stable` / rustc 1.100.1 / pyo3 0.29.0 (`:29`, `:32–33`, `:49–54`, `:92`) as its result | add a header block: "**SUPERSEDED (2026-12-17T07:46Z)**: see `phase5-results/c12-rust-verification-loop.txt` + `plans/work-p5-c12-toolchain-fix-s24.md`; the 04:35 run and `stable`/1.100.1/0.29.0 values are the historical pre-toolchain-fix state", leaving the historical body byte-intact | plan owner |
| **R3** | `plans/work-p5-c12-finish-fix-s24.md` named by two assignments but absent; `review-p5-c12-finish-fix-s24.md` reviews `work-p5-rerun-checklist-fix2-s24.md` instead | create the fix record under exactly that name, whose body is a pointer map: RC1 → `plans/work-p5-c12-toolchain-fix-s24.md` §2; RC2 → `phase5-results/c12-rust-verification-loop.txt:19–37` + `c12-raw-final-s24-toolchain-fix/input-hashes-{pre,post}.txt`; RC3 → `native-provenance.txt` + `results.tsv:6`; and note that the second review's target was the wrong file (`plans/review-p5-c12-finish-fix-s24.md:13`) | C12 owner |
| **R4** | Stale 1.79 assertions in operative docs | apply the §5 disposition set as a separate, owner-scoped doc edit (not C12 code work) | plan/runbook owners |
| **R5** | No CI run on the 1.85 pins | record as criterion-13 work, not C12: `plans/phase5-exit-criteria.md:14` marks criterion 12 **Local-only**, and criterion 13 already tracks the missing green `Parity` run | criterion-13 owner |

After R1–R3 the C12 record is self-consistent: approved toolchain contract (§1), hash-frozen inputs
with pre/post equality and commit attribution (§2), rebuilt binding with hash/ABI/build provenance and
11-pass native parity (§3), and the criterion's literal command exit 0 (R1). R4 and R5 stay outside
the C12 verdict.

---

## 7. Read-only statement and limits

- Only read operations were performed: `sed`, `grep`, `sha256sum`, `stat`, `ls`, `diff -q`,
  `git log`/`git ls-files`/`git cat-file`/`git status`. No build, test, cargo, maturin, pytest,
  benchmark, `git add/commit/push/tag` or file move.
- Hashes and paths were read at 10:13–10:15Z; the worktree drifts, so a later read may differ. The
  identity argument rests on content hashes, not on HEAD (which moved from `64fae9b` at capture time
  to `df57c10` now while the 12 input files stayed byte-identical).
- Statements about tools that would need execution (R1's chain, R5's CI run) are proposals, not
  results; nothing here claims C12 is green under a fresh run today.
- No user decision is taken here; the MSRV change cited in §1 was already approved as
  `v1797491336` Decision A.

*Read-only proposal; only this file was written.*
