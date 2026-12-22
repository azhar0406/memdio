# Phase 5 `INDEX.md` Audit — Fix 2 (s24)

**Date:** 2026-12-17 (snapshot taken 08:15Z)
**Branch:** `phase5-parity` @ `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
**INDEX.md:** `d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb`
(size 8,095 B; mtime 2026-12-17T04:36:25Z; birth 2026-12-16T18:23:37Z; **untracked**)
**Prior fix (fix1):** `plans/work-p5-index-audit-fix-s24.md`
(`b3df79e0b48f938ac5e35443f8b6b2bfbe91d4d09e422e193022822467e2b0e8`, 458 lines)
**Mode:** READ-ONLY. No edits to `INDEX.md`, no deletions, no moves, no git mutations.

---

## 0. Status of the review's required changes

| Review item | Status | Where |
|---|---|---|
| RC1 — reconcile `audit_index.py` artifacts and bridge the two count sets | **MET** | §2 |
| RC2 — include the missed top-level unlisted entries; state the `tree/` finding | **MET** | §3 (exact set is **13**, not ~11) |
| RC3 — concrete stale-status bucket (c12, c9–c11, c15, c16; keep c5–c7) | **MET** | §4 |
| Defect 1 — "13 files" vs 15 table rows | **FIXED** | §5.1 |
| Defect 2 — listed files inside "Present But Not Listed" | **FIXED** | §5.2 |
| Defect 3 — wrong §5 "created" timestamps | **FIXED** | §5.3 |
| Defect 4 — §9 expected-final-state arithmetic | **FIXED** | §5.4 |

All counts below are reproducible from the read-only commands in §7 against the
working tree at the snapshot above. The tree is shared with concurrent agents, so
every number is timestamped; re-running later will move the totals (see §2.6).

---

## 1. Canonical snapshot of `phase5-results/`

- **45 top-level entries = 37 files + 8 directories** (`os.scandir`, one level).
- **1 tracked path:** `phase5-results/local-evidence.md`. Everything else is
  untracked (`git ls-files phase5-results` → exactly that one line; `git status
  --porcelain phase5-results/` → 44 `??` lines, no `M`/`D`/`R`).
- `INDEX.md` itself is untracked, and its own presence-check paragraph (line 5)
  claims "`git ls-files phase5-results` shows only `local-evidence.md` and
  `INDEX.md` committed" — **the `INDEX.md` half is false**. (Additional finding,
  outside the four review items; recorded here because it is the same factual base.)
- Eight directories: `c12-raw-final-s23/`, `c12-raw-final-s23-retry2/`,
  `c12-raw-final-s24/`, `c12-raw-final-s24-fix/`, `c12-raw-final-s24-fix2/`,
  `c12-raw-final-s24-toolchain-fix/`, `source-snapshot-s24/`,
  `source-snapshot-final-s24/`.

---

## 2. RC1 — Reconciling `audit_index.py` with the fix's counts

### 2.1 Why the script over-reports

`phase5-results/audit_index.py`:

- `read_index()` (L17–55) harvests **every backticked token** with five regexes:
  simple `.txt` (L31), `.txt` glob/brace (L36), `.json` (L41), `.md` (L46),
  directory `.../` (L51). It does **not** distinguish a literal filename from a
  glob, a brace expansion, a cross-reference, or a cleanup instruction.
- `get_actual_files()` (L57–66) lists only `PHASE5_RESULTS.iterdir()` — top-level,
  non-recursive; directories are stored with a trailing `/`.
- It compares the two **literally** and never excludes `INDEX.md`, itself, or
  `audit_index_fix.py`.

Consequences, all visible in the live run (`28 listed / 45 on disk / 9 missing /
26 unlisted / 6 stale`):

1. **`c12-raw-*.txt`** — the glob is taken from the cleanup instruction at
   `INDEX.md:82` ("Delete `c12-raw-*.txt` files …"), not from an evidence row.
   All six concrete files exist (299/740/3601/442/25155/835 B), so the "missing"
   verdict is false.
2. **Brace patterns** (`c2` line 12, `c5` line 15, `c6` line 16, `c7` line 17)
   are compared as literal strings such as `c2-byte_parity-{ubuntu,macos}.txt`.
   Expansion and presence: `c2` 2→1 (`-ubuntu` only), `c5` 16→0, `c6` 16→0,
   `c7` 8→0. The script's "missing" therefore means "pattern not a filename", not
   "evidence absent".
3. **Cross-references** — `decisions.md` (`INDEX.md:26`) lives at repo root;
   `plans/work-p5-rerun-checklist-s23.md` (line 74) and
   `plans/work-p5-c13-access-s23.md` (line 75) live under `plans/`. All three
   exist; none is a `phase5-results/` entry.
4. **`c13-parity-ci-run.json`** (row 13, line 23) is a literal filename and is
   genuinely absent — criterion 13 is still CI-blocked.

### 2.2 The 9 "missing" tokens — 8 extraction artifacts, 1 genuine

| # | Token (INDEX line) | Kind | Reality | Verdict |
|---|---|---|---|---|
| 1 | `c12-raw-*.txt` (82) | glob in cleanup text | 6 concrete files exist | **artifact** |
| 2 | `c2-byte_parity-{ubuntu,macos}.txt` (12) | brace pattern | ubuntu present, macos not produced | **artifact** (pattern) |
| 3 | `c5-determinism-…-{ubuntu,macos}.txt` (15) | brace pattern (16) | 0/16; criterion 5 now local-only Debian | **artifact** (pattern) |
| 4 | `c6-loader-contract-…-{ubuntu,macos}.txt` (16) | brace pattern (16) | 0/16; criterion 6 now local-only Debian | **artifact** (pattern) |
| 5 | `c7-optout-leg-…-{ubuntu,macos}.txt` (17) | brace pattern (8) | 0/8; criterion 7 now local-only Debian | **artifact** (pattern) |
| 6 | `decisions.md` (26) | cross-reference | exists at repo root | **artifact** |
| 7 | `plans/work-p5-c13-access-s23.md` (75) | cross-reference | exists under `plans/` | **artifact** |
| 8 | `plans/work-p5-rerun-checklist-s23.md` (74) | cross-reference | exists under `plans/` | **artifact** |
| 9 | `c13-parity-ci-run.json` (23) | literal filename | not produced (criterion 13 blocked) | **genuine missing** |

**Reconciled:** `missing = 1 genuine + 8 extraction artifacts` (not 9 missing
files). The fix's "0 missing" is right only for its curated list; the honest
statement is "1 genuine absent artifact (`c13`), 8 token artifacts".

### 2.3 The 26 unlisted entries — fix1 covered 13, missed 13

All 26, with the two inclusion categories made explicit:

| # | Entry | Type | Category | In fix1? |
|---|---|---|---|---|
| 1 | `INDEX.md` | file | index itself | no |
| 2 | `audit_index.py` | file | audit tooling | no |
| 3 | `audit_index_fix.py` | file | audit tooling | no |
| 4 | `c1-goldens-check-s24.txt` | file | s24 evidence | yes |
| 5 | `c1-goldens-check-final-s24.txt` | file | s24 evidence | yes |
| 6 | `c2-byte-parity-s24.txt` | file | s24 evidence | yes |
| 7 | `c2-byte-parity-final-s24.txt` | file | s24 evidence | yes |
| 8 | `c3-native-python-byte-parity-s24.txt` | file | s24 evidence | yes |
| 9 | `c3-native-python-byte-parity-final-s24.txt` | file | s24 evidence | yes |
| 10 | `c5-codec-determinism-s24.txt` | file | s24 evidence (canonical) | yes |
| 11 | `c6-loader-pipeline-parity-s24.txt` | file | s24 evidence (canonical) | yes |
| 12 | `c7-optout-leg-s24.txt` | file | s24 evidence (canonical) | yes |
| 13 | `c8-native-green-run.txt` | file | green control | yes |
| 14 | `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | file | historical pre-fix | yes |
| 15 | `source-snapshot-s24-provenance-amendment-01.json` | file | supporting | yes |
| 16 | `source-snapshot-s24-verify-v2.py` | file | supporting | yes |
| 17 | `source-snapshot-s24-provenance-amendment-01.sha256` | file | supporting | **no** |
| 18 | `c2-byte_parity-ubuntu.txt` | file | brace-shadowed concrete file | **no** |
| 19 | `c12-raw-final-s23/` | dir | raw run dir | **no** |
| 20 | `c12-raw-final-s23-retry2/` | dir | raw run dir | **no** |
| 21 | `c12-raw-final-s24/` | dir | raw run dir | **no** |
| 22 | `c12-raw-final-s24-fix/` | dir | raw run dir | **no** |
| 23 | `c12-raw-final-s24-fix2/` | dir | raw run dir | **no** |
| 24 | `c12-raw-final-s24-toolchain-fix/` | dir | raw run dir | **no** |
| 25 | `source-snapshot-s24/` | dir | snapshot | **no** |
| 26 | `source-snapshot-final-s24/` | dir | snapshot | **no** |

