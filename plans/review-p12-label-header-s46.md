# Review: P12 historical label + header correction — s46-G stream B

## Verdict: CHANGES_REQUESTED

The actual P12 diff is correct, minimal, and confined to the label/header. The
work report contains two factual bookkeeping errors that must be corrected;
no P12 body change is needed.

Review UTC: 2026-12-21T07:04:18Z–07:06:01Z. HEAD:
`27f04b542db2f4f19d0581036f00d34c14fad7a8`. Only the two assigned review files
were written; no input edit, commit, push, or U-item.

## RC1 — Fix the reported line counts and diff location

`plans/work-p12-label-header-s46.md:41-42` says “843 → 846 lines” and “diff
confined to lines 1–14.” Independent `wc -l` gives **843 → 849** (+6), matching
the stated 7 insertions/1 deletion. The diff has only two hunks:

```text
@@ -2,0 +3,5 @@    # five-line label block
@@ -5 +10,2 @@        # one old header line replaced by two lines
```

Thus the diff is confined to new lines **1–12**, not 1–14. Correct those two
numbers. The substantive assertion that all body rows/sections/counts are
untouched is true and should remain.

## Independently verified acceptable evidence

- `git diff --numstat -- plans/evidence-index.md` -> **7 insertions, 1
  deletion**. The new top block contains the exact phrase **“Historical index,
  backing files unavailable, not verified”**, names both unavailable trees, and
  says the index must not be cited as evidence anywhere.
- The original generation state (`62096dd`, origin `6f7ba48`, zero tags) is
  retained and explicitly marked historical. The new measured line says HEAD
  `27f04b5` on `phase6-archive`, origin `48c3ee3`, and `v0.2.0` present/1 tag.
- Independent read-only re-measurement returned **rc 0** for each command:
  `git rev-parse HEAD` -> `27f04b542db2f4f19d0581036f00d34c14fad7a8`;
  `git rev-parse origin/phase6-archive` ->
  `48c3ee38047c5e2830c54e513fdf9f8ee098e176`; `git symbolic-ref --short HEAD`
  -> `phase6-archive`; `git tag -l v0.2.0` -> `v0.2.0`; total tag count = 1.
- Byte comparison proved body preservation: from the original **Paths updated**
  line onward, HEAD lines 7–843 are exactly current lines 13–849. Their common
  SHA-256 is `a87135f9b89745a5de8a849925157ced19f82dfab334a71e89dea6f189ad2ef2`.
  No row, section, count, or evidence body was altered.
- P12 is now 849 lines/85485 B, mtime 06:45:10.801483729Z. The work report is
  49 lines/2503 B, mtime 06:46:03.228486229Z. Its measured UTC 06:44:31Z and
  command results are otherwise consistent with independent state.
  `git diff --check HEAD` returned **rc 0**.

The label correctly implements D-017. P12 remains a historical, unavailable-
backing, not-verified record; this review does not cite its rows as evidence.

## r2 addendum — Verdict: APPROVED

The r1 CHANGES_REQUESTED verdict and evidence above are preserved as history.
RC1 is resolved; no further change is required in this stream.

Re-review UTC: 2026-12-21T07:11:21Z. HEAD remained `27f04b5`. The revised report
is 50 lines/2610 B, mtime 07:09:24.830553063Z.

- Mechanical reconstruction restored the r1 report exactly: **49 lines/2503 B**.
  Only section 4's three-line bookkeeping text changed; every other line is
  byte-identical.
- Report lines 41-43 now correctly state **843 → 849 lines (+6)**, 7 insertions/
  1 deletion, new lines **1–12**, and the two actual hunks. Independent `wc -l`
  and `git diff --unified=0` reproduced those values.
- P12 mtime remains 06:45:10.801483729Z and size 85485 B. Its body from the
  **Paths updated** line onward remains byte-identical to HEAD, SHA-256
  `a87135f9b89745a5de8a849925157ced19f82dfab334a71e89dea6f189ad2ef2`.
  `git diff --numstat` remains **7/1**; no body edit occurred during the fix.
- `git diff --check HEAD` returned **rc 0**. Only this review file was appended
  for stream B; no commit, push, U-item, or input edit.
