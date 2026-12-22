# work-p5-c16-ecc-impl-audit-s27 — C16 ECC implementation audit (read-only)

**Date:** 2026-12-18 · **Tree:** `phase5-parity` @ `e1b9066` + uncommitted fix.
**Subjects:** `memdio_rs/__init__.py` (live sha256
`79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4`, re-verified
this task) vs Rust `memdio-rs/src/multichannel.rs` (`Gf` methods) and
`memdio-rs/src/lib.rs` (`ReedSolomonECC::decode`, `decode_bytes_with_header`).
**Mode:** read-only; only this file was created; no source edits, no git mutation.

**Bottom line: no active semantic divergence found.** Every audited stage
(syndromes, fcr=0, BM update rules, Chien search, Forney magnitudes, partial
trailing block, ≤32-B remainder, unrepairable handling, CRC-before-ECC order)
is a line-for-line mirror. Two latent-only edge differences and one
error-surface breadth note are recorded below; none is reachable at
`nsym = 32` on any input `ecc_decode`/`decode` can receive.

## 1. Field setup and tables

| Aspect | Python | Rust | Verdict |
|---|---|---|---|
| GF(2^8) tables, prim poly 0x11d | `memdio_rs/__init__.py:85-101` (`v<<=1; if v & 0x100: v ^= 0x11d`, doubled `_GF_EXP` at :93-94) | `multichannel.rs:81-90` (`a=(a<<1)^(((a>>7)&1)*0x1d)`; `exp[i]=exp[i-255]` for 255..512 at :88-90 equivalent) | identical |
| mul | `__init__.py:104-107` (`_GF_EXP[log[a]+log[b]]`, 0-guards) | `multichannel.rs:108-114` (`exp[(log+log)%255]`, 0-guards) | identical (doubled table wraps like `% 255`) |
| div | `__init__.py:110-118` (`exp[log[a]+255-log[b]]`, 0-guards both operands) | `multichannel.rs:396-402` (same, `% 255`) | identical |
| fcr | generator roots `alpha^i, i=0..31` — `__init__.py:145-146` | `multichannel.rs:93-94` (`root = exp[i]`) | **fcr=0 both sides** |

## 2. Encode (context for the decode audit)

- Chunk at 223, **final chunk not padded**: `__init__.py:302-307` vs
  `lib.rs:144-147` (`data.chunks(self.data_size)`); empty input → `b""` both.
- Extended synthetic division with monic `gen[0]` skipped:
  `__init__.py:167-172` vs `multichannel.rs:133-142` (`lgen[1..]`). Python
  multiplies `_gf_mul(g[j], coef)`; Rust uses precomputed logs
  (`multichannel.rs:126-131,140`) — commutative, exact, identical results.
  Systematic restore of the data prefix: `__init__.py:174` vs
  `multichannel.rs:147`.

## 3. Decoder stages (Rust `decode_block` :165-219 vs Python `_rs_decode_block` :256-291)

