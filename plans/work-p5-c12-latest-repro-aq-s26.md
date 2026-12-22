# P5-C12-LATEST-REPRO-AQ-S26 — C12 latest-state numbers re-measured live

**Capture cutoff: 2026-12-17 17:29:27Z–17:47:44Z.** Read-only: only this file written; no source/plan/evidence edit, no
Git mutation, no benchmark, no test re-run. Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Target

`plans/work-p5-c12-latest-state-s26.md` — 10,098 B, 152 L, mtime 16:28:58Z. Reviewed by
`plans/review-work-p5-c12-latest-state-s26.md` (1,967 B, **CHANGES_REQUESTED**, mtime **16:22:28Z**): the review
*predates* the document's current mtime by ~6.5 min, and its single required change ("the assigned deliverable is
missing"; the prior handoff wrote `plans/work-p6-c2-decision-package-s26.md`, which does exist) is resolved by the
file's own existence. **No review exists of the current content** → UNREVIEWED-as-current. Sibling C12 reviews that
day were all APPROVED: `canonical-check` 17:01:48Z, `latest-facts` 17:21:49Z, `claims` 17:37:10Z.

## 2. The three named numbers — all reproduce exactly

| Doc claim (line) | Live (17:29:27Z, re-checked 17:40:39Z) | Verdict |
|---|---|---|
| **107 L / 6,875 B** (`:33`) | `wc -l` = 107, `stat`/`wc -c` = 6,875 B | **VERIFIED** |
| SHA-256 `743c2444edc7f21526447a120668fba28f1c7b0f3061095113b4271c3676fe79` (`:34`) | `sha256sum` identical, 64 hex | **VERIFIED** |
| Ends `# C12-VERDICT=PASS` + `\n` (`:35`, verdict at `:107`) | L107 = `# C12-VERDICT=PASS`; `od` tail = `… P A S S \n` (newline-terminated); 1 PASS marker, **0** `C12-VERDICT=FAIL` | **VERIFIED** |
| Git: tracked, clean, mtime 07:46:33Z (`:39`) | `git ls-files` → 1, `git status --porcelain` empty, mtime `2026-12-17 07:46:33` | **VERIFIED** |
| Raw-log cite `:99–100` → `c12-raw-final-s24-fix2/` (`:36`) | loop L99–100 name exactly that dir and the extra `results.tsv, versions.txt, input-hashes.txt, native-provenance.txt, start/end UTC` | **VERIFIED** |
| Superseded canonical 23,812 B / `d32760b8…` / mtime 07:44:35Z (`:19`, `:52`) | 23,812 B, 531 L, `d32760b87a10cf85f102f771899393cc908d37388e3a32c76106ea2f820946e0`, mtime 07:44:35Z | **VERIFIED** |
| `C12-VERDICT=FAIL` guard: 0 occurrences (`:84`) | 0 | **VERIFIED** |

## 3. Raw-directory counts — all four claimed counts are exact

