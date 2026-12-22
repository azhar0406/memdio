# P6-C2-Q2-STATUS-VERIFY-S27 — read-only verification of `phase6-c2-q2-status-s27.md`

**Capture: 2026-12-18T09:42:00Z.** PLANNING / READ-ONLY: only this report written; no source, doc,
plan, evidence or Git change; no commit, benchmark or network call. Repo `/home/node/work/memdio`,
branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verified file:** `plans/phase6-c2-q2-status-s27.md` — 114 lines / 7,281 B, sha256
`7c9f8af08a7f32801993008284cf766679e9f9bf06b3ccb1401951f750cee2d5` (self-hash as recorded).

## 0. Bottom line

The status report's central claim is **correct and live**: the most recent C2-Q2 review is
`review-work-p6-c2-q2-path-count-fix-s27.md` (2026-12-18 09:02:37Z), verdict **APPROVED**, and both
head-chain hashes, the three-required-changes quote, the governance citations and the live-tree
facts reproduce. **One discrepancy:** roster entry #2 cites a non-existent review filename
(`review-work-p6-c2-q2-memdio-issues-recheck-s24.md`); the real artifact is
`review-p6-c2-q2-memdio-issues-recheck-s24.md`. Its verdict (APPROVED) and mtime (12-17 08:14) are
as stated, so this is a citation-path error only, not a verdict error.

## 1. Identity / hash checks

| Claim in status report | Live verified | Result |
|---|---|---|
| Target 114 L / 7,281 B / sha `7c9f8af0…cee2d5` | identical | **MATCH** |
| `work-p6-c2-q2-path-count-fix-s27.md`: 4,897 B, 08:49:28, sha `ef988948…0609f` | 4,897 B, 08:49:28, sha `ef9889488d6530f36b45fa18da64a182e64dd493a876e7a5a10703355140609f` | **MATCH** |
| `review-work-p6-c2-q2-path-count-fix-s27.md`: 1,841 B, 09:02:37, sha `c77b3a34…3520b` | 1,841 B, 09:02:37, sha `c77b3a34039df474db8c20034d030d4b4b2cf22865a33ca192c3acbf0a13520b` | **MATCH** |
| Review verdict APPROVED; "All three required changes are addressed with live evidence; no real errors found" (L3–7) | exact text in review L4–6; `## No required changes` present | **MATCH** |

## 2. Roster of 17 reviews (mtime order) — verdict-by-verdict

