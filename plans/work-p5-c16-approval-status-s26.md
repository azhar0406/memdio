# P5 criterion 16 — approval status and latest review verdicts (s26)

**Task:** record criterion 16's approval status and its latest review verdicts, with citations.
**Mode:** READ-ONLY. Only this report file was written inside the repo. No source, test, evidence,
plan, decision, review or fixture file was edited, created, moved or deleted; no Git mutation; no
network call; no test, build or benchmark.
**Capture:** 2026-12-17T14:34–14:48Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); tracked tree differs from HEAD only by
` M status.md`; the untracked plan/review set is ~490 files and grows continuously.

**Citations.** `exit :N` = `plans/phase5-exit-criteria.md`; `plan :N` =
`plans/phase5-ci-evidence-plan.md`; `INDEX :N` = `phase5-results/INDEX.md`; `map :N` =
`plans/work-p5-evidence-map-s26.md`; `path :N` = `plans/work-p5-exit-path-s26.md`. Verdicts are taken
from line 3 of each review unless another line is named (one review puts its verdict on line 6).

---

## 0. Bottom line

**Criterion 16 is NOT APPROVED and has nothing to bind.** The evidence file of record exists, is
tracked and byte-identical to its HEAD blob, but it is **truncated mid-sentence inside the D5
deviation**: no D5 analysis, no final D1–D5 register, no overall verdict. Only *plan* documents are
approved (completion plan, decision options, D3-ECC scope, truncation audit/status note). The two
newest C16-scoped verdicts are both **CHANGES_REQUESTED**. INDEX calls the criterion **PENDING**.

