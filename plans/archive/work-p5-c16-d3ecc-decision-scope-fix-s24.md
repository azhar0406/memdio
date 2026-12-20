# P5 C16 — D3-ECC decision boundary: neutral scope, FIX (s24)

**Task:** resolve the four required changes in
`plans/review-work-p5-c16-d3ecc-decision-scope-s24.md` (CHANGES_REQUESTED) on
`plans/work-p5-c16-d3ecc-decision-scope-s24.md`: correct D3 control flow, distinguish
demonstrated clean helper divergence from full-frame uncertainty, restore complete
conditional governance/evidence scope, and preserve the original truncated evidence and
qualify the options approval. This file supersedes the earlier scope note where they differ.

**Mode:** READ-ONLY. Only this fix file was written. No source, test, evidence,
`decisions.md`, plan, config, Git, network, benchmark or build action was performed.

**Capture:** 2026-12-17T10:22Z · branch `phase5-parity` ·
HEAD `97c5c8ca6181d8ee9cc3cec29737414a9c9d7f57` (shared worktree) · Debian GNU/Linux 12,
x86_64. Line references were re-read live for this fix. This is a neutral scope catalogue,
not a decision: no option is chosen, ranked, endorsed or pre-authorized. C16 remains
**PENDING/BLOCKED**.

**Naming:** O1 = Option A (code fix / align implementation), O2 = Option B (explicit
user-approved ruling / exception), Option C = defer with re-check gate. A fourth distinct
possible resolution — a **reviewed finding of no divergence** — is restored in §5 alongside
O1/O2/defer; O1/O2 are not exhaustive for C16.

---

## 0. Review required changes → disposition and corrections

| Review RC | Required outcome | Where addressed | Status |
|---|---|---|---|
| **RC1** — correct D3 control flow | State that Rust `decode_bytes_with_header` checks payload CRC before ECC and then uses `ecc.unwrap_or_else(\|_\| payload.to_vec())`; it does **not** reject an ECC `Err` via `None`. The partial-block `Err` arm keeps the data prefix and returns `Ok`; Python also checks payload CRC first. Reframe same-input outcomes and N1/N2 classification as open; do not call a CRC-valid frame CRC-rejected or infer confirmed divergence from a hypothetical | §6.1, §2, §7 | **Addressed** |
| **RC2** — distinguish clean helper divergence from full-frame uncertainty | Present the installed-pair 37-byte **clean** partial codeword result (`37` vs `5` bytes) as a demonstrated public-helper divergence; withdraw "only corrupt input exposes the behavior"; keep clean full-frame examples hiding it; do not claim corrupt full-frame behavior is demonstrated without CRC-valid same-input end-to-end evidence; retain the unbound binary/source provenance limit for every frozen-source claim | §1.2, §2, §6.1, §7 | **Addressed** |
| **RC3** — complete, conditional governance and evidence scope | Restore reviewed no-divergence finding as a separate possible resolution alongside O1, O2 and defer; do not present O1/O2 as exhaustive; exceptions require explicit user approval, not a preauthorized entry; qualify O1 tests/source-matched build as path-specific evidence; use the complete cited matrix (including 31, 256 and 500), not only eleven values; keep D1 reconciliation and other unresolved items in closure assessment | §2, §3, §5, §7, §8 | **Addressed** |
| **RC4** — preserve original evidence and qualify approval | Deferral must not direct writing the truncated primary evidence file; the approved completion plan preserves it byte-exact and uses a separately authorized companion; options review identifies a 134-line version while current options file has 206 lines (205 newline-terminated + unterminated L206), so do not claim that approval establishes all current bytes without version binding | §4, §7, §8 | **Addressed** |

**Withdrawn or corrected statements from the earlier scope note:**

- Withdrawn: "Rust caller `decode_bytes_with_header` … rejects via `None`" for an ECC
  partial-block `Err`. The caller checks CRC first, then falls back to raw payload on ECC
  `Err`; it does not return `None` for that Err. The partial-block `Err` arm itself returns
  the data prefix and `Ok`.
- Withdrawn: "only corrupt input exposes the behavior." The clean 37-byte partial codeword
  exposes the public helper divergence (37 vs 5 bytes); clean full-frame examples hide it.
