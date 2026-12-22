# Phase 6 — F3a/F3b/F3c claims-tool hygiene plan (file-scoped)

**Task:** Phase 6 prep plan for the claims-tool residuals deferred from Phase 4.
**Sources read:** `.cao-tasks/20261212-phase4/residual-disposition.md` (F3a/b/c row:
*deferred to Phase 6, accepted-with-disclosure per claims r2*),
`plans/review-phase4-claims-tool-r2-20261212.md` (APPROVED; F3 = low-risk design
choices, acceptance basis), `plans/phase6-execution-plan.md` (C1–C7 ownership DAG),
`plans/phase6-stale-claims-20261212.md` (the stale-claims cleanup F3 folds into).
**Verified against the live tool** `memdio-rs/bench/results_to_claims.py` (505 lines)
and `memdio-rs/bench/test_results_to_claims.py` (22 tests) on 2026-12-12 ~23:25;
all r2 line numbers still match. No source was changed by this prep task.

---

## 1. Findings (current, verified state)

| ID | Finding | Verified location | Effect |
|---|---|---|---|
| **F3a** | wheel/manifest/source sha256 truncated to 16 hex + `…` in the emitted fragment, while the docstring (L9–11) and fragment header (L409–410) claim "full context" | `results_to_claims.py` L419 (`c.wheel_sha[:16]`), L420 (`c.manifest_sha[:16]`), L423 (`c.source_sha256[:16]`) | release-note integrity cannot be verified from the fragment alone; wording contradicts behavior |
| **F3b** | `_WHL_RE` is dead code; `--check` never enforces a wheel hash | L351 (`_WHL_RE = re.compile(r"\b[0-9a-f]{64}\b")`, unused), L370 (`triplets = [_N_RE, _IQR_RE, _HOST_RE]`) | extraction refuses missing wheel hashes, but the validation path does not — a coverage gap |
| **F3c** | `IQR=N/A` emitted by speedup/semantic claims does not match `_IQR_RE` (brackets required) | L349 (`_IQR_RE = …\[[^\]]+\]`), emissions L308 and L339 (`iqr="N/A"`) | the tool's **own output fails its own `--check`** — self-inconsistency |

CLI contract (verified, L442–505): `--results-dir DIR` (required), `--out FILE.md`,
`--check FILE.md`. Exit codes: `EXIT_OK=0`, `EXIT_REFUSAL=2`, `EXIT_INPUT=3` (L41).
In `--check` mode the exit is 2 if **violations OR refusals** exist (L493) — a
refusal-free bundle is required for a clean exit-0 self-scan proof.

## 2. Chunk placement and ownership

The Phase 6 execution plan's C1–C7 are all **docs** chunks; C4 (Claim corrector) owns
kept-live doc claims only and may not touch bench code. F3 is **tool code + tests**, so:

- **Propose chunk C8 — Claims-tool hygiene owner** (one developer, disjoint file set).
  Independent of C1–C6 (no shared files); may run in parallel with C1–C3. Its closure
  note must exist before C6 (Verification engineer) runs the final acceptance sweep.
- **Files C8 may touch (exact, exhaustive):**
  1. `memdio-rs/bench/results_to_claims.py` — the three fixes below.
  2. `memdio-rs/bench/test_results_to_claims.py` — new tests; existing 22 unchanged.
  3. `.cao-tasks/20261212-phase6/f3-closure.md` (new) — closure evidence note.
