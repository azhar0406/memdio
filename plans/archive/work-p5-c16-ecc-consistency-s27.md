# P5-C16-ECC-CONSISTENCY-S27 — ECC fix report vs implementation audit vs fix2

**Task:** compare `plans/work-p5-c16-ecc-fix-s27.md` (fix) and
`plans/work-p5-c16-ecc-impl-audit-s27.md` (audit) and fix2
(`plans/work-p5-c16-ecc-fix2-s27.md`), listing any contradiction in line ranges, algorithm
description (BM/Chien/Forney, fcr=0), error conditions, or test claims.
**Capture: 2026-12-18T10:04Z.** READ-ONLY: `read`/`grep`/`awk`/`sha256sum`/`stat` only; no source,
doc, evidence or Git change; no test/build/benchmark (all test numbers below are *quoted*, not
re-run). Repo `/home/node/work/memdio`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

**Subjects (live identities):**
- `work-p5-c16-ecc-fix-s27.md` — 149 L / 12,376 B, sha `e907ebf6…`, mtime 08:45:17Z.
- `work-p5-c16-ecc-impl-audit-s27.md` — 142 L / 10,079 B, sha `52146efe…`, mtime 09:18:33Z.
- `work-p5-c16-ecc-fix2-s27.md` — 202 L / 15,575 B, sha `1252852a…`, mtime 09:48:19Z.
- Live code `memdio_rs/__init__.py` sha `79db5302…` (20,568 B, 567 L) — **unchanged since the fix
  report**; `memdio-rs/src/lib.rs`, `memdio-rs/src/multichannel.rs` at HEAD.

## 0. Bottom line

**No contradiction in algorithm description, error conditions, or test claims.** All three agree:
fcr=0 generator/syndromes/`X_i=α^(n-1-p)`, reedsolo-identical BM (Rule A/B, leading-zero trim),
Chien over the 255 roots, Forney via reversed-Ω Horner and product-form Λ′, the same four error
*conditions* / `ValueError` class, and the same test figures. The only differences are:
- **one substantive factual error** in the original fix report (frame text **405 → 387 bytes**,
  already corrected in fix2), and
- **nine citation defects** (function/line ranges and two internal section references), most in the
  fix report's §2 table, a few in the audit.

None of the citation defects changes a behavioural conclusion; several are resolvable by the live
source cited below.

## 1. Line-range contradictions (live source is the tie-breaker)

| # | Function / symbol | Fix report §2 | Impl audit | **Live (verified)** | Verdict |
|---|---|---|---|---|---|
| 1 | `_rs_decode_block` | `256–308` | §3 `256–291` | `def` 256, `return _rs_correct_errata` 291, blank 292–293, `def ecc_encode` 294 | **fix WRONG** (308 lies inside `ecc_encode`); audit right |
| 2 | `ecc_decode` | `311–357` | §4 `311–355` | `def` 311, `return bytes(out)` 355, blank 356–357, `def _chunks` 358 | fix off by 2 (trailing blanks); audit right |
| 3 | `decode` | `530–556` | §5 `530–557` | `def` 530, `return None` 557, blank 558–559, `def extension_version` 560 | **fix WRONG** (omits final `return None`); audit right |
| 4 | Rust `decode_bytes_with_header` | `lib.rs:541-557` | §5 `lib.rs:541-555` | `pub fn` 541, `String::from_utf8(…).ok()` 556, `}` 557 | fix right; **audit truncated** (omits 556–557) |
| 5 | Raw-payload fallback (Rust) | `:553-554` (§2, §4 N2) | §5 step 4 `lib.rs:552-553` | `if crc32` 552, `let ecc = …decode(payload)` 553, `ecc.unwrap_or_else(\|_\| payload.to_vec())` **554** | both imprecise; **audit points at CRC line**; fix spans 553–554 |
| 6 | Raw-payload fallback (Python) | (not cited as range) | §5 step 4 `__init__.py:550-553` | `try:` 550, `compressed = ecc_decode(payload)` 551, `except Exception:` 552, `compressed = payload` **553** | audit too wide (550–551 are not the fallback) |
| 7 | Comment inside `decode` | — | — | `__init__.py:545` comment cites `lib.rs L553-554` | same imprecision as #5 (fallback is 554) |

**Ranges that agree** (no contradiction): `_gf_div` `110–118`, `_poly_mul_gf` `121–131`,
`_poly_eval_gf` `134–140`, `_rs_encode` `155–175`, `_rs_berlekamp_massey` `178–218`,
`_rs_correct_errata` `221–253`, generator roots `__init__.py:145-146`; Rust
`Gf::decode_block :165-219`, `berlekamp_massey :251-317`, `forney_correct :323-392`,
`encode_chunk :121-149`, `div :396-402`; Rust `ReedSolomonECC::decode :160-198`. The audit's
per-stage sub-cites (e.g. `:213-217`, `:226-252`) fall inside the fix report's function ranges.

