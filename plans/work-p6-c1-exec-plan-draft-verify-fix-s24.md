# P6 C1 — execution-plan DRAFT verify, fix (s24)

**Task (fix):** resolve the two CHANGES_REQUESTED items in
`plans/review-work-p6-c1-exec-plan-draft-verify-s24.md` (sha256 `bdc539f6f7cc2b41…36068`)
against `plans/work-p6-c1-exec-plan-draft-verify-s24.md` (170 lines, 10,836 B, sha256
`46f3307de064880e942068c1c32191aa777bf29c5c3a93f4383ae314fe39903b`) and against the draft it
verifies, `plans/phase6-c1-execution-plan-draft-s24.md` (445 lines, 24,372 B, sha256
`4d45ea1b31c663288a65997fca27ca47169cb471dc3453823b07bfa19d0864f9`). This file supersedes the
verify note where they differ; the draft itself was not edited.

**Corrections in one sentence:** (1) the inbound-link proof is now a **complete parser-based scan of
all findings — OK + WARN + FAIL — over all 890 targets**, not a scan of the failure-only JSON
arrays, and the difference between the two is stated; (2) the checklist provenance claim is
withdrawn: the checklist is APPROVED only **as a planning artifact with its gate still blocked**, the
review it cites (`plans/review-phase6-c1-prep-s23.md`) is still CHANGES_REQUESTED with its five
required changes unmet, and therefore the checklist's line-7 `CHANGES_REQUESTED` sentence is not
established as "stale" — the draft must describe it as an unresolved ambiguity plus unmet
prerequisites, not as a superseded line.

**Mode:** READ-ONLY. No source, docs, workflow, evidence, plan, checklist or draft file was changed;
no file moved, created, staged, committed or pushed; no test, build or benchmark. Only this file was
written. Checker runs wrote solely to `/home/node/tmp/opencode/` scratch.

**Capture:** 2026-12-17T11:46–11:48Z · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`. The original verify captured at 10:35Z, HEAD `0eb083c`.

---

## Verdict (corrected)

**No drift in the draft's load-bearing facts.** All four move source files still match the draft's
§2.1 (worktree sha256 + git blob, 4/4, re-checked at HEAD `e1b9066`); the destination directory and
`docs/README.md` are both absent (pre-move state confirmed, `docs/` clean); the checker baseline
reproduces its target totals (890 targets / 531 ok / 0 warn / 359 fail / exit 2; 101 live + 258
snapshot; 0 findings under `docs/`); the inbound-link claim holds under a **complete all-status
scan** (0 of 890 findings — including the 531 OK findings the JSON cannot show — name the four files
or `docs/history`, by target text or by resolved path); and the four moved files emit no relative
outbound targets. The checklist-provenance claim is **withdrawn and replaced** with the corrected
reading below. C1 execution remains blocked on unmet prerequisites.

---

## 1. Source-identity verification — §2.1 (all 4 files, live at 11:46Z)

| File | Lines | Worktree sha256 (live = draft?) | Git blob (live = draft?) |
|---|---:|---|---|
| `docs/history/IMPLEMENTATION_PLAN.md` | 67 | `325c190d…5bfac343` **= draft ✓** | `405fb63e…1f36e7` **= draft ✓** |
| `docs/history/MVP_PLAN.md` | 77 | `0f373caa…56025b` **= draft ✓** | `10028c2b…48ae` **= draft ✓** |
| `docs/history/memdio-complete-plan.md` | 1162 | `1990a375…dc951a` **= draft ✓** | `a02113c6…32dd61` **= draft ✓** |
| `docs/history/progress-checklist.md` | 89 | `83f0301e…59d17c` **= draft ✓** | `a5b792a1…fc1628` **= draft ✓** |

Full hashes compared byte-for-byte; exact values are in the draft §2.1 and reproducible with
`sha256sum docs/history/<f>` and `git ls-files -s docs/history/<f>`.
(Worktree identities also match the s23 inventory and the checklist review's recorded blobs
`405fb63e…, 10028c2b…, a02113c6…, a5b792a1…`.)

**Reviewer exact commands (read-only):**
```bash
cd /home/node/work/memdio
for f in IMPLEMENTATION_PLAN.md MVP_PLAN.md memdio-complete-plan.md progress-checklist.md; do
  echo "== $f =="
  sha256sum "docs/history/$f"            # expect the draft §2.1 worktree SHA-256
  git ls-files -s "docs/history/$f"      # expect the draft §2.1 Git blob
