# P5-C16 ECC matrix — reviewer prep (s24)

**Task:** read `plans/work-p5-c16-ecc-test-matrix-s24.md` (164-line draft matrix) and
`plans/review-p5-c16-deviation-disposition-s24.md` (CHANGES_REQUESTED, 13 lines); list what a reviewer
must verify — message matrix, expectations, cited paths/lines — and factual risks to check read-only.

**Mode:** READ-ONLY. No source, evidence, plan, Git, or `.so` file was modified; only this prep file was
written. The ECC probe was **not re-executed** (this is a prep, not a re-run); findings about the
matrix come from inspecting the draft, the review, the cited source lines, and the on-disk artifacts.
No benchmark.

**Bottom line:** the matrix is a DRAFT whose headline divergence (fallback `ecc_decode` strip-only vs
native correcting) is plausible against live source, but it carries several factual risks a reviewer
must catch: an incorrect `.so` path, a stale commit (`dfdef82e` vs live `c53a224`), unverified binary
provenance, internal numeric contradictions in the matrix, an overstated "correction semantics"
claim, and a mis-scoped D4/D5/D1 disposition that a prior review already flagged.

---

## 1. What a reviewer must verify — message matrix

The draft has six matrix parts. Verify each with the read-only probe referenced in the draft
(`/tmp/opencode/c16fix/probe_ecc.py`, run via `.venv/bin/python`), and check the probe actually emits
the values the table claims.

### 1.1 §1 boundary / full-frame table (14 rows) — §1.1–§1.6
Check every row for: message length, `py.encode` byte count, `py.decode` length + equality, `nat.encode`
byte count, `nat.decode` length + equality, and the partial/full framing label. Specifically challenge:

- **Row 7 (`b"..."×223`):** states `py.encode = "253? (fallback 223)"` — a question mark in a result
  column. §5 lists `223 → 255`, and §1's own note says `223 data + 32 parity = 255`. The reviewer must
  confirm the actual `py.encode` length (223, 253, or 255) and resolve the contradiction.
- **Row 12 (`×446`):** `Len=446`, `py.encode=446`, `py.decode=446/yes`, but `nat.encode=447`,
  `nat.decode=447/no`. §5 lists `446 → py.encode 510 / nat.encode 447`. The two sections disagree on
  `py.encode` (446 vs 510); verify which is real.
- **Row 13 (`×447`):** table header says `b"..."×447` but `Len=543`; §5 lists `447 → py.encode 543 / nat.encode 447`.
  Confirm the message length actually probed (447 vs 543) and the encode counts.
- **Rows 1–5 short blocks:** `py.decode` returns full encoded length (33/63/64/65) and `eq=no`, while
  `nat.decode` returns the original length and `eq=yes`. Confirm against source: `ecc_decode` at
  `memdio_rs/__init__.py:163–178` strips parity only for *complete* 223+32 blocks (`while i+RS_NSYM <=
  len(data)`), then appends the trailing remainder verbatim — so for a 33-byte short block it returns
  33 bytes (data+parity), matching `eq=no`. The model is consistent; verify numerically.
- **Row 6 (`×222`):** `py.encode=254`, `py.decode=223/no` — the 254-byte block has one complete
  223+32 block, so decode returns 223 (data) but `!=` original 222-byte payload (extra byte); verify.

### 1.2 §2 primary reproduction (public ECC divergence)
Expected from review: `py.ecc_encode(b"hello")` → 37 bytes (5 data + 32 parity, valid partial
codeword); `py.ecc_decode(code)` → 37 bytes (≠ `b"hello"`); `nat.ecc_decode(code)` → `b"hello"` (5
bytes). The reviewer must reproduce all three values with the same-input probe and confirm this is the
**valid-codeword length divergence**, not a corruption artifact.

### 1.3 §3 corruption cases (255-byte block, 223-byte message)
Rows claim native corrects data-byte flip, parity-byte flip, and ten parity flips (`eq=True`), while
fallback returns corrupted/data prefix. Verify with the probe's `data_corrupt`/`parity_corrupt`/
`parity_many` cases and review whether "fallback returns data prefix eq=True for parity flips" (it
ignores parity) is consistent with strip-only decoding. **Expectation risk (see §3.3):** the claim that
native "always corrects" depends on native RS decode semantics and on the input being a *decodable*
codeword; verify it, do not assume it.

