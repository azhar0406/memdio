# P5 C16 ECC static probe check (s24)

**Task:** statically verify the §1 probe table and cited source lines of
`plans/work-p5-c16-deviation-disposition-fix-s24.md` (228 lines) against the live files — line refs,
behavior descriptions, hashes, sizes, mtimes, and export claims — **without running any probe or
benchmark**; list mismatches.

**Mode:** READ-ONLY. No source, evidence, plan, `.so`, or Git object was modified; only this report was
written. No Python/Rust probe, build, or benchmark was executed. All checks are static file reads
(`nl`, `sed`, `grep`, `git`, `stat`, `sha256sum`) plus pure reasoning from source. Audit time
`2026-12-17T09:46:29Z`; live HEAD `0bd1886` (dfdef82e is an ancestor, 12 commits behind).

**Method note:** this check validates only what can be established *statically*. Runtime results in
§1.2–§1.5 (byte counts, `eq` flags, sample sizes, correction outcomes) are **not** re-executed here;
where source permits a static prediction, it is stated as such and distinguished from a measured
result.

---

## 1. Line-reference verification (all confirmed)

| Doc claim | Live file / lines | Static result |
|---|---|---|
| `ecc_decode` at `memdio_rs/__init__.py:163–178` | `def ecc_decode` at L163; `return bytes(out)` at L178 | ✅ exact |
| `ecc_encode` at `memdio_rs/__init__.py:146–160` | `def ecc_encode` L146, `return bytes(out)` L160 | ✅ function exists (doc §1.6 does not cite a specific encode line) |
| `RS_DATA_SIZE = 223`, `RS_NSYM = 32` at L56–57 | L56/L57 exactly, with comment "Reed-Solomon: RS(255, 223) — 32 ECC symbols per 223 data bytes" | ✅ exact |
| `_rs_encode` at L123; **no `_rs_decode`** | `def _rs_encode` L123; `grep def _rs_decode` → none | ✅ exact; §2's no-`_rs_decode` claim holds |
| Loader exports `ecc_encode`/`ecc_decode` under same names | native import L63/L64; fallback alias L94/L95 | ✅ both surfaces present |
| Native `extension_version()` = `0.1.0` | Rust L620 `env!("CARGO_PKG_VERSION")`; `Cargo.toml:3 version = "0.1.0"`; fallback `__version__="0.1.0"` (L39) | ✅ consistent |
| Native binary sha `d70bd1e9…`, 9,188,200 B, mtime `07:47:33Z` | live `.so`: 9,188,200 B, sha `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, mtime `2026-12-17 07:47:33` | ✅ exact |
| `dfdef82e` commit 08:28:07Z; `.so` ~41 min earlier | dfdef82e `2026-12-17 08:28:07 +0000`; `.so` `07:47:33` → 40m34s earlier | ✅ "≈41 min" accurate |
| Source clean at `dfdef82e` for ECC | `git hash-object` of live `__init__.py` == hash of `dfdef82e:__init__.py` (both `008db390…`); no worktree diff in ECC region | ✅ ECC source unchanged since dfdef82e |

---

## 2. Behavior-description verification (static prediction vs doc)

### 2.1 §1.6 cause — CONFIRMED statically
`ecc_decode` (L170–178): `while i + RS_NSYM <= len(data)` → `block = data[i:i+223+32]` →
`out.extend(block[:RS_DATA_SIZE])` (always 223) → `i += 255`; trailing remainder appended verbatim at
L176–177. For a short final block of `data+32` bytes, the loop condition fails (len < 255 relative to
that offset) and L176 appends the **whole** `data+32` block — i.e. data **plus parity** — matching the
doc: "loops `block[:RS_DATA_SIZE]` (223) regardless of the final block length" and "for a short final
block it appends the block's parity bytes to the payload." The proposed correct strip
`block[:len(block)-RS_NSYM]` would yield just the data. ✅

`ecc_encode` (L158–159) chunks at 223 and calls `_rs_encode(chunk, 32)`; `_rs_encode` (L133–143)
produces `data ++ parity` (systematic), short final chunk **not padded** (comments L154–157, L136–139
Rust). This statically confirms: for a 5-byte message, one chunk → 5+32 = **37 bytes** (§1.2's "37
bytes (5 data + 32 parity)"); for any message length `n`, encoded length = `n + 32*ceil(n/223)`
(when `n>0`). ✅ consistent with the §1.3 "encoded" column (e.g. 1→33, 32→64, 33→65, 222→254,
223→255, 224→288, 446→510, 447→543, 500→596).

### 2.2 §1.3 rule — CONFIRMED statically
"Fallback correct only when every block is full (input length a multiple of 223)" — consistent: when
encoded length is a multiple of 255, the loop strips 223 from each 255-block and no remainder is
appended. For 223-byte input → encoded 255 = one full block → decode returns 223 data bytes (§1.3 row
223 "223 / yes"). For partial final blocks, parity is appended (rows marked "no"). ✅

### 2.3 §1.4 / §1.5 native correction — CONFIRMED statically (mechanism), outcome not re-measured
Rust `ReedSolomonECC::decode` (lib.rs L160–198) calls `gf.decode_block(block)` and keeps the corrected
data prefix (L169–175 full block; L181–192 partial block, with an `Err` branch that keeps the data
prefix verbatim). `ecc_decode_py` (L612–616) wraps this. So the **mechanism** for native correction
exists in source — consistent with "the native decoder applies Reed-Solomon correction" (§1.6) and
the §1.4 "native corrects" column. The actual correction **outcomes** (`eq=True`) are runtime claims
not re-verified here. The doc itself caveats (§1.1) that the `.so` predates dfdef82e and no hermetic
build ties it to the frozen source. ✅ mechanism / ⚠ outcome runtime-only.

§1.5 "fallback decodes zlib stream and ignores trailing parity bytes, zlib tolerates trailing data":
`decode` L368 calls `ecc_decode(payload)` then L370 `zlib.decompress(payload)`; CRC check at L366–367
precedes ECC. The claim that CRC **rejects** corruption rather than repairs is consistent with L366
(`if crc32(payload) != expected_crc: return None`) — note this CRC is computed on the **ECC-encoded**
payload before `ecc_decode`, so it is a full-frame check. ✅ static consistency.

---

## 3. Mismatches / discrepancies found

### 3.1 Provenance of tested source is stated as `dfdef82e` but HEAD has advanced (context, not a defect)
- The doc (§1.1) labels the fallback source "clean at `dfdef82e`" and says the `.so` is source-matched
  only with a rebuild that "has **not** been run." This audit confirms ECC source bytes are identical
  at dfdef82e and live HEAD `0bd1886` (`008db390…`), so the *source* citation remains valid for the
  ECC functions. The doc's `.so` mtime `07:47:33Z` and 41-min-earlier-than-commit caveat reproduce
  exactly. **No mismatch** — but a reviewer should note HEAD is now 12 commits past dfdef82e; the doc
  correctly frames dfdef82e as the historical probe anchor.

### 3.2 All line refs and the full-frame/strip descriptions are accurate — no factual mismatch in static claims
Every cited line and source behavior in §1.1–§1.7 reproduces statically. The specific numeric runtime
outputs (37 bytes, all `eq` flags, 55,680/67,200/63,360 samples) cannot be confirmed or denied without
executing the probe; this check deliberately does not run them. If a reviewer wants them re-proved,
that requires a separate read-only probe execution, not a static check.

### 3.3 Inherited caveats worth flagging (from prior review, still applicable)
- The §1.4/§1.5 "native corrects under corruption" outcome is only as trustworthy as the `.so`
  provenance; §1.1 already flags the missing hermetic build (no `maturin build` from dfdef82e). This
  static check confirms the Rust source correction mechanism but cannot bind the installed `.so` to
  that source.
- The §1.3 matrix is an **invocation record** of `/tmp/opencode/c16fix/probe_ecc.py`
  (`08:30:17Z`); that scratch script is ephemeral and not archived as evidence here. Static source
  predictions match its recorded numbers, but the script itself was not inspected in this task.
- §1.5's specific sample counts are runtime-only and do not appear in source; they remain unverified
  by this static check.

**Net: no static mismatch found.** All line references, source behaviors, constants, hashes, sizes,
mtimes, and export claims in §1 reproduce exactly against live files. The only items that cannot be
statically confirmed are inherently runtime outcomes (byte-for-byte probe results and sample sizes),
which the doc already presents as measured probe output with an explicit provenance limitation.

---

## 4. Conclusion

The §1 probe table's cited source lines and behavior descriptions are **accurate**: `ecc_decode`
strip-only loop at `__init__.py:163–178`, constants L56–57, `_rs_encode` L123 with no `_rs_decode`,
loader exports both names (L63/64, L94/95), native `.so` sha/size/mtime and `0.1.0` version all
reproduce; ECC source is byte-identical at dfdef82e and current HEAD. The documented cause (short-final-
block parity appended by fallback; native Reed-Solomon correction via lib.rs L160–198) is statically
consistent. **Mismatches: none in the static claims.** Runtime probe numbers remain unverified by
design (no probe/benchmark run). Read-only; no mutations.

---

*Prepared for P5-C16-ECC-STATIC-PROBE-CHECK (s24). Read-only; no probe, build, or benchmark.*
