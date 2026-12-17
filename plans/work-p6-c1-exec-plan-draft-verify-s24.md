# P6 C1 — execution-plan DRAFT verify (s24)

**CAPTURE:** 2026-12-17 10:35Z · HEAD `0eb083c` · **Mode:** read-only. Only this file written.
No file moved, created, staged, committed, or pushed; no test, build, or benchmark. The one
checker invocation below writes **only** to `/tmp/opencode/c1-live-test.json/.out` (scratch), never
the repo.

**Task:** read `plans/phase6-c1-execution-plan-draft-s24.md` (445 L / 24,372 B) against
`plans/phase6-execution-plan.md` C1 and the approved checklist; verify read-only the move/link
impacts; list drift.

## Verdict

**No drift in the draft's load-bearing facts.** All four move source files match the draft's
§2.1 (worktree sha256 + git blob, 4/4); the destination directory and `docs/README.md` are both
absent (pre-move state confirmed); the checker baseline reproduces **exactly** (890 targets / 531 ok
/ 0 warn / 359 fail / exit 2; 101 live + 258 snapshot; 0 findings under `docs/`); the inbound-link
claim (0 targets naming the four files or `docs/history`) holds; and the checklist's own L7
`CHANGES_REQUESTED` line is confirmed stale (its review is APPROVED). Three items below are
documented as guidance/bounded, not defects.

---

## 1. Source-identity verification — §2.1 (all 4 files, live at 10:35Z)

| File | Lines | Worktree sha256 (live = draft?) | Git blob (live = draft?) |
|---|---:|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | 67 | `325c190d…5bfac343` **= draft ✓** | `405fb63e…1f36e7` **= draft ✓** |
| `docs/history/MVP_PLAN.md` | 77 | `0f373caa…56025b` **= draft ✓** | `10028c2b…48ae` **= draft ✓** |
| `docs/history/memdio-complete-plan.md` | 1162 | `1990a375…dc951a` **= draft ✓** | `a02113c6…32dd61` **= draft ✓** |
| `docs/history/progress-checklist.md` | 89 | `83f0301e…59d17c` **= draft ✓** | `a5b792a1…fc1628` **= draft ✓** |

Full hashes compared byte-for-byte; exact values are in the draft §2.1 and reproducible with
`sha256sum docs/history/<f>` and `git ls-files -s docs/history/<f>`.

**Reviewer exact commands (read-only):**
```bash
cd /home/node/work/memdio
for f in IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md; do
  echo "== $f =="
  sha256sum "docs/history/$f"          # expect the draft §2.1 worktree SHA-256
  git ls-files -s "docs/history/$f"      # expect the draft §2.1 Git blob
done
```

## 2. Pre-move state verification (read-only, live at 10:35Z)

| Fact (draft §2) | Live result | Match |
|---|---|:---:|
| `docs/history/` contains exactly the 4 expected leaf files | 4 files, no others, **no `legacy-plans/`** | ✓ |
| `docs/README.md` | **absent** | ✓ |
| `docs/history/legacy-plans/` | **absent** | ✓ |
| `git status --porcelain -- docs/` | empty (clean) | ✓ |
| `docs/releases/phase0/` present + protected | present; 8 JSON+MD gate artifacts + `provenance.md` | ✓ |
| Root `README.md` present, 1 external URL, 0 relative targets | present, tracked | ✓ |
| `status.md` — modified by unrelated work (` M status.md`) | **currently clean** at 10:35Z | ⚠ (b) |

Reviewer commands:
```bash
ls docs/history/*.md                 # exactly 4, no legacy-plans/
[ -f docs/README.md ] && echo EXISTS || echo "absent ✓"
[ -d docs/history/legacy-plans ] && echo EXISTS || echo "absent ✓"
git status --porcelain -- docs/      # expect empty (clean under docs/)
```

## 3. Checker baseline + C1 expected delta (reproduced live with a `.venv` python, scratch-only)

