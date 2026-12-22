# WORK — Phase 5 exit rulings in `decisions.md` (s26)

**Task:** search `decisions.md` for Phase 5 exit rulings and record exact line numbers.

**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision or evidence file
was edited; no Git-mutating command; no benchmark.

**Capture:** 2026-12-17T13:33:37Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). `decisions.md` is **206 lines /
30,585 B** at this capture. Line numbers below are 1-based and refer to that file as it exists now.

**Method (exact, read-only):**

```bash
cd /home/node/work/memdio
grep -n '^#' decisions.md                      # all section anchors
grep -nE '^(Decision|Reason):' decisions.md    # all decision/reason lines
grep -niE 'phase 5|criterion|c12|msrv|pyo3|parity|zero.tolerance|exception|exit' decisions.md
```

## 1. Direct Phase 5 exit rulings (with line numbers)

| # | Ruling | Section / anchor | Decision line | Outcome |
|---|---|---|---|---|
| 1 | **Parity predicate wording** — reject the literal 5-segment concatenated-blob predicate and rename to *codec byte-parity* with per-surface exact assertions (header, zlib stream, RS blocks, MC3M slots, normalized signal array) | heading **L127** (`v1797096405`, 2026-12-12); options L128; votes L129–L140 | **L141** `Decision: B…`; reason **L142** | B (supervisor ruling; asked voters abstained). Reason: the 5-segment blob is not a real wire stream and collides with Phase 4's `postfix-parity-v1` schema; zero tolerance retained. |
| 2 | **OQ-2/OQ-3 — R3 signal & zlib byte parity** — authorize **H7** (zlib-compatible Cargo backend) **and H8** (shared polynomial sin/cos), full byte parity, no register exception | heading **L144** (`v1797096661`, 2026-12-12); options L145; votes L146–L154 | **L155** `Decision: A…`; reason **L156** | A, 5 votes to 2 (C) and 1 (B). Reason: Phase 5 exit forbids an approximate-parity category; H7 closes zlib divergence, H8 makes the signal array bit-identical. If H8 proves infeasible the implementer must report back before any exception is recorded. |
| 3 | **Criterion-9 grep scoping (amended)** — zero-tolerance grep limited to its verbatim file set; `tests/test_rust_dsp_cross_language.py` out of scope | heading **L161** (supervisor decision, 2026-12-13); body **L162** | L162 (no `Decision:` line) | Verbatim file set: `tests/test_*parity*.py`, `tests/test_codec_parity_matrix.py`, `tests/test_codec_determinism.py`, `memdio-rs/tests/byte_parity.rs`. Rationale: reviewer A2 finding 6; implemented in `scripts/phase5_verify.sh` and `plans/phase5-exit-criteria.md`. |
| 4 | **Criterion-4 evidence naming/scope (first vote)** — REOPENED, not a ruling | heading **L164** (`v1797482289`, 2026-12-17); options L165; votes L166–L171 | **L172** `Decision: REOPEN`; reason **L173** | Reopened because the question omitted option descriptions. Do not treat as an evidence ruling. |
| 5 | **Criterion-4 evidence (second vote)** — local evidence must use the true Debian host token; CI matrix cells belong to criterion 13 | heading **L175** (`v1797482345`, 2026-12-17); options L176; votes L177–L186 | **L187** `Decision: A`; reason **L188** | A, 9 of 10 voters. Criterion 4 is Local-only and the host is Debian; B (label Debian as ubuntu) and C (require all 16 cells locally) rejected. |
| 6 | **C12 toolchain/MSRV conflict** — pin a supported compiler ≥1.83 (e.g. 1.85.0), update toolchain/CI consistently and record an approved MSRV exception; reject reverting pyo3 to 0.26 | heading **L190** (`v1797491336`, 2026-12-17); options L191; votes L192–L201 | **L202** `Decision: A`; reason **L203** | A, 7 votes to 2 (C), one deleted voter abstaining. pyo3 0.29 required for RUSTSEC-2026-0176/0177; revert option rejected. |
| 7 | **Phase 5 C12 MSRV exception (approved)** — record of the approved pin | heading **L205**; body **L206** | L205/L206 (decision recorded in the heading) | Rust **1.85.0** pinned in `memdio-rs/rust-toolchain.toml`, `memdio-rs/Cargo.toml` (`rust-version = "1.85"`), `.github/workflows/rust.yml` and `parity.yml`. Exception to the former 1.79 requirement in `rust-ai-tooling.md`; any future change needs a new recorded decision. |

All `Decision:`/`Reason:` anchors in the file are at L120/121, L141/142, L155/156, L172/173,
L187/188 and L202/203; L161/162 and L205/206 are the two rulings expressed without a `Decision:`
line. Searching L1–L206 found no additional Phase 5 exit ruling.

## 2. Related entries that are NOT Phase 5 exit rulings

- **D-001** heading **L6**; body L8–L18; USER ruling **L59** — Mac E5 preflight `LC_ALL=C sort`
  locale deviation accepted (run 2 GREEN, E5 stands 18/18 both hosts). Phase 0/E5, not a Phase 5
  exit criterion.
- **D-003** heading **L26**, body L28–L30 — working mode while E is held: plan/review only, no
  source changes, remote access, benchmarks or commits.
- **USER RULINGS** heading **L58**: push/tag/release **NOT AUTHORIZED** (**L62**); Phases 1–6
  **APPROVED by USER** as written in `plans/phase-plan-r4.md` with a hold for explicit user go
  before Phase 1 execution (**L63**). Pending items at **L32–L35** include that plan approval (L34).
- **Crowllm provider ban** heading **L158**, body **L159** — tooling/logistics, not exit criteria.
- **v1797077669** (Phase 4 artifact collision) heading **L107**, `Decision: A` **L120**, reason
  **L121**; **S8-1** heading **L123**, body L124–L125 — Phase 4 manifest/schema rulings; relevant
  background for parity evidence naming but not Phase 5 exit rulings.
- No `D5` entry exists (confirmed separately in `plans/work-p6-c4-d5-auth-s26.md`): `D-005` at
  **L41** is worker recycling, and `D-005 status update` at **L54** is unrelated.

## 3. Coverage / absence statement

Of the 16 Phase 5 criteria, `decisions.md` contains rulings touching **criterion 4** (L164–L188),
**criterion 9** (L161–L162) and **C12** (L190–L206, which operates as a toolchain/MSRV prerequisite
for the C12 gate), plus the cross-cutting **parity predicate** (L127–L142) and **OQ-2/OQ-3**
(L144–L156) rulings. It contains **no** recorded ruling for criteria 1, 2, 3, 5, 6, 7, 8, 10, 11,
13, 14, 15 or 16, and no USER ruling accepting or rejecting Phase 5 exit as a whole. This scan
records what is present in `decisions.md`; it does not assess criterion status or evidence.

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p5-decisions-scan-s26.md` | created (this report) |

No scratch file inside the repo was created; no Git state changed (the only tracked modification
observed is the pre-existing `M status.md`).