- Withdrawn: treating O1/O2 as the only possible resolutions for C16.
- Withdrawn: "record the demonstrated divergence in the C16 evidence file" as a direction to
  write the truncated primary file. The primary file is preserved byte-exact; any companion
  requires separate authorization.
- Withdrawn: relying on the 134-line options review approval as covering all current bytes
  of the 206-line options file without version binding.
- Corrected: the cited regression matrix has **14** rows (0, 1, 31, 32, 33, 222, 223, 224,
  254, 255, 256, 446, 447, 500), not eleven rows; the earlier list omitted 31, 256 and 500.
- Corrected: the earlier scope note's D3, D3-ECC and provenance statements were materially
  wrong and are corrected here.

---

## 1. The decision object and evidence limits

### 1.1 What is being decided

Sources: current `work-p5-c16-decision-options-s24.md:14–42` (problem),
`work-p5-c16-deviation-disposition-fix-s24.md:29–126,201–209`, and live source
`memdio_rs/__init__.py:163–178`, `memdio-rs/src/lib.rs:160–198`.

The public `ecc_decode` name is exported by both backends via `memdio_rs/_loader.py`. The
installed-pair and source-level issues have two dimensions:

- **Partial-codeword length:** fallback `ecc_decode` loops `block[:RS_DATA_SIZE]` (`223`)
  and appends a trailing short block; for a short final block it returns `block[:223]`
  rather than `block[:len(block)-RS_NSYM]`. Constants `RS_DATA_SIZE=223`, `RS_NSYM=32` at
  `memdio_rs/__init__.py:56–57`. It is correct only when every block is full (input length
  a multiple of 223).
- **Error-correction semantics:** the installed native `.so` corrects errors up to the RS
  capacity; fallback is strip-only (`memdio_rs/__init__.py:163–178`).
- **Public surface:** `memdio_rs/_loader.py:48–102,92–95` exposes `ecc_encode`/`ecc_decode`
  for both backends under the same names; this is a shipped public-surface finding, not an
  internal helper detail.

These are distinct from **D3** (the corrupt trailing-partial-block `Err`/caller path) and
**D5** (native-vs-Python export/API asymmetry). Disposition fix `:201–210` records D3-ECC
as **OPEN, blocks C16**; D3 remains open; D5 remains an API-surface asymmetry pending
scope/evidence.

### 1.2 Demonstrated clean helper divergence vs full-frame/source limits

**Demonstrated on the installed pair (clean input, no corruption):**

- From `work-p5-c16-deviation-disposition-fix-s24.md:29–126` and
  `review-p5-c16-deviation-disposition-s24.md:7`: `code = py.ecc_encode(b"hello")` produces
  **37 bytes** (5 data + 32 parity; a valid partial codeword). Fallback
  `py.ecc_decode(code)` returns all **37 bytes**; installed native
  `nat.ecc_decode(code)` returns **`b'hello'` (5 bytes)**. **No corruption is involved.**
- Boundary matrix (`work-p5-c16-deviation-disposition-fix-s24.md:64–87`) has **14 rows**:
  message lengths **0, 1, 31, 32, 33, 222, 223, 224, 254, 255, 256, 446, 447, 500**
  (`encoded` and fallback/native lengths as recorded there). `py.ecc_encode` and
  `nat.ecc_encode` produced identical bytes in every row. Fallback is wrong for any short
  final block; native strips correctly at every length. The earlier eleven-value list in
  the scope note omitted 31, 256 and 500.
- Installed-pair corruption cases (`:89–98`, 255-byte block / 223-byte message): flipped
  data byte — native corrects, fallback strip-only returns corrupted prefix; one or ten
  flipped parity bytes — native corrects, fallback returns data prefix. This shows
  correction-semantics difference on the installed pair, but is not end-to-end full-frame
  evidence.
- Installed-pair clean full-frame examples (`:100–108`): for `"hello"`,
  `"memdio parity 123"`, `"café ☕ 123"`, `py.encode` and `nat.encode` produced
  byte-identical signals (55,680 / 67,200 / 63,360 samples) and cross-decodes returned the
  text. **Clean full-frame examples hide the helper divergence** because fallback zlib
  decoding tolerates trailing parity bytes.
