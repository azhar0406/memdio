# P5 C16 user decision brief — O1/O2 and D3/D4/D5 (neutral, live-verified) — s26

**Task:** verify and complete the neutral C16 user decision brief for the O1/O2 paths and
D3/D4/D5 with exact live citations; do not select an option.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, decision, evidence,
review, ledger, brief or checklist file was edited; no file was moved or deleted; no Git-mutating
command was run; no build, test, probe, benchmark or network call was run.
**Capture:** **2026-12-17T12:57:22Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) · Debian GNU/Linux 12, x86_64.
**Pre-existing worktree state:** `git status --short` shows ` M status.md` (not touched by this
task) plus existing untracked plan files. The files cited below are clean at this HEAD.

**Neutrality:** this brief selects **no** route, ranks no option, recommends no outcome, creates
no exception, and is not a user vote or an authorization. **C16 remains PENDING/BLOCKED** at
capture; no C16 decision or exception entry exists. Nothing below changes that.

---

## 0. Which documents carry the facts

| Document | Live state at capture | Authority / limit |
|---|---|---|
| `plans/work-p5-c16-user-brief-s24.md` | 52 lines, 3,218 B, sha256 `442bf34d…c098`, tracked | Original brief. Review `plans/review-work-p5-c16-user-brief-s24.md` (19 lines, 2,648 B, sha256 `4b026fab…9bcd4`) is **CHANGES_REQUESTED** with four RCs: D3 Rust flow wrong; blocking set incomplete; C5 dependency inverted; O1/O2 presented as exhaustive. Superseded by the FIX and this brief where they differ. |
| `plans/work-p5-c16-user-brief-fix-s24.md` | 88 lines, 4,999 B, sha256 `7ef6b170…38c0`, tracked | FIX addressing all four RCs (`:14–36` D3, `:38–52` blocking set, `:54–63` C5 relation, `:65–76` non-binary options). Its neutral O1/O2 descriptions and D5 declaration requirement stand. |
| `plans/work-p5-c16-user-brief-status-s25.md` | 121 lines, 7,978 B, sha256 `0a46e11b…b8d`, untracked | Session-25 fact refresh; reproduces the FIX against live files at `e1b9066` (only drift noted: verify-prep `:555` grep note vs live `:554`). |
| `plans/work-p5-c16-deviation-disposition-fix-s24.md` | 228 lines, sha256 `2776bf0d…03fd`, tracked | Corrected deviation disposition; records the demonstrated ECC divergence, D4 correction, D1/D5 scope, and status rows `:203–210`. Not an approval or exception. |
| `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md` | 351 lines, 25,560 B, sha256 `67eb4d78…4abe`, tracked | **APPROVED** by `plans/review-work-p5-c16-d3ecc-decision-scope-fix-s24.md` (15 lines, sha256 `bcdd0e7f…11e7`). Neutral scope catalogue for O1/O2/Option C/no-divergence and corrected D3/D5 boundaries. Supersedes the earlier scope note where they differ. |
| `plans/work-p5-c16-decision-options-s24.md` | 9,079 B, 205 newline-terminated lines + unterminated content line L206, sha256 `e992df46…2b1`, tracked | Live option descriptions. Review `plans/review-p5-c16-decision-options-s24.md` is **APPROVED** but version-scoped to a **134-line** version; live file is 206 content lines (version-binding gap recorded in the approved scope fix `:322–330`). Live lines below are verified citations, not a claim that the 134-line approval covers every current byte. |
| `plans/work-p5-c16-decision-options-note-s24.md` | 59 lines, 3,643 B, sha256 `fd3ebcde…93bd`, tracked | Neutral O1/O2 summary; does not select or rule. |
| `plans/work-p5-c16-status-s25.md` | 113 lines, 8,156 B, sha256 `64e8596c…d2fc`, untracked | Session-25 C16 status refresh; C16 **PENDING/BLOCKED**. |

