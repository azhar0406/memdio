# P5 C16 — O1/O2 and D3/D4/D5 facts from the live documents (s26)

**Task:** extract the live status of the two C16 governance options (O1, O2) and of deviations
D3, D4 and D5, with line citations.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, decision, plan,
config or fixture file was edited or moved; no Git mutation; no test, build, probe, benchmark or
network call. Commands used: `ls`, `stat`, `wc`, `sha256sum`, `grep`, `sed`, `cat`, `git
status --porcelain` (read-only).
**Capture:** 2026-12-17T13:44–13:47Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only ` M status.md` among tracked files.

---

## 0. Status snapshot

| Item | Live status (as recorded in the documents below) | Primary citation |
|---|---|---|
| **C16** (criterion 16) | **PENDING** — not PASS, not FAIL | `phase5-results/INDEX.md:26` |
| Primary C16 evidence | **TRUNCATED and preserved** — 15,496 B, 243 terminated lines + 1 unterminated, sha256 `f8c77bdc…c1da`; ends inside the D5 heading | `phase5-results/c16-divergence-review.md:242–244`; `plans/work-p5-c16-status-s25.md:17,36–39` |
| **O1** — align the fallback implementation (code fix) | **NOT SELECTED.** No code change has landed; no ruling recorded | `plans/work-p5-c16-status-s25.md:24,77,87`; `plans/work-p5-c16-decision-options-note-s24.md:8–23` |
| **O2** — explicit user acceptance (exception) | **NOT SELECTED.** Requires an explicit user vote; no C16 exception entry exists | `plans/work-p5-c16-status-s25.md:24,89–90`; `plans/work-p5-c16-decision-options-note-s24.md:25–37` |
| **D3-ECC** — fallback vs native `ecc_decode` | **OPEN, blocks C16** — demonstrated on valid input, stable on replay | `plans/work-p5-c16-status-s25.md:18,59,77`; `plans/work-p5-c16-deviation-disposition-fix-s24.md:207` |
| **D3** — corrupt trailing-partial-block boundary | **OPEN** (separate from D3-ECC) | `plans/work-p5-c16-status-s25.md:19,76`; `plans/work-p5-c16-decision-options-s24.md:126–152` |
| **D4** — historical silent-substitution claim | **Corrected claim recorded; historical allegation unverified** (ground in source/commit or withdraw); only the shipped-path allegation is closable | `plans/work-p5-c16-status-s25.md:22,78`; `plans/work-p5-c16-deviation-disposition-fix-s24.md:153–165,208` |
| **D5** — PyO3/export asymmetry | **UNCLASSIFIED** — needs a user/supervisor scope declaration (harness-only vs shipped) plus evidence matched to that scope | `plans/work-p5-c16-status-s25.md:23,79`; `plans/work-p5-c16-deviation-disposition-fix-s24.md:183–197,209` |

No option is selected, ranked or pre-authorized in any live document; no C16 user decision, vote or
exception exists. C16 therefore stays PENDING/BLOCKED and cannot be scored from the current records.

---

## 1. Governing contract and state of the evidence

- **Contract** — `plans/phase5-exit-criteria.md:20`: “**No divergent shipped path or unapproved
  exception remains.** Proof: record manual code-path review and confirm every intentional deviation
  has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**”
- **Register** — `phase5-results/INDEX.md:26`: row 16 = `c16-divergence-review.md`,
  status **PENDING**, “Manual review, each deviation with `decisions.md` id. Needs rerun after source
  fixes land.” `:50` lists c16 among the entirely missing evidence.