| Stage | Rust | Python | Verdict |
|---|---|---|---|
| short-block guard `n < nsym` | `multichannel.rs:168-170` `Err("block shorter than parity")` | `__init__.py:264-265` `ValueError("reed-solomon: block shorter than parity")` | same condition/stage; text differs (N2, §7) |
| Syndromes `S_k = Σ c[j]·α^(k(n−1−j))`, k=0..31, high-degree-first (reedsolo `rs_calc_syndromes` convention) | `multichannel.rs:180-190` (`step = exp[k%255]`; iterate `c.iter().rev()`; `power=1`) | `__init__.py:267-277` (`step = _GF_EXP[k % 255]`; `for cj in reversed(c)`; `power = 1`) | **identical, fcr=0** |
| all-zero syndromes → return block verbatim | `:194-196` | `:278-279` | identical |
| BM init | `:253-255` `err_loc=[1]`, `old_loc=[1]` | `:185-186` | identical |
| discrepancy `delta = synd[i] + Σ err_loc[−(j+1)]·synd[i−j]`, `break` when `j > i` | `:261-268` | `:189-193` | identical |
| shift `old_loc += [0]` before the delta branch | `:271` | `:194` | identical |
| Rule B (only when `old_loc.len() > err_loc.len()`): `new_loc = old_loc·delta`; `old_loc = err_loc·(1/delta)`; `err_loc = new_loc` | `:273-282` | `:195-201` (`_gf_div(1, delta)` at :199) | identical |
| Rule A (always when `delta != 0`): right-aligned XOR of `err_loc` and `old_loc·delta` into a `max(len)` buffer | `:284-300` | `:202-212` | identical |
| leading-zero trim, then degree check `errs·2 > nsym → Err("too many errors to correct")` | `:303-314` | `:213-217` | identical (one theoretical edge, §8.2) |
| Chien: roots at `x = α^((n−1−l) mod 255)`, `l = 0..n−1` | `:202-208` (`((n-1-l)%255+255)%255` — defensive double-mod; `n−1−l ≥ 0` always) | `:282-284` (`_GF_EXP[(n - 1 - l) % 255]`) | identical over the reachable domain |
| no-roots → `Err("syndromes non-zero but no error locations (unrecoverable)")` | `:209-211` | `:285-288` (same text + prefix) | identical stage |
| `err_pos.len() > nsym/2` → `Err("too many errors to correct")` | `:212-214` | `:289-290` | identical |
| Forney `Ω = (synd[::-1] ++ [0])·Λ`, keep **last** `len(Λ)` coeffs | `:334-350` | `:226-231` | identical |
| `X_i = α^(n−1−p)` (fcr=0), `X_i⁻¹ = α^((255−x)%255)` | `:352-364` | `:232-237` | identical |
| magnitude numerator `y = eval(Ω reversed at X_i⁻¹) · X_i` (i.e. `X_i^(1−fcr)`, fcr=0) | `:371-374` | `:241` | identical (both evaluate the reversed `Ω` through the reversing Horner) |
| formal-derivative-free `Λ'(X_i) = Π_{j≠i}(1 − X_i⁻¹X_j)`; zero → `Err("errata locator prime zero (unrecoverable)")` | `:376-387` | `:242-251` | identical |
| `out[p] ^= magnitude` (XOR into received block) | `:388-389` | `:252` | identical |

## 4. Partial trailing block, ≤32-B remainder, unrepairable handling

Rust `ReedSolomonECC::decode` (`lib.rs:160-198`) vs Python `ecc_decode`
(`__init__.py:311-355`):

