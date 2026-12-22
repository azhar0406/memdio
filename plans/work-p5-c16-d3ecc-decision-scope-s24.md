# P5 C16 — D3-ECC decision boundary: neutral scope (s24)

**Task:** read `plans/work-p5-c16-decision-options-s24.md` (205 lines) and related material; compile a
**neutral** scope of the D3-ECC decision boundary — O1/O2 consequences, evidence needed, and owner —
**without recommending** an option; give exact line refs.

**Mode:** READ-ONLY. No source, test, evidence, `decisions.md`, plan, config, Git, network, benchmark,
or build was performed; only this report was written. All line refs below were re-read live this audit
(`2026-12-17T10:12:56Z`). This is a scope catalogue, not a decision: no option is chosen, ranked,
endorsed, or pre-authorized. C16 remains **PENDING/BLOCKED**.

**Naming note:** the task's "O1/O2" map to the documents' terms as follows — **O1 = Option A** (code
fix / align implementation), **O2 = Option B** (explicit user ruling / exception). This mapping is
stated explicitly in `plans/review-p5-c16-decision-options-s24.md:8` ("O1-equivalent (Option A code
fix) and O2-equivalent (Option B user ruling)"). A third, non-decision path is **Option C** (defer
with a re-check gate). O1/O2 are also named directly in `plans/work-p5-c16-user-brief-s24.md:11,19`.

---

## 1. The decision object (what is being decided)

Source: `work-p5-c16-decision-options-s24.md:14–42` (problem); disposition fix
`work-p5-c16-deviation-disposition-fix-s24.md:29–46,64–83,201–209`.

`ecc_decode` fallback (`memdio_rs/__init__.py:163–178`) and native `.so` produce different output on
valid, uncorrupted input (`:16–21`):
- **Partial-codeword length:** fallback returns `block[:223]` for a short final block instead of
  `block[:len(block)-32]`; correct only at 223-byte multiples (`:22–25`). Constants `RS_DATA_SIZE=223`,
  `RS_NSYM=32` at `__init__.py:56–57`.
- **Error-correction semantics:** native corrects up to 16 parity-byte errors; fallback is strip-only
  (`:26–27`).
- Both exported under the same public name via `_loader.py` → shipped surface divergence (`:29`).

The disposition fix classifies **D3-ECC (new, demonstrated)** at `:207` as "OPEN, blocks C16 — valid
partial-codeword length divergence + correction-semantics divergence; fix or explicit ruling;
source-matched rebuild before attributing to frozen source". This is distinct from D3 (corrupt
partial-block `Err` arm, `:206`) and from D5 (API-surface asymmetry, `:183–200`).

**Evidence limits (`:31–38`):** no source-matched `.so` rebuild has been run (installed `.so` mtime
`07:47:33Z`, hash `d70bd1e9…`, C12-rebuilt, not tie-recorded to source); clean full-frame path hidden
(zlib tolerates trailing parity); only corrupt input exposes the behavior. Re-verified live this audit.

---

## 2. O1 — Align implementation (code fix) — scope, consequences, evidence, owner

All refs `work-p5-c16-decision-options-s24.md` unless noted; O1 = Option A.

| Aspect | Exact scope / content | Line refs |
|---|---|---|
| **Scope** | Modify fallback `ecc_decode` to strip correctly on short blocks (`block[:len(block)-RS_NSYM]` for final partial block) | `:46–49` |
| **Decision required** | Whether the fallback also corrects errors or remains strip-only — this changes the documented contract | `:51–52` |
| **Consequences** | Corrects length discrepancy immediately | `:55` |
| | If strip-only: residual documented contract difference (native corrects, fallback does not) still needs an N2-scope exception ruling or further fix | `:56–58` |
| | If both correct: re-verify N2 boundary (same reject of corrupt partial blocks as native `Err`? CRC-valid but RS-unrepairable final block?) | `:59–61` |
| | §1.3 regression matrix becomes the acceptance test set (rows 0/1/32/33/222/223/224/254/255/446/447) | `:62–63`; matrix at disposition fix `:64–83` |
| | Post-fix: source-matched rebuild needed before attributing green state to frozen source (same-block parity evidence) | `:64–65` |
| **Evidence needed for C16 PASS** | Fallback code change (sha256 before/after) | `:68` |
| | §1.3 matrix all green | `:69` |
| | §1.4 corruption cases aligned (both correct, or divergence explicitly ruled) | `:70` |
| | Source-matched rebuild (new `.so` hash, source commit) + probe | `:71` |
| | `cargo test --locked` exit 0 (native side unchanged) | `:72` |
| **Owner / decision-maker** | The strip-only-vs-correct contract decision is for the **user** (`user-brief:15`: "The user must decide…"); implementation by a developer; no exception created by this path | `:51–52`; `user-brief:11–17` |

User-brief O1 framing (`work-p5-c16-user-brief-s24.md:11–17`): action = modify fallback `ecc_decode`
for short/partial RS blocks (`:14`); key decision = user chooses correction vs strip-only (`:15`);
requirement = if correction added, verify matching rejection for unrepairable inputs (`:16`); evidence
= source-matched native build with preserved commit and binary hash (`:17`).

---

## 3. O2 — Explicit acceptance (user ruling / exception) — scope, consequences, evidence, owner

All refs `work-p5-c16-decision-options-s24.md` unless noted; O2 = Option B.

