# P5 deferrals — status and conditions (session 24)

**Date:** 2026-12-17 · **Mode:** READ-ONLY. Only this file was written; no source document was
edited, no git mutation, no remote/benchmark access, no workflow trigger.

**Primary sources (exact):**
- `plans/phase5-exit-criteria.md` — §"May be deferred", lines **22–29** (items at **24–28**).
- `decisions.md` — USER RULINGS line **58**; D-009 heading **73** / body **74–75**;
  D-015 heading **101** / body **102**; D-016 heading **104** / body **105**;
  v1797096661 Decision A line **155** and reason line **156**;
  criterion-9 scoping decision heading **161** / body **162**.
- `phase5-report.md` — dated 2026-12-13, branch `main @ a4712d0` (line 3); H2 line **12**; H3b line **14**;
  H5a line **17**; H8 line **22**; criterion 13 line **33**; no-push line **40**;
  "Needs your decision" lines **44–46**.

**Supplementary sources (exact, used only to resolve the cross-references the three primary files
make):** `plans/phase5-rust-parity-plan.md` lines **249–253** (remote hosts / R7 byte-level
acceptance), **342–343** (execution-plan criterion 14), **458** (OQ-9);
`plans/phase5-exception-ledger.md` line **13** (E5 deferred items) and Note lines;
`plans/phase-plan-r4.md` line **320** / `plans/phase-plan-r5.md` lines **97, 327** (OQ-6);
`plans/phase5-exit-criteria.md` line **13** (criterion 9 zero-tolerance grep).

---

## Status summary

| item | Phase 5 status | What would promote it to a claim / gate |
|---|---|---|
| Agent37 determinism evidence | **Deferred** (no remote record claimed) | If retained as a Phase 5 exit gate: Agent37 record with determinism hash equal to CI's + pytest exit 0 (rust-parity-plan criterion 14); requires a host run under authorization |
| Mac Mini parity run | **Deferred / open exit item** | Explicit written authorization for a Phase 5 Mac Mini run, then an actual run and record; otherwise stays open |
| Signal-level 1 MiB cases | **Deferred** (1 MiB is byte-layer only; signal-level capped at 64 KiB in nightly) | A scope change beyond the nightly 64 KiB cap; not a current Phase 5 gate |
| Cross-host float equality | **Explicitly out of scope** (not deferrable — excluded) | Nothing; replaced by byte-exact framed/recovered data + roundtrip + determinism hash |

---

## 1. Agent37 determinism evidence

**Governing text.** `plans/phase5-exit-criteria.md:24`: "Agent37 determinism evidence **may be
deferred to the post-harness ops step**; the harness chunk plan explicitly excludes benchmark
hosts. If retained as a Phase 5 exit gate, the execution plan’s criterion 14 requires an Agent37
record and matching CI determinism hash, plus pytest exit 0."

**What "criterion 14" means.** The referenced execution plan is `plans/phase5-rust-parity-plan.md`,
not `plans/phase6-execution-plan.md`: its criterion 14 (`phase5-rust-parity-plan.md:342–343`) is
"**Remote evidence present and matching** — Agent37 (and, if authorized, Mac Mini) record contains
determinism hash equal to CI’s; `pytest` exit 0 on both." Note the numbering collision:
`plans/phase5-exit-criteria.md:18` labels *its* criterion 14 as "Phase 4 schema remains
compatible". Cite the plan explicitly to avoid ambiguity.