The fix's 13 are rows 4–16 above. The **13 missed** are rows 1–3 (metadata/
tooling), 17 (`.sha256`), 18 (concrete file hidden behind the `c2` brace
pattern), 19–24 (six `c12-raw-final-*` dirs) and 25–26 (two snapshot dirs).

Note on the review's "~11": the exact number is **13**. The review's enumeration
also said "eight `c12-raw-final-*` dirs"; the tree has **six** (four `s24*`, two
`s23*`). Eight is the total directory count once the two snapshot dirs are added.

### 2.4 The bridge table (script ↔ fix1)

| Quantity | `audit_index.py` (live) | fix1 §1 | Reconciliation |
|---|---:|---:|---|
| listed tokens | 28 | 18 | 28 = **19 tokens matching existing entries** + 9 unmatched (the §2.2 set). 18 = 19 − `local-evidence.md`, the only tracked file, which fix1 omitted from "listed". |
| on disk | 45 | 31 | 45 = **37 files + 8 dirs**. 31 = **37 files − 6 stale** (dirs and stale files both dropped). |
| missing | 9 | 0 | 9 = **8 token artifacts + 1 genuine** (`c13`). fix1's 0 checked only its own 18/13 list. |
| unlisted | 26 | 13 | 26 = **13 (fix1) + 13 missed** (rows 1–3, 17–18, 19–26 above). |
| stale | 6 | 6 | equal — both count the six `c12-raw-*.txt` files. |