### 1.4 §4 full-frame / CRC paths
For `"hello"`, `"memdio parity 123"`, `"café ☕ 123"`: claims byte-identical signals
(55,680 / 67,200 / 63,360 samples) and cross-decode round-trip. The draft itself says "Exact sample
sizes not recorded — fill after running the probe." The reviewer must either obtain real sample sizes
or strike the numbers; the current parenthetical figures are unverified. Also verify the claim that a
fallback decode of a corrupted full frame is *rejected by CRC* rather than repaired (the draft asserts
this without a shown result).

### 1.5 §5 additional boundary table
Cross-check all 14 rows against §1 — they overlap but are **not numerically identical** (see rows 7,
12, 13 above). The reviewer must reconcile the two tables into one authoritative set before relying
on either, or flag the draft as self-contradictory.

### 1.6 §6 scrambled / known values
Restates §2 with `nat.ecc_decode(nat.encode(b"hello"))` → 5 bytes `eq=yes`; verify this native→native
path too (§2 only showed native decoding *Python's* code).

---

## 2. What a reviewer must verify — expectations and dispositions

### 2.1 D3 — the blocking deviation
- Verify D3 remains the C16 blocker and that **no `decisions.md` entry exists** for it; the draft's
  grep must be reproduced (`grep -nE 'D-0[1-5]|E-0[1-5]|silent.fallback|ReedSolomonECC' decisions.md`
  showed only unrelated D-010…D-016 — no D-01…D-05/E-01…E-05, no silent-fallback ruling). Confirm.
- The draft's "Required actions" proposes adding **E6 "APPROVED, N2 ruling"**. The prior review's
  *Verified* section states **N2 does not authorize silent correction differences**. The reviewer must
  reject an N2-based approval of a *correction-semantics* divergence unless a separate, explicit
  ruling exists; the proposed action is potentially mis-scoped.
- Verify the criterion-16 status block: "Manual review ✅ PASS (evidence file exists)" contradicts the
  other review finding that `c16-divergence-review.md` is truncated mid-D5 and incomplete. Presence ≠
  acceptance; a reviewer must not accept this PASS line.

### 2.2 D4 — implementation claim (prior review RC2)
- Verify live `memdio_rs/__init__.py` has `_rs_encode` (line 123) but **no `_rs_decode`**; `ecc_decode`
  is the strip-only loop at 163–178 (both confirmed this audit). The draft's disposition must not
  claim a fallback `_rs_decode` exists.
- Verify `memdio/core/multichannel.py:139–154` has a **current `except ImportError: raise`** (fail-loud,
  confirmed this audit) — distinguish it from the removed silent *substitution* fallback. The prior
  review says the disposition falsely implies no current `except ImportError` path exists.
- Verify the historical pre-H8 assertion is either grounded in a verifiable source or labelled as the
  primary review's unverified historical claim; close only the specific silent-substitution allegation.

### 2.3 D1 / D5 scope (prior review RC3)
- D1: verify the retraction is recorded but does **not** prove full byte/edge-case equivalence; the
  draft must not issue a global "no code change" before the manual inventory and test evidence are
  reconciled.
- D5: verify the slot helpers (`mc3m_bytes_to_slots` / `mc3m_slots_to_bytes`) are **Rust functions
  that are not registered PyO3 exports** (prior review Verified) and that cross-language tests are
  *test definitions*, not proof of an executed current run. Check public/loader exposure before
  classifying the surface as internal or closing it.

### 2.4 Backend surfaces (prior review RC1)
Verify both `_loader.py` surfaces expose `ecc_decode`: native path at `memdio_rs/_loader.py:48–61`
(imports from `memdio_rs_native`) and fallback path at `86–100` (`ecc_decode = _py.ecc_decode`)
— both confirmed this audit. The public divergence must be recorded as demonstrated, not merely
potential.

---

## 3. Cited paths / lines and factual risks to check read-only

### 3.1 Path / provenance risks (confirmed issues)
| item | draft says | live fact | risk |
|---|---|---|---|
| native `.so` path | `.venv/.../memdio_rs_native/cpython-311-x86_64-linux-gnu.so` | actual is `.venv/.../memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | cited path is **wrong** (missing `memdio_rs_native.` prefix); reviewers following it hit a missing file. (sha `d70bd1e9…` and size 9,188,200 B do match.) |
| source commit | "working tree clean at `dfdef82e`" | `dfdef82e` exists (08:28:07Z) but live HEAD is **`c53a224`** (08:51:30Z) | commit is **stale**; any "clean at dfdef82e" claim must be re-verified against current HEAD or explicitly time-stamped as historical. |
| probe script | `/tmp/opencode/c16fix/probe_ecc.py`, line 218/219 | file exists (1,844 B, 08:30Z); its content matches the described cases | scratch `/tmp` path is ephemeral, not durable evidence — reviewer should not treat it as archived proof. |
| binary provenance | attributes divergence to "frozen source" | prior review: native binary provenance **unverified** | must reproduce with a source-matched build + evidence before attributing the divergence to a frozen source. |
| `decisions.md` | no D-01…D-05 / E-01…E-05 entries | confirmed (only D-010+ unrelated) | consistent — D3 truly lacks an entry. |
| exception ledger | `phase5-exception-ledger.md` | exists at `plans/phase5-exception-ledger.md` (3,955 B) | draft writes bare filename; reviewer should use the full `plans/` path. |

### 3.2 Cited plan/source lines (existence confirmed this audit)
- `plans/work-p5-c16-manual-review-s24.md` (55 lines) — §3 assessment.
- `plans/work-p5-c16-crosscheck-s24.md` (392 lines) — §315 table, §300–330.
- `plans/work-p5-c16-deviation-disposition-fix-s24.md` (228 lines) — §1.1–§1.7, §2, §3, §4, §5.
- `plans/work-p5-c16-deviation-disposition-s24.md` (142 lines) — the reviewed doc.
- `memdio_rs/__init__.py:123` `_rs_encode`, `:163–178` strip-only `ecc_decode`, constants `RS_DATA_SIZE=223`, `RS_NSYM=32` at `:56–57`.
- `memdio_rs/_loader.py:48–61` / `:86–100` backend surfaces.
- `memdio/core/multichannel.py:139–154` fail-loud `except ImportError`.
- `PARITY.md:42–43` N1–N5 (draft cites N1/N2) — verify the exact N2 text before approving any N2 ruling.

### 3.3 Internal / semantic risks in the matrix itself
1. **Numeric contradictions** — §1 vs §5 differ on rows 7, 12, 13 (§1.1 above). Also the §1 note
   "223 data + 32 parity = 255 total ... native strips correctly (length 223)" conflicts with §2 where
   native decoding a 37-byte partial codeword returns 5 bytes; both can be true only if "strips
   correctly" means different things — the reviewer must demand precise definitions.
2. **Expectation column over-reach** — §3 says native "always corrects" and fallback "returns data
   prefix eq=True" for parity flips; these are asserted, not probed in the draft's shown output.
3. **Incomplete evidence placeholders** — §4 "exact sample sizes not recorded; fill after running
   the probe"; §Required-actions "user vote ID TBD"; E6 "or next number" — the draft is not
   approval-ready and must not be mistaken for completed evidence.
4. **Status line contradiction** — "Manual review ✅ PASS (evidence file exists)" vs the known
   truncated D5; the reviewer must insist criterion 16 stay BLOCKED.

---

## 4. Recommended reviewer checklist (ordered)

1. Re-run the read-only probe (`probe_ecc.py`) on the **current** HEAD `c53a224`; capture exact outputs.
2. Fix the `.so` path typo and re-compute its sha256/mtime; document binary provenance or caveat it.
3. Reconcile §1/§5 numeric contradictions into one table; remove "?" and placeholder sample sizes.
4. Confirm D3 divergence is a valid-codeword effect and that native "correction" expectations hold.
5. Verify D4 source claims (`_rs_encode` yes / `_rs_decode` no; strip-only loop; fail-loud ImportError).
6. Verify D1/D5 scope and that cross-language tests are definitions, not an executed run.
7. Confirm no `decisions.md` D3 entry and reject an N2-based approval of a correction-semantics difference.
8. Keep C16 BLOCKED until D3 is resolved with an explicit, verified ruling and the manual review is
   completed/reconciled.

---

## 5. Conclusion

A reviewer must verify the 14-row boundary matrix, the 37-byte `hello` primary repro, the three
corruption cases and the CRC/full-frame paths against a read-only same-input probe on the **current**
HEAD, plus the exact cited paths/lines. Confirmed factual risks: wrong `.so` filename in the citation,
stale `dfdef82e` commit vs live `c53a224`, unverified native binary provenance, §1↔§5 numeric
contradictions and placeholders, an over-stated "native always corrects" expectation, a mis-scoped
N2 approval proposal, and D4/D1/D5 disposition claims already flagged by the prior review. Criterion
16 remains BLOCKED; this prep is read-only and made no changes.

---

*Prepared for P5-C16-ECC-MATRIX-REVIEW-PREP (s24). Read-only; no probe re-run, no benchmark.*