All 17 verdicts and mtimes reproduce (16 filenames exact; #2 filename wrong, see §5):

| # | Verdict stated | Live verdict | Result |
|---|---|---|---|
| 1 | CHANGES_REQUESTED | CHANGES_REQUESTED (07:59) | MATCH |
| 2 | APPROVED | APPROVED (08:14) — but under `review-p6-c2-q2-memdio-issues-recheck-s24.md` | **FILENAME MISMATCH**, verdict MATCH |
| 3 | CHANGES_REQUESTED | CHANGES_REQUESTED (08:15) | MATCH |
| 4 | CHANGES_REQUESTED | CHANGES_REQUESTED (08:16) | MATCH |
| 5 | APPROVED | APPROVED (08:38) | MATCH |
| 6 | APPROVED (keep-root disposition) | APPROVED (08:47), "records the keep-root disposition accurately" | MATCH |
| 7 | APPROVED | APPROVED (08:54) | MATCH |
| 8 | CHANGES_REQUESTED | CHANGES_REQUESTED (10:07), 3 presentation defects | MATCH |
| 9 | CHANGES_REQUESTED | CHANGES_REQUESTED (10:33) | MATCH |
| 10 | APPROVED | APPROVED (11:40) | MATCH |
| 11 | CHANGES_REQUESTED | CHANGES_REQUESTED (11:43) | MATCH |
| 12 | CHANGES_REQUESTED | CHANGES_REQUESTED (14:43) | MATCH |
| 13 | CHANGES_REQUESTED | CHANGES_REQUESTED (15:50) | MATCH |
| 14 | APPROVED | APPROVED (17:14) | MATCH |
| 15 | CHANGES_REQUESTED | CHANGES_REQUESTED (22:39) | MATCH |
| 16 | CHANGES_REQUESTED (3 items) | CHANGES_REQUESTED (03:22) | MATCH |
| 17 | APPROVED ← most recent | APPROVED (09:02:37) — newest `review-*q2*` on disk | MATCH |

The "17 review artifacts" count and the "no review newer than 09:02Z" claim both hold.

## 3. Three required changes — closures reproduce

Latest review's three verified items match the status report §2:

1. **Gemini-name search** — live `find … -iname "*gemini*"` (excluding `.git`, `phase5-results`)
   still returns **exactly six** files; root `GEMINI.md` absent (`test -e` fails); s26 two-file list
   superseded. **MATCH.**
2. **docs/history count** — exactly four files (2,080 / 2,051 / 37,284 / 2,798 B). `git log --all
   --name-status -- docs/history` shows `577fde4` adding exactly those four and `ad91c42` modifying
   only `memdio-complete-plan.md`; no fifth file ever added; `docs/history/memdio-issues.md` absent.
   **MATCH.**
3. **Qualified verdict** — spot-check of named present paths reproduces (`phase6-ops-docs.md`
   32,963; `README.md` 13,663; `check_relative_links.py` 9,593; `phase6-execution-plan.md` 22,875;
   `decisions.md` 35,536; `memdio-issues.md` 680). `GEMINI.md` annotation gap and the
   `work-p6-c2-q2-files-fix-s26.md:94-95` self-contradiction both remain on the record verbatim.
   **MATCH.** (Note: `status.md` has since drifted from the fix's 1,165,983 B to 1,189,025 B — an
   append ledger under concurrent authorship; the fix already declares sizes time-scoped, so this
   is not a discrepancy.)

## 4. Governance state of Q2 — all citations live

| Status report citation | Live verification | Result |
|---|---|---|
| `phase6-c2-q2-memdio-issues-options-fix3-s24.md:10-11` "a recommendation, not a ruling. Q2 remains an open user decision; nothing here authorises a move or a keep" | exact at L10-11 | MATCH |
| same file §5 at `:207-216` (Options A/B/C) | exact section present | MATCH |
| `review-work-p6-c2-q2-fix3-prep-fix-s24.md` "Q2 remains an open user decision; option A is a recommendation, not move/keep authorization" | exact at L9 | MATCH |
| `work-p6-c2-q2-final-note-s24.md` records keep-root disposition (review APPROVED 08:47) | review verdict/content confirmed | MATCH |
| `phase6-execution-plan.md` §5 row `(A) keep at root as live tracker; (B) move to docs/history/ if static` | exact at L51 | MATCH |
| §1c row 7 `keep-root **or** move to docs/history/` | exact at L86 | MATCH |
| `phase6-chunk-precheck.md:30` "C2 is gated behind 3 user rulings (Q1/Q2/Q5)" | exact at L30 | MATCH |
| `phase6-chunk-precheck.md:43` "C2 (Root-docs) — RUN GATED…" | exact at L43 | MATCH |
| `memdio-issues.md` root, 680 B, working-tree modified, sha `d6534d59…` | 680 B, ` M`, sha `d6534d59c69033a26394…` | MATCH |
| `GEMINI.md` absent; `docs/history/` exactly the four named files | confirmed | MATCH |
| `grep -cE 'Q1|Q2|Q5' decisions.md` = 0 | 0 | MATCH |

## 5. Discrepancy

**Roster entry #2 filename is wrong.** The status report lists review #2 as
`plans/review-work-p6-c2-q2-memdio-issues-recheck-s24.md`. That path **does not exist** on disk
(`test -e` fails; no match anywhere in the tree). The actual review artifact is
**`plans/review-p6-c2-q2-memdio-issues-recheck-s24.md`** (3,620 B, mtime 2026-12-17 08:14Z,
verdict **APPROVED**: "The recheck's central claims — reference counts, the CRC item, and the …").
The associated work file is `plans/work-p6-c2-q2-memdio-issues-recheck-s24.md` (6,254 B, 08:08Z),
so the report appears to have combined the `review-` prefix with the `work-`-prefixed name.
Verdict, mtime and the substance of entry #2 are correct; only the cited filename needs correction
to `review-p6-c2-q2-memdio-issues-recheck-s24.md`. This does not change the APPROVED head verdict
or the roster count.

**Open-items claims also re-checked and correct:** no `review-work-p6-c2-q2-facts-fix2-s26*` exists
(facts-fix2-s26 genuinely unreviewed); the three reviews that mention
`phase6-c2-q2-execution-plan-draft-fix-s24.md` (`check-s26`, `facts-s26`, `files-fix-s26`) only
verify its identity or reference it — `files-fix-s26` actually faults the fix — so **no sign-off**
exists, as the report states.

## 6. Conclusion

`plans/phase6-c2-q2-status-s27.md` is accurate on its verdict claim, both headline hashes, all
citation line numbers, the three-change closures, the governance "open user ruling" state and the
live-tree facts. The single correction needed is roster entry #2's review filename (§5). No source,
doc, plan or evidence edit is required; C2 remains gated on Q1/Q2/Q5 with no ruling recorded.
No file was modified and no Git-mutating action was taken.
