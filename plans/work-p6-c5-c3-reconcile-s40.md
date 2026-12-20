# C5↔C3 reconciliation memo — prep §2 frozen 160 vs signed C3 manifest (s40, rev 3)

UTC 2026-12-20T15:45Z · developer 3d3fc688 · read-only. Rev 3 applies all three changes from
`plans/review-p6-c5-c3-reconcile-s40-r2.md` (CHANGES_REQUESTED, sha256 `ec65b80ddf9f61e6d147d1cbc818274a48dfedaa489bfd03ad47a9822c117b10`); rev 2 closed rev 1 (`plans/review-p6-c5-c3-reconcile-s40.md`, sha256 `a108350a6ff9c4f7279f21cb808d58176b5ffa7ab9b585c65e072ec7c03e5a02`).
**Scope: no file outside this memo was created or modified; no gates weakened; nothing approved on the user's behalf.**

## 1. Disposition census of the frozen 160 (prep §2; unchanged)

Signed manifest `plans/c3-archive-manifest.json` (6034 rows; capture 2026-12-19T15:13:34Z): the 160 classify
**ARCHIVE CANDIDATE 93 / KEEP LIVE 64 / DEFER-USER-GATED 3**; `e6e42d8` (3011 R + 77 A records) contains 0/160.
- KEEP LIVE (64): rule `"cited by a live doc, or an approved live phase-6 control"`; 64/64 have inbound refs —
  e.g. `plans/action-items.md` ← decisions.md:51, status.md:308; `plans/d-mac-doc-addendum.md` ← status.md:272,309; `plans/e6-gate-contract-decision.md`.
- DEFER (3): `C7-release-gating (prep §5)`, no move until user signs — `plans/e6-acceptance-checklist.md`
  (status.md:367), `plans/e6-verify-completion.md` (status.md:383,387), `plans/release-cut-workflow.md` (decisions.md:323,328).

## 2. Signature facts and the actual hold predicate for the 93

- **The manifest IS signed**: decisions.md:334 records USER SIGNED manifest SHA-256
  `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab` (KEEP 2717 / ARCHIVE 3308 / DEFER 9); no outstanding sign-off.
- `approval_status: HOLD…` / `holds:[strict-link-acceptance-pending-signature]` are a **pre-signature capture
  snapshot**, identical on all 3,308 ARCHIVE rows — including the 3,029 that executed — so not the predicate.
- **Actual predicate (execution-time exclusion):** the C3 mover's external-reference / strict-link-acceptance pass
  held 279 of 3,308 ARCHIVE rows (`rows_searched=3308 rows_held=279 rows_eligible_to_move=3029`); the 93 are
  within that held 279. 64/3 never were ARCHIVE rows (citation rule / user gate).

## 3. Executed move set — exact composition and exceptions

3,029 executed rows = **3,011 tracked Git renames** (R records in `e6e42d8`) **+ 18 originally-untracked plain
adds** (destination exists, no rename pair, manifest `tracked: false`; content = frozen sha). The 18: 9 × `.md`
(s34-series: classifier-manifest, readme-draft, rules-audit, classifier-fix3-review, fix4-wording-result,
link-checker-rereview, readme-fix, readme-rereview, sample-review), 6 × `.txt` (review-p6-c3-sample-50,
temp_c8_lines, work-p5-c15-fresh, work-p5-c16 ×3), 2 × `.py` (work-p5-c16-probe/probe2), and 1 malformed path,
exact manifest bytes ``plans/work-p5-c6-exit-claims-s26.md`,content:`` (literal backtick+comma+`content:`;
destination ``plans/archive/work-p5-c6-exit-claims-s26.md`,content:`` same bytes on disk; ARCHIVE CANDIDATE,
`tracked:false`, destination exists — one of the 18 plain adds; rev 2 misnamed it `work-p6-c6`).
**Grammar/scope exceptions:** union of **25** rows violate the reviewed §8 grammar/vocab = 17 out-of-vocab scopes
(`phase5`×1, `phase6`×2, `phase6-c2`×9, `phase6-c4`×1, `phase6-c5`×1, `phase6-c6`×1, `other`×2) ∪ 9 non-Markdown
paths (overlap 1); basename-equal, wildcard-free (0/0). Join: signed rows ↔ commit ↔ tree; reviewer derived 3,011+18.

