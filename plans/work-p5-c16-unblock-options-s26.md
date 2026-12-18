# P5 C16 — unblock options: O1/O2 and D3/D4/D5, with decision owners (s26)

**Task:** lay out the available options for resolving the C16 scope/decision items (O1, O2, D3,
D4, D5), mark which choices are user decisions, and cite the s26 brief.
**Mode:** READ-ONLY. Only this report file was written. No source, test, evidence, decision, plan,
config or fixture file was edited, created or moved; no Git mutation; no test, build, probe,
benchmark or network call. Commands used: `ls`, `stat`, `wc`, `sha256sum`, `grep`, `sed`,
`git status --porcelain` (read-only).
**Capture:** 2026-12-17T13:49–13:53Z. **Repo:** `/home/node/work/memdio`, branch `phase5-parity`,
`HEAD e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`); only ` M status.md` among tracked files.

**Citations convention.** `brief :N` = `plans/work-p5-c16-brief-s26.md` line N; `options :N` =
`plans/work-p5-c16-decision-options-s24.md`; `note :N` = `plans/work-p5-c16-decision-options-note-s24.md`;
`scope :N` = `plans/work-p5-c16-d3ecc-decision-scope-fix-s24.md`; `disposition :N` =
`plans/work-p5-c16-deviation-disposition-fix-s24.md`; `facts :N` =
`plans/work-p5-c16-options-facts-s26.md`.

**Status of the sources used.** The s26 brief is the consolidation the task points at, but its own
review is **CHANGES_REQUESTED** (`plans/review-work-p5-c16-brief-s26.md:3`), so it is cited here for
the *decision list* (`brief :307–329`) and for anchors that were independently re-read; the option
facts were separately re-verified in `facts` (see its §0 and §9). `options` is APPROVED
(`plans/review-p5-c16-decision-options-s24.md:3`), `scope` is APPROVED
(`plans/review-work-p5-c16-d3ecc-decision-scope-fix-s24.md:3`). No option is selected, ranked or
pre-authorized in this file.

---

## 0. Decision ownership legend

| Marker | Meaning | Where the decision is recorded |
|---|---|---|
| **USER** | Only the user may decide/authorize (explicit vote or written ruling) | a new `decisions.md` entry with vote id/timestamp, or an explicit user ruling as already done for C12 (`decisions.md:205–206`) |
| **SUPERVISOR** | Supervisor authorization of a task/scope; cannot substitute for a USER decision | authorized task naming the file/action (e.g. companion write, `scope :331–337`) |
| **REVIEWER** | Independent verification; a reviewed finding is evidence, not a decision | a `plans/review-*.md` with a verdict |
| **DEV** | Implementation/evidence production by a developer | a `plans/work-*.md` report plus evidence artifacts |

**Current state:** no USER decision exists for any C16 item (`decisions.md` has 0 hits for `C16`,
`E7`, `E8`, `ecc_decode`, `ECC`; bounded search recorded in `facts` §1), and the exception ledger
holds only E1–E5 with no C16/ECC row (`plans/phase5-exception-ledger.md:7–13,19`). C16 is **PENDING**
(`phase5-results/INDEX.md:26`) and its primary evidence file is truncated and pinned
(`phase5-results/c16-divergence-review.md:242–244`).

---

## 1. Decision map (what blocks what)

| ID | Question | Owner | Options (labels) | Unblocks | Does **not** unblock |
|---|---|---|---|---|---|
| **U1** | Which route resolves D3-ECC? | **USER** (O2/exception and O1 direction); SUPERVISOR may authorize a deferral task | R1 O1 code fix · R2 O2 exception · R3 defer · R4 reviewed no-divergence | D3-ECC (alone) | D3, D4, D5, D1, companion, C16 PASS |
| **U2** | If O1: does fallback `ecc_decode` correct errors or stay strip-only? | **USER** (`options :51–52`; `note :21–23`) | O1-s strip-only · O1-c add correction | exact contract + test set for O1 | D3/D5; residual difference if strip-only |
| **U3** | If O2: exact exception text and scope | **USER**, explicit vote (`options :100–101`; `note :35–37`) | accept difference · extend ruling to D3/D5 or not | D3-ECC via exception | anything the ruling does not expressly cover (`options :89–90`) |
| **U4** | D3 evidence (CRC scope + CRC-valid same-input corrupt-final-block example) | DEV produces; SUPERVISOR authorizes task; **USER** only if a resulting divergence needs a ruling | D3-a evidence+classify · D3-b reviewed no-divergence · D3-c user ruling/scope | D3 | D3-ECC, D5 |
| **U5** | D4 historical claim: ground or withdraw | DEV (record owner) + REVIEWER; no USER vote needed | D4-a ground in source/commit · D4-b withdraw/annotate via companion · D4-c cite only the shipped-path finding | D4 | D3-ECC, D3, D5 |
| **U6** | D5 export scope: harness-only or shipped public API? | **USER or SUPERVISOR** declares (`scope :281–282`; `brief :323–325`) | D5-h harness-only · D5-s shipped + evidence · D5-e documented scope decision | D5 | D3-ECC, D3, D4 |
| **U7** | Authorize the C16 companion completion (§A–§H) | **SUPERVISOR** (explicit task naming the path) | authorize · defer | C16 register can be scored | does not resolve technical items by itself |
| — | D1 reconciliation | DEV + REVIEWER (separate item) | — | D1 only | — |
| — | D2 | closed (N1, corrected numbers) | — | — | — |

