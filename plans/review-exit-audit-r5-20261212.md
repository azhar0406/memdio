# Review — .cao-tasks/20261212-phase4/exit-audit-r5-refresh.md (2026-12-12)

**Verdict: APPROVED**

Method: every command output claimed in the refresh was independently re-run at HEAD 8c9b885;
every cited review file and commit was checked on disk/in git. Static review only; no
source, artifact or audit file modified.

## Claim-by-claim verification

| Refresh claim | Independent check | Result |
|---|---|---|
| pytest 2970 passed, exit 0 | re-run: `2970 passed in 20.33s` | MATCH |
| ruff "All checks passed!", exit 0 | re-run: rc=0 | MATCH |
| compose_parity.py 585 lines at 301ba2a | `wc -l` = 585; `git log -1 --format=%h -- compose_parity.py` = 301ba2a | MATCH |
| run_bench.py md5 bd648092… / run_repeats.py sha256 771cd858… | pins match the documented values | MATCH |
| merge-base --is-ancestor ad91c42 origin/phase4-repeats -> true | re-run: true | MATCH |
| test -e phase4-results/a37 -> ABSENT | re-run: absent | MATCH |
| four frozen gate JSON sha256 prefixes (bae307fe34…, 616a8f9d…, bf7375d31a…, c7826e2f…) | re-hashed all four; prefixes match gate-integrity.md | MATCH |
| mac-runner-r2b = CHANGES_REQUESTED; F2 fixed in local worktree only (origin L353 vs worktree L354) | confirmed via `git diff` (2 hunks) and file read | MATCH |
| a37-runner-r2 APPROVED, sha 48d70032…, B1–B4 PASS, N1–N7 | confirmed in plans/review-phase4-a37-runner-r2-20261212.md | MATCH |
| mac2 ABSENT at refresh time | dir created 22:03:10, refresh written 22:01 — claim accurate as a snapshot | OK |

## Cells remain PENDING — confirmed

Both cells (mac2 short+long, a37 short+long) are verdict PENDING, conditioned on artifacts
that do not exist yet; no PASS is claimed for either cell. (Note: `phase4-results/mac2/`
now exists as an empty dir created 22:03 — after the refresh was written — so the snapshot
claims remain truthful; the refresh's own promotion conditions keep the cell PENDING until
verify_manifest exits 0.)

## No unevidenced APPROVED verdicts

- (b) pytest PASS — evidenced by the re-run (2970 passed, exit 0). ✓
- (c) ruff PASS — evidenced by re-run ("All checks passed!", exit 0). ✓
- (e) claims r2 / compose r4 / stats-spec r3 APPROVED — each cites an existing APPROVED
  review file; compose citation updated to 585 lines at 301ba2a (review item 6 closed). ✓
- (e) manifest r2 APPROVED — correctly scoped: the APPROVED verdict belongs to the
  manifest-tooling r2 review (tooling); the relocation artifact defect stays open under
  (d)/§7-3/O2. This scoping is accurate, not overreach. ✓
- (f) Agent37 — correctly PENDING (not PASS); both cited blockers verified cleared
  (merge-base true; a37-runner-r2 APPROVED). ✓

## Edits E-4…E-11 vs the review items

Each edit maps 1:1 to a numbered item in plans/review-phase4-exit-audit-20261212.md
(items 1–6: headline snapshot, pytest, ruff, manifest r2, Agent37 blockers, compose
citation) and the residual-register sync (E-9) removes exactly the resolved
"pytest/ruff currently red" blocker. Nothing extra was re-verdicted beyond what the
review established.

## Findings

None blocking. One timing note: the refresh's `mac2 ABSENT` row is a snapshot claim that
was true at 22:01; mac2 now exists (22:03), so the audit must not be quoted as current
state for mac2 — the refresh's own PENDING/PROMOTES conditions handle this correctly.