## 2. Algorithm description — no contradiction

- **fcr=0:** fix §2 uses `X_i=α^(n-1-p)` and Chien over `α^0..α^(n-1)`; audit §1 line 24 states
  "**fcr=0 both sides**" (roots `α^i, i=0..31`, `__init__.py:145-146` / `multichannel.rs:93-94`);
  audit §3 lines 42 and 54 restate fcr=0 for syndromes and Forney. These are the same convention
  (Chien `α^((n-1-l) mod 255), l=0..n-1` is equivalent to `α^0..α^(n-1)`). ✓
- **BM:** both describe discrepancy delta loop, shift `old_loc` before the branch, Rule B only when
  `old_loc.len() > err_loc.len()`, Rule A for `delta != 0`, leading-zero trim, then
  `errs·2 > nsym` → error. ✓
- **Forney:** both give Ω = last `len(Λ)` coefficients of `(synd[::-1] ++ [0])·Λ`, magnitude
  `y = eval(reversed Ω at X_i⁻¹)·X_i` (≈ `X_i^(1-fcr)`, fcr=0), `Λ′(X_i)=Π_{j≠i}(1−X_i⁻¹X_j)`,
  `out[p] ^= magnitude`. ✓
- Audit-only findings (not contradictions): latent generator zero-coefficient quirk, theoretical
  empty-`err_loc` edge, wider `except Exception` spelling — all recorded as unreachable/record-only.

## 3. Error conditions — no contradiction

Both cite the same four raised messages with the same `ValueError` class and same stages; fix §4
gives native line cites `multichannel.rs:169,210,213,312-314,386`, audit §3/§6 gives the enclosing
ranges `168-170, 209-211, 212-214, 303-314, 376-387` — consistent. Both agree the Python text
carries the `reed-solomon: ` prefix while native does not, and that PARITY.md:43 makes exception
text "not wire format" so N2 constrains only same-stage accept/reject + identical output bytes.
Fix §3.2's native `ValueError too many errors to correct` vs post `ValueError reed-solomon: too
many errors to correct` is an instance of this, not a contradiction. ✓

## 4. Test claims — no contradiction

Quoted identically in fix §3.4/§5, audit §8 and fix2's unchanged body: 15/15 byte-identical lengths,
17 errors → `ValueError` both, 40-error deterministic miscorrection reproduced, partial-block
20-error verbatim strip, frame-level 7/7 `PARITY=OK`, fuzz **400/400** identical, correctable fuzz
**200/200** restored, contract suite **42/42 green**, cargo `byte_parity` **72 passed / 0 failed**,
pytest `1 failed, 47 passed` (the one `test_cargo_build` failure documented as environmental,
`maturin` absent + macOS-only RUSTFLAGS). ✓

Internal citation defects in the audit (not behavioural):
- §3 line 49 says "(one theoretical edge, **§8.2**)" but the file has no §8.2; the edge is **§7
  finding 3**. Dangling reference.
- §8 bullet "Fuzz 400/400 and correctable 200/200 — `work-p5-c16-ecc-fix-s27.md` **§5**" — those
  figures live in **§3.4**; §5 is "Required test runs". Wrong section cite.

## 5. fix2 vs the original fix report

- The sole above-the-fold change is L91 `405-byte text` → `387-byte text`; authority is
  `work-p5-c16-probe-verify-s27.md` (43×9 = 387, per `probe2.py:23`). **The original fix report's
  405 is the one factual error; fix2 is correct.** The probe's own `:23` comment still says 405
  and was deliberately not edited (protected evidence).
- fix2 retains the phrase "multi-block" at L91 while its addendum note 5 concedes the compressed
  ECC payload is actually a single 55-B partial chunk (387 B text → 55 B zlib → 87 B ECC). The
  note argues "multi-block" remains true of the 387-B text against 255-B RS codewords; a nuance,
  not a hard contradiction.
- `work-p5-c16-ecc-fix2-verify-s27.md` confirms fix2 is **not** strictly "identical except L91" —
  it also appends a 53-line FIX2 addendum (L150–202). Both sha256s reproduce.

## 6. Conclusion / recommended corrections

1. In **fix / fix2 §2**, change `_rs_decode_block 256–308 → 256–291`, `ecc_decode 311–357 →
   311–355`, `decode 530–556 → 530–557`; in §2/§4 change Rust fallback cite `:553-554 → :554`.
2. In **audit §5**, change `lib.rs:541-555 → 541-557`, step 4 `lib.rs:552-553 → 554`, Python
   `550-553 → 552-553`; fix §3 "§8.2 → §7 finding 3"; fix §8 "fix §5 → fix §3.4".
3. Treat the original fix report L91 `405` as superseded by fix2's `387`; do not edit the protected
   probe evidence. No semantic change to the D3-ECC fix is implied by any finding here.

Read-only; no file was modified and no Git-mutating command was run.