D1/D2 are listed for completeness only; the task scope here is O1/O2 and D3/D4/D5. Item
independence is recorded: D1/D3/D3-ECC/D4/D5 “each may be resolved independently”
(`options :128`), but C16 PASS needs all applicable items plus the completed register
(`options :184–197`; `scope :286–316`).

---

## 2. U1 — C16/D3-ECC route options

The four live routes; O1/O2 are **not exhaustive**, and no route is ranked (`scope :19–22,213,302`; `brief :73–145`):

| Option | Scope | Evidence required | Owner/actor | What it closes | Preconditions / failure modes |
|---|---|---|---|---|---|
| **R1 O1 — code fix** (`brief :79–101`; `options :46–72`; `scope :126–151`) | Align fallback `ecc_decode` with native semantics; decide strip-only vs correction (U2) | before/after sha256; 14-row matrix (0,1,31,32,33,222,223,224,254,255,256,446,447,500) green; corruption cases aligned; source-matched `.so` rebuild + probe; `cargo test --locked` exit 0; plus malformed-tail cases (see §3) | DEV implements; USER decides U2; REVIEWER verifies | D3-ECC only (path-specific) | No source-matched rebuild yet (`options :34–40`); if strip-only remains, residual correction difference still needs a fix or a USER ruling (`options :56–58`) |
| **R2 O2 — exception** (`brief :103–123`; `options :76–101`; `scope :152–176`) | USER approves a `decisions.md` exception recording the accepted difference under the same public name | exact entry text + vote id/timestamp; matrix recorded as accepted specification; shipped paths checked; D3/D5 dispositions stated or referenced | **USER only** (explicit vote); DEV/REVIEWER supply evidence | D3-ECC only, within the ruling's stated scope | No E7/E8 entry exists; supervisors/implementers cannot approve (`options :100–101`); does not waive D3/D5 (`note :36–37`) |
| **R3 defer — Option C** (`brief :125–134`; `options :105–122`; `scope :177–205`) | Keep C16 PENDING behind a re-check gate; no route chosen now | re-check gate conditions (fresh probe on a source-matched rebuild, matrix, corruption/full-frame cases) | SUPERVISOR/USER authorizes the future task | nothing now; preserves the decision | Counts as neither O1 nor O2 closure (`note :55–58`); C16 remains PENDING/BLOCKED |
| **R4 reviewed no-divergence** (`brief :136–145`; `scope :208–227`; `plans/work-p5-c16-completion-plan-s24.md:194–204`) | Independent reviewer shows the contested item is not a shipped divergence, with cited paths and reachability analysis | review with evidence; for D3-ECC it must address the demonstrated installed-pair helper divergence, not just the hidden clean full-frame path | REVIEWER; SUPERVISOR authorizes the review task | the specific item found non-divergent | No such finding exists or is pre-authorized (`scope :223–224`); evidence stays path- or item-specific (`scope :313–315`) |

**Route → item coverage.** R1/R2/R4 apply per item. Choosing R1 or R2 for D3-ECC leaves D3, D4, D5
and D1 untouched; C16 PASS still requires them (`scope :286–316`; `options :184–197`).

---

## 3. U2 — O1 sub-decision and exact evidence set

**Question (USER):** after the short-block slice is fixed, does the fallback also perform
Reed–Solomon error correction, or stay strip-only? (`options :51–52`; `note :21–23`)