So the two number sets are not contradictory once the definitions are stated:
the script counts **tokens**, fix1 counted **curated evidence entries**. The
reconciled statement to quote is in §2.6.

### 2.5 `audit_index_fix.py`'s "24 new files" is also an artifact

`audit_index_fix.py:90–91` computes
`new_files = unlisted_files - {'INDEX.md', 'audit_index.py', 'local-evidence.md'}`.
`local-evidence.md` is not unlisted, so this removes only two entries: 26 − 2 =
**24**, which is 16 files + 8 directories, and it still includes
`audit_index_fix.py` itself. It is a re-labelled unlisted set, not a
"created since the index" set. The real mtime-based set is in §5.3.

### 2.6 Counts to quote from now on

> At 2026-12-17T08:15Z, `phase5-results/` has **45 top-level entries (37 files,
> 8 dirs)**. `INDEX.md` matches **19** of them by literal token (18 criterion/
> evidence files + `local-evidence.md`) and references **9** tokens that are not
> top-level entries (8 glob/brace/cross-reference artifacts + the genuinely
> absent `c13-parity-ci-run.json`). **26** entries are unlisted: 13 evidence/
> support files, 3 metadata/tooling files, 1 brace-shadowed concrete evidence
> file, 1 support `.sha256`, 6 raw-run dirs and 2 snapshot dirs. **6** stale
> `c12-raw-*.txt` files remain.