- **Pinned primary review** — re-verified live: 15,496 B; sha256
  `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`; `wc -l` = 243; tracked and
  unmodified (`git status --porcelain` empty). Line 242 is the `### D5 — …` heading and line 244 is
  an unterminated sentence ending `` `#[ ``; no D5 analysis, no final D1–D5 register, no overall
  verdict (`plans/work-p5-c16-status-s25.md:36–39`).
- **No C16 decision exists** — bounded search of the whole of `decisions.md` (206 lines): 0 hits for
  `C16`, `E7`, `E8`, `ecc_decode`, `ECC` (word-boundary). The only “ecc” token in the file is the
  general parity-predicate text at `:127` (“header||zlib||ecc||framed||signal”), not a C16 ruling.
  The file ends with the unrelated Phase 5 C12 MSRV exception (`decisions.md:205–206`).
- **Exception ledger** — `plans/phase5-exception-ledger.md` holds exactly rows **E1–E5**, none C16 or
  ECC; `:19`: “No exception entries have been recorded for any open deviation. Do not add one without
  explicit user approval.” `:5`: “An open deviation with no user-approved `decisions.md` entry blocks
  exit (§16).”

---

## 2. O1 — align the fallback implementation (code-fix route)

**What it is.** Fix the fallback `ecc_decode` (`memdio_rs/__init__.py:163–178`) so a short final RS
block is stripped correctly instead of being returned as `block[:223]` (`:172–177`, loop at
`while i + RS_NSYM <= len(data)`; `RS_DATA_SIZE = 223` / `RS_NSYM = 32` at `:56–57`). Sources:
`plans/work-p5-c16-decision-options-s24.md:46–63`; `plans/work-p5-c16-decision-options-note-s24.md:8–23`.

**Status: not selected, not started.** `plans/work-p5-c16-status-s25.md:87` lists O1 only as an
option (“align the fallback implementation (code-fix route, with implementation and parity-evidence
obligations)”); `:24` records the user decision as **OPEN**. Live code confirms the defect is still
present: `memdio_rs/__init__.py:172–177` still does `out.extend(block[:RS_DATA_SIZE])` and appends the
remaining tail verbatim (`out.extend(data[i:])`).

**Open user decision inside O1.** Whether the fallback also performs error correction or stays
**strip-only** (`options :51–52`; `note :21–23`). If strip-only remains, the correction-capability
difference “still requires either an `N2`-scope exception ruling or a further fix”
(`options :56–58`); N2's own scope is reject semantics for *malformed* blobs (`PARITY.md:43`),
not a valid-input length difference.

**Obligations before any parity claim.** Boundary matrix all green (`options :62–72`;
`plans/work-p5-c16-deviation-disposition-fix-s24.md:64–98`), corruption cases aligned, a
**source-matched native rebuild** (new `.so` hash + source commit) plus probe, and `cargo test
--locked` exit 0 (`options :67–72`; `note :17–19`; provenance limit at `options :34–40`).

**Precision already on record (must not be lost).** A single short-block slice does **not** cover full
blocks or malformed tails: `block[:len(block)-RS_NSYM]` is valid only for a final codeword of 33–254
bytes; Python leaves a <32-byte tail verbatim and enters the loop for exactly 32 bytes, while Rust
loops only while `rest.len() > nsym` and does not append such tails
(`memdio_rs/__init__.py:170–178`; `memdio-rs/src/lib.rs:160–197`). The 14 valid-message-length rows
are not a malformed-input proof. This correction is stated in the approved scope fix
(`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:26`, RC1) and in the review of the s26 brief
(`plans/review-work-p5-c16-brief-s26.md:7`, item 1 — that review's verdict is **CHANGES_REQUESTED**).

**Owner.** The strip-only-vs-correction contract decision belongs to the **user**; O1 creates no
exception (`note :21–23`).

---

## 3. O2 — explicit user acceptance (exception route)

**What it is.** No fallback code change for the accepted behaviour; the user approves a specific
`decisions.md` exception (E7/E8 are illustrative names only) recording that fallback `ecc_decode` is
strip-only and that the partial-codeword length behaviour is an accepted, documented divergence
(`options :76–81`; `note :25–33`).

**Status: not selected; not pre-approved.** `plans/work-p5-c16-status-s25.md:24` (“User decision
(O1 / O2 / defer) — **OPEN** — no ruling recorded; no C16 E7/E8 entry in `decisions.md`”) and `:89–90`
(O2 “requires an explicit **user vote** … implementers or supervisors cannot approve it
unilaterally”). Live checks agree: 0 C16/E7/E8/ecc_decode/ECC hits in `decisions.md`; the exception
ledger has no C16 row and states at `:19` that no exception entry exists for any open deviation.

**Required content of the entry** — (a) the specific behavioural difference; (b) that it ships under
the same public name; (c) that it is a user-approved exception, not a bug; (d) the N1/N2 scope
context (`options :85–88`; `note :28–30`). Evidence: the exact entry with vote id and timestamp, the
matrix recorded as the accepted specification, the shipped paths checked, and D3/D5 dispositions
stated or referenced (`options :94–98`).

**What O2 does not do.** It does not resolve D3, D3-ECC, D4 or D5 unless the ruling expressly covers
them with evidence (`options :89–90`; `note :36–37`; `plans/work-p5-c16-deviation-disposition-fix-s24.md:160–165`).

**Third route (not O1/O2).** Option C — keep C16 PENDING behind a re-check gate — is recorded at
`options :105–122`; it “delays the decision without prejudicing it” and “counts as neither O1 nor O2
closure” (`note :55–58`). O1/O2 are therefore **not exhaustive** (approved scope fix `:19–22,213,302`;
`plans/review-work-p5-c16-d3ecc-decision-scope-fix-s24.md:10` restores a separate reviewed
no-divergence route, attributed to `plans/work-p5-c16-completion-plan-s24.md:194–204`).

---

## 4. D3-ECC — demonstrated fallback/native divergence (OPEN; blocks C16)

**What is demonstrated.** On a *valid, uncorrupted* 37-byte partial codeword (5 data + 32 parity),
`ecc_decode` returns 37 bytes in the Python fallback and 5 bytes (`b'hello'`) in native
(`options :16–22`; probe output `plans/work-p5-c16-ecc-probe-s25.md:55–56,60`). The divergence has two
dimensions: partial-codeword length and correction semantics (native corrects up to 16 parity-byte
errors; fallback is strip-only) — both exported under the same public name via `_loader.py`
(`options :24–32`).

**Stability.** The lightweight replay at HEAD reproduced the same six metrics (exit 0) and is
**APPROVED**: “identical … divergence remains stable”
(`plans/review-work-p5-c16-ecc-probe-replay-s26.md:3,13,16`; the replay covers the primary
`hello` case, not the full 14-length sweep — the review's “Note (not a defect)”, `:21–22`).

**Status.** **OPEN, blocks C16**
(`plans/work-p5-c16-status-s25.md:18,59,77`; `plans/work-p5-c16-deviation-disposition-fix-s24.md:207`).
Routes: O1 (fix + boundary matrix + source-matched build/probe) or O2 (explicit user-approved
exception with exact scope); deferral leaves C16 pending (`status-s25 :77`).

**Attribution limit.** The installed `.so` is C12-rebuilt but not tied to source (binary predates the
frozen commit by ~41 min), so no source-matched attribution exists yet (`options :34–40`;
`status-s25 :56–57`). This limits what a green probe may be attributed to; it does not weaken the
observed installed-pair divergence.

---

## 5. D3 — corrupt trailing-partial-block boundary (OPEN; separate from D3-ECC)

**Open question.** When a CRC-valid frame's final RS block is a short *corrupt* block, do the two
stacks agree on `Ok` vs `None|Err`? A valid same-input example is required to classify; without one
D3 remains an unproven risk (`options :138–141`). Decision boundary: if the CRC guard rejects in both
stacks, D3 may close as N1-behavioural; if only one rejects, D3 is a shipping divergence requiring a
user ruling or scope decision (`options :143–148`). Required next checks: CRC scope/order on the
full-frame path, a same-input example, and classification against N1/N2
(`options :150–152`; `status-s25 :76`; `note :41–42`).

**Live mechanism (re-read).**
- Rust `ReedSolomonECC::decode` (`memdio-rs/src/lib.rs:160–197`): full blocks are corrected and
  stripped; the trailing partial block keeps its data prefix both on `Ok` (`:182–186`) and on
  `Err(_)` (`:187–192`) and then `break`s — the function returns `Ok(out)`, it does **not** propagate
  an `Err` for a short unrepairable tail.
- Rust caller `decode_bytes_with_header` (`memdio-rs/src/lib.rs:541–560`): header parse (`:542–545`)
  and length (`:546–548`) checks return `None`, payload CRC is checked **before** ECC (`:550–552`),
  and RS errors fall back to the raw payload via `ecc.unwrap_or_else(|_| payload.to_vec())` (`:554`);
  decompression/UTF-8 failures also return `None` (`:555–556`).
- Python caller `decode` (`memdio_rs/__init__.py:353–372`): header parse (`:359–361`), length
  (`:362–364`) and payload CRC (`:366–367`) checks precede `ecc_decode` (`:368`); zlib/UTF-8
  failures return `None` (`:369–372`).

**Stale sentence in an APPROVED document.** `options :131–133` states that Rust `decode` “returns
`Err` on a partial block … the caller … rejects via `None`”. That no longer matches live code
(`lib.rs:182–192` returns `Ok`; `:554` falls back to the raw payload). The corrected control flow
is recorded in the approved scope fix (`plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md:26`, RC1)
and in `plans/work-p5-c16-status-s25.md:63–66`. The options review that approved the draft checked
the caller's CRC-before-ECC ordering, not this sentence
(`plans/review-p5-c16-decision-options-s24.md:11`). The D3 question itself stays open; only the
mechanism sentence is stale.

---

## 6. D4 — historical silent-substitution claim (corrected; historical part unverified)

**Corrected live facts** (`plans/work-p5-c16-deviation-disposition-fix-s24.md:132–142`, re-read):
- `memdio_rs/__init__.py` has `_rs_encode` at `:123` and **no `_rs_decode`**; `ecc_decode` is the
  strip-only loop at `:163–178`.
- `memdio/core/multichannel.py:150` has `except ImportError:` followed by `raise` at `:152` —
  **fail-loud**, not a silent substitution (confirmed live at `:145–154`).
- The loader prefers native only on explicit opt-in plus self-check, else imports the Python fallback
  (`memdio_rs/_loader.py:72–102`, including the fallback assignment of `ecc_decode` at `:94`).

**Historical claim.** The primary review asserts a pre-H8 silent `ImportError` fallback
(`phase5-results/c16-divergence-review.md:178`) and rescinds D4 at `:238–240` as pre-H8
(“D4 rescinded (pre-H8) — the H8 diff applied; the current code has no `reedsolo`
`except ImportError` on the codec path”). The corrected disposition says that silent-substitution
assertion was **not independently grounded in that pass** (no commit or blob cited) and is retained
only as an **unverified historical claim**; before any C16 citation the owner must produce the
historical source/commit or drop the sentence (`disposition :153–158`).

**Closable scope.** Only “a shipped Python codec path silently substitutes a different codec on
`ImportError`” is closable, after the shipped paths are checked (they are); any live silent
substitution found later reopens it; closure does **not** close D3-ECC
(`disposition :160–165,208`; `status-s25 :22,78`).

---

## 7. D5 — PyO3/export asymmetry (UNCLASSIFIED)

**Live surface facts** (re-read; `disposition :183–197`):
- Native PyO3 exports: `fn encode_to_signal_py` (`memdio-rs/src/lib.rs:670`), `fn decode_from_signal_py`
  (`:678`), both registered at `:717–718` (`m.add_function(wrap_pyfunction!(…))`).
- `pub fn mc3m_bytes_to_slots` (`memdio-rs/src/multichannel.rs:582`) and `pub fn mc3m_slots_to_bytes`
  (`:600`) are Rust `pub` helpers, **not** PyO3-registered (no `m.add_function` for either in
  `lib.rs:700–730`).
- Python counterparts: `MultiChannelEncoder.encode` (`memdio/core/multichannel.py:188`),
  `_bytes_to_slots` (`:161`), `_slots_to_bytes` (`:180`).
- Cross-language tests are **definitions only**:
  `tests/test_rust_dsp_cross_language.py:461,511,521`; no executed current run is cited
  (`disposition :193`).

**Status: UNCLASSIFIED** (`status-s25 :23,79`). Resolution needs (i) a user/supervisor declaration
whether the native-only names are harness utilities (N3) or shipped public API, and (ii) evidence
matching that declaration — equivalence/contract evidence or an explicit scope decision
(`options :171–180`; `note :46–48`). Do not apply the 14-row byte-oriented ECC matrix directly to
every export: the composed exports are text→signal / signal→text with different input types and
framing (`memdio-rs/src/lib.rs:665–679`), as the s26 brief review requires
(`plans/review-work-p5-c16-brief-s26.md:10`, item 4).

---

## 8. What the source documents do **not** establish

- No option choice, no user vote, no exception entry, no C16 PASS (`status-s25 :24,93`;
  `note :3–6,53–59`; `decisions.md` bounded search above).
- No source-matched native rebuild, so no source-tied acceptance (`options :34–40`;
  `note :17–19`).
- No D5 scope declaration and no executed D5/D3 same-input evidence (`options :166–180`;
  `note :41–48`).
- No completed C16 evidence file: the only `phase5-results/c16-*` record is the truncated primary
  review; the companion remains a DRAFT whose review is CHANGES_REQUESTED
  (`status-s25 :40–49`; `plans/work-p5-c16-truncation-s26.md:24–38`).

---

## 9. Provenance of the cited documents (live sizes / hashes)

| Document | Size | Lines | sha256 (16 hex) | Review state |
|---|---:|---:|---|---|
| `plans/work-p5-c16-status-s25.md` | 8,156 B | 113 | `64e8596cf0c4c0f5` | no standalone review located |
| `plans/work-p5-c16-decision-options-s24.md` | 9,079 B | 205 | `e992df46f6a4eec1` | **APPROVED** (`plans/review-p5-c16-decision-options-s24.md:3`) |
| `plans/work-p5-c16-decision-options-note-s24.md` | 3,643 B | 59 | `fd3ebcde7fc3f39b` | summary of the APPROVED draft (`:5–6`) |
| `plans/work-p5-c16-deviation-disposition-fix-s24.md` | 13,175 B | 228 | `2776bf0de008fc57` | no standalone verdict located; predecessor `work-p5-c16-deviation-disposition-s24.md` is **CHANGES_REQUESTED** (`plans/review-p5-c16-deviation-disposition-s24.md:3`); the APPROVED options draft was reviewed against this fix (`review-p5-c16-decision-options-s24.md:4`) |
| `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md` | 25,560 B | 351 | `67eb4d786aeb05e6` | **APPROVED** (`plans/review-work-p5-c16-d3ecc-decision-scope-fix-s24.md:3`) |
| `plans/work-p5-c16-brief-s26.md` | 26,766 B | 365 | `a08a2e0555c53e5b` | **CHANGES_REQUESTED** (`plans/review-work-p5-c16-brief-s26.md:3`) — used here only for cross-reference |
| `plans/phase5-exception-ledger.md` | 3,955 B | 19 | `337e32dc48c81f4e` | rows E1–E5, no C16/ECC row |
| `decisions.md` | 30,585 B | 206 | `e0b8fdf79d1261bd` | no C16/E7/E8 entry |
| `phase5-results/INDEX.md` | 8,095 B | 83 | `d4801f33c4d9f9b9` | row 16 = PENDING |
| `plans/phase5-exit-criteria.md` | 6,116 B | 29 | `3f72eb3b780c0008` | criterion 16 contract at `:20` |

All cited line numbers were read live during this capture; the documents are point-in-time on a
worktree that other sessions are writing to continuously.

---

## 10. Read-only statement

Only `plans/work-p5-c16-options-facts-s26.md` was written. No other repo file was created, modified
or moved; no Git mutation; no test, build, probe, benchmark or network access. Line references and
hashes above are from read-only commands executed at 2026-12-17T13:44–13:47Z.