| Sub-option | Behaviour | Consequence | Additional evidence |
|---|---|---|---|
| **O1-s strip-only** | Correct *length* only; fallback still does no correction | Residual correction-capability difference remains; needs a further fix or an explicit USER-approved exception (`options :56–58`) | Matrix green + a recorded statement that native corrects while fallback strips; N2 (`PARITY.md:43`) covers malformed reject semantics, not valid-input length differences |
| **O1-c add correction** | Fallback corrects like native | Must re-verify same-input boundary/rejection behaviour (`options :59–61`); more code and test surface | Matrix + corruption cases (`disposition :89–98`) + rejection-path comparison with native |

**O1 precision required by review (must be part of any O1 task):** the short-block slice
`block[:len(block)-RS_NSYM]` applies only to a valid final codeword of 33–254 bytes; full 255-byte
blocks must not be re-sliced; Python and Rust currently treat malformed tails differently (Python
appends a <32-byte tail verbatim and enters the loop at exactly 32 bytes; Rust loops only while
`rest.len() > nsym` and does not append such tails) (`memdio_rs/__init__.py:170–178`;
`memdio-rs/src/lib.rs:160–197`; `plans/review-work-p5-c16-brief-s26.md:7`). The 14 valid-message
lengths are not a malformed-input proof; a same-input malformed-tail/rejection set must be specified
separately before any parity claim.

**Evidence obligations (R1 path)** — `options :67–72`; `scope :137–148`; `note :17–19`:
1. fallback code change with before/after sha256;
2. full 14-row matrix green;
3. corruption cases aligned or explicitly ruled;
4. source-matched native rebuild (new `.so` hash + source commit) and probe;
5. `cargo test --locked` exit 0 (native unchanged);
6. malformed-tail cases (new requirement from the review above).

---

## 4. U3 — O2 exception scope (USER vote)

**Question (USER):** approve an explicit exception, and state its exact scope.

Required content of the `decisions.md` entry (`options :85–88`; `note :28–30`):
(a) the specific behavioural difference (partial-codeword length and/or correction semantics);
(b) that it ships under the same public name via `_loader.py`; (c) that it is a user-approved
exception, not a bug; (d) the N1/N2 scope context.

| Sub-option | Scope of the ruling | Effect |
|---|---|---|
| **O2-core** | Only the fallback `ecc_decode` difference | Closes D3-ECC only; D3/D5 stay open (`options :89–90`) |
| **O2-extended** | Expressly also covers D3 and/or D5, with the corresponding evidence referenced | Closes only the items expressly named and evidenced; must state each item's basis |
| **O2-declined** | No exception | D3-ECC must be resolved by O1 or a reviewed no-divergence finding, or C16 stays blocked |

**Governance:** explicit USER vote only; implementers/supervisors cannot approve
(`options :100–101`; `note :35–37`; `brief :316–318`). A vote alone is not evidence: the exception
entry plus the accepted-specification matrix and the shipped-path check are required
(`options :94–98`). No E7/E8 text exists now and none may be prefilled
(`plans/phase5-exception-ledger.md:19`).

---

## 5. U4 — D3 (corrupt trailing-partial-block boundary)

**Question:** for a *CRC-valid* frame whose final RS block is a short corrupt block, do the two
stacks return the same bytes / `Ok(String)` / `None`? (`options :138–141`; `brief :186–223`).

| Option | What is done | Evidence | Owner | Outcome |
|---|---|---|---|---|
| **D3-a evidence + classify** | Analyse CRC scope on both callers; construct a CRC-valid same-input example with a corrupt short final block; record both outcomes; classify against `PARITY.md:42` (N1) / `:43` (N2) | both callers check payload CRC before ECC (live: `memdio-rs/src/lib.rs:550–552,554`; `memdio_rs/__init__.py:366–368`); recorded inputs/outputs; classification statement | DEV + REVIEWER; SUPERVISOR authorizes | If both reject at the same stage → may close as N1-behavioural (`options :144–145`); if only one rejects → confirmed divergence needing a USER ruling or scope decision (`options :146–148`) |
| **D3-b reviewed no-divergence** | Reviewer proves no CRC-valid frame can carry a corrupt short final block on the shipped path (reachability/CRC-coverage argument) | cited code paths + CRC coverage proof | REVIEWER | Closes D3 without an exception, if the finding holds (`scope :296–298`) |
| **D3-c user ruling** | If divergence is confirmed and accepted, USER approves a scope decision/exception | exact ruling + evidence above | **USER** | Closes D3 only as stated |