Drift note: `source-snapshot-final-s24/` (mtime 07:51:15Z) and
`audit_index_fix.py` (08:00:27Z) landed after the earlier reviews, so older
totals (25/26 unlisted) are time-bound; every count above carries the 08:15Z
stamp.

---

## 3. RC2 — Complete top-level set and the `tree/` finding

### 3.1 Inclusion rule (stated, so nothing is silently dropped)

- **Indexed evidence** = concrete top-level files whose name appears verbatim in
  `INDEX.md` → 19 entries (18 evidence + `local-evidence.md`).
- **Unlisted** = every other top-level entry, with no exceptions for directories,
  tooling, `.sha256` companions, or files hidden behind a brace pattern → 26
  (§2.3).
- **Index metadata/tooling** (`INDEX.md`, `audit_index.py`,
  `audit_index_fix.py`) is listed here for completeness; whether INDEX.md should
  document its own tooling is a policy choice, but they are **not** evidence and
  must not be counted as "criterion files".

### 3.2 The real finding: `INDEX.md` never indexes the snapshot `tree/` contents

- `phase5-results/source-snapshot-s24/tree/phase5-results/` contains **22 entries
  (20 files + 2 dirs)**.
- `phase5-results/source-snapshot-final-s24/tree/phase5-results/` contains **38
  entries (31 files + 7 dirs)**.
- `INDEX.md` never mentions `tree/`; `audit_index.py` uses a non-recursive
  `iterdir()` (L61), so neither tree can ever appear in its output.
- Therefore **60 top-level entries inside the two snapshot copies are
  structurally invisible to the audit**, and the answer to "does INDEX.md index
  the snapshots?" is: it indexes the snapshot **directories** (as unlisted/
  supporting) but never their `tree/` contents — by design of the script, not by
  accident.

Required wording for INDEX.md (not applied here): add a "Snapshot trees" note
stating that `source-snapshot-*/tree/` are frozen byte-copies of the repository at
snapshot time, are intentionally not itemised, and are validated by their
`manifest.json` instead.

---

## 4. RC3 — Concrete stale-status bucket

All ten evidence files have **full headers** (Exact command + Tool version +
Host OS + UTC), which three rows still deny. Row text is quoted from
`phase5-results/INDEX.md`; evidence is from the file named.

| Row (line) | Indexed status (quoted) | Actual evidence | Verdict |
|---|---|---|---|
| 5 (15) | `PENDING`, names the 16-cell `c5-determinism-…` matrix | `c5-codec-determinism-s24.txt`: `exit_code=0`, `4 passed`, snapshot manifest SHA `dbaf5a1d…` | **STALE** → PRESENT (local-only Debian s24) |
| 6 (16) | `PENDING`, 16-cell `c6-loader-contract-…` matrix | `c6-loader-pipeline-parity-s24.txt`: `Exit code: 0`, `16 passed` | **STALE** → PRESENT (local-only Debian s24) |
| 7 (17) | `PENDING`, 8-cell `c7-optout-leg-…` matrix | `c7-optout-leg-s24.txt`: `Exit Code: 0` | **STALE** → PRESENT (local-only Debian s24) |
| 9 (19) | `PRESENT, NOT ACCEPTANCE-GRADE`; "no inverted `!`, wrong file set" | c9 L1–5: `Exact command`; L2 starts `! grep -rnE 'pytest\.approx\|max_diff *<\|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`; Tool version grep 3.8; Host Debian 12; UTC 18:45:09Z | **STALE** → PRESENT (header + inverted `!` + correct file set) |
| 10 (20) | `PRESENT, INCOMPLETE HEADER`; "Missing tool version/host/UTC" | c10 L1–5: same header block; L2 `! grep -rn '_PyMC' …` | **STALE** → PRESENT |
| 11 (21) | `PRESENT` | c11 L1–5: header block; L2 `! grep -n 'except ImportError' memdio/core/encoder.py` | **accurate**, no change |
| 12 (22) | `PRESENT (fmt/test PASS, clippy/machete/deny BLOCKED)`; "tools not installed" | `c12-rust-verification-loop.txt`: `# C12-VERDICT=PASS`; rustc/cargo 1.85.0, clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3; five-step loop | **STALE** → PRESENT (all five steps, exit 0) |
| 13 (23) | `CI-ONLY` | no `c13-parity-ci-run.json` on disk; no `gh` | **accurate**, genuine blocker |
| 15 (25) | `PRESENT, INCOMPLETE HEADER`; "Missing tool version/host/UTC" | c15 L1/L21 `Exact command 1/2`; L23 Tool version Python 3.11.2 + grep 3.8; L24 Host Debian 12; L25 UTC 18:45:12Z | **STALE** → PRESENT |
| 16 (26) | `PENDING`; "Needs rerun after source fixes land" | `c16-divergence-review.md`: **243 lines**, HEAD `c1ec536` (older than `64fae9b`); D1 → retracted by D1′; D2 APPROVED (N1); D3 UNDOCUMENTED-DEVIATION (severe); D4 severe, rescinded pre-H8 (L239); D5 intentional UNDOCUMENTED-DEVIATION | **STALE** → still needs work, but not "no review": re-confirm D3/D5 at `64fae9b` and cite the review |

