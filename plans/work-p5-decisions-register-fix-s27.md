# Phase 5 decisions register fix (s27)

**Mode:** read-only audit fix. Only this file was written; no decision, ledger,
PARITY or source edit, no git mutation.
**Fixes:** `plans/review-work-p5-decisions-register-s27.md` (CHANGES_REQUESTED,
items 1–2) against `plans/work-p5-decisions-register-s27.md`.
**Capture:** 2026-12-18, repo `/home/node/work/memdio`, HEAD `e1b9066`.

## 0. Corrections to the s27 register

1. **Missing vote added:** `v1797581928` (`decisions.md:223–232` in the working
   tree) is a Phase 5 decision and is now row 9 of §1.
2. **Line count corrected:** `decisions.md` is **206 lines at HEAD** and
   **232 lines in the working tree** (`wc -l`; `git show HEAD:decisions.md |
   wc -l` = 206; `git diff --stat` = +26 uncommitted). The s27 header said 221,
   which matched neither. The §1 line citations are working-tree lines.

## 1. Phase 5 decisions in decisions.md (working tree, 232 lines)

| Line | Vote / entry | Question (short) | Chosen | Outcome |
|---|---|---|---|---|
| 127–142 | `v1797096405` | Phase 5 parity predicate wording | B: codec byte-parity, per-surface exact assertions | DECIDED (11 B votes, supervisor ruling). = **Ruling B** |
| 144–156 | `v1797096661` | OQ-2/OQ-3 (R3 signal + zlib parity) | A: authorize H7 + H8, full byte parity | DECIDED 5 A / 2 C / 1 B (re-counted: C,C,A,A,B,A,A,A). = **Ruling A** |
| 161–162 | Supervisor decision 2026-12-13 | Criterion-9 grep scoping | Scope to the verbatim file set | DECIDED (process ruling; `phase5-exit-criteria.md:13`) |
| 164–173 | `v1797482289` | C4 evidence naming/scope | **REOPEN** | NOT DECIDED — superseded |
| 175–188 | `v1797482345` | C4 evidence naming | A: true debian host token | DECIDED 9 A (9 vote lines) |
| 190–203 | `v1797491336` | C12 toolchain/MSRV conflict | A: bump to 1.85.0, record MSRV exception | DECIDED 7 A / 2 C. = **C12 MSRV** |
| 205–206 | MSRV exception entry | Record of the 1.85.0 pin | Approved exception | DECIDED; future change needs a new decision |
| 208–221 | `v1797565949` | C3 L30–L54 byte offsets | A: accept developer re-measure | DECIDED unanimous 9-0 |
| 223–232 | `v1797581928` | C16 **D3-ECC** route: fallback `ecc_decode` returns raw partial blocks / no correction vs native strip+16-symbol correction | **A: code fix in `memdio_rs/__init__.py` aligning fallback `ecc_decode` with native Rust per PARITY S4/S7/N2, no new exception** | **DECIDED** — 5 vote lines, all A (2441e95b, 92a9ff44, a43584f8, b6f8cc8c, cf29fd6c). Reason cites S4/S7/N2 + Ruling B |

So there are now **eight vote/decision entries (seven votes + the supervisor
scoping) plus the MSRV record entry** (9 rows) in the §1 table.

Pre-Phase-5 entries still cited by Phase 5 sources are unchanged:
`v1797077669` (`:107–120`); D-001 (`:6–18`, USER ACCEPTED `:59`); D-007
(`:50–51`, USER RATIFIED `:60`); D-005 (`:41–43`, marked historical at
`:54–55`); the Pending list (`:32–35`).

## 2. User-owned vs technical items (re-verified)

- `decisions.md:3–4` still declares the USER marking convention; only D-001
  and D-007 are marked USER among these entries.
- USER authority is still referenced by ledger lines 5 and 19 (any new exception
  needs explicit user approval) and by D-005 (`:41–43`) and the Pending list
  (`:32–35`).
- `v1797581928` is a **technical** decision (option A, 5 A votes, no user
  exception; option B would have required a user ruling). It is not a USER vote.

## 3. Consistency with the exception ledger and PARITY.md (re-verified)

- **Ruling A** (`decisions.md:155` Decision): `PARITY.md:166–169` and ledger
  lines 4/5/9/10/11 agree; E1/E2 closed because H7/H8 landed.
- **Ruling B**: Decision `decisions.md:141`, Reason `:142`; `PARITY.md:163–165`
  and ledger E4 cite line 142 (the Reason). Minor imprecision, non-substantive.
- **C12 MSRV**: repo state matches `decisions.md:205–206` —
  `memdio-rs/rust-toolchain.toml` channel `1.85.0`, `memdio-rs/Cargo.toml:8`
  `rust-version = "1.85"`, `parity.yml:50` / `rust.yml:42,103` 1.85.0,
  `rust-ai-tooling.md:5,26`. The ledger does not list MSRV (it is not a
  deviation).
- **C3 offsets**: 2,386 / 4,228 / LF 4,229 matches
  `plans/work-p5-c3-l30-54-bb-fix-s26.md:81,105,107–108`; the rejected 2,358
  falls inside L29 (2,302–2,384), documented at `:111–117`.
- **D3-ECC**: `v1797581928` Decision A is now the approved entry that
  criterion 16 (`plans/phase5-exit-criteria.md:20`) requires for that item. The
  ledger entry (D3 PENDING) predates the vote and must be updated by its owner
  once the code fix lands and is reviewed; until then the ledger is stale, not
  contradictory.

## 4. Unresolved decision items (narrowed)

1. **D3** (silent `Err(_)` fallback) and **D5** (API-surface asymmetry): still no
   approved `decisions.md` entry; criterion 16 PENDING (ledger line 19). Any
   exception needs USER approval (ledger 5, 19). **D3-ECC is no longer in this
   list**: `v1797581928` decided route A (code fix), so it is closed as a
   decision question.
2. **C4 naming vote `v1797482289`**: left REOPEN (`:172–173`); resolved by
   `v1797482345`. No action unless the record should be annotated.
3. **Pending list** (`decisions.md:32–35`): Agent37 `qolohnofwe` deletion
   (USER), phase-plan approval, Python CI red build ordering.
4. **D-005** (`:41–43`) says OPEN/user approval while `:54–55` marks it
   historical: wording inconsistency only.
