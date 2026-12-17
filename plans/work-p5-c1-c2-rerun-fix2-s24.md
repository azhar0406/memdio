# Work report — Phase 5 C1–C2 rerun, fix 2 (session 24)

**Date:** 2026-12-17 UTC
**Branch:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**Mode:** Local C1/C2 tests; no source edits, no Git mutations, no benchmarks
**Result:** **C1 PASS; C2 Linux local cell PASS** against the C12 frozen state.

This is the completed report for `plans/work-p5-c1-c2-rerun-fix-s24.md`. It
supersedes that report's narrative and provides the missing §§3–5. Historical
evidence files are retained unchanged and explicitly labelled below.

---

## 1. Timestamped status

| Time (UTC) | Check | Result |
|---|---|---|
| 2026-12-17T07:46:18Z | Read-only preflight; C12 state presence and snapshot drift check | C12 state initially absent; snapshot verifier 691/691 with live drift |
| 2026-12-17T07:47Z | `plans/work-p5-c12-toolchain-fix-s24.md` became present | C12 state is now available and its recorded hashes match the live tree |
| 2026-12-17T07:47:58Z–07:47:59Z | C1 frozen-state rerun | **PASS**, exit 0 |
| 2026-12-17T07:48:11Z–07:48:15Z | C2 frozen-state rerun | **PASS**, exit 0, 72 tests |
| 2026-12-17T07:48:19Z | Post-run input hashes | Identical to the C12 frozen-state hashes |

Current disposition at 2026-12-17T07:48:19Z:

- **C1: PASS** on the C12 frozen state.
- **C2 Linux local cell: PASS** on the C12 frozen state.
- **C2 macOS local cell: NOT CAPTURED**; that is a separate local cell, not CI.
- **No hosted CI evidence** was collected or claimed.

---

## 2. Inputs and the C12 frozen state

### 2.1 Required inputs

| Input | Status at 07:48Z | Notes |
|---|---|---|
| `plans/work-p5-c12-toolchain-fix-s24.md` | **PRESENT** | C12 toolchain fix record; pins `1.85.0` and lists the frozen input hashes. |
| `plans/work-p5-c1-c2-rerun-fix-s24.md` | **PRESENT** | Earlier incomplete report; its narrative is superseded here. |
| `plans/review-p5-c1-c2-rerun-fix-s24.md` | **PRESENT** | Review requiring §§3–5, real reruns, and drift reconciliation. |
| `phase5-results/c1-goldens-check.txt` | **PRESENT, historical** | 2026-12-17T03:23Z live dirty worktree; not C12-attributed. |
| `phase5-results/c1-goldens-check-s24.txt` | **PRESENT, historical** | 2026-12-17T07:45Z live tree; manifest hash is a reference only. |
| `phase5-results/c2-byte_parity-ubuntu.txt` | **PRESENT, historical** | 2026-12-17T03:27Z Debian 12 host; misleading `UBUNTU` heading. |
| `phase5-results/c2-byte-parity-s24.txt` | **PRESENT, historical/unattributed** | 2026-12-17T06:51Z live worktree; cargo/rustc 1.100.1; not snapshot-attributed. |
| `phase5-results/source-snapshot-s24/` | **PRESENT** | Stable snapshot `p5-stable-s24-20261217T043400Z-07a76158`; old input bytes, not the C12 state. |

### 2.2 C12 frozen-state hash set

The C12 record identifies the state by these input hashes. The same values were
observed immediately before and immediately after the C1/C2 reruns:

| File | sha256 before | sha256 after |
|---|---|---|
| `memdio-rs/Cargo.toml` | `326053e5692fa6367bdefbbacd0b0c378f701c1e74c7cab7db6c1e94da3cc223` | identical |
| `memdio-rs/Cargo.lock` | `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` | identical |
| `memdio-rs/build.rs` | `deab561bc6e48bc3f7ca8e4ca9c15ec3783fcfd5a0b7085f61c99e689919c379` | identical |
| `memdio-rs/rust-toolchain.toml` | `c5d4a3a35d649b5dbd721670eda393de2266a1a8cbe192a793d413fe7a43b9bd` | identical |
| `memdio-rs/tests/byte_parity.rs` | `9bfab8061eddb8202b2840ecd20026b7888ed1880781e272c0259a0d5d9f739e` | identical |

The C12 state is a **working-tree state frozen by this hash set**, not the old
`phase5-results/source-snapshot-s24/tree/` copy. The snapshot's earlier hashes
differ for all five files (for example, `Cargo.lock` snapshot hash is
`710a5bee35b4ecf7085ca94d832f4d3828c6a5b021f4e4f08a6371cee55263fb`). A manifest
reference alone therefore cannot attribute a run to the snapshot.

Read-only preflight commands used:

