# Review — `plans/phase-plan.md` (R2, independent reviewer pass)

Verdict: **CHANGES_REQUESTED**

Reviewed: `plans/phase-plan.md` (180 lines) against `.cao-tasks/20261205-phase0-resume/
HANDOFF-2026-12-11-supervisor-restart.md` and `status.md`. Focus: internal consistency,
contradictions with handoff/status, unsupported Phase 1–6 inferences, and whether the
4 open questions are the right ones. Ground-truth facts (git 62096dd / origin 6f7ba48,
D5/D4/C/D done, E held) come from live checks performed this session.

---

## 1. Internal consistency (logic / scope)

1. **The "tag cut" is placed in two phases.** Phase 0 exit criteria (line 70) list
   "…artifacts committed with SHA256s, **tag cut**", while Phase 1 work item 5
   (line 85) is "Release cut: **tag**, publish wheels…". A release tag cannot be both a
   Phase 0 exit condition and a Phase 1 deliverable. Given the standing rule "no push,
   no tag, no release … without explicit authorization" (HANDOFF §8, line 97), the tag
   belongs in Phase 1 only; Phase 0 exit should stop at verified artifacts + SHA256s.

2. **Phase 0 completion is stated two inconsistent ways.** Line 33 says "PREPARATION
   COMPLETE (~95%); execution gates not run", but line 70 says the exit criteria are
   "**Not met today**". "~95% complete" and "not met" are reconcilable only if the doc
   defines what the 95% measures (prep vs execution). It does not, so "~95%" is an
   unsupported quantitative claim sitting next to a "not met" verdict.

3. **Rust CI claim vs E2 caveat are in tension.** Line 40 asserts "12/12 jobs green …
   (cargo test 3.11–3.14 + maturin wheels ubuntu/macos)"; line 44 (E2) then says the
   wheel legs were exercised "only macOS 3.13 + Ubuntu 3.14, so 'ubuntu/macos ×
   3.11–3.14' is NOT demonstrated". If 12/12 includes the wheel jobs, the matrix is
   demonstrated; if not, the parenthetical in line 40 is misleading. The two rows need
   an explicit reconciliation of what "12/12" actually covers.

4. **Sequencing diagram disagrees with per-phase entry criteria.**
   - Phase 5 entry (line 139) = "Phase 2/3 stability", but the diagram (lines 162–163)
     also routes Phase 4 → Phase 5. Phase 4 (bench program) is absent from Phase 5's
     stated entry, so the diagram implies a dependency the text does not.
   - Phase 6 entry (line 151) = "Phase 1 released", but the diagram (line 166) shows
     Phase 6 depending only on Phase 5. "Phase 1 released" is already true before
     Phases 2–5 run, so the entry is either wrong or trivially always satisfied.

---

## 2. Contradictions with handoff / status

`phase-plan.md` is a pre-action snapshot (authored before the five actions were
authorized and executed). Its Phase 0 "done" table now contradicts the handoff and
`status.md`:

5. Line 3: "nothing committed, pushed, deleted, or run on any remote host" — **false**:
   D4 is committed (`62096dd`), D5 deleted 3 root files, C/D ran on remote hosts
   (HANDOFF §4 lines 42–48; `status.md` lines 132–135).
6. Line 39: "`phase0-commit` = `phase0-ci-verify` = `origin` = `6f7ba48`" — now the two
   branches are `62096dd`; only `origin` is still `6f7ba48` (HANDOFF §3; verified live).
7. Line 47: "E5 **NOT STARTED**" — now DONE, GREEN 18/18 both hosts (`status.md` line 135).
8. Line 49: "D4 … **uncommitted**" — now committed (`62096dd`).
9. Line 50: "D5 … **NOT DELETED**" — now deleted (`status.md` line 132).
10. Line 59: C "produces `e4-a37-buildtree-md5.md` (still absent)" — file now present
    (5,543 B).
11. The "Blocked on explicit user authorization" table (lines 54–62) lists D5 / C / D /
    D4 as awaiting user go. All four were authorized and are DONE; only E remains held
    (HANDOFF §4; `status.md` lines 132–136). The table's blocking premise is obsolete.
12. Line 42: "1 modified tracked file (`.gitignore`, D4 patch, uncommitted)" — the
    `.gitignore` change is now committed; the workspace is untracked docs + committed
    `.gitignore`.

These are consequences of staleness, not of the plan's logic — but the plan is cited as
the authoritative plan by `backlog.md` (line 6) and `status.md` (line 109), so the stale
Phase 0 table actively misleads.

---

## 3. Unsupported Phase 1–6 inferences (per phase)

