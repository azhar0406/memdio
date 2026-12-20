# P5 C16 — D1 / D1′ retraction audit (s27, read-only)

**Mode:** READ-ONLY. Only this file is written. `phase5-results/c16-divergence-review.md` was
not modified: pre- and post run sha256 identical
(`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, confirmed after this audit).
All citations below are exact `file:line` from that file (243 terminated lines + 1 unterminated;
the file ends mid-D5, line 243, in the `#[pyfunction]` of `memdio-rs/src/lib.rs:641-735`).

## 1. D1 — retraction text (exact)

- Heading (still carries the original, stale label):
  - `phase5-results/c16-divergence-review.md:38`:
    `### D1 — MEM3 signal: Rust \`encode()\` frames no ECC / no zlib (Rust-specific codec), Python fallback does — **UNDOCUMENTED-DEVIATION**`
- Code-path evidence quoted inside D1 (both sides frame identically):
  - `:42-50`: Rust `memdio-rs/src/lib.rs:520–531` `encode(text)` doing `zlib_compress` →
    `ReedSolomonECC…encode` → `build_header(&ecc_payload)`.
  - `:51-58`: Python `memdio_rs/__init__.py:344–350` `encode(text)` doing
    `zlib.compress` → `ecc_encode` → `_build_header(ecc_payload) + ecc_payload`.
  - `:60-63`: "The **byte pipeline is intent-identical**: `zlib(6)` → `RS(223)` →
    `MEM3 <4sBII>` → encode to signal. No zlib/RS/CRC/header/normalization deviation. Both
    sides decode correctly …"
- **The retraction (exact line):**
  - `:71`: `I **RETRACT** this as a "data-format divergence." The pipeline is **identical**. What
    is *not* identical is **which layer the "signal" encodes**. See D1′ below.`
  - `:74`: `**Re-presentation:**`

**Status:** RETRACTED in the primary evidence itself (line 71). Note the inconsistency: the
heading at `:38` still reads **UNDOCUMENTED-DEVIATION** — the in-body retraction is not mirrored
in the heading/table label. Later trackers treat it as:
- `plans/work-p5-c16-deviation-disposition-s24.md:38` — D1 row: "**Documentation/evidence
  correction only:** relabel D1 as retracted / not a shipped divergence; fix the
  contradictory summary/table in the C16 review and rerun its inventory."
- `plans/work-p5-c16-deviation-disposition-fix-s24.md:205` — D1: "Retraction confirmed;
  record correction pending; **no** global no-code-change directive; equivalence unproven".
- `plans/work-p5-c16-status-s25.md:74` — D1: "**Retracted** … Reconcile the primary review,
  crosscheck and manual inventory before removing it from the active count … A stale register
  classification remains in `plans/work-p5-c16-crosscheck-fix-s24.md:25–38`".
- `plans/work-p5-c16-latest-state-s26.md:246-249` (B7): "### B7 — D1 record reconciliation
  open; D2 closed … record reconciliation across primary review/crosscheck/manual inventory
  remains open".

## 2. D1′ — status (exact)

- `:76`: "### D1′ — **`Mem3Encoder.encode`'s tone signal is decodable by `Mem3Encoder.decode`
  via the `full pipeline` …, but the `_encode_bytes` / `_decode_bytes` direct pair … expects
  the *framed blob* (header + RS + zlib) as its input, not the raw text.** — **NOT a real
  divergence** — both sides agree that the direct pair takes a `framed` blob. …
  **No divergence.** … which is a spec/plan issue, not a code-divergence issue."

**Status:** NOT a real divergence (self-classified, `:76`). It is the D1 re-representation that
the retraction at `:72` points to — the residual layering question, explicitly declared a
spec/plan issue, not a code divergence. No separate disposition action is actionable on it
beyond what D1's record reconciliation covers; latest trackers (`work-p5-c16-latest-state-s26.md:246-249`)
fold it into the D1 record reconciliation item.

## 3. Complete deviation register (every item in the file)

The register runs D1 → D1′ → D2 → D3 → D4 → D5 (headings/verdict lines):

| ID | Heading / verdict line (exact ref) | In-file label | Based on the file text |
|---|---|---|---|
| **D1** | `:38` (heading, stale label), retraction `:71-74` | **UNDOCUMENTED-DEVIATION** (heading) **but retracted in-body `:71`** | **Retracted**; record reconciliation still open (`status-s25:74`, `latest-state-s26:246-249`) |
| **D1′** | `:76` | **NOT a real divergence** / "No divergence" — spec/plan issue | Closed as non-divergence (self-classified) |
| **D2** | `:80` "### D2 — MEM3 + MC3M decode: FFT zero-padding / bin resolution differs — **APPROVED (N1)**"; verdict `:100` "Verdict: **APPROVED** — class N1, zero tolerance on the *recovered bytes*, not on the FFT-domain" | **APPROVED (N1)** | **APPROVED (N1)** — closed; covered by `PARITY.md` §1.3 N1 carve-out |
| **D3** | `:110` "### D3 — `ReedSolomonECC::decode` (Rust) has a silent-fallback 'trailing partial block' path that Python's … `ecc_decode` does not have — **UNDOCUMENTED-DEVIATION (severe)**"; verdict `:155-174` | Initially **UNDOCUMENTED-DEVIATION (severe)**; verdict `:155` says "substantive semantics are **APPROVED and documented** by N2 … **and by** the fact that … both **reject** when zlib cannot decompress"; `:171-174` "This is an **undocumented, intentional, load-bearing divergence** … **only** file:line … two paths can produce *different* `Ok` results for identical input" | **OPEN** — verdict is split: reject-semantics covered by N2, but the Rust `Err(_)` silent-fallback arm has no Python counterpart and no `decisions.md` entry. `status-s25:76` and `latest-state-s26:248` both record D3 as **OPEN** (separate from D3-ECC) |
| **D3-ECC** (referenced, not a distinct heading in this file) | `:238-240` "Verdict: D3 is the only Rust silent-fallback that has no Python counterpart." + restatement at `:229-236` | Restatement of D3, not a new line | **OPEN, blocks C16** (`latest-state-s26:248`: "D3-ECC — fallback vs native `ecc_decode` | OPEN, blocks C16") |
| **D4** | `:178` "### D4 — …silent substitution `_rs_decode` when the `reedsolo` import fails — **UNDOCUMENTED-DEVIATION (severe, load-bearing)**"; verdict `:213-240` | Verdict **rescinds** the deviation finding: "D4 rescinded (pre-H8) — the H8 diff applied; the current code has no `reedsolo` `except ImportError` on the codec path" (`:238-240`) | **Rescinded / corrected** (no shipped divergence); but the *historical* pre-H8 claim remains **unverified** — status-s25:78: "Ground the historical claim in source/commit or withdraw it" |
| **D5** | `:242` heading + fragment `:244` (file truncates here) | **UNDOCUMENTED-DEVIATION (intentional, `plans/phase5-exit-criteria` does not forbid it)** — heading only, **body missing (truncated)** | **UNCLASSIFIED / UNFINISHED** — no verdict in the file; needs user/supervisor scope declaration (harness-only vs shipped) plus matched evidence (`status-s25:79`, `latest-state-s26:244-245`) |

### D4 verdict text (exact)
- `:213-214`: "Correcting myself: **the *pre-H8* `memdio_rs/__init__.py` (R3-era) silently fell
  back `reedsolo.encode -> _rs_encode` on `ImportError`. The current shipped file … uses the
  hand-rolled GF(2⁸) encoder unconditionally …"
- `:222-226`: "ECC encode/decode: **Python and Rust are byte-identical** via the hand-rolled GF(2⁸)
  polynomial + generator `0x11d` + roots `α^0..α^31` + 223/255 RS chunk. **APPROVED** under A5 …
  Any claim of an 'ECC except-ImportError silent fallback' in the current code is a **PRE-H8**
  artifact, not a shipped path."
- `:238-240` (D4 verdict, shared with D3 restatement): "**Verdict: D3 is the only Rust
  silent-fallback that has no Python counterpart. D4 rescinded (pre-H8) — the H8 diff applied;
  the current code has no `reedsolo` `except ImportError` on the codec path.**"

## 4. Items unaddressed by existing `plans/work-p5-c16-*` reports

`plans/work-p5-latest-state-s26.md` B7 and the `work-p5-c16-status-s25` register (lines 70–79)
track every item. Against those, the genuinely unaddressed pieces (no plan has closed or fully
handled them) are:

1. **D1 record reconciliation** — retraction is written, but the **primary file's §2 status
   table still labels D1 `UNDOCUMENTED-DEVIATION`** (`c16-divergence-review.md:28-34` status
   legend + `:38` heading). No `work-p5-c16-*` report has yet edited/reconciled that file
   (it is intentionally preserved byte-exact, truncated, sha256 `f8c77bdc…c1da`; the canonical
   fix lives in a *companion* document, not this evidence file). Status: **OPEN**.
2. **D3** — the Rust silent-fallback `Err(_)` arm has **no Python counterpart and no
   `decisions.md` entry**; split verdict (`:155` APPROVED/N2 vs `:171-174` UNDOCUMENTED). No
   `work-p5-c16-*` plan has produced the authorized scope decision or the CRC-coverage/
   same-input-corrupt-partial example `status-s25:76` requires. Status: **OPEN, blocks C16**.
3. **D5** — no D5 analysis/verdict exists *in the evidence file* (truncated at the heading,
   `:242-244`) **and** no user/supervisor scope declaration has been recorded. Status:
   **UNCLASSIFIED / UNFINISHED**.
4. **D4 historical claim** — the *pre-H8* silent-substitution claim is rescinded as a shipped
   path but the **historical allegation is unverified**; no plan cites a source/commit to ground
   it or formally withdraws it (`status-s25:78`). Status: **OPEN (ground-or-withdraw)**.

**Addressed/closed** (no further action shown as open in any `work-p5-c16-*`):
- **D2** — APPROVED (N1), closed.
- **D1′** — self-classified non-divergence, folded into D1 reconciliation.
- **D4** shipped-path claim — rescinded/corrected (only the historical grounding remains open, item 4 above).

## 5. Bottom line

- The **D1** retraction is present and unambiguous at `:71` ("I RETRACT this as a
  'data-format divergence.' The pipeline is **identical**"), reprised as non-divergence in **D1′**
  at `:76`.
- The register's *internal* record is inconsistent: heading `:38` and the §2 legend still give
  D1 the **UNDOCUMENTED-DEVIATION** label even though the body retracts it; this is the
  reconciliation that `work-p5-c16-status-s25.md:74` and `work-p5-c16-latest-state-s26.md:246-249`
  keep open.
- Deviations **still open / unaddressed** by the plan set: **D1** (record reconciliation), **D3**
  (Rust silent-fallback arm), **D4** (historical claim grounding), **D5** (no verdict/scope).
- Deviations **closed**: **D1′**, **D2**, and the **D4 shipped-path** claim.
- **Two genuine open blockers** tied to a *stale in-file D1 label and D3/D5*: D1's retraction
  in-body (`:71`) is the correct disposition; the in-file label is the outstanding bookkeeping.

*No evidence was modified. Read-only audit.*