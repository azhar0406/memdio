# P5 C16 neutral decision brief — FIX (session 26)

**Task:** revise `plans/work-p5-c16-brief-s26.md` per
`plans/review-work-p5-c16-brief-s26.md` (**CHANGES_REQUESTED**): make the O1 boundary precise and
executable in principle (RC1), repair non-exhaustive route citations and time-bound Option C
(RC2), correct provenance/status/decision-search claims (RC3), make D5 evidence fit each actual
export (RC4), and state the full Phase 6 entry relationship (RC5).
**Mode:** READ-ONLY — only this file written; no source/decision/evidence edit, no Git mutation,
no build, test, probe or benchmark, no network.
**Fix capture:** 2026-12-17 **13:42–13:46Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`, committed 10:41:26Z). All statements are
time-bound to this window.

**Unchanged:** C16 remains **PENDING** (`phase5-results/INDEX.md:26`); no option is selected,
ranked or pre-authorized; the review independently verified the historical source sizes/hashes,
the pinned truncated primary-review hash, the installed native binary hash, CRC-before-ECC
ordering, Rust's prefix-preserving partial-error arm, the fail-loud D4 handler and the registered
D5 exports. What follows corrects boundaries, attributions and evidentiary scope, not the
neutrality or the PENDING status.

## 1. O1 boundary, stated precisely (RC1)

**The correction `block[:len(block) − RS_NSYM]` is a rule for valid short final codewords of
33–254 bytes** (a tail holding data bytes plus its 32 parity bytes), not an indiscriminate rule
for whole blocks: applied to a full 255-byte block it strips 32 bytes from the *end of the data*,
dropping **32 additional data bytes** on top of the parity (the full codeword's data portion is
the first 223 bytes, `block[:223]`, which the current code already returns). The brief's O1
"exact scope" (`…s26.md:81–85`) therefore describes a **conditional** change: full blocks keep the
existing `block[:RS_DATA_SIZE]` path; only the short final block changes.

**The two current loops already disagree on malformed tails, beyond the short-block length
rule** (re-read at 13:44Z):

| | `memdio_rs/__init__.py:170–178` (fallback) | `memdio-rs/src/lib.rs:160–197` (native) |
|---|---|---|
| Loop condition | `while i + RS_NSYM <= len(data)` — enters for any remaining ≥ 32 bytes | `while rest.len() > self.nsym` — enters only while more than 32 bytes remain |
| Tail < 32 bytes | left over, then **appended verbatim** (`:176–177`) | **not appended at all** (dropped) |
| Short final block | `block[:223]` (mis-splits 33–254 B tails) | corrects then keeps the `data_size` prefix (`:167–175`) |

Consequence: the 14-row matrix (`work-p5-c16-deviation-disposition-fix-s24.md:64–83`, lengths
0, 1, 31, 32, 33, 222, 223, 224, 254, 255, 256, 446, 447, 500) covers **valid message lengths
only** — it does not cover the malformed-tail boundary (e.g. a 31-byte tail: Python returns it,
Rust drops it) and must not be presented as doing so. The short-block slice alone does **not**
resolve these cases. O1's acceptance therefore requires, **before any parity claim**, separately
specified same-input **malformed-tail/rejection** cases and **corruption** cases (`:91–95` set),
recorded source-matched after the change. The **user decision stays neutral**: correction vs
strip-only changes the documented contract either way (`options draft :51–52`; `options note
:10–23`; scope fix `:133,144`), and `N2` does not approve a valid-input length/response difference
(`PARITY.md:42–43`; disposition fix `:125–126`).

## 2. Route citations repaired; Option C time-bound (RC2)

- The live options draft `work-p5-c16-decision-options-s24.md:105–122` describes **deferral and
  O1/O2 (or a variant)** — it does **not** itself state the distinct reviewed no-divergence
  route. Correct attribution: the no-divergence route comes from
  **`work-p5-c16-completion-plan-s24.md:194–204`** ("The three **distinct** resolution paths…
  2. **Reviewed finding of no divergence** — a reviewer independently demonstrates D3 and D5 are
  not shipped divergences…") and from the **approved scope fix
  `work-p5-c16-d3ecc-decision-scope-fix-s24.md:208–227`** (§5 "Separate possible resolution").
  Not every cited source records every alternative; the brief's blanket attribution at `:75–77`
  ("…the live options draft `:105–122` also record Option C… and a separate reviewed finding") is
  corrected accordingly.
- **Option C = deferral, not closure, not authorization.** It keeps C16 PENDING with a re-check
  gate (`options draft :117`; `options note :57–58`; scope fix `:177–204`) and counts as neither
  O1 nor O2 closure. **Time-bound status:** at 13:45Z, C16 is still PENDING (`INDEX.md:26`) and no
  route has been executed.
- The distinction is retained: a **reviewed no-divergence disposition for one item** (e.g. D5
  names not being shipped exports, or caller unreachability per completion-plan `:199–201`) does
  **not** erase the **observed installed-pair ECC divergence** on clean D3 input
  (disposition fix, demonstrated 08:30:17Z capture, `:64–83` context); any no-divergence claim
  must address that demonstrated divergence, not merely note that clean full-frame examples
  hide it.

## 3. Provenance, status and decision-search corrections (RC3)

- **Tracked-state claim corrected.** The brief's `:10–11` assertion that "the files cited below
  are clean at this HEAD" is **false as stated**: two explicitly cited s25 plan files are
  **untracked** (verified 13:44–13:45Z, `git ls-files --error-unmatch <f>` → NO):
  `plans/work-p5-c16-user-brief-status-s25.md` (mtime 11:50:11Z) and
  `plans/work-p5-c16-status-s25.md` (mtime 11:40:17Z). Corrected statement: the tracked rows
  (brief table rows naming `work-p5-c16-user-brief-s24/fix-s24/deviation-disposition-fix-s24/
  d3ecc-decision-scope-fix-s24/decision-options-s24`) are clean at `e1b9066`; the two s25 files
  are worktree-only and **can drift** — their figures are time-bound snapshots, not HEAD-anchored.
- **Earlier brief fix = proposed, unreviewed.** No review of
  `work-p5-c16-user-brief-fix-s24.md` was located at 13:44Z (`ls plans/review-*c16*` shows none
  targeting it); label it "a proposed correction with no independent review located", not as an
  approved revision.
- **s25 refresh claim corrected.** Its statement that the Rust caller returns `None` **only** on
  header/length/CRC errors is wrong: `memdio-rs/src/lib.rs:548–556` also returns `None` via
  `zlib_decompress(&compressed).ok()?` (**:555**) and `String::from_utf8(decompressed).ok()`
  (**:556**) — decompression and UTF-8 failures are additional `None` paths. This is exactly RC1
  of `review-work-p5-c16-user-brief-status-s25.md:7–10` (which also documents the approval-binding,
  brief-authority and decision-search issues). That review is **CHANGES_REQUESTED**; the refresh
  must be described as **unreviewed-then-critiqued at its own capture time**, and the review
  (13:33:58Z file, mtime) **must not be retroactively attributed to the 12:57 brief capture**. The
  brief's "reproduces … with one-line drift" framing is downgraded accordingly: the refresh's
  finding and scope stand **as unreviewed at the historical capture**.
- **Decision-search claim bounded.** `grep -nE '\bE7\b|\bE8\b' decisions.md || true` cannot prove
  absence (`|| true` also masks errors, and the pattern is narrower than "C16 decision"). Bounded
  re-check executed 13:44Z with explicit exit handling:
  `grep -nEi 'c16' decisions.md; echo $?` → **no C16-named lines** (exit 1);
  `grep -nEi 'ecc|exception' decisions.md` → hits only in the H7/H8 vote block (L145–156, option
  texts mentioning a *proposed* R3 exception — decision A took **no** exception) and the C12 MSRV
  exception (L190–206), neither of which covers C16. Corrected claim: **within `decisions.md`
  L1–206 at capture, searched for `C16`, `ecc`, `exception`, no C16 decision, option choice or
  exception exists**; the statement no longer generalizes beyond what was checked.

## 4. D5 evidence must fit each actual export (RC4)

The 14-row boundary matrix is defined for the **byte-oriented** `ecc_encode`/`ecc_decode` pair
(`work-p5-c16-deviation-disposition-fix-s24.md:64–83`). The registered exports are **not all
byte-oriented**: besides the bare `ecc_encode`/`ecc_decode` (`lib.rs:703–704`), the module
registers `encode_to_signal_py` / `decode_from_signal_py` (`:717–718`, definitions at
`:670, :678`) — **text→signal and signal→text** functions with `String` inputs/outputs and the
header+CRC framing of the compose path — and `mc3m_encode_py` / `mc3m_decode_py`
(`:712–713`, definitions `:782, :787`). Applying an RS-block byte-matrix to a
`String → Vec<f32>`-style export is not defined without a mapping.

Corrected requirement replacing the brief's "the 14-row matrix applied to the export names"
(`…s26.md:276`): a **reviewed, surface-specific equivalence/contract matrix** — per export:
input domain, framing layers, representative boundaries (empty/1/short-block/255-adjacent/
multi-block as applicable to that surface), malformed-input behavior, and **recorded
source-matched results** — **or** an authorized documented scope decision. The
user/supervisor declaration (internal harness vs shipped public API) remains required, and test
**definitions** (`tests/test_rust_dsp_cross_language.py:461,511,521`) remain non-executed
evidence.

## 5. Phase 6 entry relationship, complete (RC5)

Corrected formulation of `…s26.md:61–64`: C16 is a Phase 5 exit criterion; **Phase 5 completion
is an *indirect* prerequisite to C5** (C5 sits inside Phase 6; no C16→C5 chunk-DAG edge exists,
and the C5 edges are C1–C4 per `phase6-execution-plan.md:173,177,191`). **Phase entry requires
both conjuncts**: `plans/phase-plan-r5.md:259` — "**Phase 1 ends at the release cut or the
release scope is explicitly declined (OQ-7) — and Phase 5 complete**". The brief previously cited
only the Phase-5-complete conjunct; the release-cut-or-decline conjunct (a recorded-decision path,
same governance channel as C16 itself) is now stated.

## 6. Commands used at this fix capture (all read-only)

`git rev-parse HEAD`; `git ls-files --error-unmatch <f>` per cited s25 file;
`stat -c %y`; `sed`/`awk` line reads of `memdio_rs/__init__.py:163–180`,
`memdio-rs/src/lib.rs:155–199,548–558,665–733`, brief and review ranges,
`work-p5-c16-completion-plan-s24.md:192–206`,
`work-p5-c16-d3ecc-decision-scope-fix-s24.md:208–212`,
`work-p5-c16-deviation-disposition-fix-s24.md:64–83`;
`grep -nEi 'c16|ecc|exception' decisions.md` with `echo $?` exit capture. No mutation, no
build/test/probe/benchmark, no network.