done
```

## 2. Pre-move state verification (read-only, live at 11:46Z)

| Fact (draft §2) | Live result | Match |
|---|---|:---:|
| `docs/history/` contains exactly the 4 expected leaf files | 4 files, no others, **no `legacy-plans/`** | ✓ |
| `docs/README.md` | **absent** | ✓ |
| `docs/history/legacy-plans/` | **absent** | ✓ |
| `git status --porcelain -- docs/` | empty (clean) | ✓ |
| `docs/releases/phase0/` present + protected | present; 8 JSON+MD gate artifacts + `provenance.md` (draft §2 capture; protected, untouched) | ✓ |
| Root `README.md` present, 1 external URL, 0 relative targets | present, tracked | ✓ |
| `status.md` — "modified by unrelated work (` M status.md`)" | **modified again** at 11:46Z (` M status.md`); it was clean at the 10:35Z verify | ✓ / transient |

The `status.md` entry is the draft's capture-time observation and it is genuinely transient: clean at
10:35Z, modified at 11:46Z. It is not a C1 invariant.

Reviewer commands:
```bash
ls docs/history/*.md                 # exactly 4, no legacy-plans/
[ -f docs/README.md ] && echo EXISTS || echo "absent ✓"
[ -d docs/history/legacy-plans ] && echo EXISTS || echo "absent ✓"
git status --porcelain -- docs/      # expect empty (clean under docs/)
git status --porcelain -- status.md  # transient; record, do not act
```

## 3. Checker baseline + C1 expected delta (reproduced live with `.venv` python, scratch-only)

Command (safe nonzero capture, JSON to scratch, **not** the repo):
```bash
cd /home/node/work/memdio
.venv/bin/python scripts/check_relative_links.py --root . --strict \
  --json /home/node/tmp/opencode/c1-fix-verify.json > /home/node/tmp/opencode/c1-fix-verify.out 2>&1; echo "exit=$?"
```

| Metric | Draft §5.1 (10:25:53Z, HEAD `97c5c8c`) | Verify 10:35Z (HEAD `0eb083c`) | This fix 11:47:45Z (HEAD `e1b9066`) | Match |
|---|---:|---:|---:|:---:|
| total targets | 890 | 890 | **890** | ✓ |
| ok | 531 | 531 | **531** | ✓ |
| warn | 0 | 0 | **0** | ✓ |
| fail (broken) | 359 | 359 | **359** | ✓ |
| live broken (excl. snapshots) | 101 | 101 | **101** | ✓ |
| snapshot broken | 258 | 258 | **258** | ✓ |
| findings under `docs/` | 0 | 0 | **0** | ✓ |
| exit | 2 | 2 | **2** | ✓ |
| scanned Markdown files | 2331→2344 (draft window) | — | 2449 → 2451 → 2452 (three scans, ~50 s) | drifts |

**Note on drift:** HEAD at draft capture (`97c5c8ca6181d8ee…`, short `97c5c8c`) differs from this
capture (`e1b9066`), yet the **target totals** are unchanged and are the load-bearing numbers. The
scanned-file count is not stable — it moved 2449→2451→2452 across three scans inside this fix — because
concurrent agents write Markdown. Refresh immediately before any execution; the counts are
time-scoped, not a baseline.

## 4. Link-impact verification (draft §4, live) — inbound proof corrected

JSON shape (checker `scripts/check_relative_links.py:257–269`, sha256 `889a3ee37d7caacb…c173e6`):
the `--json` report has keys `root`, `scanned_files`, `total_targets`, `ok`, `warn`, `fail`,
`broken[]`, `warnings[]`. It carries **only the failing and warning findings**; the 531 **OK**
findings exist only in the in-memory `Result.findings` list (`:63–78,181–205`). Scanning
`broken`+`warnings` therefore inspects 359 + 0 = 359 findings, not 890, and an existing OK link to a
source would be invisible to it (and could break after the move). It is **not** a proof of the
inbound claim; it is a failure-only subset check.

**Complete all-status scan (the proof), 11:47:19Z:**
`scanned_files=2449  total_targets=890  ok=531  warn=0  fail=359`; status counts
`{fail: 359, ok: 531}`. Matching three independent ways over **all** findings:

| Criterion (all statuses, all 890 findings) | Hits |
|---|---:|
| A. target text names one of the four files or contains `docs/history` | **0** |
| B. resolved path equals one of the four `docs/history/<name>` source paths | **0** |
| C. finding originates in one of the four move files | **0** |

Scope: the checker's recognized syntax only — Markdown inline links, images and reference
definitions, with fenced code blocks and inline code spans stripped (`:39–47,114–164`); external
schemes, `#`-fragments and empty targets are not findings (`:110–111,186–187`). Backticked prose and
plain text are outside this scope (see the textual-mention row). Result is time-bounded.

| Claim (draft §4) | Live check (11:47Z) | Result |
|---|---|:---:|
| Inbound links: **0** targets naming any of the four files or `docs/history` across all 890 targets | **All-status scan of all 890 findings: 0** by target text, 0 by resolved path, 0 originating in the four files | ✓ |
| The four moved files contain **no outbound** relative links (only `](#anchor)` self-anchors in `memdio-complete-plan.md`) | 10 `](#` self-anchors in `memdio-complete-plan.md`; 0 relative `](path)` links in the four files | ✓ |
| Textual (non-link) mentions of old paths survive the move and need no C1 action: `plans/phase-plan.md:27,32` + `status.md:137` | **All three still present live**: `plans/phase-plan.md:27` + `:32`, `status.md:137` (backticked prose, not checker-parsed links) | ✓ |
| Root `README.md` has 0 relative Markdown targets (1 external `https://` link) | present, tracked; checker counts 0 `docs/` findings and root `README.md` contributes 0 | ✓ |

Reviewer commands (read-only; parser-based, all statuses):
```bash
cd /home/node/work/memdio
# Inbound proof: load the live checker and scan Result.findings (OK+WARN+FAIL), not the JSON.
python3 - <<'PY'
import importlib.util, pathlib, sys, os
from collections import Counter
spec = importlib.util.spec_from_file_location("crl", "scripts/check_relative_links.py")
crl = importlib.util.module_from_spec(spec); sys.modules["crl"] = crl
spec.loader.exec_module(crl)
root = pathlib.Path(".").resolve()
res = crl.check_root(root)
four = ["IMPLEMENTATION_PLAN.md", "MVP_PLAN.md", "memdio-complete-plan.md", "progress-checklist.md"]
srcs = {(root / "docs/history" / n).resolve() for n in four}
by_text = [(f.status, os.path.relpath(f.path, root), f.line, f.kind, f.target)
           for f in res.findings
           if "docs/history" in f.target or any(n in f.target for n in four)]
by_resolved = [(f.status, os.path.relpath(f.path, root), f.line, f.kind, f.target,
                os.path.relpath(f.resolved, root))
               for f in res.findings
               if f.resolved and pathlib.Path(f.resolved) in srcs]
by_origin = [f for f in res.findings if os.path.abspath(f.path) in {str(s) for s in srcs}]
print("HEAD", os.popen("git rev-parse HEAD").read().strip())
print("scanned", res.scanned_files, "targets", res.total_targets,
      "ok", res.ok, "warn", res.warn, "fail", res.fail,
      "statuses", dict(Counter(f.status for f in res.findings)))
print("inbound by target text:", len(by_text), by_text[:5])
print("inbound by resolved path:", len(by_resolved), by_resolved[:5])
print("findings originating in the four files:", len(by_origin))
PY

# Failure-only subset (for contrast: 359 entries, cannot see OK findings).
python3 - <<'PY'
import json
d = json.load(open("/home/node/tmp/opencode/c1-fix-verify.json"))
print(sorted(d), "| broken:", len(d["broken"]), "warnings:", len(d["warnings"]),
      "ok scalar:", d["ok"], "| no OK-findings array exists")
PY

# Outbound: relative Markdown links inside the four files (expect only ](#anchor) self-anchors).
for f in docs/history/IMPLEMENTATION_PLAN.md docs/history/MVP_PLAN.md \
         docs/history/memdio-complete-plan.md docs/history/progress-checklist.md; do
  echo "== $f =="; grep -oE "\]\([^)]+\)" "$f" | grep -v "](#" || echo "  (no relative path links)"
done

# Textual old-path mentions that survive (not links).
grep -n 'docs/history/' plans/phase-plan.md status.md | head -8
```
Expected: `inbound by target text: 0`, `inbound by resolved path: 0`, `findings originating in the
four files: 0`; JSON contrast shows 359 broken / 0 warnings and only an `ok` scalar.

## 5. Draft-integrity against the checklist and the execution-plan C1 (provenance corrected)

Two separate review relationships must not be merged:

- `plans/review-phase6-c1-prep-s23.md` (sha256 `fb971ba0…36f2c50`) — **CHANGES_REQUESTED** at line 3,
  with five required changes (missing deliverables/index/README draft, link/reference audit and
  rewrite ownership, real gate and correct verification, fail-closed preflight, removal of broad
  staging). It reviews the **prep**, `plans/phase6-c1-prep-s23.md`, which the checklist's line 5 cites
  as its source. Its required changes remain **unmet**; the prep is still not an approved execution
  source.
- `plans/review-p6-c1-execution-checklist-s24.md` (sha256 `458abf2d…15fcead`) — **APPROVED** at lines
  3–5 for the **checklist as a planning artifact** ("faithfully converts … carries all five review
  required changes forward … the gate is correctly kept blocked"). It does **not** approve the prep,
  clear the prep review's required changes, unblock the gate, or authorize execution.

Consequently the checklist's line-7 sentence `Review verdict = CHANGES_REQUESTED.` has **two
possible referents**, and nothing on disk decides between them: it can be read (a) as the checklist's
own outdated status, or (b) as carrying forward the **source prep review's** verdict named four lines
earlier at line 5 — which is still CHANGES_REQUESTED. Reading (b) is fully consistent with the
checklist text and with the prep review's current content; the checklist review says nothing about
line 7. Therefore the earlier verify note's "**confirmed stale**" and "the review verdict governs"
are **withdrawn**: the line is not shown stale, and an APPROVED review of the artifact cannot
override a live CHANGES_REQUESTED verdict on the document the checklist cites as its source. The
correct statement is an unresolved ambiguity plus **unmet execution prerequisites** (prep review
required changes 1–5; the checklist's own §D rewrite of §B's guarded loop and blanket
`git add docs/ && git commit`; the blocked absolute gate).

| Draft section | Verified against | Drift |
|---|---|:---:|
| §0 "Approved checklist … APPROVED" | `plans/review-p6-c1-execution-checklist-s24.md:3–5` = **APPROVED** for the checklist as a planning artifact, gate kept blocked | Qualified, not an execution approval |
| §0 "checklist own line 7 still says CHANGES_REQUESTED … stale — the review verdict governs" | `plans/phase6-c1-execution-checklist-s24.md:5,7`; `plans/review-phase6-c1-prep-s23.md:3,5–11`; `plans/review-p6-c1-execution-checklist-s24.md:3–5` | **Correction required**: line 7 is not established stale; it plausibly carries the still-live CHANGES_REQUESTED verdict on the cited prep review. Draft should call it an ambiguity and keep the prerequisites. |
| §1 "C1 disjoint file set" (4 moves + new `docs/README.md`, no other file) | `plans/phase6-execution-plan.md` C1 chunk (file set: 4 `git mv` + new `docs/README.md`, no other file; `:149–153`) | None |
| §3 move uses `git mv` per file, fail-closed preflight, idempotent | `phase6-execution-plan.md` C1 verification (`git mv` + `ls docs/history/legacy-plans/`) | None |
| §3 Step 6 `docs/README.md` 6 relative links; must not link `AGENTS.md`/`GEMINI.md` | Draft body (6 links: 4 destinations + `../plans/phase-plan.md` + `../status.md`); `AGENTS.md`/`GEMINI.md` absent from the exact README draft | None |
| §3 Step 8 publication = **separate** explicit authorization; never push/tag/release | `phase6-execution-plan.md` (C1 verification is pre-publication; commit is a later gate) | None |
| §4.4 old-path mentions reconcile later (C4 owns `phase-plan.md`; `status.md` append-only) | Live `plans/phase-plan.md:27,32` + `status.md:137` still carry the mentions | None |

## 6. Reviewer checklist (corrected order of the read-only re-checks)

1. Re-run §1's four `sha256sum` + `git ls-files -s`; confirm all 9 values match draft §2.1.
2. Confirm pre-move state: `ls docs/history/*.md` = 4 files, no `legacy-plans/`; `docs/README.md`
   absent; `git status --porcelain -- docs/` empty.
3. Re-run the scratch checker; confirm 890/531/0/359/exit 2 and 101 live + 258 snapshot, 0 under
   `docs/`. Refresh immediately before any execution; scanned-file count is time-scoped.
4. Confirm 0 inbound targets by the **all-status parser scan** in §4 (OK+WARN+FAIL, all 890
   findings): 0 by target text, 0 by resolved path, 0 originating in the four files. Do **not**
   substitute the `--json` `broken`/`warnings` arrays — they contain no OK findings.
5. Confirm the four files carry no outbound relative Markdown links (only `](#anchor)`).
6. Confirm the three textual old-path mentions (`plans/phase-plan.md:27,32`, `status.md:137`) are
   backticked prose, not parsed links; they need no C1 action.
7. Provenance: confirm `plans/review-phase6-c1-prep-s23.md:3` is still **CHANGES_REQUESTED**; that
   `plans/review-p6-c1-execution-checklist-s24.md:3–5` approves the checklist only as an artifact
   with the gate blocked; and that checklist line 7 is **ambiguous, not demonstrably stale**. Do not
   assert that the later approval overrides the prep review.
8. Confirm the unmet prerequisites: prep-review required changes 1–5, checklist-§D rewrites of §B's
   guarded loop and blanket staging, and the blocked absolute strict gate.
9. Note the `status.md` "modified by unrelated work" fact: modified at 11:46Z, clean at 10:35Z —
   a transient capture-time state, not an invariant (§7(b)).

## 7. Drift list (guidance / bounded / corrected)

- **(a) Bounded.** The draft's §5.1 baseline (890/531/0/359) is *time-scoped*: scanned-file count
  drifts as concurrent agents write Markdown (2331→2344 in the draft's window; 2449→2451→2452 inside
  this fix). The target totals reproduce flat at this capture; the OK/FAIL split could still shift if a
  new link appears, so refresh immediately before execution.
- **(b) Bounded/transient.** Draft §2 states `status.md` is "modified by unrelated work
  (` M status.md`)". It was clean at the 10:35Z verify and is modified again at 11:46Z. Append-only,
  not C1-owned; record, do not act.
- **(c) Corrected (was: "L7 is stale").** The checklist's line-7 `CHANGES_REQUESTED` sentence is not
  established as stale: it may record the still-live CHANGES_REQUESTED verdict on
  `plans/review-phase6-c1-prep-s23.md`, cited at checklist line 5. The checklist review
  (`plans/review-p6-c1-execution-checklist-s24.md:3–5`) approves the checklist as a planning artifact
  and keeps the gate blocked; it neither clears the prep review's required changes nor turns line 7
  into a stale line. Treat as an ambiguity for the checklist owner to resolve on its next edit, and
  keep all execution prerequisites.
- **(d) Corrected (method).** The earlier verify note's inbound proof scanned only the JSON
  `broken`+`warnings` arrays (359 findings) and called that "all-status". It was not: 531 OK findings
  were invisible. The proof above uses the parser's in-memory `Result.findings` (§4).

## 8. Corrections applied against the review (traceability)

| Review item | Where fixed here |
|---|---|
| 1 — all-status inbound verification and reviewer command (source `:14–20,93–115,143–145`) | Verdict ¶; §4 JSON-shape limit, three-criterion all-status scan (0/0/0 of 890), parser-based reviewer command, scope/time statement; §6 item 4; §7(d) |
| 2 — checklist review provenance (source `:18–20,126–131,149–150,164–166`) | Verdict ¶; §5 two-review distinction, line-7 ambiguity, withdrawn "confirmed stale"/"review governs"; §6 items 7–8; §7(c) |

**Read-only confirmation:** only this fix file was written; scratch checker output lives in
`/home/node/tmp/opencode/c1-fix-verify.{json,out}` and an ad-hoc in-memory scan. Reads used
`sha256sum`, `git ls-files`, `git status`, `git rev-parse`, `ls`, `grep` and the checker's
`check_root()`; no source, docs, workflow, evidence, plan, checklist or draft file was modified and
no Git state was mutated. The original verify note
(`plans/work-p6-c1-exec-plan-draft-verify-s24.md`, sha256 `46f3307d…39903b`) was left byte-identical.
