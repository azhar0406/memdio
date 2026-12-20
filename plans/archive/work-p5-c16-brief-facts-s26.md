# P5 C16 brief-fix — fact verification (session 26)

**Task:** P5-C16-BRIEF-FACTS-S26 — verify the facts in `plans/work-p5-c16-brief-fix-s26.md`
once present; write `plans/work-p5-c16-brief-facts-s26.md`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision,
evidence, test or fixture file was edited; no file was moved or deleted; no Git mutation; no
build, test, probe, benchmark or network call.

**Capture:** 2026-12-17T13:53:34–13:56:20Z UTC · worktree `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, committed
2026-12-17T10:41:26Z). Tracked worktree state at capture: only ` M status.md` (pre-existing,
untouched). Every statement below is time-bound to this window on a concurrently written
worktree.

**Target verified:** `plans/work-p5-c16-brief-fix-s26.md` — present; 147 lines, 10,773 bytes,
mtime 2026-12-17T13:47:02Z, SHA-256
`53af3ac48109c45d9702399b995a59a96bbd15c1709d939e1aa28fdebbc70b7c`. No independent review of
this fix was located at capture (`grep -rl 'work-p5-c16-brief-fix-s26' plans/review-*.md` →
none). Its parent review `plans/review-work-p5-c16-brief-s26.md` is **CHANGES_REQUESTED**
(`:3`).

---

## 0. Verdict

**The fix report exists and most of its factual claims reproduce on live files.** Five
substantive inaccuracies and several precision gaps remain (§2). None changes the conclusion
that C16 is PENDING and no route is selected, and none is a reason by itself to reject the
whole report, but the listed statements should not be quoted as facts without correction.

- **Verified:** capture/HEAD metadata; C16 PENDING; Python/Rust loop conditions; 14-row matrix
  contents and valid-message-only scope; Option C and no-divergence route attribution; the two
  s25 files being untracked; earlier brief-fix having no located independent review; the Rust
  caller's extra `None` paths (`lib.rs:555–556`); `decisions.md` having no C16-named entry;
  D5 registered exports and test-definition line citations; the Phase 6 entry/citation facts.
- **Inaccurate or overstated:** the full-255-byte-block consequence in §1; the Rust short-block
  branch description/citation in the §1 table; the review-mtime attribution in §3; the
  "hits only" decision-search claim in §3; the `Vec<f32>` type in §4.

---

## 1. Verified facts

| # | Claim in `work-p5-c16-brief-fix-s26.md` | Live check at capture |
|---|---|---|
| V1 | File/capture metadata `:3–12`; HEAD `e1b9066` committed 10:41:26Z | `stat`, `wc`, `sha256sum`, `git log -1` confirm the target sizes/hash and commit timestamp; branch `phase5-parity`. |
| V2 | C16 remains PENDING; no option selected/ranked/pre-authorized `:14–19` | `phase5-results/INDEX.md:26` says **PENDING**; `decisions.md` has no C16-named line (`grep -nEi 'c16' decisions.md` → exit 1 at capture); no C16 vote/exception found in the bounded search below. |
| V3 | `block[:len(block)-RS_NSYM]` is the strip rule for valid short final codewords of 33–254 bytes (data bytes + 32 parity) `:23–24`; constants 223/32 | `memdio_rs/__init__.py:56–57` (`RS_DATA_SIZE = 223`, `RS_NSYM = 32`); the RS(255,223) full codeword is 255 B; valid non-full codewords are 1–222 data bytes + 32 parity = 33–254 B. Confirmed by `memdio-rs/src/lib.rs:155–159`. |
| V4 | Python loop `while i + RS_NSYM <= len(data)` enters for remaining ≥ 32 B and appends a remaining <32-byte tail verbatim via `:176–177`; Rust loop `while rest.len() > self.nsym` enters only for >32 B and does not append a ≤32-byte remainder `:31–38` | `memdio_rs/__init__.py:172,176–177`; `memdio-rs/src/lib.rs:166,177–197`. The Rust function drops remainders after the loop; see the `=32` precision note §2.6. |
| V5 | 14-row matrix rows are at `work-p5-c16-deviation-disposition-fix-s24.md:64–83` with message lengths `0, 1, 31, 32, 33, 222, 223, 224, 254, 255, 256, 446, 447, 500`, and covers valid *encoded* message lengths only | Rows `:70–83` list exactly those 14 message lengths, with encoded lengths and py/native outputs; they are results on `ecc_encode` outputs (valid inputs), not arbitrary malformed tails. The §1.4 corruption table is `:89–95`. |
| V6 | Option C = deferral, not closure/authorization; Option C citations (`options draft :117`; `options note :57–58`; scope fix `:177–204`) | `work-p5-c16-decision-options-s24.md:105–122` (Option C; C16 remains PENDING, `:117`); `work-p5-c16-decision-options-note-s24.md:55–59` (defers, not O1/O2 closure); `work-p5-c16-d3ecc-decision-scope-fix-s24.md:177–204`. |
| V7 | Live options draft `:105–122` does **not** itself state the distinct reviewed no-divergence route; that route is at `work-p5-c16-completion-plan-s24.md:194–204` and scope fix `:208–227`; the brief's blanket attribution at `brief-s26.md:75–77` is therefore wrong | `grep -n -i 'no.divergence\|reviewed finding'` over the options draft returns no such route; completion plan `:194–204` lists the three distinct paths (path 2 = reviewed finding of no divergence, `:199–201`); scope fix §5 `:208–227` restores it. Original brief `:75–77` attributes it to the options draft as well. |
| V8 | Both explicitly cited s25 plan files are untracked: `work-p5-c16-user-brief-status-s25.md` (mtime 11:50:11Z) and `work-p5-c16-status-s25.md` (mtime 11:40:17Z); named tracked s24 rows are clean `:76–83` | `git ls-files --error-unmatch` exits 1 for both s25 files; `git status --porcelain` shows `??` for both; mtimes match `2026-12-17 11:50:11` and `11:40:17`; the five listed s24 files (and also `work-p5-c16-decision-options-note-s24.md`) are tracked with empty `git status` output. |
| V9 | No independent review of `work-p5-c16-user-brief-fix-s24.md` was located `:84–87` | No `plans/review-*.md` targets it; `review-work-p5-c16-user-brief-status-s25.md:9` states the live review inventory contains no independent review of it. |
| V10 | The Rust caller also returns `None` on decompression and UTF-8 failures: `zlib_decompress(...).ok()?` at `lib.rs:555` and `String::from_utf8(...).ok()` at `:556`; this is RC1 of `review-work-p5-c16-user-brief-status-s25.md:7–10`, which is CHANGES_REQUESTED | `memdio-rs/src/lib.rs:541–557` verified (also header/short/CRC `None` at `:542–552`); review `:3` says CHANGES_REQUESTED and `:7` states the same omitted failure paths. The review's own RC numbering spans lines 7–11. |
| V11 | `decisions.md` bounded search: `grep -nEi 'c16' decisions.md` no hits (exit 1); file is 206 lines; exception/ECC hits in H7/H8 vote block (`L145–156`) and C12 MSRV exception (`L190–206`) | `wc -l decisions.md` = 206; `grep -nEi 'c16' decisions.md` exit 1; H7/H8 decision lines 144–156; C12 MSRV block lines 190–206. Caveat: a third match exists at line 127 (§2.4). |
| V12 | D5 exports: bare `ecc_encode`/`ecc_decode` at `lib.rs:703–704`; `encode_to_signal_py`/`decode_from_signal_py` registered `:717–718`, definitions `:670,:678`; `mc3m_encode_py`/`mc3m_decode_py` `:712–713`, definitions `:782,:787` | All lines verified in `memdio-rs/src/lib.rs`; definitions at `:670` (`fn encode_to_signal_py(text: String) -> Result<Vec<f64>, PyErr>`), `:678` (`fn decode_from_signal_py(signal: Vec<f64>) -> Result<String, PyErr>`), `:782`, `:787`. See `Vec<f32>` error §2.5. |
| V13 | Test definitions at `tests/test_rust_dsp_cross_language.py:461,511,521` remain non-executed evidence `:124–125` | The three definitions are present at those lines (names `test_full_mc3m_rust_encode_python_decode`, `test_full_mc3m_long_multiblock_roundtrip`, `test_full_mc3m_native_binding_verified`); no test was run by this task (non-executed status itself is not independently proven here). |
| V14 | Phase 6 entry: C16 is a Phase 5 criterion; Phase 5 completion is an indirect prerequisite to C5; C5's dependencies are C1–C4 and there is no C16→C5 chunk-DAG edge (`phase6-execution-plan.md:173,177,191`); phase entry requires **both** Phase 1 release cut **or** OQ-7 decline **and** Phase 5 complete (`phase-plan-r5.md:259`) | `phase6-execution-plan.md:173` (C5 heading), `:177` (Dependencies: C1, C2, C3, C4), `:191` (`C1 → C4`, `C2 → C4`, `C3 → C4`, `C4 → C5 → C6`; C7 separate). `phase-plan-r5.md:259` quotes exactly: "Phase 1 ends at the release cut **or the release scope is explicitly declined** (OQ-7) — **and** Phase 5 complete." |

---

## 2. Inaccuracies and precision defects

### 2.1 Full 255-byte block arithmetic is wrong (brief-fix `:23–29`) — **inaccurate**

The report says applying `block[:len(block) − RS_NSYM]` to a full 255-byte block "strips 32
bytes from the *end of the data*, dropping **32 additional data bytes** on top of the parity",
and therefore calls the change conditional. But with the code's own constants
(`RS_DATA_SIZE = 223`, `RS_NSYM = 32`; `memdio_rs/__init__.py:56–57`),

`len(block) − RS_NSYM = 255 − 32 = 223`,

so `block[:len(block) − RS_NSYM]` returns `block[:223]` — **the same first-223-byte data prefix**
that `block[:RS_DATA_SIZE]` already returns (`memdio_rs/__init__.py:173–174`). It does **not**
drop an additional 32 data bytes; that would require a different slice (e.g.
`block[:RS_DATA_SIZE − RS_NSYM]` or `block[:len(block) − 2*RS_NSYM]`), which the report does not
write. The report's own parenthetical ("the full codeword's data portion is the first 223
bytes, `block[:223]`") contradicts its preceding clause.

The operational caution — apply the correction only where a short final codeword is intended,
and separately test malformed tails — is still reasonable, and the source's `decode` short-block
branch does use `block.len() − nsym`. The parent review (`review-work-p5-c16-brief-s26.md:7`)
contains the same arithmetic phrasing, so the error is inherited rather than introduced here,
but it is still false at the line level.

### 2.2 Rust short-final-block row cites the full-block branch (`:38`) — **inaccurate**

The table row "Short final block" says Rust "corrects then keeps the `data_size` prefix
(`:167–175`)". `memdio-rs/src/lib.rs:167–175` is the **full-block** branch
(`rest.len() >= self.data_size + self.nsym`, strips to `&corrected[..self.data_size]` at
`:175`). The short-final-block branch for 33–254-byte remainders is `:177–194`: on `Ok` it
keeps `&corrected[..block.len() - self.nsym]` (`:185`; `block.len()` is short, so this is the
short data length, not 223), and on `Err` it keeps `&block[..block.len() - self.nsym]` (`:191`).
The functional claim "corrects" is right via `:177–194`, but the cited lines and the phrase
"`data_size` prefix" are wrong for the short branch.

### 2.3 Review mtime attribution (`:94–95`) — **inaccurate**

The report cites "the review (13:33:58Z file, mtime)" in the sentence about
`review-work-p5-c16-user-brief-status-s25.md` (the review that documents RC1 and is
CHANGES_REQUESTED). `stat` shows:

- `plans/review-work-p5-c16-user-brief-status-s25.md` — mtime **2026-12-17 13:02:19Z**;
- `plans/review-work-p5-c16-brief-s26.md` — mtime **2026-12-17 13:33:58Z** (this is the review
  of the *s26 brief*, not of the s25 status refresh).

Both reviews post-date the original brief capture `12:57:22Z` (`work-p5-c16-brief-s26.md:8`), so
the report's substantive point (the status-s25 review must not be retroactively attributed to
the 12:57 capture) still holds; the timestamp names the wrong review file.

### 2.4 `grep -nEi 'ecc|exception' decisions.md` hits more than claimed (`:101–104`) — **inaccurate**

The report says the search "→ hits only in the H7/H8 vote block (`L145–156`) and the C12 MSRV
exception (`L190–206`)". A live re-run finds an earlier match at **`decisions.md:127`**, the
2026-12-12 parity-predicate wording decision, which quotes the matrix phrase
`header||zlib||ecc||framed||signal` (matching `ecc` case-insensitively). That line records no
C16 decision or exception, so the conclusion "no C16 decision/option/exception exists" is
unchanged; the phrase "hits only" is false. (The report's C16-only grep `grep -nEi 'c16'
decisions.md` → exit 1 reproduced exactly.)

### 2.5 Wrong numeric type for the signal export (`:114–117`) — **inaccurate**

The report calls `encode_to_signal_py` a "`String → Vec<f32>`-style export". In live
`memdio-rs/src/lib.rs`:

- `fn encode_to_signal_py(text: String) -> Result<Vec<f64>, PyErr>` (`:670`),
- `fn decode_from_signal_py(signal: Vec<f64>) -> Result<String, PyErr>` (`:678`).

`grep -n 'f32\|Vec<f32>' memdio-rs/src/lib.rs` returns no matches. The point that these are not
the byte-oriented `ecc_encode`/`ecc_decode` surface (String/signal composition, not bytes)
stands; the type should be `Vec<f64>`.

### 2.6 Smaller precision/citation gaps

1. **Tail boundary `=32` not shown (`:36–38`, `:42`).** The table row says "Tail < 32 bytes".
   With the stated loop conditions, a remainder of **exactly 32 bytes** is also a mismatch:
   Python's `while i + RS_NSYM <= len(data)` enters at 32 remaining bytes and appends all 32 via
   `block[:223]` (`memdio_rs/__init__.py:172–174`), while Rust's `while rest.len() > self.nsym`
   is false at 32 and drops them (`memdio-rs/src/lib.rs:166,197`). The report's `<32` row and
   31-byte example are correct but incomplete for the exact boundary.
2. **Corruption vs malformed-tail citation (`:44–45`).** `disposition-fix :91–95` is the
   corruption-case table (§1.4); this source does not enumerate malformed-tail cases. The
   sentence correctly asks for malformed-tail cases to be separately specified, but the line
   range cites only the corruption set.
3. **Tracked-row enumeration (`:80–83`).** The parenthetical lists five tracked s24 files; the
   original brief's row set also includes `plans/work-p5-c16-decision-options-note-s24.md`
   (`brief-s26.md:29`), which is also tracked and clean (`git ls-files` exit 0, empty status).
   The named five are clean and the two s25 untracked exception is correct; the enumeration is
   just incomplete.
4. **Function range (`:34`).** Table cites `memdio-rs/src/lib.rs:160–197`; `decode` closes at
   line 198 (`:197` is `Ok(out)`, `:198` is `}`). Immaterial to the cited loop, noted for
   precision.

---

## 3. Verified boundary/route facts in detail (no issue found)

- **N2 scope:** `PARITY.md:42–43` defines N2 as "Reject semantics for malformed blobs"; disposition
  fix `:125–126` states "No exception is approved. `N2` covers malformed-blob accept/reject
  structure, not this valid-input length/response difference." The report's use of this to keep
  the valid-input divergence open is supported.
- **Options citations:** options draft `:46–52` (O1 scope, decision required), options note
  `:10–23` (O1 decision required), scope fix `:133,144` (decision table/user decision-maker),
  completion plan `:194–204` (three distinct routes), scope fix `:208–227` (reviewed
  no-divergence route) all match the cited text. The scope fix `:195–200` and options note
  `:57–58` support "Option C defers; does not count as O1/O2 closure".
- **Timeless status of the code at verification:** `memdio_rs/__init__.py` and
  `memdio-rs/src/lib.rs` are clean at HEAD `e1b9066` (`git status --short` tracked entries show
  only ` M status.md`), so source line citations are HEAD-anchored; the two s25 plan files are
  worktree-only and time-bound as the report says.

---

## 4. Bottom line

| Question | Answer |
|---|---|
| Is `work-p5-c16-brief-fix-s26.md` present? | **Yes** — 147 L, 10,773 B, sha256 `53af3ac4…d70b7c`, mtime 13:47:02Z. |
| Do its main facts reproduce? | **Mostly yes** — V1–V14 above, including all route, provenance, D5-export, phase-entry and decisions-scope claims after the §2 caveats. |
| Material inaccuracies to correct before quoting | Full-255-block slice arithmetic (§2.1); Rust short-branch citation/description (§2.2); review mtime (§2.3); "hits only" decisions grep (§2.4); `Vec<f32>` → `Vec<f64>` (§2.5). |
| Does anything here change C16's verdict? | **No** — C16 remains PENDING (`phase5-results/INDEX.md:26`); no option selected or authorized; no C16 decision exists. |
| Review state at capture | No independent review of the brief-fix located; parent brief review is CHANGES_REQUESTED. |

---

## 5. Read-only statement

Only `plans/work-p5-c16-brief-facts-s26.md` was written. All checks were read-only file/line
reads, `grep`, `stat`, `wc`, `sha256sum`, `git ls-files`, `git status`, `git log`, and
`git rev-parse`; the `memdio` memory search/encode commands wrote only a note. No source,
criteria, evidence, decision, review, ledger or Git state was changed; no test, build, probe,
benchmark or network call was made. Cited report figures other than the live checks stated
here retain their own capture times and are quoted, not re-certified.
