# Review — plans/phase3-wheel-matrix.md (task R-3b, 2026-12-12)

**Task:** R-3b (takeover from a stalled terminal) — read-only review of the Phase 3 wheel/target-matrix plan against the live crate, packaging, workflow and release-provenance files.
**Reviewer:** developer agent takeover of R-3b (model `qwen/qwen4-max`, provider martllm).
**Reviewed file:** `plans/phase3-wheel-matrix.md` — 61 lines, 11,360 B, SHA-256 `22abc713cc7da930a48a37da787f260e562c63deffe47c4e987df3cf8d6f4176`. **Not modified by this review.**

**Verdict: CHANGES_REQUESTED** — 1 blocking item (B1) and 5 non-blocking items (NB1–NB5). Every substantive technical claim checked against the live files is correct (V1–V12 below); the blocking item is citation integrity: the plan's four plan-of-record links point at blank or wrong lines of the frozen, superseded R1 snapshot instead of the live approved plan.

---

## Method and scope

Read-only. Read in full: `memdio-rs/Cargo.toml` (63 L), root `pyproject.toml` (78 L — **`memdio-rs/pyproject.toml` does not exist**; the root file is the pure-wheel/hatchling config), `.github/workflows/rust.yml` (181 L), `docs/releases/phase0/provenance.md` (55 L), `memdio-rs/rust-toolchain.toml` (15 L), plus `memdio_rs/_loader.py` (cited lines and symbol definitions). Every archive anchor cited by the plan was spot-checked at the cited line (`postfix-SOURCE_HASHES.txt`, `e4-execution-result.md`, `ci-status-20261211.md`, `macos-ci-run-result.md`, `manifest-addendum-20261211.md`, `distribution-followup-result.md`, `decisions.md`). No builds, installs, benchmarks, remote-host access or credential use; git read-only. Exactly one file written: this review.

---

## Blocking

### B1 — Plan-of-record links are broken and point at the frozen R1 snapshot

The plan cites `plans/phase-plan.md` (R1, 185 lines) four times as the home of its entry/exit criteria and scope/ABI questions. R1 is frozen, superseded history (`plans/phase-plan-r5.md` L12 "Supersedes" chain; the user approved Phases 1–6 as written in R4, carried into R5 — `decisions.md` L63 USER RULINGS). Three of the four anchors land on **blank lines**; the fourth lands on a section heading, not the question. Verified line-by-line:

| Plan line | Link label | Cited target | Actual content at target (verified) | Correct live location |
|---|---|---|---|---|
| L3 | "Phase 3 entry and exit" | `phase-plan.md#L107` | **blank line** (R1 L107) | R1 entry/exit is L120; live plan: `phase-plan-r5.md` **L190** (Entry) / **L191** (Exit) |
| L3 | "Scope question" | `phase-plan.md#L176` | "## Open questions for the user" heading; the wheel-scope question is item 4 at R1 **L181** | `phase-plan-r5.md` **L336** (OQ-4, corrected per R11 B4) |
| L21 | "Phase 3 ABI question" | `phase-plan.md#L113` | **blank line** (R1 L113); abi3 appears in R1's Work line L118 and OQ item 4 L181 | `phase-plan-r5.md` **L187** (per-minor recommendation / abi3 trial) and **L336** (OQ-4) |
| L61 | "Phase 3 exit" | `phase-plan.md#L115` | **blank line** (R1 L115); R1's Work line is L118, entry/exit L120 | `phase-plan-r5.md` **L191** |

Aggravating fact: R1's Phase 3 Work line (L118) still claims cp311/cp312/cp313 Linux and cp312 macOS are "currently **UNVERIFIED**" — a stale claim this plan itself correctly contradicts (plan L9/L12: cp311 Linux and cp312 macOS recorded and validated; `postfix-SOURCE_HASHES.txt` L76–84). Sending a reader to R1 for the entry/exit criteria routes them to the superseded, partly false framing.

**Fix (cheap):** repoint the four links to `phase-plan-r5.md` L190/L191 (entry/exit), L336 (OQ-4 scope + ABI), L187 (abi3 recommendation). The fifth header link, `../decisions.md#L26` ("Planning decision"), is **correct** — L26 is the D-003 heading (verified) — keep it.

---

## Non-blocking

### NB1 — Anchor drift in otherwise-correct citations

These citations land on the right section/comment but not the exact line carrying the claimed fact:

