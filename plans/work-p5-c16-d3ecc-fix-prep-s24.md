# P5 C16 D3-ECC decision-scope — fix-prep checklist (s24)

**CAPTURE:** 2026-12-17 10:30Z · HEAD `97c5c8c` · **Mode:** read-only. Only this file written.
No source, evidence, plan, test, build, or Git mutation performed.

**Task:** read `plans/review-work-p5-c16-d3ecc-decision-scope-s24.md` (the review, 46 L / 2,649 B,
verdict **CHANGES_REQUESTED**) and the live source lines it concerns; prepare the **reviewer check
list** for a fix of the flagged note (`plans/work-p5-c16-d3ecc-decision-scope-s24.md`, 161 L /
10,779 B).

## Verdict status at this capture

The note under review currently carries the 4 RCs from the review. No fix file
(`work-p5-c16-d3ecc-decision-scope-fix-s24.md` or similar) exists at this capture. The reviewer's
job after the fix is written: verify each RC is closed. This prep provides the exact live facts and
commands needed to close each RC.

---

## RC 1 — Correct D3 control flow

**RC text** (review RC1): the note's L119–122 claim "Rust caller `decode_bytes_with_header`
rejects via `None`" is wrong; Rust uses `ecc.unwrap_or_else(|_| payload.to_vec())` — the `Err`
arm keeps the **raw payload** (does not `return None`), and the same CRC-first structure holds in
Python too. The note presents a boundary ("CRC rejects in one only → confirmed shipping divergence
needing a user ruling") that depends on the wrong control-flow assumption.

**Live Rust — `memdio-rs/src/lib.rs:541–557` (`decode_bytes_with_header`):**

```rust
pub fn decode_bytes_with_header(data: &[u8]) -> Option<String> {
    let (payload_len, expected_crc) = match parse_header(data) {
        Ok(v) => v,
        Err(_) => return None,           // L544: header parse failure -> None
    };
    if data.len() < HEADER_SIZE + payload_len {
        return None;                      // L548: short frame -> None
    }
    let payload = &data[HEADER_SIZE..HEADER_SIZE + payload_len];
    if crc32(payload) != expected_crc {
        return None;                      // L552: CRC fail -> None  (CHECKED FIRST)
    }
    let ecc = ReedSolomonECC::new().decode(payload);
    let compressed = ecc.unwrap_or_else(|_| payload.to_vec());   // L554: ECC Err -> keep raw payload (NO None)
    let decompressed = zlib_decompress(&compressed).ok()?;
    String::from_utf8(decompressed).ok()
}
```

The CRC is checked at **L552, before** the ECC call at L553. On an unrecoverable-ECC `Err`,
L554 falls through with the raw payload; the `?.` at L555 (zlib) and L556 (UTF-8) are the only
paths that return `None` downstream — NONE of them is triggered by the ECC `Err` itself. The
existing note's phrase "rejects via `None`" (L120) is **not supported by the live source**.

**Live Python — `memdio/core/encoder.py:200–232` (`decode`):**

```python
actual_crc = zlib.crc32(payload) & 0xFFFFFFFF        # L209: CRC checked first
if actual_crc != expected_crc:
    raise ValueError(...)                              # L211–213
...
from memdio.core.ecc import ReedSolomonECC             # L220
try:
    decompressed_payload = ecc.decode(payload)         # L224
except ReedSolomonError as e:
    raise DecodeError("unrecoverable/corrupt memory blob") from e   # L225–226
```

**Live Python ECC helper — `memdio_rs/__init__.py:163–180` (`ecc_decode`):**

```python
def ecc_decode(data: bytes) -> bytes:
    ...
    while i + RS_NSYM <= len(data):
        block = data[i : i + RS_DATA_SIZE + RS_NSYM]
        out.extend(block[:RS_DATA_SIZE])               # L174: block[:223] for a short block
        i += RS_DATA_SIZE + RS_NSYM
    if i < len(data):
        out.extend(data[i:])                             # remainder appended as-is
    return bytes(out)
```

**Reviewer live-check commands (read-only):**

```bash
# (a) confirm the live Rust has the unwrap_or_else at the expected location
grep -n "unwrap_or_else" memdio-rs/src/lib.rs
# expect line 554:  let compressed = ecc.unwrap_or_else(|_| payload.to_vec());

# (b) confirm the live Python checks CRC before calling ecc.decode
sed -n '209,226p' memdio/core/encoder.py
# expect: L209 crc32; L211 raise; L220 ReedSolomonECC import; L224 ecc.decode; L225–226 DecodeError
```

**Fix requirement for RC1 (what the fix file must change in the note's L119–128):**

Replace the false "rejects via `None`" claim with the accurate three-way boundary:
- If CRC fails: both stacks reject (`None` in Rust, `ValueError` in Python) — this is a clean N1 (same accept/reject at the same stage) and does not depend on D3.
- If CRC passes and the final partial block is unrepairable in the native `decode` Rust path
  (`ecc.unwrap_or_else` keeps raw, then zlib/UTF-8 may fail): the *caller* may still reject downstream
  depending on what produces the `None`; the ECC `Err` arm itself does not gate.
- If CRC passes and the partial block is repairable: both accept, N2 rules.

The same-input example requirement from the note (and from the review) remains valid: the open
question is a live D3 classification, not a control-flow correction.

---

## RC 2 — Distinguish demonstrated clean helper divergence from full-frame uncertainty

**RC text** (review RC2): the installed-pair 37-byte clean codeword proves the *helper* divergence
(`ecc_decode(b"hello")` → 37 bytes in fallback vs. 5 bytes in native); this is a **clean** (uncorrupted)
input. The note's sentence "only corrupt input exposes the behavior" (L39) is false for the public
helper. The limitation is about the **full-frame** decode path (zlib tolerates trailing parity in a
CRC-valid frame, hiding the difference); that is a *separate* question from the confirmed helper
divergence.

**Live provenance of the 9,188,200 B native `.so`:**

```bash
ls -la .venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so
sha256sum .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
# expect: 9,188,200 B, mtime 2026-12-17T07:47:33Z, sha256 d70bd1e9227e1c050398c1ea…bfd6a5
```

This `.so` was rebuilt by the C12 gate (see `c12-rust-verification-loop.txt`) but is **not
source-commit-bound** to any `git` commit in the frozen snapshot; its mtime (07:47:33 Z) is *after*
the snapshot manifest's `captured_at_utc` (07:51:12 Z). No `git diff` or source-matched rebuild has
been recorded to tie the `.so`'s behavior to a specific frozen-tree state.

**The live source constants at `memdio_rs/__init__.py:56–57`:**

```python
RS_DATA_SIZE = 223    # L56
RS_NSYM = 32          # L57
```

`_rs_encode` produces `data + nsym` per block (L158–159); for a 5-byte input (`b"hello"`), one
partial block of 5 + 32 = 37 bytes. The fallback `ecc_decode` on that input:
`i = 0`, `i + 32 = 32 ≤ 37` → block = `data[0:255]` (clamped to 37 bytes),
`out.extend(block[:223])` → 37 bytes (entire block, since 37 < 223). So the fallback returns **37
bytes** of a 5-byte input. The native helper returns **5 bytes**. This is a **clean helper
divergence**, not a "only corrupt input" case.

**Reviewer live-check commands (read-only):**

```bash
# (a) verify the .so pin
sha256sum .venv/lib/python3.11/site-packages/memdio_rs_native/*.so
# expect: d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5

# (b) verify the source constants and the block[:223] line that causes the 37-byte output
sed -n '56,57p' memdio_rs/__init__.py
# expect: RS_DATA_SIZE = 223 / RS_NSYM = 32
sed -n '174p' memdio_rs/__init__.py
# expect: out.extend(block[:RS_DATA_SIZE])

# (c) confirm the note's false "only corrupt input" claim at L39
grep -n "only corrupt input" plans/work-p5-c16-d3ecc-decision-scope-s24.md
# expect: line 39 (the exact phrase the RC disputes)
```

**Fix requirement for RC2 (what the fix file must change):**

At L39 of the note, replace "only corrupt input exposes the behavior" with a sentence that
distinguishes the two claims:
- **Confirmed**: the public helper `ecc_decode` on a clean 37-byte (5+32) input produces 37 bytes
  (fallback) vs. 5 bytes (native) — a 32-byte difference from the parity bytes.
- **Not yet demonstrated**: whether a CRC-valid full-frame with a short corrupt final block
  surfaces this difference end-to-end (needs a source-matched rebuild and a live same-input probe).
- The unbound native-binary provenance limitation (d70bd1e9 .so, mtime 07:47:33 Z, not
  source-commit-bound) applies to **all** claims about the frozen source and must be retained in
  the fix.

---

## RC 3 — Restore complete, conditional governance and evidence scope

**RC text** (review RC3): the note presents O1/O2 as the exhaustive options for the D3 decision;
the live `decision-options` document at `:105–122` (Option C) and the disposition fix's §6 also
offers a **defer** path (Option C). Additionally: (a) the note's O1 test list at L56 is quoted as
"rows 0/1/32/33/222/223/224/254/255/446/447" (**10 values**) but the actual matrix at
`work-p5-c16-deviation-disposition-fix-s24.md:68–83` has **14 rows** including 31, 256 and 500, which
the note omits; (b) the no-divergence finding supported by the reviewed context should be preserved
as a separate possible resolution; (c) an exception requires **explicit user approval**, not a
pre-authorized entry.

**Live matrix — `plans/work-p5-c16-deviation-disposition-fix-s24.md:68–83` (all 14 rows):**

| message length | encoded | py `ecc_decode` len / equals input | native `ecc_decode` len / equals input |
|---:|---:|---|---|
| 0 | 0 | 0 / **yes** | 0 / yes |
| 1 | 33 | 33 / **no** | 1 / yes |
| 31 | 63 | 63 / **no** | 31 / yes |
| 32 | 64 | 64 / **no** | 32 / yes |
| 33 | 65 | 65 / **no** | 33 / yes |
| 222 | 254 | 223 / **no** | 222 / yes |
| 223 | 255 | 223 / yes | 223 / yes |
| 224 | 288 | 256 / **no** | 224 / yes |
| 254 | 318 | 286 / **no** | 254 / yes |
| 255 | 319 | 287 / **no** | 255 / yes |
| 256 | 320 | 288 / **no** | 256 / yes |
| 446 | 510 | 446 / yes | 446 / yes |
| 447 | 543 | 479 / **no** | 447 / yes |
| 500 | 596 | 532 / **no** | 500 / yes |

**The 10 values the note lists** (L56): 0, 1, 32, 33, 222, 223, 224, 254, 255, 446, 447 = **11
values** (the note says 10 but lists 11 — one internal inconsistency). **Missing from the note's
list**: 31, 256, 500 (present at lines 72, 80, 83 of the matrix).

**The Option C (defer) block — `plans/work-p5-c16-decision-options-s24.md:105–122`:**

```
All refs work-p5-c16-decision-options-s24.md:105–122.
- Scope: no action now; record the demonstrated divergence in the C16 evidence file and set the
  re-open gate (:107-108).
- Consequences: C16 stays PENDING (not FAIL/PASS) (:111); divergence documented, freeze intact
  (:112); a future task authorized by the supervisor or the user must (1) run §1.3 matrix and
  §1.4 corruption cases, (2) choose Option A/B or variant, (3) record outcome as C16 closure
  (:113-117); only option that delays without prejudicing (:117).
```

**Reviewer live-check commands (read-only):**

```bash
# (a) count the actual rows in the matrix (14, not 10)
awk 'NR>=68 && NR<=84 && /^\| *[0-9]+ [0-9]+ \|/ {c++} END {print "rows:", c}' \
  plans/work-p5-c16-deviation-disposition-fix-s24.md
# expect: 14

# (b) verify 31, 256, 500 are present in the matrix
grep -E "^\| (31|256|500) \|" plans/work-p5-c16-deviation-disposition-fix-s24.md
# expect: 3 rows

# (c) verify the note's L56 row list (the 11 values it actually lists)
sed -n '56p' plans/work-p5-c16-d3ecc-decision-scope-s24.md

# (d) verify Option C exists in the options file at :105-122
sed -n '105,122p' plans/work-p5-c16-decision-options-s24.md
```

**Fix requirement for RC3 (what the fix file must change):**

1. At L56: replace the row list "0/1/32/33/222/223/224/254/255/446/447" with the complete 14-row
   list "0/1/31/32/33/222/223/224/254/255/256/446/447/500".
2. In the O1/O2 section (≈ L44–63): add a sentence after O1/O2 that states O1 and O2 are **the
   decision options**, and **Option C (defer)** is a re-check-gate path that does **not** require a
   decision now; all three are available and none is pre-authorized for C16.
3. In the "no-divergence finding" mention (if present): explicitly state this finding is a separate
   possible resolution (native and fallback agree on rejected inputs) and is not an exception.
4. Replace any "pre-authorized" or "pre-approved" wording for an exception with "explicit user
   approval required; no pre-authorization exists at this capture."
5. The O1 test qualification (§1.3 matrix all green) must be path-specific: qualified as evidence
   from the `d70bd1e9` native binary (not source-bound), not a general C16 pass.

---

## RC 4 — Preserve the original evidence and qualify the approval

**RC text** (review RC4): the note (and the options document it cites) at `:104–109,144–156`
prescribes a **companion completion file** for the truncated 243-line primary evidence
(`c16-divergence-review.md`). The review's required change: (a) the companion must not over-write or
direct a write of the truncated primary evidence file (the approved completion plan preserves it
byte-exact); (b) the options document currently at `work-p5-c16-decision-options-s24.md` has **205
lines**, but the review at `review-p5-c16-decision-options-s24.md` was approved when it had **134
lines**; the note must bind the version it is actually reviewing and must not imply general approval
of the current 205-line bytes.

**Live line counts (this capture, 10:30 Z):**

```
work-p5-c16-d3ecc-decision-scope-s24.md      161 L   (the note under review)
work-p5-c16-decision-options-s24.md           205 L   (current options file)
work-p5-c16-decision-options-note-s24.md       59 L   (the shorter note variant)
review-p5-c16-decision-options-s24.md          18 L   (the review; the 134-line claim is external)
```

**The frozen primary evidence pin (confirmed at this capture):**

```bash
sha256sum phase5-results/c16-divergence-review.md   # f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da
wc -c -l phase5-results/c16-divergence-review.md    # 15496 B, 243 L (L244 unterminated)
```

**Reviewer live-check commands (read-only):**

```bash
# (a) confirm the options file current line count (205)
wc -l plans/work-p5-c16-decision-options-s24.md
# expect: 205

# (b) confirm the shorter note variant (59) is a different file (not a 134-line predecessor)
wc -l plans/work-p5-c16-decision-options-note-s24.md
# expect: 59

# (c) confirm there is no 134-line version on disk (the review's claim is external/historical)
find plans -name "work-p5-c16-decision-options*" -exec wc -l {} \;
# expect only: 59 + 205

# (d) confirm the frozen primary evidence byte-identity
sha256sum phase5-results/c16-divergence-review.md
# expect: f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da
```

**Fix requirement for RC4 (what the fix file must change):**

1. At L104–109 (the C2/Option C consequence text): make explicit that the companion file **must not
   overwrite or direct a write of** the frozen 243-line primary evidence; the only permitted new
   file is a **separate companion** that cites (by pinned sha256) the original.
2. In the note's own header / any citation of the `decision-options` file: quote the **current
   205-line version** explicitly (not a 134-line version); if the review was written against a
   134-line version, the fix must state what the reviewed scope was ("the options file at 134 lines
   when reviewed; the current version at 205 lines extends it") and must not imply the entire
   205-line body is covered by the review's approval (the review was approved against the documented
   134-line scope, not the current 205-line body). The fix must spell out the reviewed scope's line
   range and state what the 71 added
   lines (205 - 134) change relative to the reviewed version, or decline to assert coverage.
3. State explicitly that the truncated primary evidence file `c16-divergence-review.md` (243 L /
   15,496 B / `f8c77bdc…c1da`) is **frozen and byte-exact**; the companion file is a separately
   authorized new file that cites it by sha256, does not continue, restore, or edit it.

---

## Consolidated reviewer checklist (all 4 RCs, in order)

Run every command below at the HEAD at review time (re-anchor; the HEAD captured here — `97c5c8c`
— is already stale). Each check must reproduce before the fix can be marked closing.

| # | RC | live check | expected |
|---|:---:|---|---|
| 1 | RC1 | `grep -n "unwrap_or_else" memdio-rs/src/lib.rs` | line 554 (`ecc.unwrap_or_else`) |
| 2 | RC1 | `sed -n '552,554p' memdio-rs/src/lib.rs` | CRC check (L552) precedes ECC call (L553-554) |
| 3 | RC1 | `sed -n '209,226p' memdio/core/encoder.py` | CRC raise (L211) before `ecc.decode` (L224) |
| 4 | RC1 | grep the fix note for "rejects via `None`" (the false phrase) | **absent** |
| 5 | RC1 | grep the fix note for the 3-way boundary (CRC-fail / ECC-Err / both-accept) | present |
| 6 | RC2 | `sha256sum .venv/.../memdio_rs_native/*.so` | `d70bd1e9…bfd6a5` |
| 7 | RC2 | `sed -n '56,57p' memdio_rs/__init__.py` | `RS_DATA_SIZE = 223` / `RS_NSYM = 32` |
| 8 | RC2 | `sed -n '174p' memdio_rs/__init__.py` | `out.extend(block[:RS_DATA_SIZE])` |
| 9 | RC2 | grep fix note for "only corrupt input" (false claim) | **absent** |
| 10 | RC2 | grep fix note for the 37-byte clean-helper divergence statement | present |
| 11 | RC3 | matrix row count (awk 68–84 on disposition fix) | 14 |
| 12 | RC3 | `grep -E "^\| (31|256|500) \|" disposition-fix` | 3 rows |
| 13 | RC3 | fix note L56 row list | 0/1/31/32/33/222/223/224/254/255/256/446/447/500 |
| 14 | RC3 | `sed -n '105,122p' decision-options-s24.md` | Option C defer block |
| 15 | RC3 | grep fix note for "pre-authorized"/"pre-approved" (for an exception) | **absent**; "explicit user approval" present |
| 16 | RC4 | `wc -l decision-options-s24.md` | 205 |
| 17 | RC4 | `find plans -name "work-p5-c16-decision-options*" -exec wc -l {} \;` | only 59 + 205 |
| 18 | RC4 | `sha256sum phase5-results/c16-divergence-review.md` | `f8c77bdc…c1da` |
| 19 | RC4 | grep fix note for "must not overwrite"/"separate companion" | present |
| 20 | RC4 | grep fix note for the version-binding sentence (134-line reviewed / 205-line current) | present |

## What this prep does **not** cover

- It does **not** run any test, build, benchmark, `maturin`, `pytest`, or `cargo test`; all checks
  above are `grep`/`sed`/`awk`/`sha256sum`/`find`/`wc` on read-only files.
- It does **not** resolve the D3-ECC decision (open by design at this capture); it provides the
  reviewer's mechanical checks that the fix note's wording matches the live source.
- It does **not** re-run the C12 loop or re-verify the approval chain (that is the
  `work-p5-c12-approvals-consolidation-s24.md` deliverable); it re-uses the pinned `d70bd1e9` .so
  and `f8c77bdc` evidence hashes as the current values.
- It does **not** assert the source-matched provenance limitation is resolved; the limitation is
  carried forward in the fix (RC2 item 3, RC3 item 5).
- It does **not** touch `decisions.md`, `INDEX.md`, the options file, the disposition fix, the
  review file, or any frozen artifact; the only write is this prep file.

---

*Read-only; only this file written. No source/evidence/plan/test/build/config/Git mutation; no
benchmark; no network.*