**Do not infer D3 from a hypothetical** (`options :150–152`; `brief :203–207`). The stale sentence
in `options :131–133` (“returns `Err` … rejects via `None`”) is superseded: live Rust keeps the data
prefix and returns `Ok` (`lib.rs:182–192`), and the caller falls back to the raw payload on an RS
error (`:554`); the corrected flow is in `scope :233–270` and `brief :186–223`.

---

## 6. U5 — D4 historical silent-substitution claim

**Question:** ground the pre-H8 claim in a source/commit, or withdraw it from C16 citation
(`disposition :153–158`; `brief :224–250`).

| Option | What is done | Evidence | Owner |
|---|---|---|---|
| **D4-a ground** | Locate the historical commit/blob showing the silent `ImportError` substitution; record path + commit; state whether it was ever a shipped path | commit sha/blob + review | DEV (record owner) + REVIEWER |
| **D4-b withdraw/annotate** | Do not edit the pinned primary review; in the authorized companion's §B register, record the historical claim as withdrawn/unverified (the review itself says “D4 rescinded”, `:238–240`; the disposition requires ground-or-drop, `:153–158`) | companion §B (§E evidence row) + review | DEV + REVIEWER; SUPERVISOR authorizes companion (U7) |
| **D4-c bounded citation** | Cite only the closable shipped-path finding (“no live silent substitution; fail-loud `except ImportError` at `memdio/core/multichannel.py:150–152`”) and mark the historical sentence unverified | evidence of the three shipped paths (`disposition :160–165`) | REVIEWER |

D4 closure does not close D3-ECC (`disposition :160–165`). D4 alone does not require a USER vote;
only if a *new* exception/scope decision were needed would USER approval apply.

---

## 7. U6 — D5 export/surface asymmetry

**Question (USER or SUPERVISOR declaration):** are the native-only exports harness utilities or
shipped public API? (`scope :272–282`; `brief :251–288`; `options :156–180`).

Live surface: PyO3-registered `encode_to_signal_py` / `decode_from_signal_py`
(`memdio-rs/src/lib.rs:670,678,717–718`), `mc3m_encode_py` / `mc3m_decode_py` (`:712–713`); Rust
`pub` helpers `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` (`memdio-rs/src/multichannel.rs:582,600`)
are **not** PyO3-registered; Python counterparts `_bytes_to_slots` / `_slots_to_bytes` / `encode`
(`memdio/core/multichannel.py:161,180,188`); cross-language tests are definitions only
(`tests/test_rust_dsp_cross_language.py:461,511,521`).