```bash
cd /home/node/work/memdio
date -u '+%Y-%m-%dT%H:%M:%SZ'
git rev-parse HEAD
uname -a
sha256sum memdio-rs/Cargo.toml memdio-rs/Cargo.lock memdio-rs/build.rs \
          memdio-rs/rust-toolchain.toml memdio-rs/tests/byte_parity.rs
python3 phase5-results/source-snapshot-s24/verify_snapshot.py --repo /home/node/work/memdio
```

The snapshot verifier reported 691/691 entries and identity
`07a761583aa39d6cdc0e06b89557b7a8f6b97242bb36e16f115bbb68f2015a55`, with live
drift from the snapshot. That drift is expected: the C12 fixes are newer
working-tree edits, not snapshot bytes.

---

## 3. Corrections and supersession of the S23 narrative

`plans/work-p5-c1-c2-rerun-s23.md` is retained unchanged as a historical
document. These statements in it are **superseded by this report**:

### 3.1 Wrong report date

S23 says `Date: 2026-12-16 UTC`. The C1/C2 evidence it describes was captured on
**2026-12-17**:

- C1: `2026-12-17T03:23:47Z`–`2026-12-17T03:23:59Z`.
- C2: `2026-12-17T03:27:08Z`–`2026-12-17T03:27:31Z`.

Correct statement: **the S23 rerun evidence is dated 2026-12-17 UTC.** The S23
report date is a narrative error. The historical evidence files were not
rewritten.

### 3.2 Wrong C2 summary wording

S23 paraphrased the C2 summary as `0 measured out of 72 filtered`. The actual
`phase5-results/c2-byte_parity-ubuntu.txt` line is:

```text
test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.06s
```

Correct statement: **`72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered
out`**, exit code 0. The S23 paraphrase must not be quoted as evidence.

### 3.3 Wrong macOS/CI characterization

S23 says the macOS C2 cell “still requires CI”. That conflates a local-only
criterion with hosted CI.

`plans/phase5-ci-evidence-plan.md` L24–25 defines both criteria as **Local-only
per plan**:

- C1: `gen_parity_goldens.py --check` → exit 0.
- C2: `cargo test --locked --test byte_parity` on the local claimed target.

Correct statement: **C2 is local-only.** A macOS local run is what would close
the macOS local cell. Hosted macOS CI logs are separate evidence and are not
proof of criterion 2. No macOS local C2 evidence is present at the 07:48Z check.
The `ubuntu` C2 file is itself local Debian evidence, not CI evidence.

### 3.4 Misleading `UBUNTU` heading in the historical C2 file

`phase5-results/c2-byte_parity-ubuntu.txt` line 2 says:

```text
CRITERION 2 — RUST BYTE PARITY, UBUNTU (cargo test --locked --test byte_parity)
```

The same file records Debian GNU/Linux 12 (bookworm) as the host. The `ubuntu`
token is the evidence-plan platform label, not proof that the command ran on
Ubuntu.

**The historical file is not rewritten.** It remains
`phase5-results/c2-byte_parity-ubuntu.txt` (historical Debian/Linux local
evidence with a misleading `UBUNTU` heading). The corrected narrative must call
it Debian/Linux evidence, not Ubuntu execution or CI evidence.

---

## 4. Rerun commands, versions, and complete verbatim output

### 4.1 Criterion 1 — local-only golden check

**Exact command**

```bash
cd /home/node/work/memdio
.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
```

**Timestamp and versions**

- UTC start: `2026-12-17T07:47:58Z`
- UTC end: `2026-12-17T07:47:59Z`
- HEAD: `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
- Host: `Debian GNU/Linux 12 (bookworm)`, `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux`
- Python: `Python 3.11.2`
- NumPy: `2.4.6`
- zlib: `1.2.13`
- C12 input hashes: identical to §2.2 before and after

**Complete verbatim output**

```text
--check OK: no drift
```

**Actual exit code:** `0`

### 4.2 Criterion 2 — local-only byte parity (Linux/Debian cell)

**Exact command**

```bash
cd /home/node/work/memdio/memdio-rs
cargo test --locked --test byte_parity
```

**Timestamp and versions**

- UTC start: `2026-12-17T07:48:11Z`
- UTC end: `2026-12-17T07:48:15Z`
- Working directory: `/home/node/work/memdio/memdio-rs`
- HEAD: `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
- Host: `Debian GNU/Linux 12 (bookworm)`, `Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep 4 09:10:14 UTC 2026 x86_64 GNU/Linux`
- Cargo: `cargo 1.85.0 (d73d2caf9 2024-12-31)`
- Rustc: `rustc 1.85.0 (4d91de4e4 2025-02-17)`
- Rustup active: `1.85.0-x86_64-unknown-linux-gnu (overridden by '/home/node/work/memdio/memdio-rs/rust-toolchain.toml')`
- C12 input hashes: identical to §2.2 before and after

