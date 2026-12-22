# C16 Divergence Review — Completion Companion (s24 plan, written s27)

**Companion to:** `phase5-results/c16-divergence-review.md` — pinned
`sha256 f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`,
15,496 B, truncated mid-§D5 (ends `` (`#[ `` at byte 15,496); **left untouched**.
**Plan:** `plans/work-p5-c16-completion-plan-s24.md` §5 structure, §6 disposition
(reviewed APPROVED: `plans/review-p5-c16-completion-plan-s24.md`).
**Supersedes** the primary's deviation register (D1–D5 headings) per the plan's
corrected §3 table. **Written at HEAD `e1b9066`** (plan captured at `387ac31`;
see §G). Mode: read-only audit + this file; no benchmark; no commit.

## §A — D5 completion: export scope settled; README over-claim fixed

Per `plans/work-p5-c16-d5-export-scope-s27.md` (corrected by
`plans/work-p5-c16-d5-export-scope-fix-s27.md`, environment claim fixed per
`plans/work-p5-d5-env-probe-s27.md`):

- `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (`memdio-rs/src/multichannel.rs:582,600`)
  are Rust-internal `pub fn`s — **no** `#[pyfunction]`; the module wraps only
  `mc3m_encode_py`/`mc3m_decode_py` (`memdio-rs/src/lib.rs:712-713`). Verified
  live again at write time.
- `encode_to_signal_py` / `decode_from_signal_py` are PyO3-exported but belong
  to the cross-language **harness** surface, outside the `memdio_rs/_loader.py:56-70`
  wheel/loader contract.
- **Classification: not a shipped divergence** — internal helpers + harness-only
  exports. The defect was the README API-equality over-claim, fixed by
  `plans/work-p5-c16-d5-readme-fix-s27.md` (review: CHANGES_REQUESTED) and
  completed by `plans/work-p5-c16-d5-export-scope-fix-s27.md` §1
  (`memdio-rs/README.md` now `sha256 2f99c7adf722d2f0…`: module named
  `memdio_rs_native`, native module stated as a superset, fallback scoped to the
  loader subset, wheel comment restored to the real `memdio_rs-*.whl` name).
- Environment provenance corrected: `memdio_rs_native` is absent for
  `/usr/bin/python3` but installed in `.venv`
  (`.venv/lib/python3.11/site-packages/memdio_rs_native/`, `.so` sha
  `d70bd1e9227e1c05…` identical to the in-tree cdylib) — so the export table was
  verified against the installed artifact too.

## §B — Corrected deviation-register (primary headings → final s27 status)

| Dev | Primary heading | Plan §3 correction | Companion status at write |
|---|---|---|---|
| D1 | UNDOCUMENTED-DEVIATION (L38) | **RETRACTED** — body retracts; Rust `encode` (`lib.rs:519`) and Python `encode` build the **same** framed blob | RETRACTED; evidence `phase5-results/c2-byte-parity-s24.txt`, `c3-native-python-byte-parity-*.txt` |
| D1′ | NOT a real divergence (L76) | **CONFIRMED not a divergence** (naming/spec issue only) | CONFIRMED non-divergence |
| D2 | APPROVED (N1) (L80) | **APPROVED (N1), numbers corrected**: Python 960@48 kHz → **481 bins @ 50 Hz**; Rust pad ≥4×960=4096 (`dsp.rs:204-222`) → **2049 bins @ 11.71875 Hz** (primary's 480/1024/46.875 Hz were wrong) | APPROVED (N1), behaviour-equivalent bytes; evidence `c4-codec-matrix-*-USE_RUST{0,1}.txt` |
| D3 | UNDOCUMENTED-DEVIATION severe (L110) | **UNRESOLVED RISK** pending same-input example (RC1) | **pre-fix divergence confirmed live, fix implemented, parity verified — review PENDING (§C/§F)** |
| D4 | UNDOCUMENTED-DEVIATION severe (L178) | **RESCINDED (pre-H8)** — no `except ImportError` on the codec path (re-verified: none in `memdio_rs/__init__.py`/`_loader.py`); H8 hand-rolled GF(2⁸) unconditional, ledger **E2 CLOSED** | RESCINDED (mechanism refuted by history; grounded note: the real pre-fix silent fallback was a plain-zlib `except ImportError` in `memdio/core/multichannel.py` at `45525e6`, removed by `7d93cd8`, and in `memdio/core/encoder.py`, removed by `7817d95`; the alleged `_rs_decode`/`reedsolo` substitution in `memdio_rs/__init__.py` is refuted — no `reedsolo` import, no `_rs_decode`, no `except ImportError` in any revision). Evidence `c11-no-conditional-ecc-grep.txt`; grounded-history report `plans/work-p5-c16-d4-history-ground-s27.md`.` |
| D5 | UNDOCUMENTED-DEVIATION (L242, truncated) | **UNFINISHED** — export scope unestablished (RC3) | **not a shipped divergence** (§A); README defect fixed — review PENDING |

## §C — D3 re-analysis (RC1): real pre-fix divergence, fixed; unreachable in-frame

- Pre-fix, same-input experiment confirmed the divergence for direct
  `ecc_decode` calls on a trailing partial block: pre-fix Python returned the
  275 B block verbatim where native raised; v1 harness's "unrepairable" case was
  a derivation bug — see `plans/work-p5-c16-d3-live-experiment-s27.md` +
  `plans/work-p5-c16-d3-live-experiment-fix-s27.md` (§5 F0/F1) and the
  independent control-flow study `plans/work-p5-c16-d3-controlflow-analysis-s27.md`.
- Fix landed (uncommitted): `memdio_rs/__init__.py` @ `sha256 79db5302d717…`
  adds `_gf_div`/`_poly_mul_gf`/`_poly_eval_gf`/`_rs_berlekamp_massey`/
  `_rs_correct_errata`/`_rs_decode_block` mirroring `multichannel.rs:165-402`
  line-for-line (`plans/work-p5-c16-ecc-fix-s27.md`; static stage-by-stage audit
  with zero active semantic differences: `plans/work-p5-c16-ecc-impl-audit-s27.md`).
- Post-fix parity verified on the same inputs: corruption classes 1/10/16
  correctable both, 17 → `ValueError` both, 40-error deterministic-miscorrection
  branch **agrees**, ≤32-B raw inputs → `b""` both, partial 33–254 strip/repair
  matches, fuzz 400/400 (`plans/work-p5-c16-probe-prefix.txt`,
  `work-p5-c16-probe-postfix.txt`, `work-p5-c16-probe2-postfix.txt`);
  contract suite `tests/test_ecc_decode_contract.py` **42/42** green under
  `MEMDIO_PARITY_REQUIRE=1` (`plans/work-p5-c16-ecc-tests-s27.md`,
  file sha `2c1127cc…`); Rust `cargo test --locked` 115/0 (`work-p5-postfix-parity-run-s27.txt`).
- **Unreachable via the shipped `decode()` path:** CRC32 is checked over the raw
  payload **before** ECC (`lib.rs:549-551` ≙ `memdio_rs/__init__.py:543-544`),
  so a corrupted frame never reaches ECC with a valid header unless it re-parses;
  and on ECC failure both sides fall back to the raw payload before zlib
  (`lib.rs:553-554` ≙ `__init__.py:550-553`). Corrupting a final RS block in a
  CRC-repaired frame repairs/None **identically on both sides** (contract test
  item e). **No open shipped divergence.**
- Residual risks (not asserted as divergences): fix is **uncommitted and
  unreviewed**; beyond-correction-radius outcomes are contract-pinned as
  *agreement*, not as specific bytes.

## §D — decisions.md cross-check

- **Ruling B `v1797096405`** (`decisions.md:127`) — parity-predicate wording /
  per-surface exact assertions.
- **Ruling A `v1797096661`** (`decisions.md:144-156`) — H7/H8 authorized, full
  byte parity, **no exception**; ledger E2 therefore **CLOSED**
  (`plans/phase5-exception-ledger.md:10,18`); `sincos_poly` present both sides
  (`dsp.rs` ×7; in `__init__.py` `grep -c 'sincos_poly'` = 5 lines, of which 4
  are the `_sincos_poly` symbol — def @ `:397`, uses @ `:454,462,470` — and the
  5th @ `:364` is a bare comment cross-reference to
  `memdio-rs/src/dsp.rs::sincos_poly`).
- **Vote `v1797581928`** (`decisions.md:223-232`) — C16 D3-ECC shipped
  divergence; **Option A chosen: fix the fallback code to parity; no new
  exception**. Cast and recorded.
- Ruling-label correction (A vs B) and line-range corrections per
  `plans/work-p5-parity-clauses-quote-fix-s27.md` (labels match
  `PARITY.md:163-169`; vote entry ends at :232).
- **D3/D5 have no `decisions.md` exception entries and none is required if the
  reviewed evidence lands as: D3 fixed to parity (path 1) and D5 not-shipped
  (path 2).** Ledger `:19` still lists D3/D5 PENDING — accurate until the s27
  evidence is reviewed; no exception pre-authorized (RC2).

## §E — Phase-5 evidence-record confirmation (s27 set, all on disk; review status per §F)

`plans/work-p5-c16-ecc-fix-s27.md` (+ `-pytest.txt`, `-cargo-byte-parity.txt`),
`plans/work-p5-c16-probe{,2}-*.txt`, `plans/work-p5-c16-ecc-tests-s27.md`,
`tests/test_ecc_decode_contract.py`, `plans/work-p5-c16-ecc-impl-audit-s27.md`,
`plans/work-p5-c16-d3-live-experiment-s27.md` + `-fix-`, `plans/work-p5-c16-d3-controlflow-analysis-s27.md`,
`plans/work-p5-c16-d4-history-ground-s27.md` (mechanism refuted — supports D4 rescission),
`plans/work-p5-c16-d5-export-scope-s27.md` + `-fix-s27.md`, `plans/work-p5-d5-env-probe-s27.md`,
`plans/work-p5-c16-d5-readme-fix-s27.md` + `plans/review-work-p5-c16-d5-readme-fix-s27.md` (CHANGES, applied),
`plans/work-p5-c16-native-surface-list-s27.md`, `plans/work-p5-c16-ecc-test-coverage-s27.md`,
`plans/work-p5-c16-postfix-recipe-s27.md`, `plans/work-p5-c16-completion-readiness-s27.md`,
`plans/work-p5-postfix-parity-run-s27.{md,txt}`, `plans/work-p5-parity-clauses-quote-s27.md` + `-fix-`,
plus the original s24 records `phase5-results/c2-byte-parity-s24.txt`,
`c3-native-python-byte-parity-*.txt`, `c4-codec-matrix-local-debian-py3.11-USE_RUST{0,1}.txt`,
`c11-no-conditional-ecc-grep.txt`. For every remaining classification claim a
named evidence file exists; nothing relies on assertion alone.

## §F — Criterion-16 disposition: **PENDING** (do not record APPROVED)

Per plan §6: PASS requires (a) no divergent shipped path and (b) approved
`decisions.md` entry + evidence for every intentional deviation. Status at
write time: no open shipped divergence **documented**, but the D3 fix and the
D5 settlement are **uncommitted and unreviewed**, and the exit criterion is
judged over reviewed evidence (`plans/phase5-exit-criteria.md:20`). Path taken:
**1 (D3 corrective fix + verification, done pending review)** and **2 (D5
reviewed no-divergence case, documented pending review)**; path 3 (user
exception) deliberately **not** used (RC2). **Review status of s27 evidence** (each was pending at write; the following are
now reviewed):
- `work-p5-c16-ecc-tests-s27` (+ the contract test file): reviewed
  **CHANGES_REQUESTED** (`review-work-p5-c16-ecc-tests-s27.md`); fix now
  **APPROVED** (`review-work-p5-c16-ecc-tests-fix-s27.md`, both required changes
  resolved, no test/source change).
- `work-p5-postfix-parity-run-s27.txt`: **replaced at 09:09:03Z** with a 2,938 B
  summary-style capture (header re-stamped; the earlier 50,064 B RE-RUN A/B/C +
  ROOT-CAUSE file is gone). Its "cargo 115/0" claim still holds (line 14:
  `all targets ok: 29+72+5+8+1 = 115 passed, 0 failed`); the dangling "RE-RUN A"
  / "ROOT CAUSE" citations belonged to `work-p5-c16-ecc-tests-s27` and are
  addressed by that fix's review above.

**Still PENDING reviews:** `work-p5-c16-ecc-fix-s27`,
`work-p5-c16-ecc-impl-audit-s27`, `work-p5-c16-d3-controlflow-analysis-s27`,
`work-p5-c16-d3-live-experiment-fix-s27`, `work-p5-c16-d4-history-ground-s27`,
`work-p5-c16-d5-export-scope-s27`/`-fix-s27`, README-fix2 re-review, and this
companion. Until those close, **C16 = PENDING**; **no pre-authorized exception**.

## §G — HEAD provenance

Primary review captured at `c1ec536`; completion plan captured at `387ac31`
(2,710 diff entries vs `c1ec536`); this companion written at **`e1b9066`**
(drift chain `387ac31 → c53a224 → e1b9066`, all ancestors of HEAD).
`git diff --name-only c1ec536..HEAD` = **3,047 paths**, including
`M memdio-rs/src/{dsp,lib,multichannel}.rs`,
`M memdio-rs/tests/{byte_parity,dsp_parity_and_ecc}.rs`, `M decisions.md`.
Uncommitted working-tree changes relevant to C16: `memdio_rs/__init__.py`
(ECC fix, `79db5302…`), `memdio-rs/README.md` (D5 fixes, `2f99c7ad…`),
`decisions.md` (vote), `plans/phase5-exception-ledger.md`, `memdio-issues.md`,
`status.md`, `PARITY.md` (one-line addition registering
`tests/test_ecc_decode_contract.py` at `PARITY.md:154`) — **the fix is not yet
committed**, which is part of why §F is PENDING.

## §H — Read-only closing

Only two files were created by this completion: this companion and
`plans/work-p5-c16-companion-draft-s27.md` (its `ls -l`/`sha256` receipt). The
pinned primary was re-hashed before and after the write (unchanged,
`f8c77bdc…`, 15,496 B). No source, test, plan or ledger file was edited here;
no `git add/commit/push`; no benchmark; no network.