**Current status.** Local determinism is proven: `phase5-report.md:14` marks H3b
`tests/test_codec_determinism.py` DONE ("R2 reedsolo==handrolled, two-subprocess sha256, bench
goldens"); the s24 local rerun `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_determinism.py`
exited 0 with 4 passed (evidence `phase5-results/c5-codec-determinism-s24.txt`, summary
`plans/work-p5-c5-evidence-s24.md`). **No Agent37 remote determinism record exists in these
sources**, and CI parity is not green: `phase5-report.md:33` records criterion 13 "NOT RUN —
requires pushing the branch (user-only action)", reinforced by `:40`, `:46`.

**Conditions / constraints.**
- Remote hosts are excluded from the harness chunk plan (exit-criteria:24); the parity plan's
  remote-host table allows an Agent37 run only on an **existing instance** — "creation/deletion not
  authorized" (`phase5-rust-parity-plan.md:249`).
- Prior authorizations are scope-limited: D-009 authorized four E6 gate runs on Mac Mini + Agent37
  (`decisions.md:73–75`); D-015 authorized Agent37/Mac Mini for **Phase 4** repeats, stating
  "Benchmarks remain remote-only. Execution starts only after the harness review gate is green"
  (`decisions.md:101–102`). Neither is a blanket Phase 5 remote-evidence authorization.
- `plans/phase5-exception-ledger.md:13` (E5) classifies Agent37 determinism as **DEFERRED / OUT OF
  SCOPE**, "may not be claimed as remote evidence until an authorized host run exists", with no
  `decisions.md` entry needed for Phase 5 exit unless it is retained as a gate.
- Cross-host hash equality involving Mac Mini additionally follows the Mac Mini authorization
  (`plans/phase5-exit-criteria.md:26`).

---

## 2. Mac Mini parity run

**Governing text.** `plans/phase5-exit-criteria.md:25`: "Mac Mini parity run is optional only with
written authorization (source-plan OQ-6); otherwise record it as an open exit item. It is not
required for the CI target matrix, which uses hosted macOS runners."

**Current status.** **Open/deferred — not claimed.** CI criterion 13 uses hosted macOS runners
(`phase5-exit-criteria.md:17`, `:25`) and in any case is recorded NOT RUN (`phase5-report.md:33`).
The report explicitly leaves the push decision to the user (`phase5-report.md:44–46`), and no push
or remote Phase 5 parity run is recorded (`:40`).

**Citation caveat — "OQ-6" is mislabeled in the two parity documents.** Both
`plans/phase5-exit-criteria.md:25` and `plans/phase5-rust-parity-plan.md:250` cite "OQ-6" as the
source-plan Mac Mini authorization, but in the actual source plan OQ-6 is **"delete the running
Agent37 instance `qolohnofwe`?"** (`plans/phase-plan-r4.md:320`), later resolved as USER-APPROVED
with the instance already gone (`plans/phase-plan-r5.md:97, 327`; `decisions.md:58–61`). OQ-6 is
therefore **not** a Mac Mini authorization and must not be relied on as one.

**Authorizations that do exist (all scope-limited / earlier phases).**
- D-009: Mac Mini + Agent37 E6 gate runs authorized, "No benchmarks on the operator laptop"
  (`decisions.md:73–74`).
- D-015: Mac Mini/Agent37 for Phase 4, benchmarks remote-only, after the harness review gate
  (`decisions.md:101–102`).
- D-016: a Phase 4 Mac short run completed at pinned `ba45d23` — `speedup_median 0.9936 STABLE,
  parity PASS` (`decisions.md:104–105`) — evidence of a Phase 4 run, not Phase 5 parity.
- Mac Mini SSH access was set up and verified in earlier phases (`decisions.md:93, 96`), which is
  access, not authorization for a new Phase 5 run.

**Condition to promote:** an explicit **written** authorization for a Phase 5 Mac Mini parity run,
then the actual run plus its record. Until then: record as an open exit item, and "do not claim
remote evidence until the authorized host run and record exist"
(`plans/phase5-exit-criteria.md:26`). The parity plan also requires read-only inspection unless a
task explicitly authorizes a build (`plans/phase5-rust-parity-plan.md:250`).

---

## 3. Signal-level 1 MiB cases

**Governing text.** `plans/phase5-exit-criteria.md:28`: "Signal-level 1 MiB cases are **deferred**;
1 MiB remains byte-layer only, while signal-level coverage is capped at 64 KiB in nightly testing."

**Current status.** Deferred by explicit scope rule. What exists locally is the **byte-layer** 1 MiB
coverage: H2 `memdio-rs/tests/byte_parity.rs` is DONE with "72 tests pass, 0 ignored; all C0–C6
surfaces" (`phase5-report.md:12`; s24 rerun exit 0, 72 passed —
`phase5-results/c2-byte-parity-s24.txt`), and H8 made existing signal arrays bit-identical
(`phase5-report.md:22`). Neither is a signal-level 1 MiB case above the 64 KiB cap.