**Complete verbatim output**

```text
   Compiling pyo3-ffi v0.29.3
   Compiling pyo3 v0.29.3
   Compiling memdio-rs v0.1.0 (/home/node/work/memdio/memdio-rs)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 3.65s
     Running tests/byte_parity.rs (target/debug/deps/byte_parity-b0eef8420fb18c3e)

running 72 tests
test crc32_computed_correctly_for_test_payloads ... ok
test s1_header_1b_matches_golden_c1_a ... ok
test s1_header_C0_EMPTY ... ok
test s1_header_C1_B00 ... ok
test s1_header_C1_BFF ... ok
test header_structure_is_correct ... ok
test s1_header_C1_A ... ok
test s1_header_C2_B222 ... ok
test s1_header_C2_B224 ... ok
test s1_header_C2_B255 ... ok
test s1_header_C2_B223 ... ok
test s1_header_C3_RAND64 ... ok
test s1_header_C4_ALTERNATING ... ok
test s1_header_C2_B446 ... ok
test s1_header_C4_FF_RUN ... ok
test s1_header_C4_ALLBYTE_X8 ... ok
test s1_header_C2_B669 ... ok
test s1_header_C5_CJK ... ok
test s1_header_C4_ZERO_RUN ... ok
test s1_header_C4_TWO_BLOCKS ... ok
test s1_header_C4_FOUR_BLOCKS ... ok
test s1_header_C5_COMBINING ... ok
test s1_header_C5_EMBEDDED_NUL ... ok
test s1_header_C5_EMOJI ... ok
test s1_header_C5_MEMOIRE ... ok
test s1_header_C5_U1F3B6 ... ok
test s1_header_empty_bytes_match_golden ... ok
test s4_malformed_bad_magic_detected ... ok
test s1_header_C5_RTL ... ok
test s4_malformed_crc_flip_detected ... ok
test s4_malformed_length_overrun_detected ... ok
test s4_malformed_truncated_header_detected ... ok
test s4_malformed_bad_version_detected ... ok
test s5_mc3m_framed_c0_matches_golden ... ok
test s1_header_C3_RAND4096 ... ok
test s5_mc3m_framed_match_goldens ... ok
test s5_slots_empty_matches_golden ... ok
test s2_zlib_streams_match_goldens ... ok
test s1_header_C6_1MIB ... ok
test s5_mc3m_slots_match_goldens ... ok
test s8_framed_C1_A ... ok
test s8_framed_C1_B00 ... ok
test s8_framed_C1_BFF ... ok
test s8_framed_C0_EMPTY ... ok
test s8_framed_C2_B222 ... ok
test s8_framed_C2_B223 ... ok
test s8_framed_C2_B224 ... ok
test s8_framed_C2_B255 ... ok
test s8_framed_C2_B446 ... ok
test s8_framed_C2_B669 ... ok
test s8_framed_C3_RAND64 ... ok
test s8_framed_C4_ALLBYTE_X8 ... ok
test s8_framed_C4_ALTERNATING ... ok
test s8_framed_C4_FF_RUN ... ok
test s6_signal_c1_b00_matches_golden_full_comparison ... ok
test s8_framed_C3_RAND4096 ... ok
test s8_framed_C4_FOUR_BLOCKS ... ok
test s8_framed_C4_ZERO_RUN ... ok
test s8_framed_C5_CJK ... ok
test s6_signal_c1_bff_matches_golden_full_comparison ... ok
test s8_framed_C5_COMBINING ... ok
test s8_framed_C4_TWO_BLOCKS ... ok
test s8_framed_C5_EMOJI ... ok
test s8_framed_C5_MEMOIRE ... ok
test s8_framed_C5_EMBEDDED_NUL ... ok
test s8_framed_C5_RTL ... ok
test s8_framed_C5_U1F3B6 ... ok
test s4_rs_encoding_matches_goldens_for_zlib_outputs ... ok
test s8_framed_outputs_match_goldens ... ok
test zlib_roundtrip_works_for_all_vectors ... ok
test s1_headers_match_goldens_for_all_vectors ... ok
test s8_framed_C6_1MIB ... ok

test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.03s
```

**Actual exit code:** `0`

### 4.3 Raw capture and post-run verification

The complete raw captures are at:

- `/tmp/opencode/c1c2-frozen-s24/c1.txt` — sha256 `c8784847b94e7f8b344888ca900834d957f7460ae13c255f0d3f8a8becf7de69`
- `/tmp/opencode/c1c2-frozen-s24/c2.txt` — sha256 `aa403767f2def112f1ef926707e6a6f021497abd4f770ce7aba91c0c1a30f42a`

