# P5 C16 user-decision brief fact refresh (s25)

**Task:** refresh the C16 user-decision brief facts — the O1/O2 decision boundary and D3/D4/D5 —
against live files at the current HEAD.

**Mode:** READ-ONLY. Only this report file was written; no source, evidence, decision, ledger,
brief or Git mutation; no vote, build, test, benchmark, probe or network call. **No route is
selected and no user choice is made.**

**Capture:** 2026-12-17T11:49:41Z · **HEAD:** `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`
(branch `phase5-parity`). Brief artifacts are clean at this HEAD.

## Which brief is authoritative

- `plans/work-p5-c16-user-brief-s24.md` (3,218 B, 52 lines, `442bf34d…`, tracked) is the **original**
  brief. Its review `plans/review-work-p5-c16-user-brief-s24.md` (2,648 B, 19 lines, `4b026fab…`,
  tracked) returned **CHANGES_REQUESTED** (4 RCs: D3 source error, incomplete blocking set, inverted
  C5 dependency, options presented as binary).
- `plans/work-p5-c16-user-brief-fix-s24.md` (4,999 B, 88 lines, `7ef6b170…`, tracked) is the **FIX**
  that addresses all 4 RCs and is the current fact-bearing brief. It explicitly supersedes the
  original's §2 D3 paragraph, §2 blocking list, §3 C5 line and "two primary governance paths"
  framing, while the neutral O1/O2 descriptions and D5 declaration requirement stand.
- `plans/work-p5-c16-user-brief-fix-verify-prep-s24.md` (5,861 B, 81 lines, `ad1bb8d0…`, tracked)
  holds the read-only check commands for the 4 RCs; `plans/work-p5-c16-status-s25.md` (8,156 B,
  113 lines, `64e8596c…`, untracked) is the session-25 C16 status refresh. Both are consistent with
  the live facts below.

## Reproducible commands (read-only, repo root)

```bash
git rev-parse HEAD
sed -n '157,204p' memdio-rs/src/lib.rs          # D3 decode partial-block Err arm
sed -n '541,557p' memdio-rs/src/lib.rs          # D3 caller, CRC-first
grep -n 'unwrap_or_else(|_| payload.to_vec())' memdio-rs/src/lib.rs   # -> L554
grep -nE '\bE7\b|\bE8\b' decisions.md           # -> none (no C16 ruling)
sed -n '26p' phase5-results/INDEX.md            # C16 PENDING
grep -nE 'Option [ABC]|no.divergence|not exhaustive|user' plans/work-p5-c16-decision-options-s24.md
grep -nE 'D4|D5|37 37 5|PyO3|mc3m_bytes_to_slots|OPEN, blocks' plans/work-p5-c16-deviation-disposition-fix-s24.md
sed -n '259p' plans/phase-plan-r5.md
sed -n '173,191p' plans/phase6-execution-plan.md
sha256sum plans/work-p5-c16-user-brief-fix-s24.md
```

## 1. O1 / O2 boundary — refreshed, unchanged

- **O1 (code-fix route):** align the fallback `ecc_decode` to native semantics
  (`work-p5-c16-decision-options-s24.md:46`); carries implementation + parity-evidence obligations.
- **O2 (exception route):** an explicit user ruling accepting the documented difference, recorded as
  a user-approved `decisions.md` exception **E7/E8** (`:76,78,95`). It **requires an explicit user
  vote** approving the exception and its exact scope — implementers/supervisors cannot approve it
  unilaterally (`work-p5-c16-decision-options-note-s24.md:35`).
- **The choice is not binary.** The approved options draft also has **Option C** — keep C16 PENDING
  with a defined re-check gate (`:105,113–115`) — and a **reviewed no-divergence resolution**
  (complete the source-matched rebuild/parity evidence; if no divergence exists, record that result
  — a separate outcome, not an exception). This matches the FIX's RC4 correction (fix `:65–76`).
- **No ruling exists yet:** `grep -nE '\bE7\b|\bE8\b' decisions.md` returns **nothing**; the only
  `e7…`/H7/H8 hits are unrelated decision hashes/rulings. C16 remains **PENDING** in
  `phase5-results/INDEX.md:26`. No option is preferred by the options documents; no C16 E7/E8
  entry has been recorded. O1/O2/Option-C/no-divergence all remain open.

## 2. D3 — refreshed against live `memdio-rs/src/lib.rs`

