# P5-C6-EVIDENCE-VERIFY-CB-S26 — c6-loader-pipeline-parity-s24.txt (1,895 B / 24 L / `f157e654`), live

**Capture cutoff: 2026-12-17 19:25:32Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Requested identity — all three claims VERIFIED

`phase5-results/c6-loader-pipeline-parity-s24.txt` (the **only** c6-named file in the evidence dir):

| Claim | Live at 19:25:31Z | Verdict |
|---|---|---|
| **1,895 B** | `stat -c %s` = 1,895 | **VERIFIED** |
| **24 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **24**, fully terminated (last byte LF) | **VERIFIED** |
| sha `f157e654` | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` | **VERIFIED**, 64-hex |
| Git | tracked (1 path), `git status --porcelain` empty, `git show HEAD:<path> \| sha256sum`-sha = same sha | clean, **HEAD-identical** |
| mtime | 2026-12-17 07:15:00Z — 10 s after its recorded run end | frozen |

## 2. Verdict record inside the file

Banner "Criterion 6 evidence: loader pipeline parity passes in required native parity mode";
`Command : MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_loader_pipeline_parity.py`;
working dir; `UTC start/end : 07:14:38Z / 07:14:50Z`; **`HEAD : 64fae9be3e4e729893fcbe87dc66d3e42e71062e`**
(honest pre-freeze pin, as C1/C2/C7 originals carry); `Snapshot manifest sha256 : dbaf5a1d…` (the 06:51Z
manifest lineage — same value C7 records); Python 3.11.2 / pytest 9.2.0 / Debian 12 / `Linux a7yr9xquq7`.
Full output block: `............ [100%]`, **`12 passed in 11.59s`** (pytest-asyncio deprecation warning is
config noise), then **`Exit code: 0`** and **`Skip/failure check : 0 skipped, 0 failed`** — an explicit
no-skip assertion, which is the right guard for a parity criterion.

## 3. INDEX state — matrix expectation vs one existing leg

* `INDEX:16` row 6 names **sixteen** planned artifacts
  `c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt` (16) → **PENDING**. Live: **1 of 16**
  exists, and under a *different* name (`loader-pipeline-parity-s24`, not `loader-contract-…`), covering the
  required-native-mode leg only. Same coverage pattern as C7 (1-of-8): "PENDING" is defensible, but the row
  neither acknowledges the present green leg nor explains the naming divergence.
* `INDEX:50` "Entirely missing (5): c5, c6, c7, c13, c16" — **false for c6**: the file is on disk, tracked,
  HEAD-identical (and false for c7, verified at 19:15Z). Two rows of the "missing (5)" bullet are contradicted
  by the disk; c6's own row says PENDING, not missing — internal contradiction, third instance of the family.

## 4. Review state — cleanest field in the sweep

15 strict-scope C6 reviews: **11 APPROVED / 4 CHANGES_REQUESTED**, 0 BLOCKED — best ratio so far (C9 was 11/6).
Last four verdicts are an unbroken approval chain: 17:46:52 exit-claims-check · 17:58:17 evidence-exist-check ·
18:28:26 approval-status-check · **18:35:03 APPROVED `review-work-p5-ev-c6-identity-s26.md` (818 B) — newest C6
verdict**. Census 19:24:57→cutoff: only a P6-C5 review landed; nothing C6.

## 5. Verdict

**All three requested facts verify exactly at 19:25:31Z — 1,895 B, 24 fully-terminated lines, `f157e654…0c08c0`
— tracked, clean, HEAD-identical, with a complete header, `12 passed in 11.59s`, `Exit code: 0` and an explicit
`0 skipped, 0 failed` check.** C6's evidence leg is green and under four consecutive approvals; its open items
are coverage and bookkeeping: the 15 missing matrix legs named by `INDEX:16` (run them or scope the row by
decision), the naming divergence, and the false "Entirely missing" entry for c6 at `INDEX:50`.
