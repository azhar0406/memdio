# Work — Phase 6 C3 classifier + draft manifest (s34, dev A) — fix4: break manifest/report hash circularity

**Status:** DRAFT / PROVISIONAL — pending final census refresh, independent re-review, and user signature.
No moves, renames, deletions, staging, commits, or pushes are authorized or performed.

**Exact detached artifact identity (fix4):**
- `scripts/c3_classify_plans.py` — SHA-256 `8c2c1cb26519318806e74669bd8a2ba6ae4324275da0be4c824f0b470503b7dd`
- `plans/c3-archive-manifest.json` — the manifest deliberately has no self-referential whole-file hash and
  **this report does not embed it**. The detached manifest SHA-256 is printed by the script to stdout and written
  outside the repo to `/home/node/tmp/opencode/c3-final-manifest.sha256`; the supervisor presents it to the user.
  ```
  sha256sum scripts/c3_classify_plans.py plans/c3-archive-manifest.json
  # detached manifest value: see /home/node/tmp/opencode/c3-final-manifest.sha256
  ```
- A refresh after any plans/ edit changes the detached hash and invalidates the prior sidecar; re-run and re-read it.

## Capture and counts

Counts from the full unrestricted run (the manifest `census` block is authoritative for capture time, HEAD,
branch and hashes):

| Measure | Result |
|---|---:|
| Manifest rows / `census.exact_file_count` | **6034 / 6034** |
| Tracked / untracked in scope | **5984 / 50** |
| KEEP LIVE | **2717** |
| ARCHIVE CANDIDATE | **3308** |
| DEFER/USER-GATED | **9** |
| Destination collisions | **0** |
| Top-level JSON keys | **20** |
| Rows with outbound references / total references | **13 / 35** |

The stdout `untracked=51` includes the excluded manifest itself; the manifest's `untracked_count=50` excludes it.
`census.sorted_path_set_sha256` and `census.drift_sha256` are recorded inside the final manifest and are **not**
quoted in this report, to avoid the manifest/report hash circularity: those hashes change whenever this report's
own bytes change. This report is finalized BEFORE the final manifest run, so its row `content_sha256` in the
manifest matches its on-disk bytes. JSON parsing, row/census equality, embedded script-hash equality, and every
captured row content hash were verified after the final run.

## Fix3 verification

### Complete protected set

Classification and rationale both use `is_live_by_membership()`, which includes `APPROVED_LIVE_CONTROLS`,
`PROTECTED_BAN`, and every `PROTECTED_GLOBS` match. All **83** protected-pattern rows are KEEP LIVE/DEFER;
**0** remain ARCHIVE CANDIDATE. Required examples:

| File | Current disposition |
|---|---|
| `plans/phase6-c1-execution-plan-draft-fix2-s27.md` | KEEP LIVE |
| `plans/review-phase6-c3-prep-fix-s24.md` | KEEP LIVE |
| `plans/work-p6-c3-prep-final-recheck-s24.md` | KEEP LIVE |
| `plans/review-phase6-c5-prep-s23.md` | KEEP LIVE |

### Sanctioned outbound parser semantics

`outbound_targets()` imports `scan_file`, `is_external`, and `resolve` from `scripts/check_relative_links.py`.
It therefore uses the sanctioned inline-link, image, and reference-definition scanner, strips code with the same
parser semantics, resolves each target relative to the source file, and retains deduplicated targets inside `plans/`.
No reference-definition target survived the `plans/`-only filter in this capture; definitions are nevertheless part
of the scanner input, not dropped by a separate regex implementation.

There are **35 outbound references on 13 rows** (previously all zero). Required ordinary-link example:
`plans/phase6-docs-consolidation-plan.md:300` has kind `link`, target `plans/phase-plan-r4.md`, and
`outbound_reference_count=1`. The parser resolves the source's `./phase-plan-r4.md` to that target. Every row's
outbound count is the length of its emitted outbound-reference list.

### Truthful verdict-tally evidence

Exact matching finds **302** distinct census paths in root `verdict-tally-s26.txt`. Two explicitly scoped totals
are now reported rather than mixing the review baseline with the corrected protected classification:

- Review's reproducible pre-`PROTECTED_GLOBS` baseline: **302 = 251 ARCHIVE CANDIDATE + 51 KEEP LIVE**.
- Applying the mandatory complete protected set promotes exactly **12** protected baseline-ARCHIVE reviews to
  KEEP LIVE. Therefore the **current manifest** truthfully has **302 = 239 ARCHIVE CANDIDATE + 63 KEEP LIVE**,
  with 0 DEFER and 0 unlisted.