| Directory | Doc claim | Live `find -type f` | Tracked (`git ls-files`) | Bytes |
|---|---|---|---|---|
| `c12-raw-final-s23/` | `?` | **6** (fills the doc's blank) | 1 | 22,753 |
| `c12-raw-final-s23-retry2/` | *not listed* | **6** | 1 | 35,141 |
| `c12-raw-final-s24/` (04:35Z) | 11 | **11** ✓ | 5 | 21,569 |
| `c12-raw-final-s24-fix/` (07:43Z) | 12 | **12** ✓ | 6 | 12,322 |
| `c12-raw-final-s24-fix2/` (07:46Z, the cited dir) | **13** | **13** ✓ | 6 | 10,771 |
| `c12-raw-final-s24-toolchain-fix/` (07:47Z) | 19 | **19** ✓ | 11 | 14,676 |

`results.tsv` row counts and methods: s23 **5** (fmt, clippy, test, machete, deny) · s23-retry2 **5** · s24 **7**
(step, fmt, clippy, test, machete, deny, `chain_all_five`) · fix **6** ✓ as claimed · **fix2 7 rows, exit column
`0,0,0,0,0,0,0` → "all 7 methods exit 0" VERIFIED**, window `start_utc 07:45:57Z → end_utc 07:46:11Z`, per-step
07:46:04Z→07:46:11Z · toolchain-fix **6** ✓. `chain_meta.txt` in s24 reads
`chain exit=0 start=2026-12-17T04:35:39Z end=2026-12-17T04:35:43Z` — the doc's quote reproduces verbatim.

Two defects: (a) the doc says s24 has "**6 rows** incl. `chain_all_five`" (inherited from
`work-p5-c12-run-citations-s24.md:81`) — live is **7 rows**; the `step` row is uncounted; (b) `input-hashes.txt` has
12 lines of `<64hex>␣␣<path>` with **no** `OK`/`FAILED` tokens, so a "12 OK / 0 FAILED" reading is a re-statement of
"re-checked unchanged" (loop L25), not a literal quote.

## 4. Qualification the doc understates: "fully tracked"

The doc's §5 says "No C12 file is in a ` M` or added/removed state; the C12 evidence family is fully tracked and
unmodified at HEAD". True for the records (`*.txt`, `results.tsv`, provenance, hashes), **not** for the raw logs: the
7 files missing from `git ls-files` in the cited dir are exactly
`clippy.log, deny.log, fmt.log, machete.log, maturin-develop.log, pytest-native-parity.log, test.log`, all ignored by
`.gitignore:66` → `*.log`. Same pattern everywhere (s24 11/5, fix 12/6, toolchain-fix 19/11). So 13 files *present*
✓, but only 6 are in Git; `git status` is silent because they are ignored, not because they are committed.

## 5. Cross-checks of the surrounding claims

* §7 "4 on-disk copies = 2 distinct versions": confirmed — `phase5-results/c12-rust-verification-loop.txt` (6,875 /
  107 / `743c2444…`), its byte-identical copy under `source-snapshot-final-s24/tree/`, and the 10,917 B / 247 L /
  `656002ca1a00ef21…` copy in both `source-snapshot-s24/tree/` and the nested location. But calling that variant
  "**pre-toolchain** 10,917 B" is a misnomer: the preserved pre-toolchain canonical is 23,812 B / `d32760b8…`.
* Manifest cross-ref (`work-p5-c12-file-lines-s26.md:37`): `source-snapshot-final-s24/manifest.json` records
  `size: 6875`, `sha256: 743c2444…`, `mode: 0o644` ✓ identical — but `"origin": "untracked"` for a file that is
  tracked at HEAD (the recurring origin mislabel), and a second manifest entry for the 10,917 B snapshot copy ✓.
* `phase5-results/INDEX.md:22` row 12 still reads "**PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)** …
  criterion requires all five exit 0" — **stale** against the current canonical (7 methods, all exit 0,
  `C12-VERDICT=PASS`). `INDEX:30–32` "not to be used" sizes reproduce exactly (299 B, 740 B, 3,601 B); the other old
  raws measure 25,155 B/642 L (test), 442 B/17 L (machete-deny), 835 B/28 L (versions). `INDEX:50` "Entirely missing
  (5): c5, c6, c7, c13, c16" — c12 is not among them ✓.
* `decisions.md`: 0 hits for `E7`/`E8`; its last sections are the C12 toolchain/MSRV conflict (`:190`) and the
  **approved C12 MSRV exception** (`:205`, "approved 2026-12-17; vote v1797491336 Decision A") — so the C12 toolchain
  question has a recorded ruling, unlike C4/C13/C16.

## 6. Verdict

Every headline number in the C12 latest-state document is live-true (107 L / 6,875 B / `743c2444…`, VERDICT=PASS,
raw dirs 11 / 12 / 13 / 19, all 7 loop methods exit 0, predecessor 23,812 B). Its residual weaknesses are wording and
completeness, not measurement: the s24 row-count off-by-one, "fully tracked" glossing over the gitignored logs, the
10,917 B copy mislabelled as pre-toolchain, `INDEX:22` left stale, and the fact that no review covers the current
text. C12's criterion proof therefore stands; the *documentation* of it still warrants one correction pass.
