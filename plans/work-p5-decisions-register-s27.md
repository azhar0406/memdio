# Phase 5 decisions register check (s27)

**Mode:** read-only audit. No decision, ledger, PARITY or source edits; this file is the only write.

**Sources read:** `decisions.md` (221 lines), `plans/phase5-exception-ledger.md` (19 lines), `PARITY.md` §5 (lines 155–204, governing rulings 159–169), `plans/phase5-exit-criteria.md` (criteria 1–16 at lines 5–20, criterion 16 at line 20), `plans/work-p5-c3-l30-54-bb-fix-s26.md`, `rust-ai-tooling.md`, `memdio-rs/rust-toolchain.toml`, `memdio-rs/Cargo.toml`, `.github/workflows/{rust,parity}.yml`.

## 1. Phase 5 decisions in decisions.md

| Line | Vote / entry | Question (short) | Chosen | Outcome |
|---|---|---|---|---|
| 127–142 | `v1797096405` | Phase 5 parity predicate wording (5-segment blob vs per-surface) | B: rename to codec byte-parity, per-surface exact assertions | DECIDED (supervisor ruling; 11 B votes, 0 A). = **Ruling B** |
| 144–156 | `v1797096661` | OQ-2/OQ-3 (R3 signal + zlib byte parity): how to close | A: authorize H7 + H8, full byte parity, no exception | DECIDED 5 A / 2 C / 1 B. = **Ruling A** |
| 161–162 | Supervisor decision 2026-12-13 | Criterion-9 grep scoping (`test_rust_dsp_cross_language.py` out of scope) | Scope to the verbatim file set | DECIDED (supervisor process ruling, reflected in exit criterion 9, `plans/phase5-exit-criteria.md:13`) |
| 164–173 | `v1797482289` | C4 evidence naming/scope | **REOPEN** (question omitted option descriptions) | NOT DECIDED — superseded by the next vote |
| 175–188 | `v1797482345` | C4 evidence naming (debian token vs ubuntu label vs 16 local cells) | A: true debian host token, CI cells belong to criterion 13 | DECIDED 9/10 A |
| 190–203 | `v1797491336` | C12 toolchain/MSRV conflict (1.79 pin vs pyo3 0.29) | A: bump to pinned compiler >= 1.83 (1.85.0), record MSRV exception | DECIDED 7 A / 2 C. = **C12 MSRV** |
| 205–206 | MSRV exception entry | Written record of the 1.85.0 pin (toolchain, Cargo, both workflows) | Approved exception to the former 1.79 requirement | DECIDED; "any future toolchain/MSRV change requires a new recorded decision" |
| 208–221 | `v1797565949` | C3 L30–L54 byte offsets: developer 2,386/4,228/4,229 vs reviewer 2,358/4,200/4,201 | A: accept developer re-measure | DECIDED unanimous 9-0 after live byte verification |

Pre-Phase-5 entries that the Phase 5 sources still cite:
- `v1797077669` (line 107–120, Decision A, per-workload result dirs) is cited by S8-1 (line 123–124) as "Decision A".
- D-001 (line 6–18, USER ACCEPTED at line 59) and D-007 (line 50–51, USER RATIFIED at line 60) are closed USER rulings.
- D-005 (line 41–43) is OPEN but marked historical/closed at line 54–55.
- Pending list (line 32–35): Agent37 `qolohnofwe` deletion (USER approval), phase-plan approval, Python CI red build ordering.

## 2. User-owned vs technical items

**Confirmed user-only rulings among these decisions:** none of the eight Phase 5 votes is recorded as a USER ruling. `decisions.md:3–4` says user rulings are marked USER; only D-001/D-007 (pre-Phase-5) carry that mark, plus the crowllm ban (line 158–159).

**User authority is still referenced for:**
- Any *new* exception: ledger line 5 ("No exception may be recorded unless the user approves"; open deviation without a user-approved entry blocks exit per §16) and line 19 ("Do not add an exception entry without explicit user approval").
- D-005 terminal recycling (line 41–43) and Pending items (line 32–35).

**Technical / supervisor-authorized rulings (not user votes):** Ruling A, Ruling B, criterion-9 scoping, the C12 MSRV change (a technical vote with a recorded exception), the C4 naming vote, and the C3 offset vote.

## 3. Consistency with the exception ledger and PARITY.md

- **Ruling A:** `PARITY.md:166–169` and ledger line 4/5/9/10/11 agree on the decision (lines 155) and on "full byte parity, no exception". Ledger E1 and E2 are CLOSED because H7 and H8 landed.
- **Ruling B:** `PARITY.md:163–165` and ledger E4 agree on decision line 142 (per-surface assertions). Ledger E4 also cites "line 142" as the ruling location, but line 142 is the *Reason* text; the Decision is line 141. Minor citation imprecision, not a substantive conflict.
- **C12 MSRV:** ledger line 4 lists only Ruling A/B and D-005/D-007 as sources; it does not mention the MSRV exception. The actual repo state matches `decisions.md:205–206`: `rust-toolchain.toml` channel 1.85.0, `memdio-rs/Cargo.toml:8` rust-version 1.85, `parity.yml:50` and `rust.yml:42,103` toolchain 1.85.0, and `rust-ai-tooling.md:5,26` records the approved exception. E5 (deferred items) is the only ledger row about toolchain-adjacent deferral; MSRV is not a ledger deviation.
- **C3 offsets:** the decision (2,386 / 4,228 / LF 4,229) matches `plans/work-p5-c3-l30-54-bb-fix-s26.md:81,105,107–108` (L30 starts 2,386; L54 4,149–4,228; span 1,843 B; L54 LF at 4,229). The rejected 2,358 figure is documented as falling inside L29 (starts 2,302, ends 2,384) at lines 111–117. Consistent.
- **Criterion 16** (`plans/phase5-exit-criteria.md:20`) requires every intentional deviation to have an approved `decisions.md` entry. Ledger line 19 records D3 and D5 PENDING with no approved entry, so criterion 16 stays PENDING on them.

## 4. Unresolved decision items

1. **D3** (silent `Err(_)` fallback) and **D5** (API-surface asymmetry): no approved `decisions.md` entry; criterion 16 PENDING (ledger line 19). Any exception needs USER approval (ledger lines 5, 19).
2. **C4 naming vote `v1797482289`:** left REOPEN (lines 172–173); only `v1797482345` (line 187) resolved it. No further action unless the record should be annotated.
3. **Pending list** (`decisions.md:32–35`): Agent37 `qolohnofwe` deletion (USER), phase-plan Phases 1–6 approval, Python CI red build ordering.
4. **D-005** (line 41–43) still says "OPEN, user approval needed" although line 54–55 marks it historical; wording inconsistency only.