Post-run check at `2026-12-17T07:48:19Z` showed the five C12 hashes unchanged,
HEAD still `64fae9be3e4e` and `plans/work-p5-c12-toolchain-fix-s24.md` present.
No source file was edited by these runs; Cargo build outputs are under
`memdio-rs/target/`, not source.

---

## 5. Local-vs-CI distinction, C2 drift, and acceptance

### 5.1 Local-only criteria

`plans/phase5-ci-evidence-plan.md` L24–25:

- **Criterion 1 is Local-only.** The command is
  `gen_parity_goldens.py --check`; exit 0 is the local proof.
- **Criterion 2 is Local-only.** The command is
  `cargo test --locked --test byte_parity` on the local claimed target; CI logs
  are not the criterion proof.
- **Criterion 13 is the CI-only criterion.** The 16-cell `parity.yml` matrix is
  separate and is not supplied by this report.

The runs above are **local Debian/Linux runs**. They do not prove hosted Ubuntu,
macOS, or any CI matrix cell. The historical C2 filename `...ubuntu.txt` is a
platform label, not proof of Ubuntu execution.

### 5.2 Reconcile `phase5-results/c2-byte-parity-s24.txt`

The older s24 C2 file remains historical and is **not** overwritten:

- It records `2026-12-17T06:51:06Z` pre-run and `06:51:53Z` written.
- It ran in `/home/node/work/memdio/memdio-rs`, the **live worktree**, not the
  snapshot `tree/`.
- It records cargo `1.100.1` and rustc `1.100.1`, not the C12 pinned `1.85.0`.
- It cites `phase5-results/source-snapshot-s24/manifest.json` and its manifest
  sha256, but the live `Cargo.lock`, `Cargo.toml`, `rust-toolchain.toml`,
  `build.rs`, and `tests/byte_parity.rs` were not the snapshot bytes.
- Its `72 passed` and exit 0 are accurate **for that historical live-worktree
  run**, but the run-time input identity was not established.

The new rerun in §4.2 is the current C12-state evidence. It uses cargo/rustc
1.85.0 and the C12 hashes in §2.2, verified before and after. It does not
retroactively validate the old 06:51Z file, and the old file does not validate
the new one. Both are retained; only the new one is current C12-state evidence.

The old `phase5-results/c1-goldens-check-s24.txt` is likewise historical: it was
a live-tree run whose header cites the snapshot manifest hash. The C1 evidence
for this report is the 07:47:58Z rerun in §4.1, not that older file.

### 5.3 Acceptance disposition

| Item | Disposition at 2026-12-17T07:48:19Z |
|---|---|
| C1 on C12 frozen state | **PASS** — exit 0, `--check OK: no drift`, hashes stable |
| C2 Linux local cell on C12 state | **PASS** — exit 0, 72 passed, cargo/rustc 1.85.0, hashes stable |
| C2 macOS local cell | **NOT CAPTURED** — local-only evidence still missing; CI is not a substitute |
| Hosted CI parity (C13) | **NOT CLAIMED** — separate CI-only criterion |
| S23 report narrative | **SUPERSEDED** — date, C2 summary, and macOS/CI wording corrected; historical files unchanged |
| `phase5-results/c2-byte_parity-ubuntu.txt` | **HISTORICAL** — Debian/Linux host; `UBUNTU` heading remains but is not Ubuntu proof |
| `phase5-results/c2-byte-parity-s24.txt` | **HISTORICAL/UNATTRIBUTED** — live worktree, cargo 1.100.1; not snapshot/C12 evidence |

Acceptance conclusion: **C1 and the Linux local C2 cell are proven on the C12
frozen state.** C2 is not complete for a claimed macOS local cell, and no CI
evidence is claimed. The old evidence files are not silently relabelled; their
limitations are recorded here.

---

## 6. Command/evidence index

Preflight:

```bash
cd /home/node/work/memdio
date -u '+%Y-%m-%dT%H:%M:%SZ'
git rev-parse HEAD
uname -a
sha256sum memdio-rs/Cargo.toml memdio-rs/Cargo.lock memdio-rs/build.rs \
          memdio-rs/rust-toolchain.toml memdio-rs/tests/byte_parity.rs
python3 phase5-results/source-snapshot-s24/verify_snapshot.py --repo /home/node/work/memdio
```

C1:

```bash
cd /home/node/work/memdio
.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
```

C2:

```bash
cd /home/node/work/memdio/memdio-rs
cargo test --locked --test byte_parity
```

Post-run:

```bash
cd /home/node/work/memdio
sha256sum memdio-rs/Cargo.toml memdio-rs/Cargo.lock memdio-rs/build.rs \
          memdio-rs/rust-toolchain.toml memdio-rs/tests/byte_parity.rs
git rev-parse HEAD
test -f plans/work-p5-c12-toolchain-fix-s24.md
```

No Git mutation, no source edit, and no benchmark was performed.