- **Do not claim corrupt full-frame behavior is demonstrated.** The reviewed record states
  that with a corrupted data byte the fallback's frame CRC path rejects while native repairs,
  but there is no CRC-valid same-input end-to-end evidence establishing the full-frame
  `Ok`/`None` (and zlib-stage) outcome. Treat full-frame corrupt behavior as an **open
  uncertainty** until such evidence exists.

**Provenance limit (applies to every claim about the frozen source):** the tested native
binary is `memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, 9,188,200 B, sha256
`d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, mtime
2026-12-17T07:47:33Z, `extension_version()` `0.1.0`, under `.venv/bin/python` Python 3.11.2.
It has no hermetic build record tying it to the frozen commit (`dfdef82e`); it predates that
commit and was C12-rebuilt. No source-matched rebuild has been run. The probe demonstrates
**the installed pair only**; attributing it to the frozen source requires a source-matched
rebuild and repeated probe with the new `.so` hash. This limitation is carried into every
option and closure claim below.

---

## 2. O1 — Align implementation (code fix) — scope, consequences, evidence, owner

References are current `work-p5-c16-decision-options-s24.md` unless noted; O1 = Option A.

| Aspect | Exact scope / content | Line refs |
|---|---|---|
| **Scope** | Modify fallback `ecc_decode` to strip correctly on short blocks (`block[:len(block)-RS_NSYM]` for final partial block) | `:46–49` |
| **Decision required** | Whether the fallback also corrects errors or remains strip-only — this changes the documented contract | `:51–52` |
| **Consequences** | Corrects the clean partial-codeword length discrepancy on the tested pair | `:55` |
| | If strip-only: residual documented contract difference (native corrects, fallback does not) still needs a further fix or an explicit user-approved exception/ruling; N2 does not approve a valid-input length/response difference | `:56–58` |
| | If both correct: re-verify same-input boundary/rejection behavior; do not assume the Rust caller rejects an ECC `Err` via `None` — see §6.1 | `:59–61` |
| | Regression matrix has 14 rows: **0/1/31/32/33/222/223/224/254/255/256/446/447/500**; this is **path-specific acceptance evidence**, not the whole C16 closure | `:62–63`; matrix at disposition fix `:64–87` |
| | Post-fix: source-matched rebuild needed before attributing green state to frozen source (same-block parity evidence) | `:64–65` |
| **Evidence needed for C16 PASS via this path** | Fallback code change (sha256 before/after) — path-specific | `:68` |
| | Full 14-row matrix all green — path-specific | `:69` |
| | §1.4 corruption cases aligned (both correct, or divergence explicitly ruled) | `:70` |
| | Source-matched rebuild (new `.so` hash, source commit) + probe | `:71` |
| | `cargo test --locked` exit 0 (native side unchanged) | `:72` |
| **Owner / decision-maker** | The strip-only-vs-correct contract decision is for the **user** (`user-brief:15`); implementation by a developer; no exception is created by O1 | `:51–52`; `user-brief:11–17` |

**Qualification:** O1's tests, rebuild and probe are evidence for the O1 path; they do not by
themselves establish D3, D4, D5, D1 reconciliation, or C16 PASS. The full cited matrix
includes 31, 256 and 500 (14 rows), not only the eleven rows repeated in the earlier draft.

---

## 3. O2 — Explicit acceptance (user ruling / exception) — scope, consequences, evidence, owner

References are current `work-p5-c16-decision-options-s24.md` unless noted; O2 = Option B.

