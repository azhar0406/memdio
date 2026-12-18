# P5-C16-DECISION-PACKAGE-S27 — gate conditions, s27 status, and closure wording options

**Task:** assemble a read-only decision package: (1) the current list of all C16 gate conditions,
(2) status of each s27 artifact/review, (3) exact wording options for closing C16 once reviews
finish. **This package does NOT record APPROVED and makes NO ruling.** All outstanding reviews are
marked honestly as CHANGES_REQUESTED / unreviewed / PENDING.
**Capture: 2026-12-18T09:58:30Z.** READ-ONLY: `grep`/`sed`/`stat`/`sha256sum`/`git status` only.
No source, doc, evidence or Git change; no commit, build or benchmark. Repo
`/home/node/work/memdio`, branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. Only this report was written.

## 0. Bottom line — C16 remains PENDING

**C16 is NOT closeable at this capture.** Criterion 16 requires (a) no divergent shipped path and
(b) every intentional deviation recorded with an **approved** `decisions.md` entry **and** a
Phase-5 evidence record. The evidence record exists but the four sub-items (D3, D3-ECC, D4, D5)
have only **unreviewed or CHANGES_REQUESTED** s27 work, no E7/E8 exception entry is permitted
without explicit user approval, the companion is untracked with a PENDING verdict, and the
final-approval review is CHANGES_REQUESTED with no successor. No wording in this package
pre-fills an APPROVED ruling.

## 1. Governing gate conditions (verbatim anchors)

**Criterion 16** (`plans/phase5-exit-criteria.md:20`):
> 16. **No divergent shipped path or unapproved exception remains.** Proof: record manual code-path
> review and confirm every intentional deviation has an approved entry in `decisions.md` and is
> recorded in Phase 5 evidence. **Local-only.**

**Ledger core rule** (`plans/phase5-exception-ledger.md`):
> No exception may be recorded unless the user approves. An open deviation with no user-approved
> `decisions.md` entry blocks exit (§16). Ruling A (full byte parity, no exception) won 5–2–1; H8
> is the required closing path, not an exception.

The ledger closes E1 (zlib), E2 (signal), E4 (parity predicate), defers E5, and its closing note
states explicitly: **D3** (silent `Err(_)` fallback) and **D5** (API-surface asymmetry) remain
**PENDING with no approved `decisions.md` entry**, so criterion 16 stays PENDING on D3/D5. The
ledger has no E7/E8 row; none may be pre-filled.

**Completion plan §6** (`plans/work-p5-c16-completion-plan-s24.md:184-207`) — the controlling
disposition:
> **C16 = PENDING** (do **not** record APPROVED, do **not** pre-authorize an exception). … the
> criterion is met **only** if (a) no divergent shipped path remains and (b) every intentional
> deviation has an approved `decisions.md` entry **and** a Phase-5 evidence record.

**Four conditions for PASS** (`plans/work-p5-c16-decision-options-s24.md:184-196`, review APPROVED):
1. **D3** — same-input example + CRC-scope check + N1/N2 classification recorded.
2. **D3-ECC** — Option A code fix + green matrix **OR** Option B user ruling.
3. **D4** — historical claim grounded or dropped; shipped paths confirmed (no silent substitution).
4. **D5** — export scope declared + evidence matched to that scope.
Plus: the truncated 243-line primary needs the §A–§G completion before its register can be used
for C16 scoring.

## 2. Status of each s27 artifact / review (honest, no APPROVED claimed)

| Gate item | Artifact (sha256 prefix) | Review / verdict | Live status at 09:58Z |
|---|---|---|---|
| **Criterion gate** | `phase5-results/c16-divergence-review.md` `f8c77bdc…` (15,496 B, truncated mid-§D5) | many s24–s26 reviews | **FROZEN / byte-exact.** Primary evidence untouched; tracked, clean. |
| **D3-ECC fix** | `work-p5-c16-ecc-fix-s27.md` `e907ebf6…`; code fix in `memdio_rs/__init__.py` `79db5302…` (+198/−13, uncommitted) | **NO review of `ecc-fix` exists** | **UNREVIEWED / UNCOMMITTED.** 42 contract tests green; native `.so` `d70bd1e9…` unchanged (fallback-only fix; rebuild inapplicable). Vote `v1797581928` Option A chosen. |
| **D3-ECC tests** | `work-p5-c16-ecc-tests-s27.md` `7184736d…`; `tests/test_ecc_decode_contract.py` `2c1127cc…` | `review-work-p5-c16-ecc-tests-s27.md` `9f5bc3d1…` = **CHANGES_REQUESTED** (dirty-set omits `PARITY.md`; dangling RE-RUN A / ROOT CAUSE citations) | **NOT APPROVED** — fix owed, then re-review. |
| **D3 classification** | `work-p5-c16-d3-live-experiment-s27.md` `dab20b63…` + `-fix-s27.md` `6db9e460…` (09:10, corrects `:92→:87`) | `review-work-p5-c16-d3-live-experiment-s27.md` = **CHANGES_REQUESTED** (bad line cite); **no review of the -fix** | **UNREVIEWED fix.** Same-input experiment produced; companion §C still says "review PENDING". |
| **D4 grounding** | `work-p5-c16-d4-history-ground-s27.md` `53398767…`; `work-p5-c16-d4-final-check-s27.md` `32769ef2…` (09:42) | **NO review names these**; `work-p5-c16-d4-citation-audit-s27.md` **absent** | **UNRECORDED / UNREVIEWED.** Independent check refutes the mechanism claim, grounds a silent zlib fallback at `45525e6` (removed `7d93cd8`/`7817d95`); one `git log -S sincos_poly` wording fix + D4 register annotation owed. |
| **D5 README fix** | `memdio-rs/README.md` `2f99c7ad…` (fix2, correct `target/wheels/memdio_rs-*.whl`, uncommitted) | `review-work-p5-c16-d5-readme-fix-s27.md` `1b789dd3…` = **CHANGES_REQUESTED** (stale `f5c67967…` "after" hash; env claim) | **NOT APPROVED.** fix2 superseded the reviewed version; unreviewed. |
| **D5 export scope** | `work-p5-c16-d5-export-scope-fix-s27.md` `91e93700…` (09:20; system `/usr/bin/python3` `find_spec`→None vs `.venv/bin/python` installed) | **NO review** | **UNREVIEWED.** USER-or-SUPERVISOR scope declaration still owed (no D5-h/s/e ruling on record). |
| **Companion (§A–§G completion)** | `phase5-results/c16-divergence-review-completion-s24.md` `7695b397…` (152 L / 10,716 B, §F **PENDING**), **untracked** | `work-p5-c16-companion-citation-check-s27.md` `0d61da2f…` verifies 50+ citations, 4 findings; **no APPROVED review of the companion** | **AUTHORED BUT UNTRACKED / UNREVIEWED.** §E/§F labels stale on `ecc-tests`; must not be recorded APPROVED. |
| **Final sign-off** | `review-work-p5-c16-final-approval-s26.md` `0ccd73e3…` | **CHANGES_REQUESTED** (RC1: decision-owner claims in §§0/6/7) | **NO fix / successor exists** (no `work-p5-c16-final-approval-fix-s26*`); its U4/U5/U6 owner table needs correction (see §4). |
| **Side chains** | `work-p5-c16-orig-identity-fix2-s27.md`, `work-p5-c16-native-surface-list-s27.md` | both have CHANGES_REQUESTED reviews; fixes unreviewed | Open but **not C16 gates**; do not fold into sign-off. |