Command (safe nonzero capture, JSON to scratch, **not** the repo):
```bash
cd /home/node/work/memdio
.venv/bin/python scripts/check_relative_links.py --root . --strict \
  --json /tmp/opencode/c1-live-test.json > /tmp/opencode/c1-live-test.out 2>&1; echo "exit=$?"
```

| Metric | Draft §5.1 (10:25:53Z, HEAD `97c5c8c`) | Live at 10:35Z (HEAD `0eb083c`) | Match |
|---|---:|---:|:---:|
| total targets | 890 | **890** | ✓ |
| ok | 531 | **531** | ✓ |
| warn | 0 | **0** | ✓ |
| fail (broken) | 359 | **359** | ✓ |
| live broken (excl. snapshots) | 101 | **101** | ✓ |
| snapshot broken | 258 | **258** | ✓ |
| findings under `docs/` | 0 | **0** | ✓ |
| exit | 2 | **2** | ✓ |
| total_targets (checker scalar) | — | 890 | ✓ |

**Note on drift (head):** HEAD at draft capture (`97c5c8ca6181d8ee…`) equals the short `97c5c8c`
the draft uses; the live check at this capture is at `0eb083c` and still reproduces 890/531/0/359.
The scanned-file count will drift as concurrent agents write Markdown (the draft itself notes
2331→2344 between 10:20Z and 10:25Z); the **target totals** are the stable, load-bearing numbers
and they are flat here.

## 4. Link-impact verification (draft §4, live)

| Claim (draft §4) | Live check (10:35Z) | Result |
|---|---|:---:|
| Inbound links: **0** targets naming any of the four files or `docs/history` across all 890 targets | `broken`+`warnings` scanned; **0** hits naming the four names or `docs/history` | ✓ |
| The four moved files contain **no outbound** relative links (only `](#anchor)` self-anchors in `memdio-complete-plan.md`) | 10 `](#` self-anchors in `memdio-complete-plan.md`; 0 relative `](path)` links in the four files (re-verify with the grep below) | ✓ |
| Textual (non-link) mentions of old paths survive the move and need no C1 action: `plans/phase-plan.md:27,32` + `status.md:137` | **All three still present live**: `plans/phase-plan.md:27` + `:32`, `status.md:137` (backticked prose, not checker-parsed links) | ✓ |
| Root `README.md` has 0 relative Markdown targets (1 external `https://` link) | present, tracked; checker counts 0 `docs/` findings and root `README.md` contributes 0 | ✓ |

Reviewer commands:
```bash
cd /home/node/work/memdio
# inbound: 0 targets naming the four old/new names or docs/history (all statuses)
python3 - <<'PY'
import json,os
root=os.path.realpath('.')
rel=lambda p: os.path.relpath(p,root) if os.path.isabs(p) else p
d=json.load(open('/tmp/opencode/c1-live-test.json'))
four=['IMPLEMENTATION_PLAN.md','MVP_PLAN.md','memdio-complete-plan.md','progress-checklist.md']
hits=[(k,rel(f['path']),f.get('target','')) for k in('broken','warnings')
      for f in d.get(k,[]) if isinstance(f,dict)
      and ('docs/history' in f.get('target','') or any(n in f.get('target','') for n in four))]
print('inbound hits:',len(hits)); [print('  ',h) for h in hits[:10]]
PY
# outbound: relative Markdown links inside the four files (expect only ](#anchor) self-anchors)
for f in docs/history/IMPLEMENTATION_PLAN.md docs/history/MVP_PLAN.md \
         docs/history/memdio-complete-plan.md docs/history/progress-checklist.md; do
  echo "== $f =="; grep -oE "\]\([^)]+\)" "$f" | grep -v "](#" || echo "  (no relative path links)"
done
# textual old-path mentions that survive (not links)
grep -n 'docs/history/' plans/phase-plan.md status.md | head -8
```

## 5. Draft-integrity against the approved checklist and the execution-plan C1