| Aspect | Exact scope / content | Line refs |
|---|---|---|
| **Scope** | User explicitly approves a new `decisions.md` exception entry (E7/E8 are illustrative names only; no entry exists) recording fallback `ecc_decode` strip-only/no-correction and partial-codeword length behavior as an accepted documented divergence | `:76–81` |
| **Consequences** | No code change to fallback | `:84` |
| | Entry must state: (a) specific behavioral difference, (b) shipped under same public name, (c) user-approved exception not a bug, (d) N1/N2 scope context | `:85–88` |
| | D3/D3-ECC/D4/D5 remain separate open items unless the ruling expressly covers them with evidence | `:89–90` |
| | §1.3 14-row matrix becomes the documented behavior benchmark/specification (including 31, 256, 500), not a test to green | `:91–92` |
| **Evidence needed for C16 PASS with exception** | New `decisions.md` entry (exact text, vote id, timestamp) — explicit user approval | `:95` |
| | 14-row §1.3 matrix recorded as accepted specification | `:96` |
| | Three shipped paths checked (no silent substitution) | `:97` |
| | D3/D5 dispositions stated in same ruling or referenced; source-matched limits recorded | `:98` |
| **Owner / decision-maker** | **Explicit user vote required** — "cannot be decided by the implementer or supervisor unilaterally" | `:100–101`; `user-brief:23` |

**Authorization caveat:** no E7/E8 entry exists; `decisions.md:127` (`v1797096405`) and
`:144/:155` (`v1797096661`, Ruling A = full byte parity, no exception for H7/H8) are the
recorded rulings. O2 requires a new, separately authorized **explicit user approval** — it
is not pre-approved, not created by this note, and not a preauthorized entry. An exception
requires explicit user approval, never implementer/supervisor self-approval.

---

## 4. Option C — Defer with re-check gate (no decision now)

References are current `work-p5-c16-decision-options-s24.md:105–122`; preservation rules
from `work-p5-c16-completion-plan-s24.md:1–20,32–45,147–150,252–264` and
`work-p5-c16-truncation-repair-plan-fix2-s24.md` §1.1–1.3.