## 4. C5 schema/scope mapping and exact V1–V7 impacts

Manifest basis: 3,029 C3 + 4 C1 (§4, executed 4/4) = **3,033 rows**; 3,016 map to reviewed `SCOPE_VOCAB` today
(`work` 2,231 / `review` 781 / `legacy-roadmap` 4); the 17 out-of-scope + 9 non-Markdown rows (union 25) need an
owner/user vocabulary-or-exception decision first — C5 cannot self-approve new scopes.
**V1**: on the executed tree **preflight fails closed** — `v1_preflight` (validator.py:520-532) requires each C1/C3
source present, destination absent, hashes/tracking matched, and all 4 C1 + 3,029 C3 sources are already moved;
preflight is meaningful only against a reconstructed pre-execution fixture, and the already-executed set needs a
separately reviewed post-execution validation path. Postmove: the manifest parser still exits 2 on the 25 unmapped
rows. **V2**: per-operation evidence = 3,011 committed rename pairs + 18 untracked `mv` rows (dest-exists + frozen
sha), not a fresh TSV. **V4**: the 68 move-dependent §7 rewrite rows are prep-move **source** paths — verified
today 68/68 live, 0 archived — inapplicable while frozen sources stay live, so **deferred** under option A;
**except** the independent **R4 typo repair** `phase3-wheel极matrix.md` → `phase3-wheel-matrix.md` (prep §7 row
R4, L320; broken independently of any move; assigned to the separate C6 source-repair workstream) — preserved as
a rewrite row/owner in the regenerated inventory. V4 on an empty submitted table exits 2 by design; it must run
only against an inventory regenerated for the executed set. **V6**: settled operation records mirror the final
manifest basis (3,033 ± approved exceptions). **V7**: unchanged (protected live set, allowed-C4 evidence,
baseline rev semantics).

## 5. Historical baseline 392 vs the current live gate

`OK=594 WARN=0 FAIL=392` (exit 2) is the **historical signed/C5-captured baseline** (manifest
`acceptance.link_baseline`; `plans/c5-link-baseline-s40.json`). **Live re-measure 15:32:05Z**:
`python3 scripts/check_relative_links.py --root . --strict` → **exit 2, OK=608 WARN=0 FAIL=400** (60 files; 21
under `phase5-results/source-snapshot-s24/`; drift from snapshot copies, other-stream untracked docs, validator fixtures)
— 400 is the truthful current RED state; the gate is not weakened and acceptance stays held.

## 6. Recommendation (unchanged): option A

Base the C5 manifest on actual executed moves (3,029 + 4 C1); amend prep §2 to mark the frozen 160 superseded/
deferred per their dispositions and move nothing new; 93 stay live under the execution-time hold, 64 KEEP LIVE
unless citations are removed, 3 DEFER await user sign-off; acceptance held until C6 strict green + 25-row decision.

## Commands and exit codes (rev 3)

| Command | rc / result |
|---|---|
| join: signed rows ↔ `git show e6e42d8 --name-status` ↔ tree; `rg -n bfa34125 decisions.md` | 0 → 3029 = 3011 R + 18 A(untracked); scopes {work:2231, review:781, OOV 17}; non-MD 9; union 25; L334 USER SIGNED |
| manifest repr of malformed row; `rg "wheel.matrix\|极" plans/phase6-c5-prep-s23.md` | 0 → path ``plans/work-p5-c6-exit-claims-s26.md`,content:`` (tracked:false, dst exists); R4 row prep L3494, `极` typo L320 |
| `validator.parse_rewrite_rows(prep)`; review files untouched | 0 → 69 rows; 69/69 live, 0/69 archived (68 move-dependent + R4 typo); r1 sha256 `a108350a…`, r2 sha256 `ec65b80d…` (before/after) |
| `python3 scripts/check_relative_links.py --root . --strict` | 2 → `OK=608 WARN=0 FAIL=400`; 60 files, 21 in snapshot |