13. **Phase 1 (MEDIUM)** — the execute half (D5/D4/C/D/E) is well-supported by the four
    authorizations and the E6 runbook. The "release cut" half (tag + publish, line 85)
    is a scope **expansion** with no grounding: nothing in the evidence authorizes
    publishing, and the hard rule forbids it without explicit go. Split it — Phase 1 =
    execute + evidence; release cut = a separately authorized step.
14. **Phase 2 (MEDIUM-HIGH)** — well-supported (documented, reproduced red Python CI).
    Confidence and placement are reasonable; no change requested beyond the entry
    softness (line 101 offers two unrelated entry conditions).
15. **Phase 3 (MEDIUM)** — the specific interpreter list "cp311/312/313 Linux and
    cp312 macOS" is **asserted, not sourced**. Line 113 says these are "currently
    UNVERIFIED", which presupposes they *are* the targets. The only grounding is the E2
    caveat (line 44). Reword to "proposed targets to confirm" and bind them to Q4.
16. **Phase 4 (MEDIUM-LOW)** — the "≥5 alternating repeats, median+IQR" methodology
    (line 125) is a sound standard but is **not sourced from any runbook**; it is the
    author's own. The "semantic ≥1.3×" threshold is inherited from line 61 without a
    definition of "semantic", and Phase 4 then proposes to *define* it (line 125) —
    circular: the phase defines the very thing its gate depends on.
17. **Phase 5 (LOW)** — grounded in the `rust-ai-tooling.md` parity rule; specifics like
    `ecc_encode(300)==364` (line 137) are illustrative, not verified. LOW confidence is
    honest; keep it.
18. **Phase 6 (LOW)** — grounded (11 stale statements, root-level doc sprawl). Only the
    entry mismatch (item 4) needs fixing.

---

## 4. Are the 4 open questions right?

The four questions (lines 173–176) are **well-targeted and mutually orthogonal**:
Q1 (numbering) is forced by the docs/history disambiguation (lines 26–27); Q2 (Phase 1
vs Phase 0 done) is forced by the tag-cut duplication (item 1); Q3 (Python CI placement)
by the red build (line 66); Q4 (wheel scope) by Phase 3's inferred targets (item 15).
All four are the right questions to ask.

**Missing questions that should be added:**
19. **Is release/tag/publish in scope at all**, or does this engagement stop at verified
    artifacts + recorded SHA256s? Q2 gestures at it but never asks the scope-of-release
    question the hard rule (HANDOFF line 97) forces.
20. **Who owns the "semantic ≥1.3×" speedup threshold and its measurement definition?**
    Phase 4 assumes the plan can define it, but it is a product claim the user must own.
21. **Must the two open disclosures be closed before Phase 0 exit** — the D4
    branch-topology deviation (HANDOFF §3, line 35) and the D-001 Mac locale ruling
    (HANDOFF §6.1) — or is "E6 green" sufficient to declare exit?

---

## 5. CHANGES_REQUESTED (concrete, prioritized)

1. **(Blocker) Refresh or quarantine the Phase 0 "done" table** (lines 37–52, 54–62):
   either update it to post-action reality (62096dd, D5/D4/C/D DONE, E held) or add a
   dated "superseded by `status.md` 2026-12-11 session 3" banner, since `backlog.md`
   and `status.md` cite this file as the plan.
2. **Resolve the tag-cut duplication** (lines 70 vs 85): keep the tag in Phase 1 only;
   change Phase 0 exit to "verified artifacts + SHA256s recorded, no tag".
3. **Drop or justify "~95%"** (line 33) and define what "Phase 0 complete" means
   relative to "exit criteria not met" (line 70).
4. **Reconcile the CI claim** (line 40) with the E2 matrix caveat (line 44) — state
   explicitly which of the 12 jobs cover wheels vs cargo-test.
5. **Fix the sequencing text/diagram mismatch**: Phase 5 entry (line 139) should name
   Phase 4 too (or drop Phase 4 from the convergence), and Phase 6 entry (line 151)
   should match the diagram (Phase 5 complete, not "Phase 1 released").
6. **Split Phase 1** (line 74–87) into execute (authorized) vs release-cut (separate
   authorization), and reword Phase 3's target list (line 113) as "proposed, to confirm".
7. **Add the three missing open questions** (items 19–21) to lines 171–176.

---

## What I could not verify (out of scope / no external access)

- The literal "12/12 CI jobs" and the "45/45 pytest + 43/43 cargo" figures (lines 40–41)
  were not re-run; they are treated as within-doc claims to reconcile, not as externally
  re-verified facts.
- The "semantic ≥1.3×" threshold's provenance beyond the E6 runbook.
- Remote-host facts (E5/E6 transcripts, Agent37 instance state) — planning-only mode.