- **Scope:** no option chosen or action taken now; record the open items and set the
  re-open gate (`:107–108`) via a separately authorized companion if an evidence record is
  wanted (never in the primary file). **Do not write or edit
  `phase5-results/c16-divergence-review.md`.** That primary evidence file is truncated and
  pinned byte-exact: **15,496 bytes**, 243 newline-terminated lines + unterminated L244
  (244 lines; `wc -l` 243), sha256
  `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, last byte `[`, clean
  at capture. The approved completion plan requires a **separate companion** (recommended
  `phase5-results/c16-divergence-review-completion-s24.md`) that cites the pinned original
  and supersedes only its register/conclusion; no companion exists at capture and writing it
  requires its own **explicit authorization**. This scope note and deferral do not authorize
  any write to either file.
- **Consequences:** C16 stays **PENDING** (not FAIL/PASS) (`:111`); divergence documented,
  freeze intact (`:112`); a future task **authorized by the supervisor or user** must
  (1) run a fresh probe (source-matched `.so` rebuild first), the full 14-row matrix and
  corruption/full-frame same-input checks, (2) choose a resolution route (O1/O2/other
  authorized route, or reviewed no-divergence finding) without prejudice, and (3) record the
  outcome as a C16 closure (`:113–117`); deferral delays without deciding (`:117`).
- **Evidence to reopen:** fresh probe on current tree with source-matched `.so` rebuild
  first (`:120`); complete §1.3/§1.4 matrix/corruption/full-frame results at that tree state
  (`:121`); chosen route and implementation/evidence (`:122`).
- **Owner of future re-open task:** supervisor or user (`:113`).

---

## 5. Separate possible resolution — reviewed finding of no divergence

This restores the second resolution path recorded in
`work-p5-c16-completion-plan-s24.md:194–207` (and crosscheck RC2 at
`review-p5-c16-crosscheck-s24.md`): alongside O1, O2 and defer, a **reviewed finding of no
divergence** is a distinct possible resolution where supported. **O1/O2 are not exhaustive
for C16 and no route is selected or ranked here.**

- **What it requires:** an independent reviewer demonstrates with cited paths, reachability
  analysis and evidence that the contested item is not a shipped divergence (examples from
  the plan: the caller path is unreachable with a CRC-valid corrupt final partial block; or
  a helper/export difference is not part of a shipped path). For D3-ECC this must address the
  **demonstrated clean installed-pair public-helper divergence** (§1.2), not merely repeat
  that clean full-frame examples hide it; and any frozen-source claim still requires
  source-matched evidence. For D5, evidence of export/caller scope is required.
- **Status:** only a reviewed finding with its evidence can support a no-divergence
  disposition; this note does not make that finding and does not pre-authorize it.
- **Interaction with other items:** a finding for one deviation does not resolve D1
  reconciliation or other independent items; the closure assessment remains conditional and
  itemised (§7). No exception is created by this path.

---

## 6. Adjacent boundaries that constrain the D3-ECC decision (corrected)

### 6.1 D3 — corrupt trailing-partial-block path (corrected control flow)

Source verified live at capture: `memdio-rs/src/lib.rs:160–198,541–557`;
`memdio_rs/__init__.py:163–178,353–373`; `PARITY.md:42–43`.

- **Rust `ReedSolomonECC::decode`** (`lib.rs:160–198`): full blocks (≥ 255 bytes) call
  `gf.decode_block`; failure propagates as `InvalidData`. A trailing partial block
  (`> nsym`, `< 255`) calls `decode_block`; on `Ok` it keeps
  `corrected[..block.len()-nsym]`, and on `Err` it keeps `block[..block.len()-nsym]`
  verbatim and breaks, so the partial-block `Err` arm returns data prefix and overall
  `Ok` — it does not reject via `None`.
- **Rust caller `decode_bytes_with_header`** (`lib.rs:541–557`): parse header → length check
  (`data.len() < HEADER_SIZE + payload_len` → `None`) → **payload CRC check**
  `if crc32(payload) != expected_crc { return None; }` → `let ecc =
  ReedSolomonECC::new().decode(payload);` → `let compressed =
  ecc.unwrap_or_else(|_| payload.to_vec());` → `zlib_decompress(&compressed).ok()?` →
  `String::from_utf8(decompressed).ok()`. **It does not reject an ECC `Err` via `None`**; on
  an ECC `Err` returned by `decode`, it falls back to the raw payload and continues to
  zlib/UTF-8. (The partial-block `Err` arm above already returns `Ok`; a full-block error
  can produce the caller's fallback path.)
- **Python caller `decode`** (`memdio_rs/__init__.py:353–373`): header → length check →
  **payload CRC check** (`if crc32(payload) != expected_crc: return None`) → `payload =
  ecc_decode(payload)` (no error path) → `zlib.decompress(payload).decode("utf-8")` inside
  try/except returning `None`. Both stacks check payload CRC **before** ECC.
- **Open question (D3):** for a same-input **CRC-valid** frame whose final RS block is a
  short corrupt block, do the two stacks return the same bytes/`Ok(String)`/`None`? A
  CRC-valid frame passes the payload CRC guard in **both** stacks; do **not** describe it as
  rejected by CRC. Whether it reaches different output depends on the post-CRC ECC helper/
  fallback and conditional zlib/UTF-8, and no valid same-input example establishes it.
  A frame whose payload CRC mismatches is rejected at the same CRC stage in both, but that
  is not a CRC-valid frame and does not prove the CRC-valid case. **D3 and its N1/N2
  classification remain open**; do not infer a confirmed divergence (or equality) from a
  hypothetical.
- **Decision requirements:** (i) CRC scope check for the full-frame path (including whether
  any construct can be CRC-valid with a corrupt final partial block), (ii) a valid
  same-input CRC-valid example, (iii) classification against `PARITY.md:42` (N1) and `:43`
  (N2: same-stage accept/reject; when both accept, identical output bytes). D1/D3/D3-ECC/
  D4/D5 are independently resolvable; this note does not resolve D3.

### 6.2 D5 — export/surface asymmetry (scope unchanged, conditional)

References `work-p5-c16-decision-options-s24.md:156–180` and disposition fix `:183–200`.
Native `encode_to_signal_py`/`decode_from_signal_py` are PyO3-registered
(`lib.rs:717–718`); `mc3m_bytes_to_slots`/`mc3m_slots_to_bytes` are Rust `pub` helpers, not
PyO3-registered (`multichannel.rs:582,600`; re-export `lib.rs:42`); Python counterparts are
`memdio/core/multichannel.py:161–186,188–190`. Existing cross-language tests are
definitions; no executed run is cited. D5 is out of C16 only if a supervisor/user declares
the names harness-only with evidence (N3); if shipped public API, equivalence evidence on
boundary inputs or a documented scope decision is required. The owner of the scope
declaration is the user/supervisor (`:178–180`); this note does not declare it.

---

## 7. Closure assessment: what must be true for C16 PASS (preconditions, not a recommendation)

`work-p5-c16-decision-options-s24.md:184–198` and completion plan `:184–207,268–280`, with
the corrections above:

1. **D1 reconciliation (separate unresolved item):** record the D1 retraction and its
   residual scope — retraction supports "no framing divergence", not exhaustive byte
   equivalence (the three-text full-frame probe is a sample); reconcile the C16 review/
   crosscheck rows and manual inventory before removing D1 from the active count; do not
   direct a global "no code change" conclusion (`work-p5-c16-deviation-disposition-fix-s24.md:169–179`).
2. **D3:** valid same-input **CRC-valid** example + CRC-scope check + N1/N2 classification
   recorded, or a reviewed finding of no divergence supported by evidence; keep open until
   then.
3. **D3-ECC:** resolved by one of the distinct governance paths — O1 fix + full path-specific
   evidence (including 14-row matrix and source-matched rebuild), O2 explicit user-approved
   exception, or a reviewed finding of no divergence where supported; defer keeps C16
   pending and is not a resolution. O1/O2 are not exhaustive.
4. **D4:** historical silent-substitution claim grounded in source/commit or dropped;
   shipped paths confirmed with no silent substitution; closure of that specific allegation
   does not close D3-ECC (`work-p5-c16-deviation-disposition-fix-s24.md:130–165`).
5. **D5:** export/caller scope declared by the proper owner + evidence matched to that scope.
6. **Evidence register / bookkeeping:** the truncated primary review remains preserved;
   §A–§H completion (separately authorized companion) is required before its register can
   score C16; H8/E2 ledger stale text is a separate bookkeeping item (recommendation only,
   editing requires its own authorization) and must not drive the parity conclusion
   (`work-p5-c16-completion-plan-s24.md:147–207`; `plans/phase5-exception-ledger.md`).

Only when all applicable items are resolved through an authorized route may C16 be recorded
PASS; until then it remains **PENDING/BLOCKED**. O1's tests/build, O2's exception, a deferral,
or a reviewed no-divergence finding are path- or item-specific evidence; none alone
establishes all C16 conditions.

---

## 8. Approval and primary-evidence qualifications

- **Options approval is version-scoped:** `review-p5-c16-decision-options-s24.md:3–4`
  records **APPROVED** for "`plans/work-p5-c16-decision-options-s24.md` (134 L)". The
  current file is **206 lines** (205 newline-terminated + unterminated L206; `wc -l` = 205;
  9,079 B) at capture. The review approval therefore cannot establish all current bytes or
  later-added content without version binding; the verified points in that review apply to
  the reviewed 134-line version. Current lines cited in this fix were live-read for
  inspection only and are not represented as blanket-approved. Any reliance on current
  content requires version binding or re-review; the neutral mapping and stated limits are
  retained only to the extent supported by the live review of current lines.
- **Original truncated evidence is preserved byte-exact:** `phase5-results/c16-divergence-review.md`
  remains 15,496 bytes, 243 newline-terminated lines + unterminated L244 (last byte `[`),
  sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, clean. Deferral
  or any scope note must not direct writing it. The approved completion plan uses a separate
  companion (`phase5-results/c16-divergence-review-completion-s24.md` recommended), which
  does not exist at capture and requires separate explicit authorization; writing it is not
  authorized by this fix, the options draft, or the completion plan.

---

## 9. Neutrality / conclusion

This is a **neutral scope catalogue**, corrected under review. O1 (code fix), O2 (explicit
user-approved ruling/exception), Option C (defer with re-check gate) and the separate
reviewed no-divergence finding (§5) are presented with their conditions, evidence and
owners; **no option is recommended, chosen, ranked, or pre-authorized**. Exceptions require
explicit user approval and none exists. The truncated primary evidence file is preserved
byte-exact and no writing of it is directed. C16 stays **PENDING/BLOCKED**; D3-ECC remains
open as recorded at disposition fix `:207`, with the clean installed-pair helper divergence
demonstrated and source-matched attribution still unbound. Read-only; no benchmark or
mutation; only this fix file was written.
