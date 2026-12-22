# P5-C8-APPROVAL-REPRO-AU-S26 — C8 evidence sizes/hashes and the latest review verdicts, live

**Capture cutoff: 2026-12-17 17:43:23Z–17:55:05Z.** Read-only: only this file written; no source/plan/evidence edit, no
Git mutation, no benchmark, no re-run. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Both C8 artifacts re-measured (and proven byte-identical to their HEAD blobs)

| Artifact | Size | Lines | SHA-256 | mtime | Git |
|---|---|---|---|---|---|
| `phase5-results/c8-red-leg-scratch-venv.txt` | **35,134 B** | **634** | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | 03:45:28Z | tracked, `git status --porcelain` empty, mode 0644 |
| `phase5-results/c8-native-green-run.txt` | **1,212 B** | **11** | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | 03:35:21Z | tracked, porcelain empty |

HEAD-blob cross-check (proves the worktree copies are the committed ones, not edited since):
`git show HEAD:…c8-red-leg-scratch-venv.txt | sha256sum` = `c2c29cfb…97a46` = worktree; `git cat-file`/`hash-object` for
the green file give blob `441bd6c8e1c0a8465263fd37996988de96f41b47` with HEAD-blob size **1,212 B** = disk and
HEAD-blob sha256 `49e12730…fd057f` = disk. Both were added by commit **`dfdef82`** ("wip(s24): preserve session 24
work…", 08:28:07Z) and neither has been touched since. **All four claimed values (2 sizes, 2 hashes) reproduce exactly**,
as do the claimed line counts and mtimes.

## 2. The one stale C8 size claim, and its correction

`plans/work-p5-c8-evidence-exist-s26.md` (4,509 B, 149 L, 13:36:19Z) still records the red leg as
"**35,840 bytes** … ✅ VERIFIED" at `:36`, `:70`, `:72`, `:103` — **706 B too high**. `review-work-p5-c8-evidence-exist-s26.md`
(**CHANGES_REQUESTED**, 1,898 B, 14 L, 14:59:03Z) item 1 corrects it to 35,134 B, and
`work-p5-c8-evidence-exist-fix-s26.md` (5,798 B, 162 L, 15:25:56Z) `:36` carries the corrected value. The live file
settles it: 35,134 B.

## 3. Latest review verdicts on C8 (first-verdict-marker rule, `plans/review-*c8*`)

17 C8-scoped review files exist: **7 APPROVED / 10 CHANGES_REQUESTED**, no BLOCKED. Chronology (UTC):

`03:56:07 CR` ready-check · `03:59:19 **AP**` rerun · `04:10:23 CR` ready-check-fix · `06:48:39 CR` fix2 ·
`07:45:53 CR` fix3 · `07:52:30 **AP**` fix4 · `13:08:58 CR` status-s25 · `14:10:06 **AP**` files ·
`14:59:03 CR` evidence-exist · `14:59:50 **AP**` evidence-header · `15:12:39 CR` evidence-ls ·
`15:29:12 **AP**` header-order · `15:58:03 CR` evidence-names · `16:11:33 CR` status-facts ·
`16:42:44 CR` evidence-sha · `16:55:13 **AP**` approval-status · `17:43:03 **AP**` latest-facts.

The two newest verdicts are both **APPROVED**:
* `review-work-p5-c8-approval-status-s26.md` (2,549 B, 21 L, 16:55:13Z) — "Required changes: None"; independently
  re-verifies the red-leg identity (35,134 B / 634 L / `c2c29cfb…` / 03:45:28 / tracked-clean), the green run
  (`1,212 B`, `81 passed in 38.12s`, `# exit: 0`), the result block at red-leg `:617–633`
  (`red_full_rc=1 red_single_rc=1 neg_rc=0 green_rc=0`) and the cited approvals.
* `review-work-p5-c8-latest-facts-s26.md` (2,550 B, 35 L, 17:43:03Z) — APPROVED, "No required changes"; confirms both
  identities, the `0644` modes, the `dfdef82` commits, the quoted rc/grep values, and the absence of any
  `C8-VERDICT|VERIFY SUMMARY` marker in the red leg. It does log four non-blocking defects in the *report text*
  (D1 the "fully satisfied" sentence is at `review-p5-c8-rerun-s23.md:59` not `:36`; D2 the s25 review's required change
  is at `:20`; D3 the Python/pytest headers are at red-leg `:26`/`:28` not `:1–20`; D4 a 12-vs-14 report count at the
  14:28:28Z cutoff).

Doc identities the newest review cites, verified live: `work-p5-c8-latest-facts-s26.md` = 8,028 B / 122 L /
`dad2daffb2a242de…` ✓, `work-p5-c8-approval-status-s26.md` = 16,761 B / 224 L / `3c092dff457405fb…20c2` ✓,
`work-p5-c8-approval-status-fix-s26.md` = 18,553 B / 247 L / `216db7fc8f6b030b…` (mtime 14:52:17Z).
`phase5-results/INDEX.md:18` row 8 = "**PRESENT** … Native-import failure AND exit ≠ 0; paired with c3 … Proper evidence
header" ✓ exact.

## 4. Verdict and caveats

**C8's two evidence files measure exactly what the approved chain records (35,134 B / 634 L / `c2c29cfb…`; 1,212 B /
11 L / `49e12730…`), both tracked, clean and unmodified since `dfdef82`; the newest two C8-scoped verdicts are
APPROVED, with 7 APPROVED / 10 CHANGES_REQUESTED across the day and one superseded 35,840 B claim still standing in the
uncorrected `evidence-exist` document.** Caveats: (a) approvals bind the *reports*, not the criterion — the approvals at
16:55:13Z and 17:43:03Z verify identity and citation, not a fresh execution, and nothing was re-run here; (b) the
point-in-time tallies inside those reviews ("eight reviews / 3 APPROVED / 5 CR by 14:28:28Z") are capture-scoped — the
live set is 17 and growing, since several workers are writing `review-*` files continuously; (c) only the **red** leg's
HEAD blob was compared by sha256 in the same call as the green one's `hash-object`, but both match their committed
content.
