# P5 C16 manual-review sync, FIX (s24)

**Task:** fix the three required changes of `plans/review-work-p5-c16-manual-sync-s24.md`
(**CHANGES_REQUESTED**) against `plans/work-p5-c16-manual-sync-s24.md`.
**Mode:** READ-ONLY. No source/evidence/decisions/ledger edit, no git mutation, no benchmark. This
file is the only write.
**Capture:** 2026-12-17T10:2xZ · branch `phase5-parity` · HEAD moving.

**Supersedes:** the sync table and Required actions 1 and 4 of the audited file. Its verdict line
"PENDING/CHANGES" stands.

---

## 1. RC1 — rebuilt D1–D5 comparison, source-cited, with a D2 row

The audited crosscheck citations were wrong. Verified current line numbers in
`plans/work-p5-c16-crosscheck-s24.md`:

| Cited by the audited file | Actual content at that line |
|---|---|
| `:374` "Why D3 is the Only Critical Risk" | `:374` is the heading text "To mitigate the critical risk of D3:" (a mitigation intro) |
| `:377` D1 retraction | `:376–383` is the E6 mitigation list; D1 retraction is elsewhere (status tables, `:14,38–54,78–87`) |
| `:380` D4 pre-H8 | `:380` is "Rationale" inside the mitigation list |
| `:385` D5 intentional | `:385` is the "Future Steps" heading |
| `:374–387` = E6 mitigation | Correct: `:374–392` is E6 mitigation plus future steps |

Rebuilt comparison (each claim quoted from its actual source; primary review
`plans/work-p5-c16-manual-review-s24.md`, crosscheck, disposition fix
`plans/work-p5-c16-deviation-disposition-fix-s24.md`, neutral options
`plans/work-p5-c16-decision-options-s24.md`):

| Dev | Primary manual review (status) | Crosscheck (reviewed CHANGES_REQUESTED) | Disposition fix `:202–209` | Neutral options | Conflict |
|---|---|---|---|---|---|
| **D1** | Retracted as not a real divergence (L9, L71–77) | Retracted (`:377`-area status table) | Retraction confirmed; record correction pending; no global no-code-change directive; **equivalence unproven** | — | Scoping only: all retract, but evidence of equivalence is still missing |
| **D2** | N1 applies (L19); FFT grid errors noted | Wrong `480/1024` bin and `46.875 Hz` values | — | Corrected: 960 samples at 48 kHz → NumPy rFFT 481 bins | **Crosscheck numbers wrong**; not a deviation question |
| **D3** | Undocumented deviation, severe, open, blocks C16 (L32, L43) | Missing approved E6 entry = critical risk | **D3 (corrupt partial-block `Err` arm): unchanged, same-surface confirmation required; N2 is not approval** | D3: establish CRC scope (`:41`) | Documentation location vs open finding |
| **D3-ECC** | Not separately named in the primary review | Same E6 framing | **D3-ECC (new, demonstrated): OPEN, blocks C16** — valid partial-codeword length divergence + correction-semantics divergence; fix or explicit ruling; source-matched rebuild before attributing to frozen source | D3-ECC: choose O1 or O2 (`:44`) | **Observed clean-codeword difference** on the installed pair — distinct from D3's unproven path |
| **D4** | Silent-substitution allegation closable (L164); historical claim unverified (L189) | "Was in pre-H8 version" | Corrected: no `_rs_decode`; strip-only `ecc_decode` 163–178; historical claim **unverified** (not grounded in a commit/blob) | D4: ground historical claim or drop (`:46`) | Pre-H8 timeline is an allegation, not established |
| **D5** | Intentional design choice, not forbidden (L183) | Intentional, not forbidden | Surface asymmetry; tests are **definitions only**; equivalence/contract decision pending | User/supervisor must declare it (`:48`) | **Distinct issue**: is an API-surface asymmetry a deviation requiring declaration? |

Review status of each source (as of capture): `work-p5-c16-manual-review-s24.md` ends mid-D5 (truncated);
`review-p5-c16-crosscheck-s24.md` = CHANGES_REQUESTED; `work-p5-c16-deviation-disposition-fix-s24.md`
has its own review; `work-p5-c16-decision-options-s24.md` is a neutral options paper (no selection).

## 2. RC2 — D3 vs D3-ECC and D5 distinctions

- **D3** = the corrupt partial-block `Err` arm: a *suspected* behavior difference whose path is
  **unproven**; the disposition fix keeps it "same-surface confirmation still required". N2 is a
  behavior-equivalence *category*, **not** an approval of this arm.
- **D3-ECC** = a **demonstrated** difference on the installed pair: clean input, valid partial
  codeword, different message length plus different correction semantics. It is the one that
  "**blocks C16**" today, and only after a **source-matched rebuild** may its cause be attributed to
  the frozen source (the installed .so may differ from the source).
- These are not one item: D3's effect is unproven; D3-ECC's effect is observed. Do not merge them
  and do not cite one's status for the other.
- **D5** = API-surface asymmetry (Python exposes parameters Rust does not); its tests are
  *definitions*, and no executed run is cited. It is a contract/equivalence question, separate from
  both D3 items.

## 3. RC3 — remove the prescribed E6 approval and the destructive rewrite

The audited file's Required actions 1 and 4 repeated the **rejected crosscheck's** prescription:
add a prefilled approved E6 entry and rewrite `phase5-results/c16-divergence-review.md`. The
crosscheck that proposed them was reviewed CHANGES_REQUESTED, and `review-p5-c16-crosscheck-s24.md`
rejects pre-authorizing an exception. The cited disposition status (`:202–209`) contains no
"add E6" instruction.

Preserved as **distinct corrective options** (none is prescribed):

1. **Corrective code fix** — align the fallback `ecc_decode` to native semantics, as a separate
   approved task (Option A in the neutral options paper).
2. **Reviewed no-divergence finding** — complete the source-matched rebuild and parity evidence;
   if no divergence exists, record that result.
3. **Separately user-approved exception** — only with explicit user approval; E6 is not
   pre-authorized and N2 does not authorize it.
4. **Declare or scope D5** — user/supervisor decides whether the API-surface asymmetry needs a
   declaration.

Do **not** rewrite or append to the truncated primary review; a new report at the current HEAD is
the non-destructive path.

## 4. Summary

- Citations rebuilt from verified line numbers; D2 row added (crosscheck's FFT values are wrong).
- D3 (unproven), D3-ECC (observed, blocks C16) and D5 (surface asymmetry) are kept distinct.
- E6 prescription and destructive rewrite removed; four distinct paths preserved, none selected.
- C16 stays **BLOCKED/PENDING**; no exception entry may be added without explicit user approval.

*Read-only; no source, evidence, decisions, ledger or git state was modified.*