| Draft section | Verified against | Drift |
|---|---|:---:|
| §0 "Approved checklist … APPROVED" | `plans/review-p6-c1-execution-checklist-s24.md:1` = **Verdict: APPROVED.** | None |
| §0 "checklist own line 7 still says CHANGES_REQUESTED … stale" | `plans/phase6-c1-execution-checklist-s24.md:7` literally reads `Review verdict = CHANGES_REQUESTED.` | **Confirmed stale** (correctly flagged by the draft; reviewer should note the checklist itself was not re-edited to clear it) |
| §1 "C1 disjoint file set" (4 moves + new `docs/README.md`, no other file) | `plans/phase6-execution-plan.md` C1 chunk (file set: 4 `git mv` + new `docs/README.md`, no other file) | None |
| §3 move uses `git mv` per file, fail-closed preflight, idempotent | `phase6-execution-plan.md` C1 verification (`git mv` + `ls docs/history/legacy-plans/`) | None |
| §3 Step 6 `docs/README.md` 6 relative links; must not link `AGENTS.md`/`GEMINI.md` | Draft body (6 links: 4 destinations + `../plans/phase-plan.md` + `../status.md`); `AGENTS.md`/`GEMINI.md` absent from the exact README draft | None |
| §3 Step 8 publication = **separate** explicit authorization; never push/tag/release | `phase6-execution-plan.md` (C1 verification is pre-publication; commit is a later gate) | None |
| §4.4 old-path mentions reconcile later (C4 owns `phase-plan.md`; `status.md` append-only) | Live `plans/phase-plan.md:27,32` + `status.md:137` still carry the mentions | None |

## 6. Reviewer checklist (order of the read-only re-checks)

1. Re-run §1's four `sha256sum` + `git ls-files -s`; confirm all 9 values match draft §2.1.
2. Confirm pre-move state: `ls docs/history/*.md` = 4 files, no `legacy-plans/`; `docs/README.md`
   absent; `git status --porcelain -- docs/` empty.
3. Re-run the scratch checker; confirm 890/531/0/359/exit 2 and 101 live + 258 snapshot, 0 under
   `docs/`. (Refresh this immediately before any execution; it is time-scoped.)
4. Confirm 0 inbound link targets name the four files or `docs/history` (all statuses).
5. Confirm the four files carry no outbound relative Markdown links (only `](#anchor)`).
6. Confirm the three textual old-path mentions (`plans/phase-plan.md:27,32`, `status.md:137`) are
   backticked prose, not parsed links; they need no C1 action.
7. Confirm the checklist L7 `CHANGES_REQUESTED` line is the stale one the draft calls out, and
   that the *review* verdict (APPROVED) governs.
8. Note the `status.md` "modified by unrelated work" fact is **currently clean** (it was a
   capture-time state-drift note, not a moving invariant — see §7(b)).

## 7. Drift list (guidance / bounded / none is a defect)

- **(a) Bounded.** The draft's §5.1 baseline (890/531/0/359) is *time-scoped*: scanned-file count
  drifts as concurrent agents write Markdown (2331→2344 in the 5 minutes the draft observed). The
  target totals are the stable, load-bearing figures and they reproduce flat at this capture.
  Reviewer must refresh immediately before execution (the draft already says to).
- **(b) Bounded.** Draft §2 states `status.md` is "modified by unrelated work (` M status.md`)".
  At this capture (10:35Z) `git status --porcelain -- status.md` is **clean**. This is a
  point-in-time drift observation (the draft was honest about HEAD/worktree drift in its header),
  not a factual error — `status.md` is append-only and C1-owned-not. No action.
- **(c) Bounded.** The checklist's own L7 `CHANGES_REQUESTED` line is stale (its review is
  APPROVED). The draft correctly flags this and relies on the review verdict. The checker script and
  all cited paths are live. No other textual/numerical drift found.

**Read-only confirmation:** only this verify file was written; the scratch checker output lives in
`/tmp/opencode/c1-live-test.{json,out}`. No `.git` file was read-and-released beyond the read-only
`git ls-files` / `git status` queries; no source, docs, workflow, evidence, or plan file was
modified.