**Verification notes on older/superseded text (do not cite as current behavior):**

- `plans/work-p5-c16-decision-options-s24.md:130–136` still states that Rust's caller
  "rejects via `None`" for a partial-block error. That statement is **superseded** by the
  corrected control flow in the approved scope fix `:233–270` and the live source below.
- The truncated primary review `phase5-results/c16-divergence-review.md` contains pre-correction
  D3/D4 prose (`:110–176`, `:178–240`, including `memdia_rs` spellings); the corrected facts are
  in the disposition fix and approved scope fix, not in those lines.
- The earlier verify-prep note's grep anchor `:555` for `unwrap_or_else` is off by one; the live
  line is `memdio-rs/src/lib.rs:554`.

---

## 1. Current status and governing contract (live)

- **Criterion 16 contract:** `plans/phase5-exit-criteria.md:20`:
  "**No divergent shipped path or unapproved exception remains.** Proof: record manual
  code-path review and confirm every intentional deviation has an approved entry in
  `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**"
- **C16 status:** `phase5-results/INDEX.md:26` records
  `| 16 | No divergent shipped path / exception | c16-divergence-review.md | **PENDING** | ...`.
- **No C16 user decision exists:** `grep -nE '\bE7\b|\bE8\b' decisions.md` returns **0 hits** at
  capture. `decisions.md` ends with the Phase 5 C12 MSRV exception (unrelated to C16); no C16
  exception or option choice is recorded. No vote, option selection or exception is created here.
- **Primary evidence file is truncated and pinned:** `phase5-results/c16-divergence-review.md`
  is 15,496 B, 243 newline-terminated lines plus an unterminated final content line (L244; last
  byte `[`), sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, clean.
  It ends at the incomplete D5 heading (`:242`) and has no complete D5 analysis, final D1–D5
  register or overall verdict. Preserve it byte-exact; do not edit it.
- **Real dependency relationship (corrected):** C16 is a **Phase 5** exit criterion; Phase 6
  entry requires Phase 5 complete (`plans/phase-plan-r5.md:259`). C5 is a **Phase 6** audit-trail
  chunk with dependencies C1, C2, C3, C4 (`plans/phase6-execution-plan.md:173,177`) and DAG
  `C1 → C4`, `C2 → C4`, `C3 → C4`, `C4 → C5 → C6` (`:191`). There is **no C16 → C5** edge.
- **Other active C16 items:** D1 reconciliation (retraction recorded, records not reconciled),
  D3-ECC (demonstrated, open, blocks C16), D3 (open boundary), D4 (shipped-path allegation
  closable; historical claim unverified), D5 (unclassified API-surface asymmetry). They are
  independently resolvable; see `plans/work-p5-c16-deviation-disposition-fix-s24.md:203–210` and
  approved scope fix `:286–316`.

---

## 2. Governance paths for C16 — O1, O2 and the other non-exhaustive routes

**O1 and O2 are not exhaustive.** The approved scope fix `:19–22, :208–227` and the live options
draft `:105–122` also record Option C (defer with a re-check gate) and a separate reviewed finding
of no divergence. **No path is selected, ranked or pre-authorized here.**

### O1 — Align fallback implementation (code fix; Option A)

- **Exact scope:** modify the fallback `ecc_decode` in `memdio_rs/__init__.py:163–178`, which
  currently loops `block[:RS_DATA_SIZE]` and appends the tail (`:172–177`), to strip a short
  final block correctly as `block[:len(block)-RS_NSYM]`; constants `RS_DATA_SIZE = 223` and
  `RS_NSYM = 32` are at `memdio_rs/__init__.py:56–57`. Cites: options draft `:46–49`; approved
  scope fix `:132`.
- **User decision required:** whether the fallback also performs error correction or remains
  **strip-only** — this changes the documented contract. Cites: options draft `:51–52`; options
  note `:10–23`; approved scope fix `:133,144`.
- **Consequences:** corrects the clean partial-codeword length discrepancy (`:55`). If strip-only
  remains, the residual correction-capability difference still requires a further fix or an
  explicit user-approved exception/ruling; `N2` does not approve a valid-input length/response
  difference (`:56–61`; `PARITY.md:42–43`; disposition fix `:125–126`; scope fix `:135`). If
  both sides correct, re-verify same-input boundary/rejection behavior (see D3 below).
- **Path-specific evidence:** fallback code change before/after sha256; full 14-row boundary
  matrix (`work-p5-c16-deviation-disposition-fix-s24.md:68–83`, lengths 0, 1, 31, 32, 33, 222,
  223, 224, 254, 255, 256, 446, 447, 500) all green; corruption cases aligned (`:91–95`); a
  source-matched native rebuild (new `.so` hash, source commit) plus probe; `cargo test --locked`
  exit 0. Cites: options draft `:62–72`; approved scope fix `:137–148`. These are path-specific
  evidence; they do not by themselves establish D3, D4, D5, D1 reconciliation or C16 PASS.
- **Owner:** the strip-only-vs-correction contract decision is for the **user**; implementation
  is by a developer; O1 creates no exception. Cite: approved scope fix `:144`.

### O2 — Explicit user acceptance (exception; Option B)

- **Exact scope:** the user explicitly approves a new exception entry in `decisions.md` (`E7`/`E8`
  are illustrative names only; none exists) recording that fallback `ecc_decode` is strip-only /
  no correction and that the partial-codeword length behavior is accepted as a documented
  divergence. Cites: options draft `:76–81`; options note `:25–37`; approved scope fix `:158,169–173`.
- **Required content of the exception:** (a) the specific behavioral difference; (b) that it is
  shipped under the same public name via `memdio_rs/_loader.py:56–70,92–95`; (c) that it is a
  user-approved exception, not a bug; (d) the N1/N2 scope context. Cites: options draft `:85–88`;
  approved scope fix `:160`; loader lines verified live (native import names `:56–70`, fallback
  assignment `:83–102`, including `ecc_decode` at `:94`).
- **Consequences / evidence:** no fallback code change for the accepted behavior (`:84`); the
  14-row matrix becomes the documented behavior specification rather than a test to green
  (`:91–92`); D3/D3-ECC/D4/D5 remain separate open items unless the ruling expressly covers them
  with evidence (`:89–90`; scope fix `:161`). Evidence: new `decisions.md` entry with exact text,
  vote id and timestamp; the matrix recorded as the accepted specification; the shipped paths
  checked; D3/D5 dispositions stated or referenced; source-matched provenance limits recorded
  (`:95–98`; scope fix `:163–166`).
- **Governance requirement:** an **explicit user vote** is required; implementers or supervisors
  cannot approve it unilaterally (`:100–101`; options note `:35–37`; scope fix `:167,169–173`).
  No E7/E8 entry exists; O2 is not pre-approved.

### Option C — Keep C16 PENDING with a re-check gate

- **Scope:** choose nothing now; retain C16 PENDING and set a gate for re-opening. A future task
  authorized by the supervisor or user must: (1) run a fresh probe (source-matched `.so` rebuild
  first), the full 14-row matrix and corruption/full-frame same-input checks; (2) choose a
  resolution route without prejudice; (3) record the outcome as a C16 closure. Cites: options
  draft `:105–122`; approved scope fix `:177–204`; options note `:55–58`.
- **Consequence:** deferral delays the decision without prejudicing it and counts as neither O1
  nor O2 closure (`options draft :117`; `options note :57–58`). Any evidence companion must be
  separately authorized; do not write the pinned primary review (`scope fix :183–194`).

### Reviewed finding of no divergence (separate possible resolution)

- **What it requires:** an independent reviewer demonstrates with cited paths, reachability
  analysis and evidence that the contested item is not a shipped divergence; for D3-ECC this
  must address the demonstrated clean installed-pair public-helper divergence, not merely note
  that clean full-frame examples hide it; for D5 it requires export/caller scope evidence. Only
  a reviewed finding with its evidence can support a no-divergence disposition; no such finding
  is made or pre-authorized here. Cites: approved scope fix `:208–227, :299–302`.

---

## 3. D3-ECC — demonstrated public-helper divergence (OPEN; blocks C16)

This is distinct from D3 (the corrupt partial-block/caller boundary below).

- **Recorded probe (installed pair, clean input, no corruption):**
  `plans/work-p5-c16-deviation-disposition-fix-s24.md:51–62` records
  `code = py.ecc_encode(b"hello")` → 37 bytes (5 data + 32 parity; a valid partial codeword),
  Python fallback `py.ecc_decode(code)` → **37 bytes**, installed native
  `nat.ecc_decode(code)` → **5 bytes `b'hello'`** (captured output line `:57`: `37 37 5 b'hello'`).
  No corruption is involved. The 14-row boundary matrix is at `:64–87`; installed-pair
  corruption cases are at `:89–98`; clean full-frame examples that hide the helper divergence are
  at `:100–108`.
- **Live source cause:**
  - Fallback `memdio_rs/__init__.py:163–178`: loops `block = data[i : i + RS_DATA_SIZE + RS_NSYM]`
    (`:173`), extends `block[:RS_DATA_SIZE]` (`:174`), and if `i < len(data)` appends the
    remaining tail verbatim (`:176–177`). This is correct only when every block is full (input
    length a multiple of 223); for a short final block it returns `block[:223]` rather than
    `block[:len(block)-32]` (`disposition fix :110–116`). Constants at `memdio_rs/__init__.py:56–57`.
  - Native `memdio-rs/src/lib.rs:612–616` `ecc_decode_py` calls `ReedSolomonECC::new().decode(&data)`;
    `ReedSolomonECC::decode` is at `:160–198` and strips the 32-symbol parity per block (`:175`,
    `:185`, `:191`). It is registered as `ecc_decode` at `:704` (`m.add("ecc_decode", ...)` at
    `:703–704`).
  - Both paths expose the same public name: `memdio_rs/_loader.py:56–70` imports `ecc_decode`
    from `memdio_rs_native`, and `:83–102` assigns `ecc_decode = _py.ecc_decode` (`:94`).
- **Provenance limit:** the tested native `.so` is
  `memdio_rs_native.cpython-311-x86_64-linux-gnu.so`, 9,188,200 B, sha256
  `d70bd1e9227e1c050398c1ea9938e2d3c0696820b0fb47f3031f4668b8bfd6a5`, mtime
  2026-12-17T07:47:33Z, `extension_version()` `0.1.0`. It has no hermetic build record tying it
  to the frozen commit; it predates `dfdef82e` and was C12-rebuilt. No source-matched rebuild
  has been run. The probe demonstrates **the installed pair only**; attributing results to the
  frozen source requires a source-matched rebuild and repeated probe with the new `.so` hash.
  Cites: `disposition fix :31–47, :114–122`; approved scope fix `:114–122`.
- **Status:** `plans/work-p5-c16-deviation-disposition-fix-s24.md:207`:
  "**D3-ECC (new, demonstrated)** — **OPEN, blocks C16** — valid partial-codeword length
  divergence + correction-semantics divergence; fix or explicit ruling; source-matched rebuild
  before attributing to frozen source." Also options draft `:14–40`; approved scope fix `:83–122`.

---

## 4. D3 — corrupt trailing-partial-block boundary (OPEN; not the same as D3-ECC)

- **Live Rust control flow:**
  - `memdio-rs/src/lib.rs:160–198` `ReedSolomonECC::decode`: full blocks call
    `gf.decode_block` and propagate failure as `InvalidData` (`:167–172`). For a trailing partial
    block (`else`, `:177–195`), `Ok` keeps `corrected[..block.len() - self.nsym]` (`:182–186`) and
    `Err(_)` keeps `block[..block.len() - self.nsym]` verbatim (`:187–192`), then `break`; the
    function returns `Ok(out)` (`:197`). The partial-block `Err` arm does **not** reject via
    `None`.
  - Caller `memdio-rs/src/lib.rs:541–557` `decode_bytes_with_header`: parses header
    (`:542–545`), checks length (`:546–548`), checks **payload CRC first**
    (`if crc32(payload) != expected_crc { return None; }`, `:550–552`), then calls
    `ReedSolomonECC::new().decode(payload)` (`:553`) and
    `ecc.unwrap_or_else(|_| payload.to_vec())` (`:554`), then zlib-decompress (`:555`) and UTF-8
    (`:556`). It does **not** return `None` on an ECC `Err`; the fallback yields the raw payload.
  - Python caller `memdio_rs/__init__.py:353–373`: header (`:359–361`), length (`:363–364`),
    payload CRC check first (`:366–367`), then `payload = ecc_decode(payload)` (`:368`), then
    zlib/UTF-8 (`:370–372`). Both stacks check payload CRC before ECC.
- **Open question (not resolved here):** for a same-input **CRC-valid** frame whose final RS
  block is a short corrupt block, do the two stacks return the same bytes / `Ok(String)` / `None`?
  A CRC-mismatching frame is rejected at the same CRC stage in both stacks, but that is not a
  CRC-valid case. The exact behavior must be pinned with a valid same-input example, not inferred
  from a hypothetical. Cites: approved scope fix `:257–265`.
- **What resolution requires:** (i) a CRC-scope check for the full-frame path (including whether
  any construct can be CRC-valid with a corrupt final partial block); (ii) a valid same-input
  CRC-valid example; (iii) classification against `PARITY.md:42` (N1) and `PARITY.md:43` (N2:
  same accept/reject at the same stage; when both accept, identical output bytes). Cites:
  approved scope fix `:266–270, :296–298`; options draft `:143–152`.
- **Status:** `plans/work-p5-c16-deviation-disposition-fix-s24.md:206`:
  D3 (corrupt partial-block `Err` arm) — "Unchanged: same-surface confirmation still required;
  N2 is not approval." Keep open until the above evidence exists or a reviewed no-divergence
  finding is supported.
- **Superseded warning:** `plans/work-p5-c16-decision-options-s24.md:130–136` contains the old
  statement that Rust rejects the partial block via `Err`/`None`; use the approved scope fix
  `:233–270` and the live lines above instead.

---

## 5. D4 — historical silent-substitution claim (corrected; historical claim unverified)

- **Live shipped-path facts:**
  - `memdio/core/multichannel.py:139–154`: the current `except ImportError:` handler is at
    `:150` and is followed by `raise` at `:152` — **fail-loud**, not a silent substitution
    (`disposition fix :138`).
  - `memdio_rs/__init__.py:163–178` is a strip-only `ecc_decode` loop; there is **no `_rs_decode`
    symbol** in the live file (read-only grep returns no hits; `_rs_encode` exists at `:123`).
    `memdio/core/ecc.py:3,15,23` uses `reedsolo.RSCodec` unconditionally in the core ECC class.
  - The loader prefers native only on explicit opt-in plus self-check, otherwise imports the
    Python fallback (`memdio_rs/_loader.py:72–102`; not an exception to C16).
- **Historical primary-review claim:** `phase5-results/c16-divergence-review.md:178` asserts a
  pre-H8 silent fallback (`_rs_decode` on `ImportError`), while `:238–240` rescinds D4 as pre-H8.
  The corrected disposition states that the primary review's silent-substitution assertion was
  **not independently grounded in the review pass** (no commit or blob cited) and remains an
  **unverified historical claim**; before any C16 citation the owner must produce the historical
  source/commit or drop the sentence. Cites: `disposition fix :153–158`.
- **What is closable / what is not:** only the specific allegation "a shipped Python codec path
  silently substitutes a different codec on `ImportError`" is closable after the shipped paths
  are checked; any live silent substitution found later reopens it. **D4's closure does not
  close D3-ECC** (`disposition fix :160–165`). Status row `:208`: "Silent-substitution allegation
  closable for shipped paths; corrected facts recorded; historical claim unverified." Approved
  scope fix `:303–305` restates the requirement and says closure of that specific allegation does
  not close D3-ECC.

---

## 6. D5 — PyO3/export and API-surface asymmetry (scope declaration pending)

- **Live API surface (verified at `e1b9066`):**
  - Native PyO3 module registration is `memdio-rs/src/lib.rs:686–733`. Registered functions
    include `mc3m_encode_py` / `mc3m_decode_py` at `:712–713` (definitions `:782, :787`) and
    `encode_to_signal_py` / `decode_from_signal_py` at `:717–718` (definitions `:670, :678`).
    `ecc_encode`/`ecc_decode` are registered under the bare names at `:703–704`.
  - `mc3m_bytes_to_slots` is `pub fn` at `memdio-rs/src/multichannel.rs:582` and
    `mc3m_slots_to_bytes` at `:600`; both are re-exported by `memdio-rs/src/lib.rs:41–42` as Rust
    `pub` helpers, but are **not** registered as PyO3 functions in the `lib.rs:686–733` list.
  - Python counterparts are methods on `MultiChannelEncoder`: `_bytes_to_slots`
    (`memdio/core/multichannel.py:161–178`), `_slots_to_bytes` (`:180–186`), `encode` (`:188–190`),
    and `decode` (`:218`). Native-only PyO3 names (`encode_to_signal_py`, `decode_from_signal_py`,
    `mc3m_encode_py`, `mc3m_decode_py`) have no matching definitions in `memdio_rs/__init__.py`
    (live grep returns no hits), while `ecc_encode`/`ecc_decode` are exposed under the same names
    on both backends (`_loader.py:56–70,94`).
  - Cross-language tests are **definitions only**:
    `tests/test_rust_dsp_cross_language.py:461` (`test_full_mc3m_rust_encode_python_decode`),
    `:511` (`test_full_mc3m_long_multiblock_roundtrip`), and `:521`
    (`test_full_mc3m_native_binding_verified`). No currently executed run/output is cited.
    Cites: `disposition fix :183–197`.
- **What is needed:** a **user/supervisor declaration** whether the native-only exports are
  internal/harness utilities or shipped public API, plus evidence matching that declaration:
  if harness-only, record why the names are outside the shipped contract and preserve that
  boundary; if shipped public API, provide equivalence evidence on the boundary inputs (the
  14-row matrix applied to the export names) or an authorized documented scope decision, with a
  recorded run (definitions do not count). Cites: options draft `:156–180`; options note `:46–48`;
  `disposition fix :192–197,209`; approved scope fix `:272–282`.
- **Live citation caveat:** the options draft `:173` and approved scope fix `:280` refer to
  "N3 — harness-only"; live `PARITY.md:44` defines **N3** as "Loader opt-in / fallback
  selection", not harness-only. Do not rely on that label alone; any D5 declaration must state
  the classification and its basis explicitly.
- **Status:** `plans/work-p5-c16-deviation-disposition-fix-s24.md:209`: "Surface asymmetry;
  tests are definitions; equivalence/contract decision pending." Not yet classified; no scope
  declaration exists at capture.

---

## 7. Other C16 conditions (context; not O1/O2/D3/D4/D5 decisions)

- **D1 reconciliation (separate unresolved item):** the primary review retracts the
  "Rust `encode()` omits ECC/zlib" framing claim (`phase5-results/c16-divergence-review.md:38–76`,
  retraction at `:71–76`), which supports "no framing divergence", not exhaustive byte
  equivalence. The C16 review/crosscheck rows and manual inventory must be reconciled before D1
  is removed from the active count; do not direct a global "no code change" conclusion
  (`disposition fix :169–179`; status `:205`; approved scope fix `:291–295`).
- **D2:** approved (N1) with corrected FFT segment grid numbers; not an open decision
  (`plans/work-p5-c16-completion-plan-s24.md:65,91,96`; status s25 §4).
- **Evidence completion:** the truncated primary review still needs a separately authorized
  companion with §A–§H completion before its register can score C16; the companion does not
  exist at capture and writing it requires explicit authorization (`approved scope fix :307–311,
  :331–337`). No C16 PASS can be recorded until all applicable items are resolved through an
  authorized route (`approved scope fix :313–316`; `phase5-exit-criteria.md:20`).

---

## 8. What the user is asked to decide (no choice made here)

The open choices/declarations at capture are:

1. **Which C16 resolution route to take** — O1 (code fix), O2 (explicit user-approved exception),
   Option C (defer with re-check gate), or a reviewed finding of no divergence where supported.
   No option is selected or preferred by this brief.
2. **If O1:** approve the implementation direction and state whether fallback `ecc_decode` should
   also perform error correction or remain strip-only.
3. **If O2:** cast an explicit user vote approving the exception and its exact scope (no E7/E8
   entry exists yet; the scope must cover the documented difference, same public name, N1/N2
   context, and D3/D5 dispositions or references).
4. **D3:** provide or authorize the CRC-valid same-input example and CRC-scope check needed to
   classify the boundary under N1/N2; do not infer an outcome from the hypothetical.
5. **D4:** ground the historical silent-substitution claim in source/commit or withdraw it; the
   shipped paths currently show fail-loud handling and no live silent substitution.
6. **D5:** declare whether the native-only exports are harness-only or shipped public API, and
   supply evidence matching that declaration.

No user name, vote, date, exception text or E7/E8 entry has been invented or prefilled here.

---

## 9. Read-only verification commands (exact live anchors)

Run from the repository root; all are read-only and were used to check the citations above:

```bash
git rev-parse HEAD
sed -n '160,198p' memdio-rs/src/lib.rs        # RS decode partial Err arm, Ok(out)
sed -n '541,557p' memdio-rs/src/lib.rs        # caller: CRC :550-552, ECC :553, fallback :554
sed -n '163,178p' memdio_rs/__init__.py       # fallback ecc_decode strip loop
sed -n '139,154p' memdio/core/multichannel.py # D4 ImportError :150, raise :152
sed -n '686,733p;782,789p' memdio-rs/src/lib.rs # PyO3 registrations/defs
sed -n '582p;600p' memdio-rs/src/multichannel.rs # slot helpers (not PyO3 in list)
sed -n '41,42p' memdio-rs/src/lib.rs          # pub use re-exports
sed -n '461p;511p;521p' tests/test_rust_dsp_cross_language.py # test definitions
sed -n '20p' plans/phase5-exit-criteria.md
sed -n '26p' phase5-results/INDEX.md
grep -nE '\bE7\b|\bE8\b' decisions.md || true   # no C16 exception entry
sed -n '57p;68,83p;91,95p;203,210p' plans/work-p5-c16-deviation-disposition-fix-s24.md
sed -n '233,270p;280,282p' plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md
sed -n '259p' plans/phase-plan-r5.md
sed -n '173,191p' plans/phase6-execution-plan.md
sed -n '42,46p' PARITY.md
wc -l -c phase5-results/c16-divergence-review.md
sha256sum phase5-results/c16-divergence-review.md
```

All facts above are a point-in-time snapshot at **2026-12-17T12:57:22Z** on the shared worktree.
No option was selected; no exception was added; no C16 status was changed.

---

## 10. Read-only compliance

Only `plans/work-p5-c16-brief-s26.md` was written. No source, plan, decision, evidence, review,
ledger, brief or checklist file was edited; no file was moved or deleted; no Git-mutating command
was run; no build, test, probe, benchmark or network call was run.