Rows **8** (`c8-red-leg-scratch-venv.txt`, `PRESENT`) and **11** are accurate as
written. Row **13** remains genuinely blocked (no `gh` / no CI run), and rows
**1–4, 14** are outside this review's scope.

---

## 5. Internal defects in fix1 — corrections

### 5.1 The 13-vs-15 count

fix1 §1 says "13 files present but not listed"; §2 contains **15 file rows**
(verified: lines beginning with `` | ` `` inside §2). The arithmetic that makes
both true is:

- **15 rows − 2 listed files = 13 genuinely unlisted.**
- The two listed rows are `c8-red-leg-scratch-venv.txt` (`INDEX.md:18`, row 8)
  and `c12-rust-verification-loop.txt` (`INDEX.md:22`, row 12).

Corrected statement: "§2 has 15 rows; 13 are unlisted and 2 are listed files that
were misplaced into the section."

### 5.2 Listed files inside "Present But Not Listed"

fix1 §2.3 and §2.4 placed **listed** files under the unlisted heading. They must
move out of §2 into the stale-status bucket (§4 above): row 8's
`c8-red-leg-scratch-venv.txt` and row 12's `c12-rust-verification-loop.txt` are
both named verbatim in `INDEX.md`. `local-evidence.md` is likewise listed (and
tracked) and must never be counted as unlisted.

### 5.3 §5 timestamps — corrected

Birth = creation time (`stat -c %w`); mtime = last write (`stat -c %y`). "New
since INDEX" = mtime later than INDEX.md's 04:36:25Z mtime.

| File (§5 row) | fix1 said | Actual birth | Actual mtime | New since INDEX? |
|---|---|---|---|---|
| `c1-goldens-check-final-s24.txt` | 07:45 | 07:52:11.608Z | 07:52:11.609Z | **yes** (fix1 wrong) |
| `c2-byte-parity-final-s24.txt` | 07:45 | 07:52:13.274Z | 07:52:13.276Z | **yes** (fix1 wrong) |
| `c3-native-python-byte-parity-final-s24.txt` | 07:52 | 07:52:14.895Z | 07:52:14.897Z | yes |
| `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 07:44 | 07:44:35.081Z | 07:44:35.082Z | yes |
| `source-snapshot-s24-provenance-amendment-01.json` | 07:51 | 07:51:48.811Z | 07:51:52.981Z | yes |
| `source-snapshot-s24-verify-v2.py` | 07:51 | 07:51:02.511Z | 07:51:14.787Z | yes |
| `c8-native-green-run.txt` | 07:16 | **03:32:48.817Z** | **03:35:21.456Z** | **NO — predates INDEX.md** |

`c8-native-green-run.txt` is older than `INDEX.md` (born 2026-12-16T18:23:37Z,
last written 04:36:25Z); it is untracked but **not new since the audit**.

The full mtime-later-than-INDEX set is **20 entries** (16 files + 4 dirs),
excluding INDEX.md itself: `audit_index.py`, `audit_index_fix.py`,
`c1-goldens-check-s24`, `c1-…-final-s24`, `c2-byte-parity-s24`,
`c2-…-final-s24`, `c3-…-s24`, `c3-…-final-s24`, `c5-…-s24`, `c6-…-s24`,
`c7-…-s24`, `c12-…-pre-toolchain-fix-s24`, `c12-rust-verification-loop.txt`,
`…-amendment-01.json`, `…-amendment-01.sha256`, `…-verify-v2.py`, plus dirs
`c12-raw-final-s24-fix/`, `c12-raw-final-s24-fix2/`,
`c12-raw-final-s24-toolchain-fix/`, `source-snapshot-final-s24/`. fix1's "7 new"
files therefore both includes a non-new file and omits nine later ones.

### 5.4 §9 arithmetic — corrected

fix1 §9 claims "Total files on disk: **30** (24 criterion + 3 supporting + 3
directories)". That is wrong twice: there are **8** directories, not 3, and
30 = 24+3+3 counts directories inside a "files" total. From the §1 snapshot:

| State | Files | Dirs | Entries |
|---|---:|---:|---:|
| Current tree | 37 | 8 | **45** |
| A: delete the 6 stale `c12-raw-*.txt` (fix1 §7.1) | 31 | 8 | **39** |
| B: A + delete the 6 `-s24` variants (c1/c2/c3 ×2) | 25 | 8 | **33** |
| C: B + delete the pre-toolchain c12 file | 24 | 8 | **32** |

Scenario C decomposes as **24 files = 17 criterion + 3 supporting + 4
metadata** (`INDEX.md`, `audit_index.py`, `audit_index_fix.py`,
`local-evidence.md`) plus **8 dirs**. If the 6 `c12-raw-final-*` dirs and/or the
2 snapshot dirs are also retired, subtract them from the dir count — fix1 leaves
their disposition unstated.

---

## 6. Corrected `INDEX.md` update plan (proposed, not applied)

Delta against the current `INDEX.md` (`d4801f33…`); no edit was made.

1. **Rows 5/6/7** — replace the 16/16/8-cell matrix names and `PENDING` with the
   s24 local-only canonical files and `PRESENT`:
   - `c5-codec-determinism-s24.txt` (4 passed, exit 0)
   - `c6-loader-pipeline-parity-s24.txt` (16 passed, exit 0)
   - `c7-optout-leg-s24.txt` (exit 0)
   Add one line recording the s24 "local-only Debian" scope decision.
2. **Row 9** — set `PRESENT`; delete the "no inverted `!`, wrong file set" text
   (the file now carries both); keep the "untracked" note.
3. **Rows 10 and 15** — set `PRESENT`; drop `INCOMPLETE HEADER` (headers are
   present at L3–5 and L23–25 respectively).
4. **Row 12** — set `PRESENT`; cite `# C12-VERDICT=PASS` and the five step
   results (clippy 0.1.85, cargo-machete 0.10.1, cargo-deny 0.22.3).
5. **Row 16** — keep `PENDING` but replace "Needs rerun" with: "243-line review
   exists at HEAD `c1ec536`; re-confirm D3 (severe) and D5 (intentional) at
   `64fae9b` and record `decisions.md` ids." Do **not** mark PASS.
6. **Rows 8, 11, 13** — unchanged (8/11 accurate; 13 genuinely `CI-ONLY`).
7. **Supporting Files** — add the 5 non-criterion artefacts: manifest
   (`source-snapshot-s24/manifest.json`), amendment `.json`, its `.sha256`,
   `verify-v2.py`, and `c8-native-green-run.txt`.
8. **Snapshot trees** — add the §3.2 note (tree contents intentionally not
   itemised; validate via manifest).