**Ruling context.** The open question was resolved by **Decision A** of v1797096661: "authorize H7
(Cargo.toml zlib-compatible backend) and H8 (shared polynomial sin/cos) — full byte parity, no
exception" (`decisions.md:155`), winning 5 votes to 2 (C) and 1 (B) (`decisions.md:156`). The C
options would have deferred R3 signal-level byte parity to Phase 6 as an exception
(`decisions.md:147–148`) but lost. H8 is the required closing path, not an exception.

**Temporal caveat on status.** `plans/phase5-exception-ledger.md:13` (dated 2026-12-12) still lists
E2 signal-array parity as OPEN because "H8 has not landed"; the later `phase5-report.md:22`
(2026-12-13) records H8 DONE with signal arrays bit-identical. Use the later report for H8 status;
the ledger's "no exception may be added without user approval" rule still stands
(`phase5-exception-ledger.md` Notes).

**Condition:** changing this requires widening the nightly 64 KiB signal-level cap; it is not a
Phase 5 exit gate, and no exception may be recorded without explicit user approval
(`decisions.md:155–156`; `plans/phase5-exception-ledger.md:13`).

---

## 4. Cross-host float equality

**Governing text.** `plans/phase5-exit-criteria.md:27`: "Decode-side floating-point magnitude
equality and cross-host float-decode equality are **explicitly out of scope**. Require byte-exact
framed/recovered data and roundtrip behavior instead." This is an **exclusion**, not a deferral.

**Corroboration.**
- `plans/phase5-rust-parity-plan.md:252–253` (R7): "Cross-host acceptance is byte-level … both
  hosts compare against the committed `tests/parity_vectors/codec_vectors.json`; float decode
  arrays are not compared across hosts."
- `plans/phase5-rust-parity-plan.md:458` (OQ-9, cross-host float decode): "Recommended: confirmed;
  acceptance is framed bytes + roundtrip + determinism hash."
- `decisions.md:161–162` scopes the zero-tolerance grep (criterion 9) to its verbatim file set and
  rules that `tests/test_rust_dsp_cross_language.py`'s `abs(denom) > 1e-10` is a divide-by-zero
  guard, not an acceptance predicate; no allowlist filter is needed.
- `phase5-report.md:17` records H5a DONE with "1e-9/1e-6 acceptance retired"; `phase5-report.md:4`
  cites ruling B (per-surface exact assertions) and ruling A (H7 + H8, no exception).
- `plans/phase5-exit-criteria.md:13` forbids `pytest.approx`, `max_diff <`, `1e-[0-9]` acceptance
  in the parity test set.

**Cross-host mechanism that *is* in scope:** byte-level comparison plus the determinism hash —
Agent37 (and authorized Mac Mini) record hash equal to CI's
(`plans/phase5-rust-parity-plan.md:343`), with cross-host hash equality involving Mac Mini
conditional on the Mac Mini authorization (`plans/phase5-exit-criteria.md:26`). No float-decode
equality claim should be made even after a host run.

---

## Compliance

Read-only task: the three source files and all referenced evidence were inspected only. No source
edit, git mutation, benchmark, remote call or workflow trigger occurred; `plans/work-p5-deferrals-note-s24.md`
is the sole deliverable.
