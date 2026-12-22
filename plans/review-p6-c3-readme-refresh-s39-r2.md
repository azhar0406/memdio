# Re-review — C3 README post-move refresh (s39, r2)

**Verdict: APPROVED**

Both findings from `plans/review-p6-c3-readme-refresh-s39.md` are resolved. No further changes are required.

## Resolution of prior findings

1. **Current link figures are corrected and the baseline is labelled.** `plans/README.md:51-55` now states current `check_relative_links` figures `OK=595 WARN=0 FAIL=392` and archive-warn figures `OK=595 WARN=6 FAIL=386 live_fail=386`, while keeping `OK=594 WARN=0 FAIL=392` only as the historical C3 pre-move baseline. Independent fresh runs reproduced every current figure exactly.
2. **Phase5 acceptance now passes reproducibly.** `TMPDIR=/home/node/tmp/opencode/pytest-root bash scripts/phase5_verify.sh` exited **0** in this review, with `RESULT: PASS (all executed steps green)` and **81 passed** in the five-file parity pytest leg. The TMPDIR override is environment-only: the directory is root-owned and writable for the current uid 0, avoiding the inherited root/node ownership mismatch. Criterion 13 remains explicitly `EXTERNAL-PENDING`, as the detail records, and does not change the script's exit status. No source, test, or script diff exists.

## Evidence

- Fresh `python3 scripts/check_relative_links.py --root .` → exit **2**, `OK=595 WARN=0 FAIL=392`; zero diagnostic lines originate at `plans/README.md`, hence **0 FAIL / 0 WARN** from the README.
- Fresh read-only `python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json --root .` → exit **2**, `OK=595 WARN=6 FAIL=386`, `live_fail=386 live_warn=0 archive_downgraded_warn=6`; all seven manifest live docs have zero diagnostics, and no moved source/destination appears in the LIVE FAIL set.
- Independent tree reconciliation still gives **3,029 moved**, **279 held**, **3,030 archive files** including `CONSOLIDATION-SUMMARY.md`, **2,717 KEEP LIVE**, and **9 DEFER/USER-GATED**. There are no missing/extra archive destinations, eligible sources remaining, missing held sources, or held destinations. The eligible split remains 3,011 tracked plus 18 previously untracked.
- The signed manifest remains SHA-256 `bfa34125ea1b9e21083403c1a03da0902408e7b64243cfb276558dd0c805f1ab`; its detached sidecar verifies with `sha256sum -c` → `OK`.
- The README remains a lean 73-line index with the stale no-moves/pending-signoff claims removed, accurate pending C4-C7/held-row text, and no CJK, Kana, or Hangul text. Non-ASCII characters are limited to English typographic punctuation. `git diff --check -- plans/README.md` passes.
- The only tracked `plans/` diff is `plans/README.md`; the updated detail is the expected untracked work file, and this r2 review is the only new review output. `git diff --name-only HEAD -- scripts tests memdio-rs src` is empty. Pre-existing `status.md` and phase5-results modifications remain outside the developer's doc-fix scope; the requested verification refreshes only its normal result logs.
- `memdio encode` timed out after 60 seconds without returning a memory ID; this verdict is based on direct repository evidence and fresh command results.