| Question | Answer | Source |
|---|---|---|
| Criterion | "No divergent shipped path or unapproved exception remains. Proof: record manual code-path review and confirm every intentional deviation has an approved entry in `decisions.md` and is recorded in Phase 5 evidence. **Local-only.**" | `exit :20` |
| Evidence of record | `phase5-results/c16-divergence-review.md` — 15,496 B, 243 terminated lines + 1 unterminated line 244, sha256 `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`, tracked (blob `5c94186`), committed `dfdef82` (2026-12-17 08:28:07Z), mtime 04:28:24Z; last bytes are `` (`#[ `` with no trailing newline | live `stat`/`sha256sum`/`git ls-files`/`tail -c`; `map :57`, `:121` |
| Recorded result | D1, D1′, D3, D4 each labelled **UNDOCUMENTED-DEVIATION** (D3 and D4 "severe"); D2 **APPROVED (N1)**; D5 heading exists at `:242` with no body; **no overall verdict line** | evidence `:28–38`, `:76`, `:80`, `:110`, `:178`, `:242–244` |
| Evidence approval | **NONE.** No review approves the file as complete. `map :57`: "**NOT APPROVED** — no review approves this file as complete … **n/a** (nothing to bind)" | `map :57`, `:121–124` |
| Plan/scope approvals only | APPROVED: `review-p5-c16-truncation-audit-s24.md:3` (09:05:46), `review-p5-c16-completion-plan-s24.md:3` (09:14:00), `review-p5-c16-decision-options-s24.md:3` (09:28:15), `review-work-p5-c16-truncation-status-note-s24.md:3` (10:11:56), `review-work-p5-c16-d3ecc-decision-scope-fix-s24.md:3` (10:28:45) | §3 |
| Latest verdicts | **CHANGES_REQUESTED** 14:12:23Z (`review-work-p5-c16-ecc-probe-fix-s25.md:3`); **CHANGES_REQUESTED** 14:05:18Z (`review-work-p5-c16-preservation-check-fix-s25.md:3`) | §4–§5 |
| Criterion-level status | **BLOCKED / PENDING.** `path :92` records it as a hard blocker; `path :57` lists C16 among "Hard blockers"; `INDEX :26` says PENDING | §5 |
| Deciding party | User. O1-vs-O2 disposition unselected; D3/D4/D5 classification open; companion completion is authorization-gated | §5–§6 |

---

## 1. The criterion and its proof form

- **Text** (`exit :20`): a **manual code-path review** must show that every intentional deviation
  carries an **approved `decisions.md` entry** and is **recorded in Phase 5 evidence**. The criterion
  forbids "unapproved exception" — i.e. an intentional cross-backend difference with no approved
  ruling.
- **Plan row** (`plan :39`): evidence `c16-divergence-review.md` — "list of reviewed code paths,
  each intentional deviation with its `decisions.md` entry id (e.g. S6/R3 exception per vote
  `v1797096661` option B)"; **none — human review**; **Local-only**; naming summary `plan :69`.
- **Index row** (`INDEX :26`): "No divergent shipped path / exception | `c16-divergence-review.md` |
  **PENDING** | Manual review, each deviation with `decisions.md` id. Needs rerun after source fixes
  land." The file is also listed under "PENDING rerun after source fixes" (`INDEX :55`).
- **No CI obligation:** criterion 16 is local-only and manual.

---

## 2. The evidence file as it stands

- **Header (`:1–10`):** title "CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native";
  Date 2026-12-17; branch `phase5-parity`; **HEAD `c1ec536`** (an older label — the file is tracked
  and byte-identical to its `dfdef82` HEAD blob, so the label is provenance, not drift); criterion
  quoted verbatim; "Mode: read-only".
- **Governing rulings (`:12–26`):** `decisions.md:127–142` Ruling B (per-surface exact assertions,
  vote `v1797096405`), `decisions.md:144–156` Ruling A (H7 zlib backend + H8 shared polynomial
  authorized "for full byte parity, **no exception**", with the report-back-before-exception
  condition), supervisor decision 2026-12-13 on criterion-9 grep scope, `PARITY.md` §1.2/§1.3
  (S1–S7 vs N1–N5), `plans/phase5-exception-ledger.md` E1–E5. It states no other approved-deviation
  entry touches codec parity.
- **Status legend (`:28–36`):** APPROVED = has an approved `decisions.md` entry; STALE-CLOSED =
  closed in code, ledger not updated; **UNDOCUMENTED-DEVIATION = intentional, load-bearing
  difference with no `decisions.md` entry and no Phase-5 record — "what criterion-16 forbids".**
- **Register as written:**

| Entry | Line | Label in the document | Completed? |
|---|---:|---|---|
| D1 — MEM3 signal: Rust `encode()` frames no ECC/no zlib, Python fallback does | 38 | UNDOCUMENTED-DEVIATION | body present |
| D1′ — `Mem3Encoder.encode` tone signal decodable via full pipeline but not the direct `_encode_bytes`/`_decode_bytes` pair | 76 | (D1′ analysis) | body present |
| D2 — MEM3+MC3M decode FFT zero-padding / bin resolution | 80 | **APPROVED (N1)** | body present |
| D3 — `ReedSolomonECC::decode` silent-fallback "trailing partial block" path absent from Python `memdia_rs` `ecc_decode` | 110 | **UNDOCUMENTED-DEVIATION (severe)** | body present |
| D4 — Python fallback silently substitutes `_rs_decode` when `reedsolo` import fails | 178 | **UNDOCUMENTED-DEVIATION (severe, load-bearing)** | body present |
| D5 — PyO3 exports `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` not in `memdia_rs` | 242 | UNDOCUMENTED-DEVIATION (intentional) | **heading only — truncated** |

- **Truncation, measured live:** 243 newline characters plus an unterminated line 244; last byte
  `[`; the file ends `` (`#[ `` immediately after the D5 heading and an opening code span. There is
  **no D5 analysis, no consolidated D1–D5 register and no overall pass/fail statement** — the very
  thing `exit :20` requires. `map :57` and `path :92` record the same facts; the APPROVED
  `review-p5-c16-completion-plan-s24.md` re-measured them (`15,496 bytes; 244 lines … D5 heading at
  L242, blank L243, fragment at L244`).

---

## 3. What is actually approved (plan-level, never the evidence)

Five APPROVED reviews cover preparatory or scope documents; none approves the register as a
criterion-16 proof.

- `plans/review-p5-c16-truncation-audit-s24.md` — "**Verdict: APPROVED**" (`:3`, 09:05:46Z).
  Approves the truncation audit that concludes the file "**is truncated mid-line** … D5 has no
  analysis and no verdict, and the document has **no overall conclusion** mapping deviations to
  `decisions.md` entries — which is exactly what criterion 16 requires … C16 remains
  **incomplete/pending**; this file cannot be cit[ed]".
- `plans/review-p5-c16-completion-plan-s24.md` — "**Verdict: APPROVED.** The plan is a genuinely
  read-only, fully verified specification: every truncation fact, live source reference, corrected
  number, quote, and verification command reproduces against the tree at `387ac31`" (`:3`). It
  verifies the 15,496 B / `f8c77bdc…` / last-byte-`[` facts and the `lib.rs` line references — not
  the evidence's completeness.
- `plans/review-p5-c16-decision-options-s24.md` — "**Verdict: APPROVED**" (`:3`, 09:28:15Z). It
  approves a neutral options document (O1/O2/deferral), not a choice.
- `plans/review-work-p5-c16-truncation-status-note-s24.md` — "**Verdict: APPROVED**" (`:3`,
  10:11:56Z), on a status note that preserves the original and keeps C16 pending.
- `plans/review-work-p5-c16-d3ecc-decision-scope-fix-s24.md` — "**Verdict: APPROVED**" (`:3`,
  10:28:45Z). It verifies D3's control-flow analysis and "RC4 (preserve evidence, qualify
  approval)": the primary file is pinned at 15,496 B / 243 lines + unterminated L244 /
  `f8c77bdc…c1da`, and the decision scope explicitly says **"do not write
  `phase5-results/c16-divergence-review.md`"**. Neutrality holds and "C16 stays PENDING/BLOCKED".

**Companion-draft review is CHANGES_REQUESTED:** `review-phase5-c16-truncation-companion-draft-s24.md:3`
(10:37:40Z) — the draft exists, but no companion file exists under `phase5-results/` (`map :57`,
`path :92`), and completing it is behind an authorization gate.

---

## 4. Review census (C16-scoped reviews, chronological)

| # | Review | Time (UTC) | Verdict | Target |
|---:|---|---|---|---|
| 1 | `review-p5-c16-crosscheck-s24.md` | 08:11:40 | **CHANGES_REQUESTED** | crosscheck of deviations |
| 2 | `review-p5-c16-deviation-disposition-s24.md` | 08:25:19 | **CHANGES_REQUESTED** | deviation disposition |
| 3 | `review-p5-c16-truncation-audit-s24.md` | 09:05:46 | **APPROVED** | truncation audit (confirms file unusable) |
| 4 | `review-p5-c16-completion-plan-s24.md` | 09:14:00 | **APPROVED** | completion plan |
| 5 | `review-p5-c16-decision-options-s24.md` | 09:28:15 | **APPROVED** | neutral O1/O2 options |
| 6 | `review-p5-c16-truncation-repair-plan-s24.md` | 09:51:39 | **CHANGES_REQUESTED** | repair plan |
| 7 | `review-work-p5-c16-truncation-context-s24.md` | 09:53:03 | **CHANGES_REQUESTED** | truncation context note |
| 8 | `review-work-p5-c16-manual-sync-s24.md` | 09:55:59 | **CHANGES_REQUESTED** | manual sync |
| 9 | `review-work-p5-c16-crosscheck-audit-s24.md` | 10:06:04 | **CHANGES_REQUESTED** | crosscheck audit |
| 10 | `review-work-p5-c16-evidence-roster-s24.md` | 10:07:43 | **CHANGES_REQUESTED** | evidence roster |
| 11 | `review-work-p5-c16-truncation-status-note-s24.md` | 10:11:56 | **APPROVED** | truncation status note |
| 12 | `review-work-p5-c16-truncation-repair-plan-fix-s24.md` | 10:12:33 | **CHANGES_REQUESTED** | repair plan fix |
| 13 | `review-work-p5-c16-manual-sync-fix-verify-s24.md` | 10:15:12 | **CHANGES_REQUESTED** | manual-sync fix verify |
| 14 | `review-work-p5-c16-d3ecc-decision-scope-s24.md` | 10:18:34 | **CHANGES_REQUESTED** | D3-ECC decision scope |
| 15 | `review-work-p5-c16-d3ecc-decision-scope-fix-s24.md` | 10:28:45 | **APPROVED** | D3-ECC scope fix |
| 16 | `review-work-p5-c16-user-brief-s24.md` | 10:33:40 | **CHANGES_REQUESTED** | user brief |
| 17 | `review-phase5-c16-truncation-companion-draft-s24.md` | 10:37:40 | **CHANGES_REQUESTED** | companion draft |
| 18 | `review-work-p5-c16-completion-sections-s25.md` | 12:59:32 | **CHANGES_REQUESTED** | completion sections |
| 19 | `review-work-p5-c16-user-brief-status-s25.md` | 13:02:19 | **CHANGES_REQUESTED** | user-brief status |
| 20 | `review-work-p5-c16-ecc-probe-s25.md` | 13:02:26 | **CHANGES_REQUESTED** (verdict at `:6`) | ECC probe |
| 21 | `review-work-p5-c16-preservation-check-s25.md` | 13:02:59 | **CHANGES_REQUESTED** | preservation check |
| 22 | `review-work-p5-c16-brief-s26.md` | 13:33:58 | **CHANGES_REQUESTED** | neutral decision brief (5 changes) |
| 23 | `review-work-p5-c16-ecc-probe-replay-s26.md` | 13:38:25 | **APPROVED** | ECC probe replay |
| 24 | `review-work-p5-c16-user-brief-status-fix-s25.md` | 13:58:29 | **APPROVED** | user-brief status fix |
| 25 | `review-work-p5-c16-user-brief-verify-s26.md` | 13:58:48 | **APPROVED** | user-brief verify |
| 26 | `review-work-p5-c16-preservation-check-fix-s25.md` | 14:05:18 | **CHANGES_REQUESTED** | preservation-check fix |
| 27 | `review-work-p5-c16-ecc-probe-fix-s25.md` | 14:12:23 | **CHANGES_REQUESTED** | ECC-probe fix (3 changes) |

Tally: **8 APPROVED, 19 CHANGES_REQUESTED**. Newest verdict: #27 (CHANGES_REQUESTED). Newest
APPROVED: #25 (13:58:48Z). Neither #26 nor #27 concerns the evidence file's completeness; both
concern probe/preservation reports.

---

## 5. Latest verdicts and required changes

**#27 — `review-work-p5-c16-ecc-probe-fix-s25.md` (14:12:23Z), CHANGES_REQUESTED.** Three required
changes:

1. **Correct the fallback partial-block mechanism** (`:80`): the loop runs whenever ≥32 bytes
   remain and appends `block[:223]` — including for incomplete blocks; it does not "return every
   partial block whole".
2. **Limit claims to what the probe measures** (`:76,82–84`): parity-only cases return the original
   data, but that alone does not prove native corrected parity rather than discarded it; the script
   checks one flipped and ten flipped parity bytes only.
3. **Correct the verbatim-output label** (`:19–42`): the recorded scratch output has trailing spaces
   on length rows that the report omits — preserve exactly or declare normalization.

It also verifies: "11 of 14 length rows differ, with three matching. Source and probe hashes
reproduce, as do the 20 recorded output rows when the probe is independently run with bytecode
writes disabled".

**#26 — `review-work-p5-c16-preservation-check-fix-s25.md` (14:05:18Z), CHANGES_REQUESTED.** RC1 is
resolved; the reviewer re-measured the original at "15,496 B, SHA-256 `f8c77bdc…c1da`, with 243
newline characters plus unterminated content line 244 and last byte `[`. It is clean and matches
its HEAD blob. The companion absence and C16 PENDING/BLOCKED disposition remain intact." It then
requires **RC2 to be finished**: the preservation script does not assert several statements the
report says are asserted/covered (s24 draft pins `:38–44`, scope note `:477–485`, restatement
`:491–494`; the three-part gate per artifact). Its §1 script did exit 0 and print
`ALL CHECKS PASSED`.

**#22 — `review-work-p5-c16-brief-s26.md` (13:33:58Z), CHANGES_REQUESTED** (five changes): make the
O1 boundary precise (a short final codeword of 33–254 bytes, not every block); repair route
citations and time-bound Option C; correct provenance/status/decision-search claims; fit D5 evidence
to each actual export rather than a 14-row ECC matrix defined for `ecc_encode`/`ecc_decode`; state
the full Phase 6 entry relationship. It verifies that the brief includes O1, O2, deferral and
reviewed no-divergence **without selecting**, and that C16 is recorded PENDING.

**Still open on the C16 line:**

1. **No evidence approval is possible yet.** The file is truncated and contains four
   UNDOCUMENTED-DEVIATION entries (§2), which the criterion expressly forbids. `map :57` marks it
   "**NOT APPROVED** … **n/a** (nothing to bind)".
2. **User decisions unselected.** `path :92` lists the required sequence: choose O1 vs O2 vs defer
   (O1 = fix/align the fallback and decide the fallback ECC contract; O2 = explicit user vote on an
   exact exception scope); settle the D3 boundary and N1/N2 classification; ground or withdraw the
   D4 historical claim; classify the D5 native-only exports. Ruling A's condition
   (`decisions.md:144–156`) is report-back-before-exception, and the exception ledger's core rule is
   "no exception may be recorded unless the user approves".
3. **Companion completion is authorization-gated.** The companion draft's review is CR (#17); no
   companion file exists under `phase5-results/`; the approved D3-ECC scope explicitly says not to
   write the evidence path until authorized (`path :92`, `map :57`).
4. **Exception-ledger contradiction (G4).** `plans/phase5-exception-ledger.md:10,18` records **E2
   OPEN** and says no shared polynomial exists in `memdio-rs/src/*.rs`, while live
   `memdio-rs/src/dsp.rs:109` has `sincos_poly` with `poly_sin`/`poly_cos` at `:129–136` (and
   `.cos()`/`.sin()` calls remain at `dsp.rs:175–176`, `lib.rs:452–453,812`). `path :110` requires
   reconciling the ledger without recording any unapproved exception.
5. **D3 reproduces.** The reviewer of #15 confirmed live the 37-byte partial-codeword divergence:
   fallback 37 bytes vs native 5 bytes; "only corrupt input exposes the behavior" (`path :156`).

---

## 6. s26 C16 documents and their review status (scope boundary)

Twenty `plans/work-p5-c16-*-s26.md` reports exist (12:53–14:17Z, 27–438 lines): `brief-facts`,
`brief-fix`, `brief`, `companion-count`, `companion-shas`, `decision-needs`, `ecc-probe-replay`,
`latest-state` (438 L), `lines`, `options-facts`, `orig-check`, `orig-facts`, `package-facts`,
`package-review-check`, `pending-facts`, `preservation-verify`, `sections-check`, `truncation`,
`unblock-options`, `user-brief-verify`. Three are reviewed: `brief-s26` (#22, **CR**),
`ecc-probe-replay-s26` (#23, APPROVED) and `user-brief-verify-s26` (#25, APPROVED). The other
seventeen — including the large `latest-state` (438 L) and `unblock-options` (260 L) — are
unreviewed.

`INDEX :26` still says PENDING and `INDEX :55` lists C16 among files needing a rerun after source
fixes, which matches the live state; `path :57` lists C16 as one of three hard blockers and `path :92`
gives it "BLOCKED / PENDING" with "**NOT APPROVED for evidence**".

---

## 7. Read-only statement and caveats

No file other than this report was written; no Git mutation, no network call, no test execution, no
build, no benchmark. Sizes/hashes/mtimes were read with `stat`, `sha256sum`, `git ls-files`,
`git log`; the truncation was confirmed with `wc` and `tail -c … | cat -A`; quotes come from the
cited evidence and review lines.

Caveats: (a) counts on the shared worktree move between captures (the untracked set, and one review
puts its verdict on line 6 rather than line 3); (b) "not approved" here means no review approves the
evidence file as a complete criterion-16 record — several plan documents are approved, and this
report does not imply their approvals transfer to the evidence; (c) this report does not re-run any
probe, does not adjudicate D1/D1′/D3/D4/D5, and does not choose O1 vs O2 — it records that the choice
is the user's and that the document of record cannot pass until it is complete.
