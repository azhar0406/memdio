# P5-C1-EVIDENCE-VERIFY-CB-S26 — c1 goldens evidence, both files (3,003 B/`68f5344e`; 5,093 B/`0b8f76d4`), live

**Capture cutoff: 2026-12-17 19:16:49Z** (identity at 19:16:38Z; bodies re-read immediately after). Read-only:
only this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run of `--check`.
Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Both requested identities — verified exactly

| File | Claim | Live at 19:16:38Z | Verdict |
|---|---|---|---|
| `c1-goldens-check.txt` (original) | **3,003 B** | `stat -c %s` = 3,003 | **VERIFIED** |
| | **51 L** | `wc -l` = `awk END{NR}` = 51, terminated | **VERIFIED** |
| | sha `68f5344e` | `68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739` | **VERIFIED** |
| `c1-goldens-check-final-s24.txt` (current) | **5,093 B** | `stat -c %s` = 5,093 | **VERIFIED** |
| | **80 L** | `wc -l` = `awk END{NR}` = 80, terminated | **VERIFIED** |
| | sha `0b8f76d4` | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` | **VERIFIED** |

All three c1 files (including the 1,264 B / 22 L / `17d6f824…` `‑s24` sibling, re-measured unchanged) are
**tracked, `git status --porcelain`-empty and byte-identical to their HEAD blobs** (`git show` sha256 = file
sha256 for each). mtimes 03:27:59Z / 07:52:11Z / 07:45:18Z — all frozen.

## 2. Verdict records inside each file

* **Original (3,003 B):** `Exit code     : 0  →  PASS` under `Exact command : uv run python
  memdio-rs/tests/gen_parity_goldens.py --check`; command output `--check OK: no drift` and `EXIT=0`; goldens
  compared: `codec_vectors.json`, `signals.bin` (sha256-pinned LE-f64 sidecar), `parity_goldens.rs`. Header:
  UTC window `03:23:47Z–03:23:59Z`, tool versions (uv 0.13.5, Python 3.11.2; Rust side pinned 1.79.0, noted as
  not used by this command), and an honest **`WORKTREE DIRTY at run time` disclosure enumerating all 21
  modified paths** — "This evidence describes exactly that dirty state; it is not a clean-HEAD claim." NOTES
  disclose it supersedes the `2026-12-16T18:47Z` predecessor and that no source was edited for the evidence.
* **Final (5,093 B):** `:14` snapshot self-verification `RESULT: PASS`; two run blocks `:61`/`:72`
  `exit code: 0`; `:78–79` `run 1/run 2: exit code 0; output_bytes=21`; `:80` **`C1-VERDICT=PASS`** — the
  freeze-anchored version of the same green result (per the 18:26:40Z reviewer, its blocks record the `--check`
  command and `--check OK: no drift`).

## 3. INDEX and review state (context)

`INDEX:11` still cites only the 03:27:59Z original (its "empty diff" phrasing is answered by the
`--check … no drift` mechanism, already accepted by the review chain) — the row ignoring the current `-final-s24`
freeze is the same stale-pointer family as `:12`, `:17`, `:19`, `:20`, `:22`, `:25`, `:26`-vs-`:50`.
C1 reviews: strict-scope **8 APPROVED / 9 CHANGES_REQUESTED** (9/9 counting the adjacent `ev-c1` identity
review). Tail unchanged since capture: 17:33:26 AP latest-facts · 18:10:44 AP check-facts · 18:26:40 CR
check-snapshot-check (report-level point-in-time wording) · **18:33:07 APPROVED `ev-c1-identity`**. Census
19:15:36→cutoff: `index-c15-row`, `c16-final-approval`, `index-c13-row` landed; nothing C1.

## 4. Verdict

**All six requested facts verify exactly at 19:16:38Z — 3,003 B / 51 L / `68f5344e…` and 5,093 B / 80 L /
`0b8f76d4…` — with both files (and the sibling) tracked, clean and HEAD-identical, and both recorded verdicts
green (`Exit code : 0 → PASS` / `C1-VERDICT=PASS`, `--check OK: no drift` in both).** C1's evidence pair is
intact across the whole lineage; the remaining C1 work is one INDEX row refresh plus the open editorial item from
the 18:26:40Z CR, neither touching the artifacts.
