# WORK — P6 C1 link audit (s26): planned moves, inbound links, strict baseline at HEAD

**Task:** read-only verification of (a) the planned C1 move set, (b) inbound links to the
four move sources, and (c) the strict relative-link-checker baseline at current HEAD.

**Mode:** READ-ONLY. No source, plan, decision, evidence or Git state was edited. No
`git add`/`mv`/`commit` or any other Git mutation was run; no test, build or benchmark.
The only repo file written is this report. Checker scratch output was confined to
`/tmp/opencode/c1-link-audit-s26.{json,out}` (outside the repo).

**Capture:** 2026-12-17T12:52Z · repo `/home/node/work/memdio` · branch `phase5-parity` ·
**HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`** ("wip(s24): final worker outputs and
status before close"). Checker: `scripts/check_relative_links.py`, SHA-256
`889a3ee37d7caacb31b90aca98cf19bccf9386fa12a9b1e645731a07c9c173e6`, Python 3.11.2
(same checker identity as the s25 baseline).

**Authority / planned moves** (`plans/phase6-c1-execution-plan-draft-s24.md` §1–§2.1;
`plans/phase6-execution-plan.md` C1 lines 149–153): create `docs/README.md` (new), and
`git mv` four leaf files — unchanged names, no renames — into `docs/history/legacy-plans/`:
`IMPLEMENTATION_PLAN.md`, `MVP_PLAN.md`, `memdio-complete-plan.md`, `progress-checklist.md`.

## Verdict

**All planned-move facts reproduce and the inbound-link claim holds under the corrected,
all-status method. The strict baseline at HEAD is unchanged: 890 targets / 531 OK /
0 WARN / 359 FAIL / exit 2, with 101 live + 258 snapshot failures and 0 findings under
`docs/`.** The strict gate remains BLOCKED by those pre-existing failures; this audit
authorizes no move, stage, commit, or gate change. One non-load-bearing observation:
the scanned-file count drifts upward with concurrent plan writes (2470 here vs 2389/2394
in s25) while the link totals stay byte-for-byte flat.

## 1. Planned C1 moves — verified at HEAD (all match plan §2.1)

| Source (`docs/history/…`) | Lines | Worktree SHA-256 | Git blob | = plan |
|---|---:|---|---|:---:|
| `IMPLEMENTATION_PLAN.md` | 67 | `325c190d…bfac343` | `405fb63e…1f36e7` | ✓ |
| `MVP_PLAN.md` | 77 | `0f373caa…56025b` | `10028c2b…48148e` | ✓ |
| `memdio-complete-plan.md` | 1162 | `1990a375…dc951a` | `a02113c6…32dd61` | ✓ |
| `progress-checklist.md` | 89 | `83f0301e…59d17c` | `a5b792a1…fc1628` | ✓ |

Full hashes (all 8 values) match the draft §2.1 and inventory-fix2 §1.1 byte-for-byte.
Reproduce with `sha256sum docs/history/<f>` and `git ls-files -s docs/history/<f>`.

Pre-move state:
- `docs/history/` contains **exactly the 4 expected leaf files** (no others, no hidden entries).
- Destination `docs/history/legacy-plans/` — **absent** (OK).
- New file `docs/README.md` — **absent** (OK).
- `git status --porcelain -- docs/` — empty; `git diff --cached --name-status -M -- docs/` — empty (clean).
- `docs/releases/phase0/` present and untouched (9 protected gate artifacts).
- `status.md` is modified by unrelated work (` M status.md`) — not touched by C1.

## 2. Inbound links — zero targets naming move sources or `docs/history` (all statuses)

Method note: the s24 reviews (`review-work-p6-c1-exec-plan-draft-verify-s24.md`,
`review-p6-c1-checker-path-audit-fix2-recheck-s24.md`) rejected a `broken`+`warnings`-only
JSON query because it cannot see OK findings, and an existing OK link to a source would
break after a move. This audit therefore imports the checker as a module, calls
`check_root`, and filters **every** finding across all statuses (OK/WARN/FAIL) by target:

```python
import importlib.util, sys
spec = importlib.util.spec_from_file_location("crl", "scripts/check_relative_links.py")
crl = importlib.util.module_from_spec(spec); sys.modules["crl"] = crl
spec.loader.exec_module(crl)
res = crl.check_root(Path(".").resolve())
names = ["IMPLEMENTATION_PLAN.md","MVP_PLAN.md","memdio-complete-plan.md","progress-checklist.md"]
hits = [f for f in res.findings
        if "docs/history" in f.target or "legacy-plans" in f.target
        or any(n in f.target for n in names)]
```

**Result: 0 inbound hits across all 890 findings** (status breakdown of findings:
531 OK + 359 FAIL, 0 WARN). No checker-recognized link/image/definition points to any of
the four sources, to `docs/history`, or to `docs/history/legacy-plans`. Scan is scoped to
the checker's recognized Markdown syntax and is capture-time, not universal.

Corroborating checks:
- **Outbound from the 4 move sources:** 0 relative-path links in any of the four. The only
  extracted links are 10 `](#anchor)` self-anchors in `memdio-complete-plan.md`; the other
  three files have none. A move therefore breaks no outbound relative link.
- **Textual old-path mentions (prose, not parsed links):** still present and needing no
  C1 action — `plans/phase-plan.md:27`, `plans/phase-plan.md:32`, `status.md:137`. All are
  backticked inline code (blanked by the checker's `strip_code`), consistent with the
  all-status scan's zero hits.
- **Root `README.md`:** 1 external URL (`https://github.com/…/LongMemEval`), 0 relative targets.

## 3. Strict link-checker baseline at HEAD

```bash
python3 scripts/check_relative_links.py --root . --strict \
  --json /tmp/opencode/c1-link-audit-s26.json > /tmp/opencode/c1-link-audit-s26.out 2>&1
echo "exit=$?"     # 2
```

Header output (verbatim): `Scanned 2470 Markdown files, 890 relative link(s).` /
`OK=531  WARN=0  FAIL=359` · **exit code 2** (gate not clean; `--strict` makes WARN fail too).

| Metric | Value | vs s23/s24/s25 baseline |
|---|---:|:---:|
| total targets | 890 | flat ✓ |
| OK | 531 | flat ✓ |
| WARN | 0 | flat ✓ |
| FAIL (broken) | 359 | flat ✓ |
| live FAILs | 101 | flat ✓ |
| snapshot FAILs | 258 | flat ✓ |
| findings under `docs/` | 0 | flat ✓ |
| exit | 2 | flat ✓ |
| scanned files | 2470 | drifts (s25: 2389→2394) |

`OK + WARN + FAIL = 531 + 0 + 359 = 890` ✓. The 258 snapshot failures are duplicate copies
inside the preserved `phase5-results/source-snapshot-s24/` and `source-snapshot-final-s24/`
trees; 0 WARNs confirms no link currently points into `docs/history/legacy-plans/`.
**Interpretation:** the strict absolute gate stays blocked by the pre-existing 359 failures
(101 live + 258 snapshot); this is an interim, reported-alongside baseline, not a clean gate.
C1's own acceptance target — no new findings and no findings under `docs/` — is currently met.

## 4. Files

| Path | Status |
|---|---|
| `plans/work-p6-c1-link-audit-s26.md` | created (this report) |
| `/tmp/opencode/c1-link-audit-s26.json` | scratch checker JSON (outside repo) |
| `/tmp/opencode/c1-link-audit-s26.out` | scratch checker stdout/stderr (outside repo) |
