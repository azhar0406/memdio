# P5 C16 — latest state, blockers and user decisions (s26)

**Task:** P5-C16-LATEST-STATE-S26 — consolidate the latest criterion-16 state, blockers and user
decisions with citations.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, review, plan,
decision, ledger or fixture edit; no Git mutation; no build, test, probe, benchmark or network call.
Reads used `nl`, `sed`, `cat`, `grep`, `stat`, `wc`, `sha256sum`, `git rev-parse`, `git status`.
**Capture:** 2026-12-17T13:49–14:04Z UTC (live re-checks at 14:03–14:04Z). **Worktree:**
`/home/node/work/memdio`, branch `phase5-parity`, `HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(`e1b9066`). Tracked working-tree state: only the pre-existing ` M status.md`; untracked
`plans/*-s26*.md` files are concurrent session output. All counts are time-bound to this capture.

**Criterion text:** `plans/phase5-exit-criteria.md:20` — "**No divergent shipped path or unapproved
exception remains.** Proof: record manual code-path review and confirm every intentional deviation
has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**"

**Primary sources (read directly):** `phase5-results/c16-divergence-review.md`;
`phase5-results/INDEX.md`; `plans/work-p5-c16-status-s25.md`; `plans/work-p5-c16-user-brief-status-s25.md`
and its fix; `plans/work-p5-c16-brief-s26.md` and `plans/work-p5-c16-brief-fix-s26.md`;
`plans/work-p5-c16-brief-facts-s26.md`; `plans/work-p5-c16-decision-needs-s26.md`;
`plans/work-p5-c16-options-facts-s26.md`; `plans/work-p5-c16-package-facts-s26.md`;
`plans/work-p5-c16-package-review-check-s26.md`; `plans/work-p5-c16-orig-facts-s26.md`;
`plans/work-p5-c16-truncation-s26.md`; `plans/work-p5-c16-preservation-verify-s26.md`;
`plans/work-p5-c16-ecc-probe-fix-s25.md`; `plans/work-p5-c16-ecc-probe-replay-s26.md`;
`plans/work-p5-c16-unblock-options-s26.md`; `plans/work-p5-c16-completion-plan-s24.md`;
`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md`; `plans/work-p5-c16-deviation-disposition-fix-s24.md`;
`plans/phase5-exception-ledger.md`; `decisions.md`; `PARITY.md`; all `plans/review-*c16*.md`.

---

## 0. Bottom line (at 2026-12-17T14:04Z, `e1b9066`)

**C16 is PENDING / BLOCKED — not PASS, not FAIL.** It is a hard Phase 5 exit blocker.

| Item | Latest live state | Citation |
|---|---|---|
| Criterion 16 | **PENDING** in `phase5-results/INDEX.md:26` ("Manual review, each deviation with `decisions.md` id. Needs rerun after source fixes land."); `:50` lists c16 among entirely missing evidence | `phase5-results/INDEX.md:26,50` |
| Evidence record count | Exactly **one** `phase5-results/c16-*` record; no other C16 record exists | `work-p5-c16-package-facts-s26.md:9-27`; `work-p5-c16-truncation-s26.md:7-15` |
| Primary evidence | `phase5-results/c16-divergence-review.md` — **truncated**; 15,496 B; 243 newline characters (`wc -l` 243) + 1 unterminated line (244 content lines); SHA-256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`; last bytes `` `#[ `` (last byte `[`, no trailing newline); tracked, unmodified, byte-identical to HEAD blob | `work-p5-c16-orig-facts-s26.md:9-27`; `work-p5-c16-preservation-verify-s26.md:19-33`; live re-check 14:03:52Z |
| Truncation position | Ends mid-§D5 (D5 heading at L242; blank L243; fragment L244) — **no D5 analysis, no final D1–D5 register, no overall verdict**; header records creation at older HEAD `c1ec536` | `work-p5-c16-package-facts-s26.md:22-27`; `work-p5-c16-truncation-s26.md:17-22`; `work-p5-c16-status-s25.md:32-49` |
| Companion in `phase5-results/` | **None** (no `*completion*`/`*companion*` file); only drafts under `plans/` | `work-p5-c16-preservation-verify-s26.md:28,80`; `review-work-p5-c16-preservation-check-s25.md:5,17` |
| User decision (O1 / O2 / defer / no-divergence) | **OPEN / none recorded** — `decisions.md` has 0 matches for word-bounded `C16`, `E7`, `E8` (live 14:03Z) and no tied vote; no option selected, ranked or pre-authorized | live `grep`; `work-p5-c16-options-facts-s26.md:18-28,45-52`; `work-p5-c16-package-facts-s26.md:34-36`; `work-p5-c16-decision-needs-s26.md:20-28` |
| Exception ledger | Rows **E1–E5 only**, none C16/ECC; `:19` "No exception entries have been recorded for any open deviation"; `:5` open deviation without approved `decisions.md` entry blocks exit (§16) | `plans/phase5-exception-ledger.md:5,7-13,19` |
| Deviations | **D3-ECC OPEN, blocks C16**; **D3 OPEN**; **D4** historical claim unverified; **D5 UNCLASSIFIED**; **D1** record reconciliation open; **D2** approved (N1) | `work-p5-c16-status-s25.md:14-24,70-79`; `work-p5-c16-options-facts-s26.md:16-25` |
| Phase 6 relation | C16 blocks Phase 5 exit; Phase 5 completion is an indirect prerequisite to Phase 6 (entry requires Phase 1 release cut or OQ-7 decline **and** Phase 5 complete); no C16→C5 chunk edge | `plans/phase-plan-r5.md:259`; `plans/phase6-execution-plan.md:173-191`; `plans/review-work-p5-c16-user-brief-verify-s26.md:33-36` |

No agent can close C16: it needs a technical resolution for each open item, an authorized and
reviewed companion, and user rulings where the criteria/decisions reserve the choice to the user.

---

## 1. What criterion 16 requires (two conjuncts)

The governing contract (live, `plans/phase5-exit-criteria.md:20`) has **two** requirements:

1. **No divergent shipped path remains** (a confirmed shipped divergence is a failure even if not
   shown to be intentional); and
2. **Every intentional deviation** has an approved entry in `decisions.md` and is recorded in Phase 5
   evidence, plus the manual code-path review is recorded.

The later criterion-logic correction is explicit: "no divergent shipped path is a separate
requirement from recording intentional deviations" (`plans/review-phase5-c16-truncation-companion-draft-s24.md:4-5`;
restated in `plans/review-work-p5-c16-completion-sections-s25.md:7`). An older sentence in
`plans/work-p5-c16-completion-plan-s24.md:169-170` ("the criterion is failed for those **only if**
they are confirmed intentional+shipped") must not be used to weaken the first conjunct.
`PARITY.md:42-43` defines N1 (decode-side exact recovery) and N2 (reject semantics for malformed
blobs); N2 does **not** authorize silent correction/length differences on valid input
(`work-p5-c16-options-facts-s26.md:147-158`; `work-p5-c16-brief-facts-s26.md` §3).

---

## 2. Latest evidence and record state

### 2.1 Primary evidence file (live-measured)

- `phase5-results/c16-divergence-review.md`: 15,496 B; SHA-256
  `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`; `wc -l` 243 (243 newlines),
  `splitlines()` 244; last byte `[`; tracked, `git status --porcelain` empty; byte-identical to HEAD
  blob (`work-p5-c16-orig-facts-s26.md:9-27`; `work-p5-c16-preservation-verify-s26.md:23-29`; live
  re-check 14:03:52Z).
- Content is truncated mid-D5: heading at L242, blank L243, unterminated fragment L244
  (`` `memdia-rs/src/lib.rs:641-735` (`#[ `` — note the file itself uses the typo `memdia`); no D5
  body, no final D1–D5 register, no overall criterion verdict (`work-p5-c16-package-facts-s26.md:22-27`;
  `work-p5-c16-truncation-s26.md:17-22`).
- Header records creation at HEAD `c1ec536` (older commit; `c1ec536` is an ancestor of `e1b9066`);
  the committed content has always been truncated (`work-p5-c16-truncation-s26.md:21`;
  `plans/review-work-p5-c16-completion-sections-s25.md:10,15`). No earlier complete version exists
  (`work-p5-c16-status-s25.md:34-35`).
- Preservation is byte-exact and verified: the file is unchanged at `e1b9066`
  (`work-p5-c16-preservation-verify-s26.md:13-33`; its s25 parent is CHANGES_REQUESTED for two
  explanatory/reproducibility defects, not for the hash facts, `review-work-p5-c16-preservation-check-s25.md:3-17`).

### 2.2 Companion and repair artifacts (live states)

| Artifact | Live size / hash prefix | State |
|---|---|---|
| `plans/work-p5-c16-completion-plan-s24.md` | 17,730 B; `7ea6eb1e6845…` | **APPROVED plan** (`review-p5-c16-completion-plan-s24.md:3`) — route/specification only, **not** C16 PASS; defines companion §A–§H and recommended path `phase5-results/c16-divergence-review-completion-s24.md` (`:147-180`) |
| `plans/phase5-c16-truncation-companion-draft-s24.md` | 37,000 B; `7fd5e929ec78…` | **Superseded draft** (tracked); its review `plans/review-phase5-c16-truncation-companion-draft-s24.md:3-8` is **CHANGES_REQUESTED** (unsupported corruption/criterion claims; D4 scope) |
| `plans/phase5-c16-truncation-companion-draft-fix-s24.md` | 45,572 B / 570 L; `cfc6e668f41f…` | **Current draft, untracked and unreviewed**; states it is a DRAFT, not the companion; C16 remains PENDING/BLOCKED; §A–§H at L138/175/198/374/386/398/431/452 (`work-p5-c16-preservation-verify-s26.md:37-47,72-80`; `review-work-p5-c16-preservation-check-s25.md:5,17`) |
| `plans/phase5-c16-truncation-companion-draft-fix-s24-report.md` | 2,966 B / 43 L; `aa2c27e585c8…` | untracked fix report |
| `plans/work-p5-c16-truncation-repair-plan-fix2-s24.md` | 41,360 B / 676 L; `2b426561dae1…` | **current A–H content spec; untracked, unreviewed**; predecessor fix and its review are CHANGES_REQUESTED (`work-p5-c16-package-facts-s26.md:48-62`; `review-work-p5-c16-truncation-repair-plan-fix-s24.md:3`) |
| Companion in `phase5-results/` | — | **Does not exist**; write is behind the explicit authorization gate (pre-write hash match + authorized task naming the path) (`work-p5-c16-preservation-verify-s26.md:28,80`; `work-p5-c16-completion-plan-s24.md:147-150`; `work-p5-c16-d3ecc-decision-scope-fix-s24.md:307-316,331-337`) |
| `plans/work-p5-c16-sections-check-s26.md` | — | **Unreviewed**; `review-work-p5-c16-completion-sections-s25.md:11` says it "incorrectly calls this outline structurally sound; do not use it to override the approved work-plan sections or the corrections above" |

Companion count: four `c16-truncation-companion-draft`-named files exist in `plans/` (original draft,
fix draft, fix report, review), per `plans/work-p5-c16-companion-count-s26.md:16-18,151-177`.
Names `plans/phase5-c16-ecosystem.md` and `plans/phase5-c16-truncation-companion-draft-report.md`
are **not** on disk and must not be cited (`work-p5-c16-package-facts-s26.md:64-72`).

### 2.3 INDEX, decisions and ledger (live)

- `phase5-results/INDEX.md:26` = C16 **PENDING**; `:50` lists c16 under "Entirely missing".
- `decisions.md`: no C16 entry. Live bounded searches find 0 matches for word-bounded `C16`, `E7`,
  `E8`; the only `ecc|ECC` matches are the unrelated parity-predicate/vote block
  (`decisions.md:127-156`) and the C12 MSRV exception (`:190-206`) (`work-p5-c16-package-facts-s26.md:30-38`;
  `work-p5-c16-options-facts-s26.md:45-48`; `work-p5-c16-decision-needs-s26.md:87-94`).
- `plans/phase5-exception-ledger.md`: exactly E1–E5; E1 CLOSED (H7), E2 **OPEN**, E3 governance,
  E4 CLOSED, E5 deferred; `:19` forbids recording an exception without explicit user approval
  (`plans/phase5-exception-ledger.md:7-19`).
- **Ledger accuracy caveat (live):** ledger `:10`/`:18` says E2 is OPEN because "no shared
  polynomial … present … H8 has not landed", but live `memdio-rs/src/dsp.rs:109` defines
  `fn sincos_poly(x: f64)` with `poly_sin`/`poly_cos` at `:129-136`; `.cos()`/`.sin()` calls remain
  at `dsp.rs:175-176` and `lib.rs:452-453,812`. Either way the ledger's "no shared polynomial"
  statement is stale and E2 needs reconciliation to the live source without recording any
  unapproved exception (also `plans/work-p5-exit-table-s26.md:167-175`; the conflict with
  `work-p5-c16-package-review-check-s26.md:12` "H8 not landed" is unresolved in the s26 reports).

---

## 3. Blockers (what prevents C16 PASS)

### B1 — Truncated primary review / no final register or verdict (exit blocker)

The only C16 evidence record stops mid-D5 and has no criterion verdict
(`work-p5-c16-package-facts-s26.md:23-27`). Merely editing the original or padding prose is
forbidden: the original is pinned and must remain byte-exact; completion is via an authorized
companion (`plans/work-p5-c16-completion-plan-s24.md:147-180`;
`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:307-316,331-337`).

### B2 — No companion in `phase5-results/`; companion draft unauthorised/unreviewed (exit blocker)

Only a draft exists (`phase5-c16-truncation-companion-draft-fix-s24.md`, untracked, unreviewed);
the earlier draft's review is CHANGES_REQUESTED; the write gate (pre-write hash match + explicit
authorized task naming the path) is unsatisfied (`work-p5-c16-preservation-verify-s26.md:28,37-47,80`;
`plans/review-phase5-c16-truncation-companion-draft-s24.md:3-8`;
`plans/work-p5-c16-completion-plan-s24.md:147-150`). Companion §A–§H must include §F with **PENDING**
(not approval or a preselected exception) and the corrected criterion logic
(`plans/review-work-p5-c16-completion-sections-s25.md:7-11`).

### B3 — D3-ECC: demonstrated fallback/native ECC divergence, OPEN and blocks C16

- **Demonstrated on valid, uncorrupted input:** a 37-byte partial codeword (`ecc_encode(b"hello")`)
  decodes to **37 bytes** in the Python fallback vs **5 bytes (`b"hello"`)** in
  `memdio_rs_native.ecc_decode`; `py_dec_eq_input=False`; native version `0.1.0`. The lightweight
  replay at `e1b9066` reproduced all six metrics (exit 0) and its review is **APPROVED** — "identical
  … divergence remains stable" (`work-p5-c16-ecc-probe-replay-s26.md:20-30`;
  `plans/review-work-p5-c16-ecc-probe-replay-s26.md:3,13-22`).
- **Full 14-length sweep (s25, reproduced by its reviewer):** fallback matches native on only
  **3 of 14** lengths (0, 223, 446 — exact multiples of 223); **11 of 14** lengths drift
  (1, 31, 32, 33, 222, 224, 254, 255, 256, 447, 500). The probe also shows native corrects one
  flipped data byte and up to ten flipped parity bytes while the fallback does no correction
  (`plans/review-work-p5-c16-ecc-probe-s25.md:12,23-27,33-35`;
  `work-p5-c16-ecc-probe-fix-s25.md:80-82`; `work-p5-c16-options-facts-s26.md:126-131`).
  Note: `work-p5-c16-ecc-probe-s25.md` §6.1 says "12 of 14" and is **CHANGES_REQUESTED** for that
  arithmetic error; the correction appears in `work-p5-c16-ecc-probe-fix-s25.md` (8,440 B, untracked,
  13:14:52Z), which has **no review**.
- **Mechanism:** fallback `ecc_decode` (`memdio_rs/__init__.py:163-178`) strips parity only for
  complete 223+32 blocks (`while i + RS_NSYM <= len(data)`), then appends any trailing partial block
  verbatim; native (`memdio-rs/src/lib.rs:160-198`) handles partial blocks (`lib.rs:182-192`) and
  corrects. Difference has two dimensions: partial-codeword length and correction semantics, both
  under the same public name via `_loader.py` (`work-p5-c16-options-facts-s26.md:126-131,160-164`).
- **Attribution limit:** the installed `.so` (9,188,200 B, SHA-256
  `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, mtime 07:47:33Z, version
  `0.1.0`) is C12-rebuilt but **not tied to source** (predates the frozen commit), so no
  source-matched rebuild/attribution exists (`work-p5-c16-options-facts-s26.md:143-146`;
  `work-p5-c16-status-s25.md:55-62`; `review-work-p5-c16-ecc-probe-s25.md:26-36`).
- **Status:** OPEN, blocks C16 (`work-p5-c16-status-s25.md:18,59,77`;
  `work-p5-c16-deviation-disposition-fix-s24.md:207`).
- **Precision required before any parity claim (from the brief review):** a short-block slice
  `block[:len(block)-RS_NSYM]` is valid only for a **valid final codeword of 33–254 bytes**; it must
  not be applied to full 255-byte blocks (that would drop 32 extra data bytes). Malformed tails
  differ: Python leaves a <32-byte tail verbatim and enters the loop at exactly 32 bytes, while
  Rust loops only while `rest.len() > nsym` and does not append such tails
  (`plans/review-work-p5-c16-brief-s26.md:7`; `memdio_rs/__init__.py:170-178`;
  `memdio-rs/src/lib.rs:160-197`). The 14 valid-message lengths are not a malformed-input proof;
  malformed-tail/rejection and corruption cases must be separately specified
  (`work-p5-c16-unblock-options-s26.md:92-107`; `work-p5-c16-brief-facts-s26.md` §2.6).

### B4 — D3: corrupt trailing-partial-block boundary, OPEN (distinct from D3-ECC)

- Open question: for a **CRC-valid** frame whose final RS block is a short corrupt block, do the two
  stacks agree on `Ok` vs `None`/`Err`? A CRC-valid same-input example is required; without one D3
  is an unproven risk (`work-p5-c16-options-facts-s26.md:150-158`;
  `work-p5-c16-status-s25.md:76`).
- Live control flow (corrected): Rust `decode_bytes_with_header` checks header/length, then payload
  CRC **before** ECC (`lib.rs:542-552`), calls `ReedSolomonECC::decode`, and on ECC `Err` falls back
  to the raw payload via `ecc.unwrap_or_else(|_| payload.to_vec())` (`:554`) before zlib/UTF-8
  (`:555-556`) — **not** a `None` rejection on ECC error. `ReedSolomonECC::decode` returns `Ok(out)`
  for partial blocks, keeping the data prefix on `Ok` and on `Err(_)` (`lib.rs:160-198`). Python
  `decode` (`memdio_rs/__init__.py:353-372`) also checks CRC before `ecc_decode`. The older sentence
  in `work-p5-c16-decision-options-s24.md:131-133` ("returns Err … rejects via None") is stale;
  the correction is in the APPROVED scope fix (`work-p5-c16-d3ecc-decision-scope-fix-s24.md:26`)
  and `work-p5-c16-options-facts-s26.md:160-180`.
- Possible closings: D3-a evidence + classify (if both reject at the same stage, may close as
  N1-behavioural; if only one rejects, confirmed divergence needing a ruling); D3-b reviewed
  no-divergence finding; D3-c user ruling if divergence confirmed
  (`work-p5-c16-unblock-options-s26.md:134-148`).
- D4's correction does **not** close D3-ECC (`work-p5-c16-status-s25.md:78,105-106`).

### B5 — D4: historical silent-substitution allegation unverified

- Shipped paths are fail-loud: no `_rs_decode` in `memdio_rs/__init__.py`; `ecc_decode` is the
  strip-only loop at `:163-178`; `memdio/core/multichannel.py:150-152` has `except ImportError: raise`
  (fail-loud, not silent substitution) (`work-p5-c16-options-facts-s26.md:184-193,202-205`).
- The primary review asserts a pre-H8 silent fallback at `c16-divergence-review.md:178` and rescinds
  D4 at `:238-240` as pre-H8; the disposition says the silent-substitution assertion was not
  independently grounded (no commit/blob cited) and must be **grounded in source/commit or
  withdrawn** before any C16 citation (`work-p5-c16-options-facts-s26.md:194-205`;
  `work-p5-c16-decision-needs-s26.md:55-60`).
- Options: D4-a ground; D4-b withdraw/annotate in the authorized companion §B; D4-c bounded citation
  of only the shipped-path finding. D4 alone does not require a user vote and does not close
  D3-ECC (`work-p5-c16-unblock-options-s26.md:152-164`).

### B6 — D5: export/API surface asymmetry, UNCLASSIFIED

- Live surface: PyO3-registered `encode_to_signal_py` (`lib.rs:670`), `decode_from_signal_py`
  (`:678`) (registered at `:717-718`), `mc3m_encode_py`/`mc3m_decode_py` (`:712-713`); Rust `pub`
  helpers `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` (`memdio-rs/src/multichannel.rs:582,600`) are
  **not** PyO3-registered. Python counterparts `_bytes_to_slots`/`_slots_to_bytes`/`encode`
  (`memdio/core/multichannel.py:161,180,188`). Cross-language tests are definitions only
  (`tests/test_rust_dsp_cross_language.py:461,511,521`), not an executed current run
  (`work-p5-c16-options-facts-s26.md:209-229`).
- **UNCLASSIFIED:** requires a **user/supervisor declaration** (harness utilities vs shipped public
  API) plus evidence matched to that scope (`work-p5-c16-status-s25.md:23,79`;
  `work-p5-c16-unblock-options-s26.md:168-187`).
- Do not treat `N3 = harness-only` as authority: `PARITY.md:44` defines N3 as *loader opt-in /
  fallback selection*, not harness-only (`work-p5-c16-unblock-options-s26.md:182`).
- Do not blindly apply the 14-row byte-oriented ECC matrix to every export: the composed exports are
  text→signal / signal→text with different input types and framing (`lib.rs:665-679`); type is
  `Vec<f64>` (`encode_to_signal_py` at `:670`, `decode_from_signal_py(signal: Vec<f64>)` at `:678`;
  `plans/review-work-p5-c16-brief-s26.md:10`; `work-p5-c16-brief-facts-s26.md` §2.5). Ship an
  evidence-based caller/usage check; if unresolved, the companion §A must mark D5 **UNFINISHED**, not
  "undocumented deviation" (`work-p5-c16-completion-plan-s24.md:152-157`;
  `work-p5-c16-unblock-options-s26.md:180-187`).

### B7 — D1 record reconciliation open; D2 closed

- **D1** (retracted framing claim): retracted — both paths frame zlib + RS + header; record
  reconciliation across primary review/crosscheck/manual inventory remains open; a stale register
  classification remains in `plans/work-p5-c16-crosscheck-fix-s24.md:25-38`
  (`work-p5-c16-status-s25.md:20,74`).
- **D2** (FFT segment numbers): APPROVED (N1) with corrected numbers
  (`work-p5-c16-status-s25.md:21,75`).

### B8 — No user decision / exception recorded

`decisions.md` has no C16 entry and no `E7`/`E8`; the exception ledger has no C16 row; no exception
may be prefilled or approved by an implementer/supervisor (`work-p5-c16-package-facts-s26.md:30-38`;
`plans/phase5-exception-ledger.md:19`; `work-p5-c16-unblock-options-s26.md:126-130`). O1, O2,
Option C and reviewed no-divergence are all open and unranked
(`work-p5-c16-status-s25.md:83-96`; `work-p5-c16-options-facts-s26.md:18-28`).

### B9 — Review/record integrity caveats around the latest reports

- The neutral s26 brief (`work-p5-c16-brief-s26.md`) is **CHANGES_REQUESTED**
  (`plans/review-work-p5-c16-brief-s26.md:3-11`, 5 RCs). Its fix `work-p5-c16-brief-fix-s26.md`
  (147 L, 10,773 B) is **unreviewed** and `work-p5-c16-brief-facts-s26.md` records five material
  inaccuracies still in it: full-255-block slice arithmetic; Rust short-branch citation/description;
  wrong review mtime attribution; "hits only" decisions grep claim; `Vec<f32>` should be `Vec<f64>`
  — plus boundary/precision gaps (`brief-facts :175-186`). Quote the corrected facts, not the brief,
  until fixed/reviewed.
- `work-p5-c16-package-review-check-s26.md:10` cites criterion 16 at criteria `:22` (actually `:20`),
  and its claim 11 ("H8 not landed") conflicts with the ledger reconciliation finding in §2.3;
  treat as an unreviewed report with those two defects.
- Approved-source scoping: `plans/work-p5-c16-decision-options-s24.md` review is APPROVED for a
  **134-line** version, while the live file is 205 newlines / 206 content lines, 9,079 B; the
  approved scope fix records this version-binding caveat
  (`plans/review-work-p5-c16-d3ecc-decision-scope-fix-s24.md:15`;
  `plans/review-p5-c16-decision-options-s24.md:3-4`;
  `work-p5-c16-brief-facts-s26.md` §1). Its `:131-133` sentence is stale (B4).
- `work-p5-c16-deviation-disposition-fix-s24.md` has no dedicated review file at capture (cited as
  input by several reviews); its facts are corroborated by the APPROVED
  `review-work-p5-c16-user-brief-status-fix-s25.md:9-18` and
  `review-work-p5-c16-user-brief-verify-s26.md:22-36`.

---

## 4. Decisions and authorizations needed

### 4.1 User-owned choices (explicit vote/ruling; no agent can substitute)

Decision ownership legend and full mapping: `work-p5-c16-unblock-options-s26.md:28-62,204-217`.
No option is recommended here.

| # | User question | Options | Prerequisite | Record to create |
|---|---|---|---|---|
| **UD-1** | Resolution route for D3-ECC/C16 (U1) | R1 O1 code fix · R2 O2 exception · R3 defer (Option C) · R4 reviewed no-divergence | none (choice is the gate) | ruling/vote; R3 needs a re-check gate statement |
| **UD-2** | If R1: fallback ECC semantics (U2) | O1-s strip-only · O1-c add correction | UD-1 = R1 | decision text; then DEV evidence |
| **UD-3** | If R2: exception text and scope (U3) | O2-core (fallback `ecc_decode` only) · O2-extended (also D3/D5 as expressly named) · decline | UD-1 = R2 | new `decisions.md` entry with vote id/timestamp |
| **UD-4** | If D3 divergence is confirmed: accept or fix | accept with scope decision · require parity fix | D3-a evidence produced | decision/ruling + evidence reference |
| **UD-5** | D5 classification (U6) | D5-h harness-only · D5-s shipped + evidence · D5-e documented scope decision | none (declaration first) | declaration + evidence basis (user or supervisor per `scope :281-282`) |
| **UD-6** | Whether to extend any exception to D3/D5 | extend · keep separate | UD-3 or UD-4 | explicit scope wording |

Citations: `work-p5-c16-unblock-options-s26.md:204-217`; `work-p5-c16-decision-needs-s26.md:20-69`;
`work-p5-c16-options-facts-s26.md:18-28`; `work-p5-c16-status-s25.md:83-96`.

### 4.2 Route details (neutral)

- **R1 O1 — code fix:** align fallback `ecc_decode` with native semantics and decide UD-2. Evidence:
  before/after sha256; full 14-row matrix (0,1,31,32,33,222,223,224,254,255,256,446,447,500) green;
  corruption cases aligned; same-input malformed-tail/rejection cases specified; **source-matched
  `.so` rebuild + probe** (new `.so` hash + source commit); `cargo test --locked` exit 0. Closes
  D3-ECC only; if strip-only remains, a residual correction difference still needs a further fix or
  user ruling (`work-p5-c16-unblock-options-s26.md:72,82-107`; `plans/review-work-p5-c16-brief-s26.md:7`).
- **R2 O2 — exception:** user approves a specific `decisions.md` exception (E7/E8 illustrative only).
  Required content: (a) the specific behavioural difference; (b) that it ships under the same public
  name via `_loader.py`; (c) that it is a user-approved exception, not a bug; (d) the N1/N2 scope
  context; plus evidence (vote id/timestamp, accepted-specification matrix, shipped paths checked,
  D3/D5 dispositions stated or referenced). Closes D3-ECC only within the ruling's stated scope
  (`work-p5-c16-unblock-options-s26.md:111-130`; `work-p5-c16-decision-needs-s26.md:38-45`).
- **R3 defer (Option C):** keep C16 PENDING behind a re-check gate; counts as neither O1 nor O2
  closure (`work-p5-c16-unblock-options-s26.md:74`; `work-p5-c16-status-s25.md:91`).
- **R4 reviewed no-divergence:** independent reviewer shows the contested item is not a shipped
  divergence, with cited paths and reachability analysis; for D3-ECC it must address the
  demonstrated installed-pair helper divergence, not just a hidden clean full-frame path; no such
  finding exists or is pre-authorized (`work-p5-c16-unblock-options-s26.md:75`;
  `work-p5-c16-decision-needs-s26.md:22-28`).

### 4.3 Supervisor-only authorizations (not user votes)

- Authorize the C16 companion completion (§A–§H) in `phase5-results/` at the recommended path
  `phase5-results/c16-divergence-review-completion-s24.md`, with pre-write hash match and original
  preserved byte-exact (`work-p5-c16-completion-plan-s24.md:147-150`;
  `work-p5-c16-d3ecc-decision-scope-fix-s24.md:307-316,331-337`;
  `work-p5-c16-unblock-options-s26.md:55,191-200`).
- Authorize DEV tasks for D3 evidence/classification (U4) and D4 record correction (U5); D4 needs no
  user vote absent a new exception (`work-p5-c16-unblock-options-s26.md:52-53,163-164,215-217`).
- The D5 scope declaration is owned by "USER or SUPERVISOR" (`scope :281-282`; `brief :323-325`),
  but no declaration may invent an approval or a route (`work-p5-c16-unblock-options-s26.md:54,186-187`).

### 4.4 Items no choice can shortcut

A chosen route resolves only its own item; C16 PASS still needs all applicable items resolved, the
authorized reviewed companion, the register/ledger reconciled, and evidence recorded in Phase 5
(`work-p5-c16-unblock-options-s26.md:221-231`; `plans/work-p5-c16-completion-plan-s24.md:147-180`;
`work-p5-c16-status-s25.md:102-108`). A vote alone is not evidence; a reviewed plan approval is not a
C16 verdict (`work-p5-c16-package-facts-s26.md:74-88`).

---

## 5. Latest review state of C16-related artifacts (capture 14:03Z)

| Artifact | Latest review | Verdict / note |
|---|---|---|
| `work-p5-c16-user-brief-verify-s26.md` | `review-work-p5-c16-user-brief-verify-s26.md` | **APPROVED** |
| `work-p5-c16-user-brief-status-fix-s25.md` | `review-work-p5-c16-user-brief-status-fix-s25.md` | **APPROVED** (fixes RC1–RC5 of `review-work-p5-c16-user-brief-status-s25.md`, `:3`) |
| `work-p5-c16-ecc-probe-replay-s26.md` | `review-work-p5-c16-ecc-probe-replay-s26.md` | **APPROVED** (hello case only, not the full sweep) |
| `work-p5-c16-ecc-probe-s25.md` | `review-work-p5-c16-ecc-probe-s25.md` | **CHANGES_REQUESTED** (one arithmetic error: "12 of 14" → "11 of 14"); `work-p5-c16-ecc-probe-fix-s25.md` (untracked) corrects it and is **unreviewed** |
| `work-p5-c16-brief-s26.md` | `review-work-p5-c16-brief-s26.md` | **CHANGES_REQUESTED** (5 RCs); `work-p5-c16-brief-fix-s26.md` **unreviewed** |
| `work-p5-c16-user-brief-status-s25.md` | `review-work-p5-c16-user-brief-status-s25.md` | **CHANGES_REQUESTED** (superseded by approved fix) |
| `work-p5-c16-preservation-check-s25.md` | `review-work-p5-c16-preservation-check-s25.md` | **CHANGES_REQUESTED** (narrow authorization claim; reproducibility procedure) |
| `work-p5-c16-completion-sections-s25.md` | `review-work-p5-c16-completion-sections-s25.md` | **CHANGES_REQUESTED** (5 RCs; restore approved A–H, correct evidence/preservation/line-count claims) |
| `phase5-c16-truncation-companion-draft-s24.md` | `review-phase5-c16-truncation-companion-draft-s24.md` | **CHANGES_REQUESTED** (corruption/criterion/D4 claims) |
| `plans/work-p5-c16-completion-plan-s24.md` | `review-p5-c16-completion-plan-s24.md` | **APPROVED** (plan only) |
| `work-p5-c16-d3ecc-decision-scope-fix-s24.md` | `review-work-p5-c16-d3ecc-decision-scope-fix-s24.md` | **APPROVED** (corrects D3 flow, restores no-divergence route, pins version binding) |
| `work-p5-c16-decision-options-s24.md` | `review-p5-c16-decision-options-s24.md` | **APPROVED** for 134-line version; live file is 206 lines (version-binding caveat, B9) |
| `work-p5-c16-deviation-disposition-fix-s24.md` | no dedicated review file found | Facts corroborated by approved reviews above; treat as supported but unreviewed as a file |
| `work-p5-c16-user-brief-verify-s26.md` → parent `work-p5-c16-user-brief-status-s25.md` | `review-work-p5-c16-user-brief-verify-s26.md` | APPROVED for the verification report, not a new decision |
| `work-p5-c16-options-facts-s26.md`, `work-p5-c16-decision-needs-s26.md`, `work-p5-c16-unblock-options-s26.md`, `work-p5-c16-package-facts-s26.md`, `work-p5-c16-package-review-check-s26.md`, `work-p5-c16-orig-facts-s26.md`, `work-p5-c16-truncation-s26.md`, `work-p5-c16-preservation-verify-s26.md`, `work-p5-c16-companion-count-s26.md`, `work-p5-c16-lines-s26.md`, `work-p5-c16-sections-check-s26.md`, `work-p5-c16-brief-facts-s26.md`, `work-p5-c16-truncation-repair-plan-fix2-s24.md`, `phase5-c16-truncation-companion-draft-fix-s24.md` (and its report) | none found (`grep -rl` over `plans/review-*.md`) | **unreviewed** at capture |

None of these approved reviews approves criterion 16 itself or authorizes a companion write.

---

## 6. Shortest ordered path to close C16 (no route recommendation)

1. **User/owner rulings first where required:** UD-1 route for D3-ECC (R1/R2/R3/R4); UD-2 if R1;
   UD-3 if R2; UD-5 D5 classification; UD-4/UD-6 as applicable
   (`work-p5-c16-unblock-options-s26.md:204-217`).
2. **Technical evidence per item (can proceed independently):**
   - D3-ECC: if R1, implement on a precise boundary/malformed-tail spec, then 14-row matrix +
     corruption + malformed-tail cases + source-matched rebuild/probe + `cargo test --locked`; if R2,
     record the exact `decisions.md` exception with evidence; if R4, obtain an independent reviewed
     finding (`work-p5-c16-unblock-options-s26.md:72-107,111-130`).
   - D3: produce the CRC-scope check and a CRC-valid same-input corrupt-final-block example; record
     both outcomes; classify against N1/N2 (`work-p5-c16-unblock-options-s26.md:134-148`).
   - D4: ground the historical claim in commit/source or withdraw/annotate it in the companion
     register (`work-p5-c16-unblock-options-s26.md:152-164`).
   - D5: obtain the scope declaration and matching surface-specific evidence or authorized scope
     decision (`work-p5-c16-unblock-options-s26.md:168-187`).
   - D1: reconcile its retracted record (`work-p5-c16-status-s25.md:74`).
3. **Supervisor authorizes the companion write** at the recommended path, preserving the original
   byte-exact and satisfying pre/post pin checks (`work-p5-c16-completion-plan-s24.md:147-150`;
   `work-p5-c16-d3ecc-decision-scope-fix-s24.md:307-316,331-337`).
4. **Fix and review the companion content:** use the approved completion plan §A–§H and the review
   corrections (including the two-conjunct criterion logic and the 243/244 line-count clarity);
   supersede the CHANGES_REQUESTED draft and unreviewed draft-fix; do not rely on the criticized
   `work-p5-c16-sections-check-s26.md` (`plans/review-work-p5-c16-completion-sections-s25.md:7-11`;
   `work-p5-c16-completion-plan-s24.md:145-180`).
5. **Write the reviewed companion into `phase5-results/`** (under separate authorization; original
   preserved; §F states PENDING unless all items resolved), then review it.
6. **Reconcile records:** update `phase5-exception-ledger.md` only after decisions/evidence exist
   (and reconcile E2/H8 wording), record evidence in Phase 5, and update `phase5-results/INDEX.md:26`
   only on real evidence (`work-p5-c16-unblock-options-s26.md:191-200`;
   `plans/phase5-exception-ledger.md:19`).
7. **Score criterion 16** against `plans/phase5-exit-criteria.md:20`: both no-divergent-shipped-path
   and approved/recorded deviations satisfied.

---

## 7. What does not change the verdict

- An approved *plan* (`review-p5-c16-completion-plan-s24.md`) or approved *scope fix*
  (`review-work-p5-c16-d3ecc-decision-scope-fix-s24.md`) is not C16 PASS.
- Paying/specifying edits to the truncated original is forbidden; the original remains pinned
  (`work-p5-c16-preservation-verify-s26.md:19-33`).
- D1 retraction and D4 correction do not close D3-ECC (`work-p5-c16-status-s25.md:78,105-106`).
- Test definitions in `tests/test_rust_dsp_cross_language.py` are not executed equivalence evidence
  (`work-p5-c16-options-facts-s26.md:219-221`).
- An approved options document is not a user choice; an implementer/supervisor cannot approve an
  exception (`work-p5-c16-status-s25.md:85-96`).
- Approved s26 verification reports (`user-brief-verify`, `user-brief-status-fix`, `ecc-probe-replay`)
  confirm facts but decide no route and authorize no write.
- Phase 6 remains blocked behind Phase 5 completion (`plans/phase-plan-r5.md:259`;
  `plans/phase6-execution-plan.md:173-191`).

---

## 8. Read-only statement and time-bounding

Only `plans/work-p5-c16-latest-state-s26.md` (this file) was written. No source, test, criteria,
evidence, review, plan, decision, ledger, snapshot or Git state was modified; no test, build, probe,
benchmark or network call was executed; commands were read-only (`nl`, `sed`, `cat`, `grep`, `stat`,
`wc`, `sha256sum`, `git rev-parse`, `git status`). All states/sizes/hashes are point-in-time
observations at 2026-12-17T13:49–14:04Z UTC on a worktree other sessions are writing to
continuously; concurrent untracked `plans/*-s26*.md` files may change afterwards.

**File created:** `plans/work-p5-c16-latest-state-s26.md`.