| Rule | Rust | Python | Verdict |
|---|---|---|---|
| loop guard `while rest.len() > nsym` — a trailing remainder of **≤ 32 bytes is dropped** | `lib.rs:166` | `__init__.py:338` (`while total - i > RS_NSYM`, comment :336-337) | identical |
| full block iff `remaining ≥ 223+32` (the `>=`, not `>` — a 224-B block is partial) | `lib.rs:167` | `__init__.py:340` | identical |
| full block unrepairable → **propagate the error** (`map_err(InvalidData)` → `ValueError` via the binding) | `lib.rs:168-172` | `__init__.py:341-343` (`_rs_decode_block` raises) | identical |
| full block corrected → keep `corrected[..223]` | `lib.rs:174-177` | `__init__.py:342-344` | identical |
| trailing partial block `[33, 254]`: corrected → keep `corrected[:len−32]` | `lib.rs:179-186` | `__init__.py:348-351` | identical |
| trailing partial block unrepairable → keep `block[..len−32]` **verbatim** (caller's CRC/zlib surfaces corruption) and `break` | `lib.rs:187-193` | `__init__.py:352-354` | identical |

## 5. Pipeline order: CRC **before** ECC

`lib.rs:541-555` (`decode_bytes_with_header`) vs `__init__.py:530-557` (`decode`):

1. parse header (magic/version/len) — `lib.rs:542-545` / `__init__.py:536-538`;
2. length bound `data.len() ≥ HEADER_SIZE + payload_len` — `lib.rs:546-548` / `:540-541`;
3. **CRC32 over the raw (parity-bearing) payload, before any ECC work** —
   `lib.rs:549-551` / `__init__.py:543-544`;
4. ECC decode with fallback to the raw payload on failure —
   `lib.rs:552-553` (`unwrap_or_else(|_| payload.to_vec())`) /
   `__init__.py:550-553` (`except Exception: compressed = payload`, comment
   :545-549 citing `lib.rs:553-554`);
5. zlib, then strict UTF-8; any failure → `None` — `lib.rs:554-555` (`.ok()?`)
   / `__init__.py:554-557`.

Order and accept/reject semantics match exactly.

## 6. Exception surface (PARITY.md N2, L43)

- Native `ecc_decode_py` maps every Rust `Err` to **`ValueError`**
  (`lib.rs:612-616`); the Python fallback raises **`ValueError`** at the same
  stages (`__init__.py:265, 217, 249-251, 286-290`). Same class, same stage. ✓
- Message text differs by the prefix `reed-solomon: ` on the Python side only;
  N2 explicitly states exception text is not wire format. Not a divergence.

## 7. Findings

1. **No active semantic difference** between the new fallback RS decoder and
   the Rust `Gf`/`ReedSolomonECC` implementation at `nsym = 32` for any input
   `ecc_decode`/`decode` can receive.
2. **Latent (unreachable) difference — generator zero-coefficient quirk.**
   Rust multiplies through the log table without a zero guard when building
   `gen` (`multichannel.rs:99`, `log[0]=0` → would XOR `root` for a zero
   coefficient), and `encode_chunk` maps `gc == 0 → 0` logs
   (`multichannel.rs:126-131`, would XOR `coef`); Python guards zeros
   (`__init__.py:104-107, 150`). Live check: every stage of
   `_rs_generator_poly(32)` has **zero zero-coefficients** (final gen: 33
   coeffs, none 0; all 32 intermediates scanned) — so the paths cannot fire
   today. If `nsym` ever changes, re-check. Not a defect; a maintenance note.
3. **Theoretical edge — empty `err_loc` after BM.** If BM ever returned an
   all-zero locator, Python would proceed to Chien and fail closed
   ("too many errors", `__init__.py:216-217, 289-290`), whereas Rust would
   underflow `err_loc.len() - 1` (`multichannel.rs:311`) — panic in debug,
   wrap in release. Unreachable in practice (BM keeps a monic constant term);
   record-only.
4. **Catch breadth note.** Python `decode` uses `except Exception` around
   `ecc_decode` (`__init__.py:552`) vs Rust matching the typed `Err`
   (`lib.rs:552-553`). The only exception type `ecc_decode` raises is
   `ValueError`, so behavior is identical; the Python catch is merely wider
   in spelling. Record-only.

## 8. Dynamic corroboration (pre-existing artifacts, not re-run here)

- Pre/post-fix byte-identical parity on 15/15 lengths and corruption classes
  (1/parity/10/16 correctable; 17 → `ValueError` both; 40-error deterministic
  miscorrection reproduced) — `plans/work-p5-c16-probe-prefix.txt`,
  `plans/work-p5-c16-probe-postfix.txt`, `plans/work-p5-c16-probe2-postfix.txt`.
- Fuzz 400/400 and correctable 200/200 — `plans/work-p5-c16-ecc-fix-s27.md` §5.
- New contract suite `tests/test_ecc_decode_contract.py`: 42/42 green under
  `MEMDIO_PARITY_REQUIRE=1` — `plans/work-p5-c16-ecc-tests-s27.md`.
- Rust `cargo test --locked --test byte_parity`: 72 passed / 0 failed —
  `plans/work-p5-c16-ecc-fix-s27-cargo-byte-parity.txt`.

## 9. Read-only closing

Source files opened read-only: `memdio_rs/__init__.py`,
`memdio-rs/src/multichannel.rs`, `memdio-rs/src/lib.rs`, `PARITY.md`. One
live probe (generator-stage scan) and one grep pass. No file changed except
this report; no git state touched; no benchmark.
