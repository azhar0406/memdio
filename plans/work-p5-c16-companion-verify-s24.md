# P5 C16 approved-plan companion — read-only verification points (s24)

**Task:** read the APPROVED P5 C16 completion plan (`plans/review-p5-c16-completion-plan-s24.md`,
57 lines) and `plans/phase5-c16-truncation-companion-draft-s24.md` (494 lines); list read-only
verification points for the A–H sections and for original-file preservation, for the reviewer.

**Mode:** READ-ONLY preparation. Only this file was written. No source, evidence, companion,
`decisions.md`, ledger, `PARITY.md`, or Git file was modified; no test, build, benchmark, probe,
companion write, or GitHub call. Verification points below were spot-checked live this prep at
`2026-12-17T10:38:26Z`, HEAD `f206b1b` (drifts — re-anchor at review time).

**Objects:**
- Authoritative spec: approved completion plan `plans/work-p5-c16-completion-plan-s24.md` (282
  lines; APPROVED per `review-p5-c16-completion-plan-s24.md:3`, "every truncation fact, live source
  reference, corrected number, quote and verification command reproduces against the tree at
  `387ac31`").
- Draft under review: `plans/phase5-c16-truncation-companion-draft-s24.md` — a **DRAFT**, not the
  companion; its proposed A–H companion text lives inside the fence at `:69–404`.
- Companion draft has its own **CHANGES_REQUESTED** review:
  `plans/review-phase5-c16-truncation-companion-draft-s24.md` (12 lines; 2 RCs — see §3).

---

## 0. Scope boundary / hard stop (verify first)

1. The draft is **not** the companion and does **not** authorize a write. Its §1 (`:48–59`) and §5
   (`:477–485`) must state: the real companion write to `phase5-results/` requires an explicit
   authorized task naming the path, a pre-write hash match, and a post-write hash recheck.
2. C16 stays **PENDING/BLOCKED**; no route, exception or approval selected (draft `:13–18`, §F).
   Any wording that marks D5 intentional, picks a resolution route, or pre-authorizes an exception
   is a fail.
3. The authoritative source at selected HEAD is the **approved completion plan**; repair-plan fix2
   (which adds the D3-ECC row and installed-pair evidence) has **no review yet** and must NOT be
   presented as approved (draft §4.1 `:447–450`; review Verified).

---

## 1. Verification points — ORIGINAL-FILE PRESERVATION

Commands are read-only; run from repo root. Target: `phase5-results/c16-divergence-review.md`.

| # | Check | Command | Expected (reproduced live this prep) |
|---|---|---|---|
| P1 | Full SHA-256 | `sha256sum phase5-results/c16-divergence-review.md` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` ✓ |
| P2 | Size + newline count | `wc -c -l phase5-results/c16-divergence-review.md` | `243 15496` → 15,496 B, `wc -l`=243 ✓ |
| P3 | Truncation signature | `tail -c 5 … \| od -c` | ends ``(`#[ `` — last byte `[`, **no trailing newline** ✓ |
| P4 | Git clean | `git status --short phase5-results/c16-divergence-review.md` and `git status --porcelain phase5-results` | both empty ✓ (tracked, unmodified) |
| P5 | Pre/post pin in draft | read draft `:38–44`, `:415`, `:491–494` | pre-write pin (10:25:57Z) and post-write recheck (10:29:39Z) both record P1–P3 + clean state; claim "byte-exact, unchanged" ✓ |
| P6 | No companion yet | `ls phase5-results/c16-divergence-review-completion-s24.md` | absent (draft §5 `:479`); any companion under `phase5-results/` is written only after authorization |
| P7 | Truncation facts vs approved plan | compare P1–P3 with approved-plan review `:9–12` | 15,496 B / 244 lines (243 terminated + 1 unterminated) / `f8c77bdc…` / last byte `[` — all match ✓ |

**Pass:** all P1–P7. **Fail:** any hash/size/line/final-byte drift, any dirty state on the original or
`phase5-results/`, any evidence the draft edited/padded/continued the original, or a companion
already written without authorization.

---

## 2. Verification points — A–H SECTIONS (draft `:69–404`)

Confirm the A–H sections exist in order (reproduced this prep: `§0 :90`, `§A :116`, `§B :153`,
`§C :168`, `§D :322`, `§E :334`, `§F :346`, `§G :366`, `§H :387`) and check each against the
approved plan (review `:13–37`):

- **§0 Truncated original (`:90–114`):** pins P1–P7; states typos `memdia-rs`/`memdia_rs` are inside
  the frozen artifact and preserved; fragment's `641–735` range not authoritative; missing parts
  named. ✓
- **§A D5 completion (`:116–151`):** PyO3 registrations `lib.rs:712–713` (MC3M), `:717–718`
  (signal); slot helpers `multichannel.rs:582/600` Rust `pub fn`, **not** PyO3-wrapped; re-export
  `lib.rs:42`; shipped-Python imports 13 native symbols at `_loader.py:56–70`, none a D5 name;
  global six-name search and shipped-Python-only search quoted; disposition **UNFINISHED**, original
  "intentional" withdrawn. Verifier must re-run the two greps at write time and replace
  `<<RE-ANCHOR>>` markers (`:137–144`). Matches approved-plan review `:17–19`.
- **§B Corrected register (`:153–166`):** rows D1 (retracted), D1′ (not a divergence), D2 (N1,
  corrected numbers), D3 (open), D3-ECC (open/blocks, installed-pair + source-attribution limit),
  D4 (rescinded pre-H8), D5 (unfinished); each with `decisions.md` entry, Phase-5 evidence,
  disposition. Matches review `:25–28`.
- **§C D3/D3-ECC re-analysis (`:168–321`):** C.1 installed-pair evidence with the binding
  source-attribution limit (`.so` sha `d70bd1e9…`, **not** source-matched; rebuild not run) —
  reproduced pin ✓; C.2 static code analysis (Rust `lib.rs:160–198` partial-block Err keep-prefix,
  caller CRC-before-ECC at `:550–552`/`:553`; Python `ecc_decode` `:163–178`, `decode` `:353–371`
  CRC-first); C.3 test coverage stated as **absence-of-found-test under quoted searches**, not
  executed coverage; C.4 open outcomes as risks, not results; C.5 D2 arithmetic
  (481@50 Hz vs 2049@11.71875 Hz). Matches review `:14–24,29–33`.
- **§D `decisions.md` cross-check (`:322–332`):** Ruling B `v1797096405` `:127`, Ruling A
  `v1797096661` `:144` (live rulings verified this prep via review `:34`). **Watch RC2 defect** —
  the "failed only if intentional AND shipped" claim at `:329` (see §3).
- **§E Evidence-record confirmation (`:334–344`):** D1/D2/D4 cite Phase-5 evidence files with
  sizes; D4 carries the `c11` scope caveat (greps `encoder.py`, not `__init__.py`); D3/D3-ECC/D5
  "no evidence record exists" stated as a finding, not a pass.
- **§F Conclusion (`:346–364`):** C16 = PENDING/BLOCKED; three **distinct** routes listed with none
  selected/ranked/preauthorized. **Watch RC2 defect** — wording at `:348–351` (see §3).
- **§G Provenance/drift (`:366–385`):** original HEAD `c1ec536`, `<<RE-ANCHOR>>` write-time HEAD;
  `c1ec536` ancestor = true (reproduced this prep ✓); diff count **2,977** at draft capture `97c5c8c`
  (now drifted: **3,031** paths at `f206b1b` — recompute, never copy); 7-path relevant subset; E2/H8
  ledger staleness reconciliation as **recommendation only** (ledger pin `337e32dc…` reproduced ✓;
  `sincos_poly` `dsp.rs:109` / `_sincos_poly` `__init__.py:220`).
- **§H Read-only closing (`:387–403`):** only file written is the companion; original byte-exact
  P1–P5; no source/test/decisions/ledger/PARITY/Git edit; includes the repair-plan fix2 §4.3
  "what cannot validate this review" caveat (quoted source at stated HEAD, CRC/ECC/zlib ordering,
  global searches with dirty state, quoted test searches, independently checked same-input example
  or explicit "unproven").

**Pass:** all nine sections present in order with the substance above and no `<<RE-ANCHOR>>`
marker left unresolved in the final companion. **Fail:** missing/reordered section, a filled-in route
or approval, a stale copied HEAD/diff count, or loss of a source-attribution / read-only caveat.

---

## 3. Known defects the reviewer must confirm are corrected before acceptance

The companion draft's own review is **CHANGES_REQUESTED** with 2 RCs
(`plans/review-phase5-c16-truncation-companion-draft-s24.md:7–8`):

1. **RC1 — separate helper corruption from full-frame observations** (draft `:218–232`). The cited
   probe demonstrates corruption of a **255-byte ECC helper input** and **clean** full-frame round
   trips; it does NOT show a corrupt full frame rejected by fallback while native repairs it. Both
   full-frame callers check CRC before ECC (`lib.rs:549–555`, `__init__.py:365–370`). The text at
   `:230–232` ("with a corrupted data byte the fallback's CRC path rejects (`None`) while native
   repairs") must be removed or backed by a precisely specified same-frame experiment with
   evidence; the CRC-valid reachability question stays OPEN. **Do not run the probe without
   authorization.**
2. **RC2 — correct the criterion and D4 scope** (draft `:162`, `:324–329`, `:340`, `:348–351`).
   C16 requires *no divergent shipped path* as well as approved recorded deviations; a confirmed
   shipped divergence is not harmless merely because intent is unproven — the `:329` "failed only
   if intentional **and** shipped" claim must be corrected to keep C16 PENDING without that
   conjunctive requirement. For D4, distinguish the disproved silent-substitution allegation from
   the existing fail-loud `except ImportError` in `memdio/core/multichannel.py:139–154`; do not use
   the encoder-only C11 grep or H7/H8 authorization as proof of all relevant paths (draft `:162`,
   `:340`); preserve the historical pre-H8 claim as unverified.

The review's Verified section confirms: original byte-identical to HEAD, all **seven** full hashes
in the draft match their files, A–H retained, authorization gate and source-attribution caveat
retained, pending disposition kept, fix2 not represented as approved.

---

## 4. Reviewer pass/fail summary

| Area | Pass requires | Fail if |
|---|---|---|
| Preservation | P1–P7 all reproduce; original byte-exact and clean; no companion without authorization | any hash/size/line/final-byte drift; dirty original; companion written early |
| A–H | nine sections in order, substance per §2, all `<<RE-ANCHOR>>` resolved, caveats kept, C16 PENDING | missing/reordered section; route/approval selected; stale HEAD/count; dropped attribution |
| RC1/RC2 defects | both review RCs visibly corrected in the final companion text | helper-corruption/full-frame conflation remains; conjunctive "intentional and shipped" claim remains; D4 scope still over-claimed |

**Prep result:** original file reproduced byte-exact (P1–P7); all nine A–H headings present; seven
cited plan/ledger/binary pins match (completion plan `7ea6eb1e…`, review `c4ebf4c9…`, fix2
`2b426561…`, ledger `337e32dc…`); `c1ec536` ancestry true; drift live (diff 3,031 at `f206b1b`).
The two CHANGES_REQUESTED defects are flagged for correction. This prep does **not** certify the
draft, authorize a companion write, or claim C13/C16 evidence exists. Read-only; no benchmark or
mutation.

---

*Prepared for P5-C16-APPROVED-PLAN-COMPANION-VERIFY (s24). Read-only; no benchmark.*