| Aspect | Exact scope / content | Line refs |
|---|---|---|
| **Scope** | User approves `decisions.md` exception entry E7 (or E8) recording fallback `ecc_decode` as strip-only/no-correction and the partial-codeword length behavior as accepted documented divergence | `:76–81` |
| **Consequences** | No code change to fallback | `:84` |
| | Entry must state: (a) specific behavioral difference, (b) shipped under same public name, (c) user-approved exception not a bug, (d) N1/N2 scope context | `:85–88` |
| | D3 (corruption case) remains a separate open item unless the ruling also covers it | `:89–90` |
| | §1.3 matrix becomes the documented behavior benchmark (specification, not a test to green) | `:91–92` |
| **Evidence needed for C16 PASS (with exception)** | `decisions.md` entry E7/E8 (exact text, vote id, timestamp) | `:95` |
| | §1.3 matrix recorded as accepted specification | `:96` |
| | Three shipped paths checked (no silent substitution) | `:97` |
| | D3 and D5 dispositions stated in same ruling or referenced | `:98` |
| **Owner / decision-maker** | **Explicit user vote required** — "cannot be decided by the implementer or supervisor unilaterally" | `:100–101`; `user-brief:23` |

User-brief O2 framing (`work-p5-c16-user-brief-s24.md:19–25`): action = no code change (`:22`); key
decision = user explicitly approves an exception record in `decisions.md` (e.g., E7/E8) (`:23`);
requirement = exception describes difference, public API scope, N1/N2 classification (`:24`); evidence
= a-priori length matrix as final accepted-behavior specification (`:25`).

**Authorization caveat:** no E7/E8 entry exists; `decisions.md:127` (`v1797096405`) and `:144`/`:155`
(`v1797096661`, Ruling A = full byte parity, no exception for H7/H8) are the recorded rulings. O2
would require a new, separately authorized user vote — it is not pre-approved here.

---

## 4. Option C — Defer with re-check gate (no decision now)

All refs `work-p5-c16-decision-options-s24.md:105–122`.

- **Scope:** no action now; record the demonstrated divergence in the C16 evidence file and set the
  re-open gate (`:107–108`).
- **Consequences:** C16 stays PENDING (not FAIL/PASS) (`:111`); divergence documented, freeze intact
  (`:112`); a future task **authorized by the supervisor or the user** must (1) run §1.3 matrix and
  §1.4 corruption cases, (2) choose Option A/B or variant, (3) record outcome as C16 closure
  (`:113–117`); only option that delays without prejudicing (`:117`).
- **Evidence to reopen:** fresh probe on current tree (source-matched `.so` rebuild first, per §1.1)
  (`:120`); §1.3/§1.4 matrix results at that tree state (`:121`); decided option and implementation +
  evidence (`:122`).
- Owner of a future re-open task: supervisor or user (`:113`).

---

## 5. Adjacent boundaries that constrain the D3-ECC decision (not resolved here)

- **D3 (corrupt partial-block `Err` arm)** — `decision-options:126–152`: D1/D3/D3-ECC/D4/D5 each
  resolvable independently (`:128`); Rust caller `decode_bytes_with_header` (`lib.rs:541–560`) rejects
  via `None`, Python `ecc_decode` returns `block[:223]` with caller CRC-first (`:130–136`, re-verified:
  `lib.rs:541`). Open question = do both stacks agree on `Ok`/`None|Err` for a CRC-valid frame with a
  short corrupt final block; needs a valid same-input example (`:138–141`). Boundary: CRC rejects in
  both → may close as N1-behavioural (`:144–145`); CRC rejects in one only → confirmed shipping
  divergence needing a user ruling/scope decision (`:146–148`). Decision requires (i) CRC-scope check,
  (ii) same-input example, (iii) N1/N2 classification vs `PARITY.md:42`/`:43` (`:150–152`; N2 standard
  "same accept/reject at the same stage; when both accept, identical output bytes" verified at
  `PARITY.md:43`).
- **D5 (export asymmetry)** — `decision-options:156–180`: native-only `encode_to_signal_py`/
  `decode_from_signal_py` (`lib.rs:717–718`), slot helpers not PyO3-registered, Python counterparts in
  `memdio/core/multichannel.py:161–186,188–190`; harness-only → out of C16 (N3), shipped API →
  equivalence evidence or scope decision (`:171–176`). Owner = user/supervisor declaration (`:178–180`;
  `user-brief:43`).

---

## 6. What must be true for C16 PASS (preconditions, not a recommendation)

`decision-options:184–197`:
1. D3: same-input example + CRC-scope check + N1/N2 classification recorded (`:187`).
2. D3-ECC (new): **O1 code fix + green matrix OR O2 user ruling** (`:188`).
3. D4: historical claim grounded or dropped; shipped paths confirmed, no silent substitution (`:189–190`).
4. D5: export scope declared + evidence matched to that scope (`:191`).
Only when all four resolved can C16 be recorded PASS (`:193–194`); the truncated 243-line primary
review also needs the §A–§G completion (completion plan) before its register can be scored (`:194–197`).

---

## 7. Neutrality / conclusion

This is a **neutral scope catalogue**. O1 (code fix), O2 (user ruling/exception) and Option C (defer)
are presented with their exact consequences, evidence and owners as recorded in
`work-p5-c16-decision-options-s24.md` and `work-p5-c16-user-brief-s24.md`; **no option is recommended,
chosen, ranked, or pre-authorized**, and no `decisions.md`, ledger, evidence, or source action is
directed. The decision-options doc was itself reviewed **APPROVED** (`review-p5-c16-decision-options-s24.md:3`)
for neutrality and correctness. C16 stays **PENDING/BLOCKED**; D3-ECC remains open at disposition fix
`:207`. Read-only; no benchmark or mutation.

---

*Prepared for P5-C16-D3-ECC-DECISION-SCOPE (s24). Read-only; no benchmark.*