The FIX's corrected D3 (fix `:14–36`) reproduces on the live source (40,567 B, 981 lines):

- `ReedSolomonECC::decode` (`lib.rs:160–198`): the trailing partial-block `Err(_)` arm **does not
  return `None` or an error** — it keeps the data prefix verbatim
  (`out.extend_from_slice(&block[..block.len() - self.nsym]);` at `:191`) and the function returns
  `Ok(out)` at `:197`. Even full-block success keeps only the data prefix (`:175`).
- Caller `decode_bytes_with_header` (`:541–557`): returns `None` only for a bad header (`:544`),
  short buffer (`:547`) or **CRC mismatch** (`:550–552`); it then swallows an ECC `Err` with
  `ecc.unwrap_or_else(|_| payload.to_vec())` (`:554`) before zlib/UTF-8. **There is no `None` on an
  ECC `Err`.**
- Therefore D3 is correctly framed as an **open question** (CRC-valid same-input example needed),
  not a settled `None` rejection path. The original brief's implying a `None` rejection was the RC1
  error and is superseded.
- **Minor anchor drift to note:** the verify-prep expects `unwrap_or_else` at `:555`, but the live
  line is `:554` (the FIX correctly cites `:553–554`). No factual change — only an off-by-one in the
  prep's grep note.

## 3. D4 — refreshed against disposition fix

- The silent-substitution allegation is **closable for shipped paths**: no `_rs_decode`, strip-only
  `ecc_decode` (`deviation-disposition-fix-s24.md:24,163–178`), and the current
  `except ImportError:` handling at `memdio/core/multichannel.py:150` followed by `raise` at `:152`
  is **fail-loud**, not silent substitution (fix `:130–152`).
- The **historical pre-H8 claim remains UNVERIFIED** and must be grounded in source/commit or
  dropped before any C16 citation (fix `:153–164,208`). D4's correction does **not** close D3-ECC.
- This matches the FIX's D4 statement (fix `:48`) and the session-25 status (D4 "corrected claim;
  historical allegation to ground or withdraw").

## 4. D5 — refreshed against disposition fix

- D5 is an **API-surface asymmetry**, still **UNCLASSIFIED**: `mc3m_encode_py` / `mc3m_decode_py`
  are PyO3-registered while `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` are not PyO3-wrapped in the
  reviewed evidence (`deviation-disposition-fix-s24.md:188–193`).
- The cited tests are **definitions, not executed output**; there is no current executed run cited.
- Resolution requires a **user/supervisor declaration** whether the native-only exports are harness
  utilities or shipped, plus evidence matching that declaration (fix `:183–197,209`;
  `decision-options-note-s24.md:46`). This is unchanged in the FIX (`:49`).

## 5. Related boundary facts (also re-checked)

- **D3-ECC** — the demonstrated installed-pair divergence: a 37-byte valid partial codeword returns
  **37 bytes in the Python fallback vs 5 bytes native** (`deviation-disposition-fix-s24.md:57–61`),
  **OPEN, blocks C16** (`:207`). It is distinct from D3 (the Rust partial-block error arm).
- **Blocking set** is D1 (retraction; record reconciliation open), D3, D3-ECC, D4, D5 — each needs
  independent resolution (options draft `:128,188–193`; FIX `:38–52`). The original brief's
  D3/D4/D5-only set was the RC2 omission and is superseded.
- **C5 dependency is corrected:** C16 is a Phase 5 exit criterion; Phase 5 completion is the Phase 6
  entry condition (`phase-plan-r5.md:259`); C5 is a Phase 6 audit-trail chunk with dependencies
  C1–C4 and DAG `C4 → C5 → C6` (`phase6-execution-plan.md:173,177,191`). There is **no C16→C5
  edge**; the original brief's "C16 prerequisite for C5" was RC3 and is superseded (FIX `:54–63`).

## 6. Disposition

All O1/O2-boundary and D3/D4/D5 facts in the authoritative user-brief FIX reproduce against live
files at `e1b9066`; the only drift is the verify-prep's one-line `:555` vs live `:554` grep note.
C16 remains **PENDING/BLOCKED**, no user decision recorded, no exception added. This refresh selects
no route, decides no scope and makes no recommendation (the brief is neutral).

*Read-only; numbers time-scoped to 2026-12-17T11:49:41Z. This report lives in `plans/`.*