| Plan line | Cite | Lands on | Exact line |
|---|---|---|---|
| L19 | `memdio-rs/Cargo.toml#L31` "PyO3 feature declaration" | start of the explanatory comment (L31–38) | declaration is **L39**: `pyo3 = { version = "0.26", features = ["extension-module", "auto-initialize"] }` |
| L21 | `memdio-rs/rust-toolchain.toml#L12` "Rust toolchain pin" | `[toolchain]` header | `channel = "1.79.0"` is **L13** |
| L50 | `pyproject.toml#L62` "Pure-wheel package list" | `[tool.hatch.build.targets.wheel]` header | `packages = ["memdio", "memdio_rs"]` is **L63** |
| L25 | `rust.yml#L23` "Workflow matrices" | `rust-test:` job start (its matrix: L28–29) | `rust-wheel` matrix is **L63–65** (os L64 × python L65); the same cite is fine for L34's "Cargo tests" use |
| L32 | `rust.yml#L67` "Current setup and interpreter selection" | `steps:` start | setup-python **L70–73**; interpreter passed to maturin at **L87** |
| L15/L38 | `postfix-SOURCE_HASHES.txt#L73` "E4 wheel inventory" | intro prose of the wheel section | wheel rows: cp312-macOS **L76–80**, cp311-Linux **L81–84**, pure **L85–87** |
| L19/L46 | `postfix-SOURCE_HASHES.txt#L77` "native wheel tags / manifest wheel rows" | inside the cp312 row (`.so` contents line) | tag-bearing rows **L76** and **L81** |

### NB2 — The evidence pipeline needs an artifact-upload step the workflow does not have

Plan L34 requires archiving each wheel + evidence "under a unique OS/minor/architecture key", and L38 requires recording "build job ID and artifact location" and verifying bytes "after download". The checked workflow has **no `actions/upload-artifact` step anywhere** (all 181 lines read; the only occurrence of "artifact" is the comment at L85). Wheels exist only in `memdio-rs/target/wheels/` on the ephemeral runner (L105/L148). Add an explicit per-cell upload step (unique OS/minor/arch key, wheel + link receipts + interpreter capture) to the future-workflow fix list (items 1–3), otherwise the archive/download-verify requirements are not executable.

### NB3 — maturin configuration location and pinning

Plan L21 says "verify the pinned PyO3 and maturin configuration", but there is **no maturin configuration file**: `memdio-rs/` has no `pyproject.toml` (directory listing verified) and `Cargo.toml` has no `[package.metadata.maturin]` section (all 63 lines read). Wheel identity comes from Cargo metadata (`memdio-rs/Cargo.toml` L2–3 name/version → `memdio_rs-0.1.0`; L10 lib name `memdio_rs_native`) plus workflow flags (`rust.yml` L87 `maturin build --release --interpreter python${{ matrix.python-version }}`). Also, maturin is installed **unpinned** (`rust.yml` L80–81 `pip install --upgrade pip maturin`), while plan L38 rightly requires recording the exact maturin version. State where the configuration actually lives, and pin maturin in the future workflow so receipts are reproducible.

### NB4 — Name the mechanism that produces the claimed platform floors

The expected tags `manylinux_2_34_x86_64` / `macosx_11_0_arm64` (plan L9–13) are empirically achievable on the current runners — the archived run produced exactly those platform tags (`macos-ci-run-result.md` L41–46: cp313-macosx_11_0_arm64, cp314-manylinux_2_34_x86_64) — and plan L15/L38 already require checking actual tags and recording the deployment target. Recommended addition: name the mechanism (auditwheel repair policy for the glibc floor; `MACOSX_DEPLOYMENT_TARGET` for the macOS floor) so the receipts capture *how* the floor was achieved, not just that it was observed. The historical cp311 wheel's builder is documented as Debian 12 / rustc 1.75 (`memdio-rs/Cargo.toml` L16–17; `rust-toolchain.toml` L4–8) while the pin is 1.79.0 — record which builder/toolchain produced each candidate wheel (plan L38 already asks for this; keep it).

### NB5 — "once available" is stale: the Phase 1 baseline now exists

Plan L3: "Use the approved Phase 1 artifacts as the release baseline **once available**." They are available: E6 artifacts + provenance committed as `336714b`, plans as `b2467ac`, published in the `v0.2.0` GitHub Release (`docs/releases/phase0/provenance.md` L18–21; `decisions.md` L78–85 RELEASE CUT block; `plans/phase-plan-r5.md` L123 Phase 1 "Status (R5): COMPLETE"). Update the wording; the Phase 3 entry condition ("Phase 1 artifacts as the baseline", `phase-plan-r5.md` L190) is now satisfiable.

---

## Verified correct (checked against live files)