| Option | Declaration | Evidence required | Effect |
|---|---|---|---|
| **D5-h harness-only** | Names are internal/harness, outside the shipped contract (the companion's §A requires an evidence-based caller/usage check; if unresolved it must say **UNFINISHED**, not “undocumented deviation” — `plans/work-p5-c16-completion-plan-s24.md:152–157`) | evidence of entry points/consumers; boundary preserved; explicit basis (note: `PARITY.md:44` defines N3 as *loader opt-in*, not “harness-only” — do not rely on the label) | D5 out of C16 scope, if the declaration and evidence hold |
| **D5-s shipped + evidence** | Names are shipped public API | surface-specific equivalence/contract matrix — not the byte-oriented 14-row ECC matrix applied blindly; text→signal and signal→text have different inputs/framing (`memdio-rs/src/lib.rs:665–679`); representative boundaries; recorded source-matched run | D5 closes only with the matched evidence |
| **D5-e documented scope decision** | Shipped but asymmetry accepted by an authorized scope decision | decision record + rationale + evidence limits | D5 closes as decided, not as equivalence |

Owner of the declaration: user/supervisor (`scope :281–282`); evidence produced by DEV, verified by
REVIEWER. Test *definitions* do not count as executed evidence (`disposition :193`).

---

## 8. U7 — evidence-register gate (SUPERVISOR)

The truncated primary review remains byte-exact; the companion completion (§A–§H, recommended path
`phase5-results/c16-divergence-review-completion-s24.md`) is the only way its register can be
scored, and writing it requires a separate explicit authorization
(`plans/work-p5-c16-completion-plan-s24.md:147–150`; `scope :307–311,331–337`; `brief :289–306`). No C16 PASS can be recorded before the companion,
the technical items above, and any needed USER rulings are in place (`scope :313–316`;
`phase5-exit-criteria.md:20`). The exception ledger is updated only *after* a decision and evidence
exist (`plans/phase5-exception-ledger.md:19`); `phase5-results/INDEX.md:26` changes only on real
evidence.

---

## 9. User-only decision sheet (nothing decided here)

| # | USER question | Options to choose from | Prerequisite | Record to create |
|---|---|---|---|---|
| **UD-1** | Resolution route for D3-ECC/C16 (U1) | R1 O1 code fix · R2 O2 exception · R3 defer · R4 reviewed no-divergence | none (choice is the gate) | ruling/vote; R3 needs a re-check gate statement |
| **UD-2** | If R1: fallback semantics (U2) | O1-s strip-only · O1-c add correction | UD-1 = R1 | decision text; then DEV evidence |
| **UD-3** | If R2: exception text and scope (U3) | O2-core · O2-extended · decline | UD-1 = R2 | new `decisions.md` entry with vote id/timestamp |
| **UD-4** | If D3 divergence is confirmed: accept or fix (D3-c) | accept with scope decision · require parity fix | D3-a evidence produced | decision/ruling + evidence reference |
| **UD-5** | D5 classification (U6) | D5-h harness-only · D5-s shipped + evidence · D5-e scope decision | none (declaration first) | declaration + evidence basis |
| **UD-6** | Whether to extend any exception to D3/D5 | extend · keep separate | UD-3 or UD-4 | explicit scope wording |

Supervisor-only authorizations (not user votes): U4/U5/U7 task authorization; the D4 record
correction; the companion write. Reviewer-only outputs: R4/D3-b/D4 findings. Nothing in this table
is a recorded decision; no name, date, vote or exception text is invented.

---

## 10. Interaction matrix (what a route choice leaves open)

| Chosen route | D3-ECC | D3 | D4 | D5 | D1 | Companion | C16 |
|---|---|---|---|---|---|---|---|
| R1 O1 (+U2) | closes on path-specific evidence | open (needs D3-a/b/c) | open until ground/withdraw | open until declaration | open | still required | PENDING until all |
| R2 O2 (+U3) | closes within ruling scope | open unless extended | open unless extended | open unless extended | open | still required | PENDING until all |
| R3 defer | open | open | open | open | open | still required | PENDING (no closure) |
| R4 no-divergence (per item) | closes if finding holds for the installed pair | closes only if its own finding holds | n/a | closes only if its own finding holds | open | still required | PENDING until all |

Independent technical items can proceed in any order; this is a dependency statement, **not** a
route recommendation.

---

## 11. Citation index — what the s26 brief says, and its review status

| Brief section | Content used here | Brief lines | Review note |
|---|---|---|---|
| §1 | Contract, C16 PENDING, truncated evidence, dependency correction | `:45–71` | review item 5 required the full Phase 6-entry relation; used only for C16 facts here |
| §2 | O1, O2, Option C, reviewed no-divergence; O1/O2 not exhaustive | `:73–145` | review items 1–2 require route-citation precision; this file attributes the no-divergence route to `scope :208–227` and the completion plan `:194–204` |
| §3 | D3-ECC probe, provenance limit, OPEN/blocks | `:147–185` | verified; probe values independently reproduced (`facts` §4) |
| §4 | D3 corrected control flow and required checks | `:186–223` | verified against live code (`facts` §5) |
| §5 | D4 corrected facts; historical claim unverified | `:224–250` | verified (`facts` §6) |
| §6 | D5 surface facts; scope declaration owner | `:251–288` | review item 4 requires surface-specific evidence; adopted in §7 above |
| §7 | Other conditions (D1, D2, evidence completion) | `:289–306` | context only |
| §8 | The six open user questions | `:307–329` | mapped to UD-1…UD-6 above |

Brief review state: **CHANGES_REQUESTED** (`plans/review-work-p5-c16-brief-s26.md:3`), with required
changes at `:7–11`; its “Verified” paragraph confirms O1/O2/defer/no-divergence are presented
without selection and C16 is recorded PENDING. This file therefore cites the brief but does not
treat it as approved fact; each technical anchor is from the live files.

---

## 12. Read-only statement

Only `plans/work-p5-c16-unblock-options-s26.md` was written. No other repo file was created,
modified or moved; no Git mutation; no test, build, probe, benchmark or network access. All line
references and status facts above were read live at 2026-12-17T13:49–13:53Z on a worktree that other
sessions are writing to continuously.
