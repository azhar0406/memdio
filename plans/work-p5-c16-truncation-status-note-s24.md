# P5 C16 truncation — current repair status (s24)

**Task:** read the approved completion plan, the truncation repair-plan fix and the
truncation-context fix, and compile the current C16 repair status and the remaining open
review items, read-only.
**Mode:** READ-ONLY. This file is the only write. No source, evidence, plan, ledger,
`decisions.md` or Git change; no tests or benchmarks.
**Capture:** 2026-12-17T10:03–10:06Z, branch `phase5-parity`, HEAD `0aee456` then `348427a`
(shared worktree; HEAD moved `6a8e587 → 0aee456 → 348427a` during the work). All times UTC.

**Bottom line:** the **original evidence file is still truncated and preserved**, no
companion completion exists, and **C16 is still PENDING**. Two repair-track fixes are on
disk and **neither has been reviewed yet**; the approved completion plan remains the
binding A–H specification.

---

## 1. Original artifact — current state (unchanged)

| Field | Value at capture |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size | **15,496 bytes** |
| Line structure | 243 newline-terminated lines + **unterminated L244** (`wc -l` = 243) |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| End state | L242 = D5 heading; L243 blank; L244 = `` (`memdia-rs/src/lib.rs:641-735` (`#[ `` |
| Git | committed in this truncated state (`dfdef82`); working tree clean at capture |
| `phase5-results/INDEX.md` | row 16 = **PENDING** ("Needs rerun after source fixes land") |
| Companion completion | **absent** — no `phase5-results/*completion*` file exists |

The truncation is real, committed, and has no recoverable prior complete version (the
truncation audit, APPROVED, verified a single commit). Preservation is the only correct
handling of the artifact itself.

---

## 2. Repair-track document status

| Document | Time | Verdict / state | Role |
|---|---|---|---|
| `work-p5-c16-truncation-audit-s24.md` | 08:32 | **APPROVED** (09:05) | Fact audit of the truncation; no required changes |
| `work-p5-c16-completion-plan-s24.md` | 08:38 | **APPROVED** (09:14) | Binding A–H completion specification |
| `review-p5-c16-truncation-repair-plan-s24.md` | 09:51 | **CHANGES_REQUESTED** (3 RCs) | Review of the repair plan |
| `work-p5-c16-truncation-repair-plan-s24.md` | 09:41 | Superseded by the fix | Original repair plan (rewrite-based, wrong paths) |
| `work-p5-c16-truncation-repair-plan-fix-s24.md` | 09:55 | **No review yet** | Fix for RCs 1–3 (425 lines) |
| `review-work-p5-c16-truncation-context-s24.md` | 09:53 | **CHANGES_REQUESTED** (2 RCs) | Review of the context note |
| `work-p5-c16-truncation-context-s24.md` | 09:48 | Superseded by the fix | Companion guidance note |
| `work-p5-c16-truncation-context-fix-s24.md` | 09:54 | **No review yet** | Fix for RCs 1–2 (plus a drift flag) |

No later reviews of either fix exist on disk at capture, and no companion completion has
been written.

### 2.1 What the repair-plan fix (09:55) does

- Withdraws the old "restore"/"rewrite the existing 243 lines" path; pins the artifact
  (hash, 15,496 B, 243 + unterminated L244) and specifies **forward companion** completion.
- Requires explicit authorization before any evidence write, plus pre- and post-write hash
  checks.
- Supplies the full A–H completion spec: D5 evidence, corrected register (D1 retracted,
  D1′ not divergent, D2 corrected, D3 open, D4 rescinded pre-H8, D5 unfinished), D3
  independent analysis, decisions crosswalk, evidence records, C16 PENDING with three
  unselected routes, provenance/drift, read-only closing.
- Corrects paths (`memdio-rs/` vs `memdio_rs/`; the original's `memdia-rs` is a literal
  typo), PyO3 facts, D2 arithmetic, and the seven-field evidence standard.

### 2.2 What the context fix (09:54) does

- RC1: adds the corrected D2 numbers (481 bins @ 50 Hz Python; 2049 bins @ 11.71875 Hz Rust)
  as a mandatory insertion for the note's §B, with citations.
- RC2: adds the E2/H8 ledger reconciliation: verify `sincos_poly`/`_sincos_poly` at the
  capture HEAD, treat "H8 has not landed" as stale 2026-12-16 text, distinguish
  implementation presence from the parity evidence needed to close E2, and do not edit the
  ledger without authorization.
- Extra note (not an RC): the context note's "now `0bd1886`" is itself stale; re-query HEAD.

---

## 3. RC coverage (self-assessed; no independent review yet)

### 3.1 Repair-plan fix vs the 09:51 review

| RC | Requirement | Where in the fix | Status |
|---|---|---|---|
| 1 | Preserve/pin original; forward completion; no rewrite/restoration claim; authorization + hash gate | §1, §5 | **Self-assessed addressed** |
| 2 | Complete A–H content and safe disposition (D1/D1′/D4, H8 ledger, D2, D3, D5, crosswalk, provenance, closing; C16 PENDING; no pre-label; three routes) | §2 | **Self-assessed addressed** |
| 3 | Paths/scope/reproducibility (`memdio-rs`/`memdio_rs`, typo distinction, PyO3 wraps, usage before classification, command/field standard, current-HEAD re-anchor, header-only cannot validate) | §3, §4 | **Self-assessed addressed** |

### 3.2 Context fix vs the 09:53 review

| RC | Requirement | Where in the fix | Status |
|---|---|---|---|
| 1 | Corrected D2 numbers in the completion instructions, cited to approved plan §3 / crosscheck RC4 | §1 (insert at :43–68) | **Self-assessed addressed** |
| 2 | Explicit E2/H8 ledger reconciliation; verify at capture HEAD; stale text vs evidence; not a parity exception | §2 (insert at :78–106) | **Self-assessed addressed** |
| — | Extra drift flag: stale literal HEAD in the context note | §3 | Recorded, not an RC |

---

## 4. Remaining open review items

### O1 — Repair-plan fix has no verdict

A reviewer must verify the 3 RCs against the fix, in particular:

1. No surviving "restore"/"rewrite/reconstitute" instruction, and no claim that the missing
   text is recoverable; the pin facts are exact (15,496 B, `f8c77bdc…`, 243 + unterminated
   L244, last byte `[`).
2. Authorization and pre/post hash gates are present and unambiguous.
3. A–H content is complete and does not invent D3/D5 outcomes; D1/D1′/D4 statuses are
   corrected; H8/E2 ledger reconciliation is present; D2 numbers are correct; C16 is
   PENDING; the three routes are distinct and unselected; no D5 "intentional" label.
4. Paths/PyO3 facts are right; the evidence-field standard includes command, tool version,
   host, UTC, result, source identity and dirty state; "header/length cannot validate the
   review" is stated.

### O2 — Context fix has no verdict

A reviewer must verify:

1. The D2 insert uses 481 bins @ 50 Hz and 2049 bins @ 11.71875 Hz, cites the approved plan
   §3 and crosscheck RC4, and tells the author to re-anchor line numbers.
2. The E2/H8 insert distinguishes stale ledger text from live `sincos_poly`/`_sincos_poly`,
   requires capture-HEAD verification, and does not assert E2 closed or edit the ledger.
3. The extra stale-HEAD note is accurate and does not itself present a stale HEAD as current.

### O3 — Cross-track reconciliation (not yet reviewed by anyone)

The two fixes are **parallel, overlapping guidance** and have not been reconciled:

| Item | Repair-plan fix | Context fix | Risk |
|---|---|---|---|
| Authoritative checklist | Full A–H spec (§2) | Inserts into the context note's §B/§D | A completing author may apply only one; the two must be folded into one checklist, or one declared authoritative |
| E2 status | Says record "**E2 should be CLOSED**, no exception" as a recommendation | Says presence of the polynomial does **not** prove byte parity and the ledger row may not be edited | **Direct tension**: the repair fix's "should be CLOSED" is stronger than the evidence; reconcile to the context fix's stricter wording |
| D5 evidence | Records the loader's 13-symbol import list as the usage evidence | Requires scope to be established, without naming the list | Ensure one shared evidence set in the companion |
| HEAD anchoring | Capture `6a8e587`, re-anchor required | Flags `0bd1886` as stale, capture `6a8e587` | Both are already stale (HEAD `0aee456` at this capture); only the re-anchor rule survives |
| D2 numbers | 481/2049 @ 50/11.71875 Hz | Same | Consistent — no action |

### O4 — Downstream constraints still undischarged

- `plans/review-p5-c16-crosscheck-s24.md` (CHANGES_REQUESTED, 08:11) has four RCs against
  the primary crosscheck; the approved completion plan carries them forward. They are not
  "repaired" by either fix and must be satisfied **by the future companion**: D3 control
  flow/risk, no pre-authorized exception, D1/D4/D5 + H8 reconciliation, and corrected
  numbers/provenance.
- D3 remains **open/risk**; D5 remains **unfinished**; no companion; no acceptance-owner
  decision; no route selected.
- C16 stays **PENDING**; `INDEX.md` row 16 says PENDING and is unchanged.

### O5 — Authorization state

Neither fix authorizes the companion write. Per the repair-plan fix §1.3, a companion may
be written only under an explicit authorized task that names the path, with a pre-write
pin check and a post-write pin check. That authorization does not exist at capture.

---

## 5. Exact read-only evidence to re-verify this status

```bash
cd /home/node/work/memdio
# Artifact pin and preservation
sha256sum phase5-results/c16-divergence-review.md    # f8c77bdc…c1da
wc -c -l phase5-results/c16-divergence-review.md      # 15496 / 243
tail -c 40 phase5-results/c16-divergence-review.md    # …(`#[  (no newline)
git status --short phase5-results/c16-divergence-review.md
git log --oneline -- phase5-results/c16-divergence-review.md   # single add (dfdef82)

# No companion, no later verdicts
ls phase5-results/*completion* 2>&1
ls plans/review-*c16*truncation* plans/review-work-p5-c16-truncation* 2>&1
ls plans/work-p5-c16-truncation-repair-plan-fix-s24.md \
   plans/work-p5-c16-truncation-context-fix-s24.md

# Verdicts and dates
sed -n '1,6p' plans/review-p5-c16-truncation-repair-plan-s24.md
sed -n '1,6p' plans/review-work-p5-c16-truncation-context-s24.md
sed -n '1,6p' plans/review-p5-c16-completion-plan-s24.md
sed -n '1,6p' plans/review-p5-c16-truncation-audit-s24.md

# Current state
sed -n '26p' phase5-results/INDEX.md
git rev-parse HEAD
```

---

## 6. Status summary

| Question | Answer |
|---|---|
| Is the original evidence file repaired? | **No** — and it must not be; it is preserved byte-exact |
| Is there a forward completion? | **No** — no companion file exists |
| Is the completion content specified? | **Yes** — approved A–H plan, plus two fixes refining the checklist |
| Are the repair fixes reviewed? | **No** — both await a verdict |
| Is C16 PASS? | **No** — **PENDING** |
| Is D3 resolved? | **No** — open/risk, no same-input example |
| Is D5 classified? | **No** — unfinished until shipped export/caller scope is reviewed |
| Is any exception/route authorized? | **No** |

**Next actions (no authorization implied):** (1) review the repair-plan fix; (2) review the
context fix; (3) reconcile O3 into one authoritative completion checklist, correcting the
E2 "should be CLOSED" wording to the stricter parity-evidence position; (4) only under an
authorized task, write the companion with pre/post pin checks; (5) keep C16 PENDING until
D3/D5 are resolved by reviewed evidence.

---

## 7. Live facts at capture (recheck; do not copy forward)

- HEAD `0aee456` at 10:04Z, then `348427a` at the last check (moved from `6a8e587`);
  branch `phase5-parity`.
- Artifact: `f8c77bdc…c1da`, 15,496 B, 243 newline-terminated + unterminated L244.
- No `phase5-results/*completion*`; no review of either 09:54/09:55 fix.
- C16 row in `phase5-results/INDEX.md` still **PENDING**.
- `sincos_poly` / `_sincos_poly` still present (E2 ledger text still stale).

**Read-only confirmation:** only this status note was written; no other file, evidence path
or Git state changed.