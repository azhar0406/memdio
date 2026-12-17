# Review - P5 C13 job/artifact ID raw facts (s24)

**Verdict: APPROVED**
**Reviewed:** `plans/work-p5-c13-jobid-raw-facts-s24.md` (218 lines) - extraction of recorded job IDs/attributions from the C13 plans docs. Read-only, no GitHub call. No required changes.

## Verified live (offline)

- **Coverage counts reproduce.** Scanning the same scope (`plans/work-p5-c13-*.md`, `review-p5-c13-*.md`, `review-c13-*.md`; 33 files at the 10:13:47Z capture, excluding the output itself) yields exactly **42 distinct job IDs** (31 `150769…` + 11 `154171…`, no string in both), and the `170…` tokens resolve to **4 concrete artifact IDs** + `170970??` placeholder + `1702857600` (correctly excluded as a rate-limit epoch, as are `1797497336`). The 24 run IDs and the §1/§6 split (6 runs carrying job/artifact IDs + 18 others) reconcile.
- **Job-ID attributions spot-checked against source lines**: latest-run-track `:29,30,45,46,47,48,64,67,68,87,88,89,50` - the claimed names/statuses and artifact sample all match the cited lines verbatim. `154171446982` really is placed 4 times (Parity table/detail, Rust table/detail).
- **Historical block**: §2 has 31 unique rows, no duplicates, agreeing with status-s24 §3 (16+3+12 = 31) and with status-fix:49 / review-status:13 / review-status-fix:12 / review-presence:21-23 corroboration.
- **New block**: §3 has 11 unique rows, all `154171…`, only from latest-run-track (+ its review and dedupe-audit), with the D1-D6 conflicts correctly flagged and not resolved.
- **D1 wording correction is right:** `review-latest:13` says "twice in the Rust detail", but the Rust detail has it once (`:64`); the doc states the actual placements.
- **Run-level §1 and §6 citations** (capture-acceptance-fix:41-42, capture-acceptance-prep:77,106, review-c13-capture-acceptance-fix:13, ci-runs-current:54-56,85) all match the cited content.
- **Honest limits:** it declares itself evidence-only extraction of recorded claims, not fresh verification, and says resolving D1-D6 needs an authorized `/jobs`/`/artifacts` read - correct.

## Notes (non-blocking)

- A few "long numeric token" hits are digit runs inside hex SHAs/hashes (`…d0634701372550c6`, `…1d5177663639bd…`, `…42698292956d…`); they are implicitly dropped, which is right, but the extraction rule could say it only counts standalone tokens.
- `work-p5-c13-triggers-prep-s24.md` appeared at 10:19Z, after the capture - the point-in-time scope is correctly timestamped.