1. **V1 — E4 fingerprint table is byte-exact.** Plan L42–44 (names, bytes, SHA-256 for cp311-manylinux_2_34 329668 B / cp312-macosx_11_0_arm64 291390 B / memdio-0.2.0-py3-none-any 61538 B) match `docs/releases/phase0/provenance.md` **L19–21** and `postfix-SOURCE_HASHES.txt` **L76–87** character-for-character, including the full SHA-256 strings.
2. **V2 — Target set and floors are consistent with the release evidence.** Proposed targets (plan L9–13) = released cp311-Linux + cp312-macOS plus the genuinely missing cp312/cp313 Linux; matches `phase-plan-r5.md` L182–183 (validated vs genuinely unverified), L187 and OQ-4 L336. glibc floor 2.34 ≤ Agent37's Debian 12 glibc 2.36 (`provenance.md` L14); macOS arm64 3.12.13 host (`provenance.md` L13).
3. **V3 — PyO3 claim accurate.** "PyO3 0.26 … declares `extension-module` and `auto-initialize`, with no `abi3` feature in that declaration" (plan L19) — exactly `memdio-rs/Cargo.toml` **L39**. The careful wording ("in that declaration") is correct: abi3 is simply not enabled there.
4. **V4 — abi3 trial guidance is technically sound.** Expected `cp311-abi3-<platform>` tag, one build per platform, identical hashed wheel across CPython 3.11–3.14, and the distinction between extension linking and Cargo test-binary linking (plan L21) are backed by `Cargo.toml` L31–38 (extension-module keeps CPython symbols undefined; auto-initialize links libpython for test/bench binaries via build.rs) and `rust.yml` **L7–21** (the cited "Test and wheel linking" comment — anchor correct).
5. **V5 — Python floor and package ownership.** `requires-python = ">=3.11"` at `pyproject.toml` **L14** (plan L15 cite exact); pure wheel ships `memdio` + `memdio_rs` fallback (**L63**), native import is the distinct `memdio_rs_native` (`Cargo.toml` **L10**; `memdio_rs/_loader.py` **L50/L56**). The "3.11–3.14 in this plan" scoping of the pure companion (plan L13) is an honest, explicit restriction of the unbounded `>=3.11` floor.
6. **V6 — Probe symbols exist.** `using_rust()` L105, `backend()` L110, `fallback_reason()` L115 in `memdio_rs/_loader.py`; plan L50/L57 cites (#L48 import try-block, #L72 selection branch) land in the right code.
7. **V7 — Workflow declaration and job arithmetic.** `rust-test` = separate four-minor Ubuntu matrix (`rust.yml` **L23–29**); `rust-wheel` = ubuntu/macos × 3.11–3.14 (**L58–65**); 4 + 8 = 12 jobs, consistent with "12 successful jobs at `6f7ba48`" (plan L25; `provenance.md` **L10**; `ci-status-20261211.md` **L73** — anchor correct).
8. **V8 — Archived duplication claim accurate.** Run 48561980378: four macOS legs all 3.13.17 → cp313-macosx_11_0_arm64, four Ubuntu legs all 3.14.10 → cp314-manylinux_2_34, with job IDs (`macos-ci-run-result.md` **L38–46** — anchor correct; caveat section **L57** — anchor correct). The plan's two-distinct-cells table (L27–30) matches.
9. **V9 — Link-check descriptions match the workflow.** Linux: `readelf --dyn-syms` undefined Py symbols + no `DT_NEEDED` libpython (`rust.yml` **L89–130**, checks at L119/L125 — plan L33 cite #L89 exact). macOS: `nm -u` + `otool -L`, no Python.framework/libpython (**L132–181**, captures L162–163, check L175 — plan L33 cite #L132 exact).
10. **V10 — Current interpreter selection is implicit, as the plan frames it.** setup-python (**L70–73**) + `--interpreter python${{ matrix.python-version }}` PATH name (**L87**); no absolute-path resolution, no pre-build major/minor assertion. The plan's fix (name jobs OS+minor, capture and assert the observed interpreter, pass the exact executable to maturin — plan L32) targets a real gap, and "the exact cause is unverified" is honest. Toolchain pin 1.79.0 consistent across `rust-toolchain.toml` L13 and `rust.yml` L42/L78.
11. **V11 — ECC and prior-test anchors correct.** `e4-execution-result.md` **L131–135** is the short-chunk trailing-parity observation (plan L57 "if reproduced" conditional is the right framing; note `Cargo.toml` L41–44 records the later byte-identical RS port — re-verification remains necessary); **L111** = §7.3 additional portability evidence (plan L15 cite). `manifest-addendum-20261211.md` **L31** (historical capture vs authoritative heredoc), `distribution-followup-result.md` **L71** (clean-venv both orders) and **L87** (uninstall behavior) all land on the claimed sections.
12. **V12 — Install matrix and honesty.** 4 targets × 2 orders ≥ 8 fresh environments (plan L50) — arithmetic correct; ownership/fallback expectations match V5/V6. "Proposed, planning-only", candidate fingerprints pending, target/ABI policy requiring user approval (plan L3/L46/L61) are consistent with the INFERRED Phase 3 framing (`phase-plan-r5.md` L179) and the standing per-action authorization rules.

---

## Required changes

1. **B1 (blocking):** repoint the four `phase-plan.md` links (plan L3 ×2, L21, L61) to the live approved plan `phase-plan-r5.md` — L190/L191 (entry/exit), L336 (OQ-4 scope/ABI), L187 (abi3 recommendation). Keep `decisions.md#L26`.
2. NB1–NB5 are recommended, not gating: tighten the drifted anchors (NB1 table), add the per-cell artifact-upload step to the fix list (NB2), state the maturin config location and pin maturin (NB3), name the floor-producing mechanism (NB4), and refresh "once available" (NB5).

## Non-actions in producing this review

The reviewed file was not modified (SHA-256 recorded above for integrity). No other file was edited. No code, config, workflow or ledger changes; no builds, installs, benchmarks, remote-host access or credential use. Exactly one file was written: `plans/review-phase3-wheel-matrix-20261212.md`.