- **Files C8 must NOT touch:** `README.md` (C2), `plans/phase-plan.md` (C4),
  `plans/phase6-stale-claims-20261212.md` (stale-claims owner/C4 appends the F3 closure
  cross-reference from C8's note), frozen point-in-time records
  (`plans/review-phase4-claims-tool-*.md`, `.cao-tasks/20261212-phase4/*`),
  `phase4-results/**` (frozen evidence — read-only inputs), any `Cargo.toml`.
- **No live shipped fragment needs regeneration:** repo-wide grep for
  `wheel SHA256 = ` finds truncated-hash fragments only in frozen review/task records
  (3 files), not in any kept-live release doc. The data correction is forward-looking.

## 3. Fixes (design decisions, in dependency order)

### F3a — claims data correction + disclosure wording (do first)
- **Data:** emit **full 64-hex sha256** for wheel, manifest and source at L419/L420/L423
  (drop `[:16]` and the `…`). Field labels stay (`wheel SHA256 = \`<64hex>\`` etc.).
  Rationale: makes the docstring/fragment "full context" claim true and the fragment
  independent verifiable against `postfix-MANIFEST.txt` — the r2 concern.
- **Disclosure wording:** keep docstring L9–11 (now accurate); add one explicit
  hash-policy line to the fragment footer in `emit_claims` (after L410): hashes are full
  SHA256 (64 hex), verifiable against the cell manifest; truncated historical fragments
  predate this policy. No "approximate"/weakening language.
- **Alternative (not recommended):** keep 16-hex truncation and instead correct the
  docstring + footer to disclose it. This satisfies disclosure but leaves the fragment
  unverifiable standalone; choosing it requires a `decisions.md` entry (supervisor).

### F3b — tool guard (requires F3a)
- Make the wheel hash enforceable in `--check`: add a **wheel-specific** context regex
  `_WHEEL_CTX_RE = re.compile(r"wheel\s+SHA256\s*=\s*`?[0-9a-f]{64}", re.I)` and extend
  L370 to `triplets = [_N_RE, _IQR_RE, _HOST_RE, _WHEEL_CTX_RE]`. Keep `_WHL_RE` (L351)
  as the generic full-hash presence check (now also used, e.g. in the same guard set or
  documented as the extraction-side pattern) — no dead code remains.
- Why wheel-specific and not just `_WHL_RE`: a generic 64-hex token could be satisfied
  by the *source* hash while the wheel hash is missing/truncated; F3b names the **wheel**
  hash specifically. With F3a landed, the tool's own output satisfies the guard.
- Extraction-side refusal behavior (F1/F2 fixes, L255–312) is **not touched**.

### F3c — self-scan consistency (independent, land with F3b)
- Extend `_IQR_RE` (L349) to accept the documented sentinel:
  `re.compile(r"\biqr\b.*(?:\[[^\]]+\]|=\s*N/A)", re.I)`.
- Emissions at L308/L339 stay `iqr="N/A"` — N/A is the legitimate value for
  speedup/semantic claims (no IQR defined); the guard must accept what the tool
  legitimately emits. Do **not** broaden to arbitrary text after `iqr`.
- Result: `--check` on the tool's own freshly emitted fragment reports zero violations.

## 4. New tests (required; names fixed, additions only)

In `memdio-rs/bench/test_results_to_claims.py` (existing 22 must stay green):
1. `test_emit_full_sha256_no_truncation` — emitted fragment contains the full 64-hex
   wheel/manifest/source hashes (fixture values), no `[:16]`/`…` fragments.
2. `test_check_requires_wheel_hash` — a numeric-timing markdown block with n/IQR/host
   but **no** wheel hash (or a truncated 16-hex one) yields a violation line.
3. `test_check_accepts_iqr_na_sentinel` — a block with `iqr=N/A` plus the other context
   passes `_IQR_RE` (no violation).
4. `test_check_accepts_own_output` — round-trip: `emit_claims` output fed to
   `check_markdown` returns `[]` (self-scan, covers F3a+F3b+F3c together).

## 5. Acceptance checks (exact commands, expected results)

Run from repo root with the project venv (Python ≥3.11; plain `pytest` resolves to 3.9):

```sh
# A1 — suite green (22 existing + 4 new = 26)
.venv/bin/python -m pytest -q memdio-rs/bench/test_results_to_claims.py
#    expected: 26 passed, exit 0

# A2 — lint clean
.venv/bin/ruff check memdio-rs/bench/results_to_claims.py memdio-rs/bench/test_results_to_claims.py
#    expected: All checks passed!

# A3 — data correction on frozen evidence (read-only inputs; scratch outputs only).
#    Copy the canonical (non-" 2") artifacts of one cell into a scratch dir to avoid
#    the duplicate " 2" files confusing load_dir, then:
.venv/bin/python memdio-rs/bench/results_to_claims.py \
  --results-dir <scratch>/mac2-long --out <scratch>/claims.md
grep -E 'wheel SHA256 = `[0-9a-f]{64}`' <scratch>/claims.md
#    expected: every claim line carries a 64-hex wheel hash; the value equals the
#    wheel sha256 recorded in postfix-MANIFEST.txt (compare with sha256sum/grep).

# A4 — self-scan (F3c + F3b): zero violations on own output
.venv/bin/python memdio-rs/bench/results_to_claims.py \
  --results-dir <scratch>/mac2-long --check <scratch>/claims.md
#    expected: stderr "OK: … every numeric timing statement carries the context";
#    exit 0 iff the bundle has zero refusals (L493 semantics) — record the refusal
#    count; "FAIL:" must be absent regardless.

# A5 — negative guard (F3b): truncate the wheel hash in a copy of claims.md
.venv/bin/python memdio-rs/bench/results_to_claims.py \
  --results-dir <scratch>/mac2-long --check <scratch>/claims-truncated.md
#    expected: "FAIL: … line(s) …" naming the mutated line; exit 2.

# A6 — no truncation / no dead code remains
grep -n '\[:16\]' memdio-rs/bench/results_to_claims.py        # expected: no match
grep -n '_WHL_RE\|_WHEEL_CTX_RE' memdio-rs/bench/results_to_claims.py
#    expected: both defined AND referenced in the check path (no unused regex).

# A7 — closure record
ls -l .cao-tasks/20261212-phase6/f3-closure.md
#    note lists F3a/F3b/F3c each CLOSED with the A1–A6 outputs; the stale-claims
#    owner (C4) appends the cross-reference entry, closing the residual-disposition
#    F3a/b/c row ("resolve during Phase 6 stale-claims cleanup").
```

Frozen inputs for A3–A5: `phase4-results/mac2/results/long/` (canonical
`postfix-parity-mac.json`, `postfix-parity-summary.md`, `postfix-MANIFEST.txt`;
5 valid rounds ≥ MIN_ROUNDS=5). `phase4-results/a37/results/{short,long}` and
`composed2/results/{short,long}` are equivalent alternates. **No new measurements,
no benchmarks, no remote hosts** — regeneration reads frozen JSON only.

## 6. Risks / guardrails

- **Ordering:** F3b before F3a would make the tool fail its own `--check` (16-hex
  never matches a 64-hex guard). Land F3a → F3b+F3c in one commit-sized change.
- **Exit semantics:** `--check` exits 2 on refusals even with zero violations (L493);
  acceptance A4 must read the stderr OK/FAIL line, not the exit code alone.
- **Duplicate artifacts:** every cell dir holds `" 2"` copy files; use a scratch copy
  of the canonical three files for A3–A5 (do not edit or delete the frozen copies).
- **No weakening:** refusal rules (n<5, UNSTABLE, no per-round samples), the ±5-line
  context window, and the F1/F2 fixes stay byte-for-byte; ruff must stay clean.
- **Ownership:** C8 never edits docs owned by C1–C7; the stale-claims inventory entry
  is appended by its owner (C4) from C8's closure note, keeping the DAG disjoint.
- **Decision point (supervisor, non-blocking):** full-hash emission (recommended, §3
  F3a) vs truncate-and-disclose alternative; the alternative needs a `decisions.md`
  entry before implementation. Default proceeds with full hashes per r2's integrity
  concern — no user question is required to start.