## 3. Decision ownership (corrected per the s26 final-approval RC)

Per `plans/work-p5-c16-unblock-options-s26.md:134-186` — use this table, not the overstated
"user-only" version in `review-work-p5-c16-final-approval-s26.md`:
- **D3-a** (evidence + classify): DEV + REVIEWER, SUPERVISOR authorizes → may close as N1-behavioural
  if both callers reject at the same stage; only a confirmed divergence needs a USER ruling.
- **D3-b** (reviewed no-divergence): REVIEWER. **D3-c** (accept confirmed divergence): **USER only**.
- **D4-a/b**: DEV + REVIEWER (D4-b needs SUPERVISOR authorization for the companion); D4 **does not
  require a USER vote** unless a new exception is needed.
- **D5-h/s/e** (export-scope declaration): **USER or SUPERVISOR**; evidence by DEV, verified by
  REVIEWER. Preserve **U7 supervisor ownership** of the companion.
- Truly USER-reserved: O1/O2 disposition of a confirmed divergence, any exception/scope ruling, U2.

## 4. Exact wording options for closing C16 (once reviews finish — NOT choices made here)

Three **distinct** resolution paths; exactly one must be taken by an authorized actor
(completion plan §6; `decision-options-note-s24.md` O1/O2, `decision-options-s24.md` Option A/B/C):

- **O1 / Option A — Corrective parity fix + verification (the s27 D3-ECC path already taken).**
  Wording: *"D3-ECC fallback `ecc_decode` aligned byte-for-byte to native semantics; 42-case
  contract matrix green; `.so` unchanged (fallback-only change); fix committed; evidence recorded."*
  Requires: review of `ecc-fix` → APPROVED; fix of `ecc-tests` RC1/RC2 → APPROVED; commit
  `memdio_rs/__init__.py`. This closes D3-ECC under `v1797581928` Option A with **no exception**.
- **O2 / Option B — Explicit user ruling to accept a documented difference.** Wording: *"USER
  explicitly approves an `decisions.md` exception entry for [D3/D5] plus a Phase-5 evidence record."*
  Requires an explicit user vote; implementers/supervisors cannot approve unilaterally; no E7/E8
  text may be pre-filled. This is the only route that can accept a confirmed divergence.
- **Option C — Keep C16 PENDING behind a defined re-check gate.** Wording: *"C16 remains PENDING;
  re-check when the outstanding s27 reviews are APPROVED."* This defers and does **not** count as
  O1 or O2 closure — it is the current, honest state.

Companion resolution paths (same three, restated in completion plan §6): (1) corrective fix +
verification, (2) reviewer finding of no divergence (D3 unreachable with a CRC-valid corrupt final
partial block; D5 names not shipped exports), (3) separately user-approved exception. D3/D4/D5
item-level wordings live in `unblock-options-s26.md` tables: D3-a/b/c, D4-a/b/c, D5-h/s/e (§2 above).

**Closure sequence (procedural, not a ruling):** review all s27 fixes → APPROVED; record the D5
scope declaration by USER or SUPERVISOR; ground or withdraw D4; fix + track the companion and move
§F off PENDING only with a review; revise `final-approval-s26` (correct §3 ownership table,
preserve U7) → APPROVED; commit the fix. Only then can C16 be recorded PASS by an authorized actor.

## 5. Conclusion

Gate conditions are unchanged and fully stated in §1. Every s27 artifact that would satisfy them is
currently **unreviewed or CHANGES_REQUESTED**, the companion is untracked and PENDING, and the
final-approval review has no successor. **C16 = PENDING; no APPROVED ruling, no exception, no
closure is recorded in this package.** Read-only; no file modified and no Git-mutating action taken.