9. **Tooling/metadata** — decide explicitly whether `INDEX.md`,
   `audit_index.py`, `audit_index_fix.py` belong in the index (recommended: a
   short "audit tooling" note, not evidence rows).
10. **s24 variants** — either list each `-s24`/`-final-s24` file under its
    criterion row or archive them; do not leave them unlisted (13 of the 26).

---

## 7. Read-only verification commands

```bash
cd /home/node/work/memdio

# Script counts (expected: 28 / 45 / 9 / 26 / 6)
python3 phase5-results/audit_index.py | tail -9

# Top-level inventory (expected: 45 entries = 37 files + 8 dirs)
python3 -c "import os;from pathlib import Path;p=Path('phase5-results');e=list(os.scandir(p));print(len(e),sum(x.is_file() for x in e),sum(x.is_dir() for x in e))"

# Tracked paths (expected: only phase5-results/local-evidence.md)
git ls-files phase5-results

# c12 verdict / tool versions
grep -n 'C12-VERDICT\|clippy 0\|cargo-machete\|cargo-deny' phase5-results/c12-rust-verification-loop.txt

# Headers that rows 9/10/15 still deny
grep -n 'Tool version\|Host OS\|UTC timestamp' phase5-results/c9-no-tolerance-grep.txt phase5-results/c10-no-pymc-grep.txt phase5-results/c11-no-conditional-ecc-grep.txt phase5-results/c15-parity-doc-set-equality.txt

# c16 size and HEAD
wc -l phase5-results/c16-divergence-review.md
grep -n 'HEAD' phase5-results/c16-divergence-review.md | head -1

# Snapshot tree sizes (expected: 22 and 38 entries)
python3 -c "import os;[print(d,len(list(os.scandir(d)))) for d in ('phase5-results/source-snapshot-s24/tree/phase5-results','phase5-results/source-snapshot-final-s24/tree/phase5-results')]"

# §5 creation times (expected birth/mtime pairs)
for f in c1-goldens-check-final-s24.txt c2-byte-parity-final-s24.txt c3-native-python-byte-parity-final-s24.txt c12-rust-verification-loop-pre-toolchain-fix-s24.txt source-snapshot-s24-provenance-amendment-01.json source-snapshot-s24-verify-v2.py c8-native-green-run.txt; do stat -c '%n %w %y' phase5-results/$f; done
```

All commands are read-only; none edits `INDEX.md` or touches git.

---

## 8. Ground-truth anchors

| Path | Size | sha256 / note |
|---|---:|---|
| `phase5-results/INDEX.md` | 8,095 B | `d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb` |
| `phase5-results/c12-rust-verification-loop.txt` | 6,875 B | contains `# C12-VERDICT=PASS` |
| `phase5-results/c16-divergence-review.md` | 15,496 B | 243 lines; HEAD `c1ec536` |
| `phase5-results/local-evidence.md` | 17,082 B | only tracked file in the dir |
| `phase5-results/source-snapshot-s24/` | dir | tree copy: 22 entries |
| `phase5-results/source-snapshot-final-s24/` | dir | tree copy: 38 entries |
| `plans/work-p5-index-audit-fix-s24.md` | 19,911 B | fix1, 458 lines |

---

## 9. Grounding and scope

- **INDEX.md source:** `phase5-results/INDEX.md` at the sha256 above; not edited.
- **Disk source:** `os.scandir('phase5-results')` + `stat` at 2026-12-17T08:15Z.
- **Script behavior:** `phase5-results/audit_index.py` and
  `phase5-results/audit_index_fix.py`, each executed once (read-only) for the
  live counts.
- **Git:** `git ls-files phase5-results` and `git status --porcelain` only; no
  add/commit/push/tag; HEAD unchanged at `64fae9be…`.
- **Deliverable:** this file only. No other file was created or modified; no
  deletions, moves, or INDEX.md edits were performed.

*Prepared for session 24 — P5 INDEX audit fix 2. READ-ONLY.*