These tally-file references are outbound references, not root live-doc citations. The full repo-wide
inbound/outbound audit remains explicitly `PENDING before user signature`; the corpus-only evidence is not
presented as that complete audit.

### Drift inputs and seven-root text

`drift_sha256` covers every row's path, disposition, content SHA-256, inbound `(source,line)` evidence and outbound
`(kind,line,target)` evidence, plus the complete seven-root corpus contents and the classifier rule inputs
(`ROOT_LIVE_DOCS`, approved controls, protected exact/glob sets, defer globs, and planned-live set). Thus content,
classification, corpus, rule, inbound-line, and outbound-reference changes invalidate the captured drift hash.

The searched/emitted corpus is exactly **7 root docs**: `README.md`, `docs/README.md`, `status.md`, `backlog.md`,
`decisions.md`, `memdio-issues.md`, and `rust-ai-tooling.md`. `corpus_file_count=7`, `live_docs` contains those
seven entries, and no stale "8 root" text remains. Membership-only protected plans documents are not searched as
citation evidence.

## Performance optimization (classification semantics unchanged)

The root corpus is no longer rescanned for every row. The implementation:

1. Precompiles boundary-aware basename and relative-path literal alternations once.
2. Scans each root-corpus line once and groups literal hits by basename/relative path.
3. Builds `inbound_cache` once per row; `in_detail` is then a lookup, retaining one entry per `(document,line)`.
4. Runs the sanctioned outbound scanner once per source row and reuses the emitted list for counts/drift/output.
5. Reuses the `rows_by_path` index for tally evidence and avoids repeated per-row root-corpus helper calls.

The final unrestricted command completed in **10.997 seconds** (previously a five-minute timeout), cleanly writing
the full manifest. Construction remains deterministic for fixed inputs and `--timestamp`; the only default clock
value is the real UTC capture timestamp.

## Exact refresh command and validation

```bash
python3 scripts/c3_classify_plans.py --out plans/c3-archive-manifest.json
```

Final run output: `count=6034 tracked=5984 untracked=51`, `KEEP LIVE=2717`,
`ARCHIVE CANDIDATE=3308`, `DEFER=9`, `collisions=0`. The detached manifest hash is NOT printed here; it is in
`/home/node/tmp/opencode/c3-final-manifest.sha256`. The run took ~11 s.
Compilation to an external pyc succeeded. The JSON parsed with 20 top-level keys. The link baseline remains
`exit=2 OK=594 WARN=0 FAIL=392`, with `live_docs_fail=0`; the acceptance text consistently refers to seven roots.

## Fresh immutable presign backup

Final backup (created after this report so its bytes are included):

- Backup: `/home/node/tmp/opencode/plans-backup-c3-s34-presign4/`
- Verifier: `/home/node/tmp/opencode/BACKUP-VERIFY-presign4.txt`

The fresh copy uses the requested `rm -rf`/`mkdir -p`/`cp -a plans/. …presign4/` sequence outside the repository.
The verifier independently walks both trees, hashes every file, checks equality in both directions, records file
counts and byte total, enumerates the current untracked `plans/` files and their count, and requires
`mismatches=0`, `missing_from_backup=0`, `extra_in_backup=0`. The completed verifier is the authoritative record
of the final counts and **0 mismatches**. No file is restored or removed from the live tree.

Rollback caveat: `cp -a backup/. plans/` alone is not an exact rollback because it cannot remove files created
after the backup. Exact rollback would additionally require removing post-backup additions and re-staging; neither
restoration nor live deletion is authorized here.

## Provisional capture and no-move confirmation

This is a time-boxed capture, not a signed final census. This report is updated BEFORE the final manifest run, so
its row content hash in the manifest matches its on-disk bytes (verified); the external backup/verifier are
refreshed after that run. Parallel workers may still add files or change root corpus documents. Consequently the
manifest must be regenerated and independently re-approved immediately before signature; any path, content,
classification, corpus, rule, or reference drift voids prior approval.

No-move checks after regeneration: `git status --porcelain -- plans` has no non-`??` entries, and `plans/archive/`
still contains only tracked `CONSOLIDATION-SUMMARY.md`. There were no moves, renames, live deletions, staging,
commits, or pushes.
