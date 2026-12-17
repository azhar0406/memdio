# Phase 5 INDEX.md update proposal (session 24)

**Date:** 2026-12-17 UTC · **Live capture:** `2026-12-17T08:52:34Z` (verification re-run at the same
instant) · **Branch/HEAD:** `phase5-parity` / `c53a224015aa183161aeaf70db6a567ad420819e`
**Mode:** READ-ONLY. This file is the only artifact written. `phase5-results/INDEX.md` was **not**
edited; no evidence, source, plan, or Git object was changed; no benchmark, test, or build was run.

**Deliverable note.** This is the file the task asked for —
`plans/work-p5-index-update-proposal-s24.md`. The earlier submission for this task was
`plans/phase6-c6-execution-checklist-fix2-s24.md`, which the review
(`plans/review-p5-index-update-proposal-a7cccead-s24.md`, CHANGES_REQUESTED) correctly rejected
because it is a Phase 6 C6 checklist that never mentions `phase5-results/INDEX.md`. This proposal
contains no checklist and no Phase 6 content.

**Inputs read**

| Input | Lines / size | Role |
|---|---:|---|
| `plans/review-p5-index-update-proposal-a7cccead-s24.md` | 9 lines | the CHANGES_REQUESTED verdict this file answers |
| `plans/work-p5-index-audit-fix-s24.md` | 458 lines | prior audit (captured 07:52Z); its counts and deletion advice are re-checked below |
| `plans/work-p5-index-update-proposal-fix-s24.md` | 392 lines | earlier reconstruction of this same proposal (08:10Z); reconciled in §7 |
| `phase5-results/INDEX.md` | 83 lines / 8,095 B, sha256 `d4801f33c4d9f9b9d68f9483da72fc932c35bf5e12d96908befcf6f40f9555cb` | the file proposed for edit; tracked, clean, mtime `04:36:25Z` |
| live `phase5-results/` top level | **45 entries = 37 files + 8 directories** | the inventory compared against |
| `plans/work-p5-c16-truncation-audit-s24.md`, `plans/work-p5-c16-ecc-mismatch-audit-s24.md` | — | C16 status used in row 16 |
| `plans/phase5-exit-criteria.md` | items 1–16 | criterion text (local-only scoping) |
| evidence files named in this proposal | — | each read to verify its presence string |

---

## 1. Three-way comparison: INDEX.md vs live inventory vs the audit

### 1.1 Headline numbers

| Quantity | `work-p5-index-audit-fix-s24.md` (07:52Z) | **Live (08:52:34Z)** | Assessment |
|---|---:|---:|---|
| Top-level entries in `phase5-results/` | 31 "files on disk" | **45 (37 files + 8 dirs)** | audit omits every top-level directory and undercounts files |
| Literal entries named in INDEX.md | 18 | **20** (19 evidence/meta files + `c2-byte_parity-ubuntu.txt` under a brace pattern) | audit counts 18 via a different tokenizer; 20 is the literal measurement |
| Present but unlisted | 13 | **25** (17 files + 8 dirs) | audit's 13 does not reconcile with its own §2 tables |
| Listed but missing | 0 | **0** | agrees |
| Stale files present | 6 | **6** | agrees |
| Criterion rows | 16 | **16** | agrees |

### 1.2 Why the audit's 13 does not reconcile

`work-p5-index-audit-fix-s24.md` §2 enumerates 14 table rows: 7 s24 variants, 2 local-only legs,
1 green run, 2 "toolchain fix" files, 2 snapshot files, and 1 duplicate green-run row (§2.6 repeats
§2.3). Two of those 14 are not unlisted at all: `c12-rust-verification-loop.txt` is the canonical
file INDEX already names (§2.4 marks it "✅ Correct"), and `c8-native-green-run.txt` is counted twice.
That leaves **11 genuinely unlisted files**, versus **17 live**, and it counts **no directories** at
all. The six missing files are `audit_index.py`, `audit_index_fix.py`,
`source-snapshot-s24-provenance-amendment-01.sha256`, `c2-byte_parity-ubuntu.txt` (pattern-covered
but never named literally), plus the two entries the duplicate row displaced. Its "31 files on disk"
is likewise not reproducible: live has 37 files and 45 entries.

The audit's §2.1/§7 deletion advice ("delete the six `-s24` variants", "delete stale files") is
**not adopted**: this task is a read-only proposal, and those files are cited evidence or historical
records. The proposal lists them instead; deletion remains a separate, explicitly authorized action.

### 1.3 Set arithmetic at the capture instant

| Set | Count | Definition |
|---|---:|---|
| Top-level entries | **45** | `os.listdir('phase5-results')` = 37 files + 8 directories |
| Literally named in INDEX.md | **20** | 19 files (18 evidence/meta + `local-evidence.md`) + `c2-byte_parity-ubuntu.txt` appears only inside `c2-byte_parity-{ubuntu,macos}.txt` — counted as literal because its name is a substring of the brace token |
| Literally unlisted | **25** | 17 files + 8 directories |
| Required and missing | **0** | criterion 2/5/6/7 are Local-only; c13 is CI-only and outside this directory |
| Stale files retained in INDEX | **6** | `c12-raw-*.txt`, all present at the recorded sizes |
| Stale/incorrect status rows | **9** | rows 5, 6, 7, 9, 10, 11 (missing-header list only), 12, 15, 16 |
| Additional mismatch | **2** | row 2 macOS expectation; INDEX's own presence-check line 5 (tracking status) |
| Bottom-section text made stale by the edits | **5 blocks** | lines 37–42, 44–46, 48–55, 57–70, 77–83 |

---

## 2. Row-by-row state of the 16 criterion rows

| Row | INDEX says now | Live evidence (verified) | Verdict |
|---:|---|---|---|
| 1 | PRESENT; only `c1-goldens-check.txt` | canonical exit 0 `→ PASS`; `c1-goldens-check-s24.txt` PASS; `c1-goldens-check-final-s24.txt` `C1-VERDICT=PASS` (2 runs, both exit 0) | row incomplete |
| 2 | PRESENT (ubuntu); macOS `PENDING`; matrix name | `c2-byte_parity-ubuntu.txt` exit 0, 72 passed; `c2-byte-parity-s24.txt` 72 passed; `c2-byte-parity-final-s24.txt` `C2-VERDICT=PASS`; criterion 2 is **Local-only** | row wrong (macOS not required) |
| 3 | PRESENT; canonical only | canonical 11 passed exit 0; `-s24` 11 passed 0 skipped; final `C3-VERDICT=PASS`; green control `c8-native-green-run.txt` 81 passed exit 0 | row incomplete |
| 4 | PRESENT (local Debian); both USE_RUST legs | both files exist; text unchanged and correct | correct — keep byte-exact |
| 5 | PENDING; expects 16-cell matrix | `c5-codec-determinism-s24.txt`: exact criterion-5 command, `exit_code=0`, 4 passed / 0 skipped, HEAD `64fae9b`; criterion 5 Local-only | stale row |
| 6 | PENDING; expects 16-cell matrix | `c6-loader-pipeline-parity-s24.txt`: 12 passed in 11.59s, `Exit code: 0`; Local-only | stale row |
| 7 | PENDING; expects 8-cell matrix | `c7-optout-leg-s24.txt`: 16 passed in 14.72s, `Exit Code: 0`; Local-only | stale row |
| 8 | PRESENT; red leg verified | file exists; text unchanged and correct | correct — keep byte-exact |
| 9 | PRESENT, NOT ACCEPTANCE-GRADE | exact criterion-9 command with inverted `!`, identical file set, tool/host/UTC header, exit 0, empty match set | stale row |
| 10 | PRESENT, INCOMPLETE HEADER | tool version, host OS, UTC header present; exit 0, empty output | stale row |
| 11 | PRESENT, but listed under "Missing headers" | header present (tool/host/UTC), exit 0, empty output | stale bottom bullet only |
| 12 | PRESENT (fmt/test PASS; clippy/machete/deny BLOCKED) | loop refreshed `2026-12-17T07:46:29Z`, 107 lines, fmt/clippy/test/machete/deny/maturin/pytest all `exit 0`, `# C12-VERDICT=PASS` | stale row |
| 13 | CI-ONLY | no local file expected; correct label | correct — keep byte-exact |
| 14 | PRESENT; JSON fixture | file exists with seven-check verdicts | correct — keep byte-exact |
| 15 | PRESENT, INCOMPLETE HEADER | header present; both-direction set equality PASS; forbidden-wording grep empty | stale row |
| 16 | PENDING | `c16-divergence-review.md` is **15,496 B / 243 lines and truncated mid-D5** (file and the committed `HEAD:` blob are both 15,496 B; no complete version exists in Git); recorded at older HEAD `c1ec536` | stale row — and weaker than the fix proposal's "D1–D5 with verdicts" |

Rows 4, 8, 13 and 14 are accurate and are left untouched — that keeps the edit minimal.

---

## 3. The 25 unlisted entries and their disposition

### 3.1 Files (17)

| # | File | Bytes | sha256 (first 16) | Disposition |
|---:|---|---:|---|---|
| U1 | `audit_index.py` | 4,472 | `9ae47b0ba61cb2c4` | §4.5 raw runs/tooling section |
| U2 | `audit_index_fix.py` | 5,080 | `261cfe01fd216c0f` | §4.5 raw runs/tooling section |
| U3 | `c1-goldens-check-final-s24.txt` | 5,093 | `0b8f76d477c18c27` | row 1 |
| U4 | `c1-goldens-check-s24.txt` | 1,264 | `17d6f8244275c4c8` | row 1 |
| U5 | `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` | 23,812 | `d32760b87a10cf85` | row 12 |
| U6 | `c2-byte-parity-final-s24.txt` | 7,551 | `b3edf050087cbc7a` | row 2 |
| U7 | `c2-byte-parity-s24.txt` | 4,249 | `4d16dd2fdad8599e` | row 2 |
| U8 | `c2-byte_parity-ubuntu.txt` | 4,538 | `f93049874d5ddde4` | row 2 (name it literally) |
| U9 | `c3-native-python-byte-parity-final-s24.txt` | 5,516 | `7dbc44e7dc1db1c0` | row 3 |
| U10 | `c3-native-python-byte-parity-s24.txt` | 2,919 | `30b2458797a0b127` | row 3 |
| U11 | `c5-codec-determinism-s24.txt` | 858 | `9e2b135314297235` | row 5 |
| U12 | `c6-loader-pipeline-parity-s24.txt` | 1,895 | `f157e6541edecdf0` | row 6 |
| U13 | `c7-optout-leg-s24.txt` | 1,256 | `7cf065056d829720` | row 7 |
| U14 | `c8-native-green-run.txt` | 1,212 | `49e12730d1c8706a` | row 3 green control |
| U15 | `source-snapshot-s24-provenance-amendment-01.json` | 4,762 | `a84a5cf77a0cb97b` | §4.4 support table S2 |
| U16 | `source-snapshot-s24-provenance-amendment-01.sha256` | 115 | `c609f2429d2c6b9e` | §4.4 support table S3 (verifies S2) |
| U17 | `source-snapshot-s24-verify-v2.py` | 9,933 | `b092ede6f97d9f06` | §4.4 support table S4 |

U16's single line is
`a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5  source-snapshot-s24-provenance-amendment-01.json`
— the pairing with U15 is verified, not assumed.

### 3.2 Directories (8)

| # | Directory | Files | Disposition |
|---:|---|---:|---|
| U18 | `c12-raw-final-s23/` | 6 | §4.5 raw runs |
| U19 | `c12-raw-final-s23-retry2/` | 6 | §4.5 raw runs |
| U20 | `c12-raw-final-s24/` | 11 | §4.5 raw runs (holds the only `chain.log`/`chain_meta.txt`, 04:35Z, toolchain 1.100.1) |
| U21 | `c12-raw-final-s24-fix/` | 12 | §4.5 raw runs |
| U22 | `c12-raw-final-s24-fix2/` | 13 | §4.5 raw runs (raw dir cited by the canonical loop) |
| U23 | `c12-raw-final-s24-toolchain-fix/` | 19 | §4.5 raw runs (07:47Z confirmation) |
| U24 | `source-snapshot-s24/` | 697 | §4.4 snapshot archive (top level only) |
| U25 | `source-snapshot-final-s24/` | 1,548 | §4.4 snapshot archive (top level only) |

Neither snapshot's `tree/` contents are indexed: the directories hold 690 and 1,541 `tree/` copies
respectively (the rest are `manifest.json`, provenance files and the verifier). INDEX is a top-level
evidence inventory, not a copy manifest; §4.4 records the two directories and their file counts and
states the `tree/` exclusion explicitly.
---

## 4. Exact minimal edits (19 operations; not applied)

All line numbers refer to `phase5-results/INDEX.md` as captured above.

### 4.1 E1 — replace the presence-check line (line 5)

```markdown
**Presence check:** `ls phase5-results/` and `git status --short phase5-results` on 2026-12-17 (08:52Z). `git ls-files phase5-results` lists 2,310 tracked paths, including all 37 top-level files and both snapshot directories; `git status --porcelain phase5-results` is empty. The earlier statement that only `local-evidence.md` and `INDEX.md` were committed, and that c9/c10/c11/c12/c14/c15 were untracked, is superseded.
```

### 4.2 E2 — replace rows 1, 2, 3, 5, 6, 7, 9, 10, 12, 15, 16 of the table (lines 11–13, 15–17, 19–20, 22, 25–26)

```markdown
| 1 | Golden vectors stable | `c1-goldens-check.txt` (canonical); `c1-goldens-check-s24.txt` (s24 live-tree); `c1-goldens-check-final-s24.txt` (final-freeze) | **PRESENT** | All three exit 0: canonical `→ PASS`, final-freeze `C1-VERDICT=PASS` (2 runs). |
| 2 | Rust byte parity | `c2-byte_parity-ubuntu.txt` (canonical); `c2-byte-parity-s24.txt`; `c2-byte-parity-final-s24.txt` | **PRESENT** | All three exit 0, 72 passed. Criterion 2 is Local-only; macOS is covered only by c13's CI matrix, not by this row. |
| 3 | Native/Python byte parity + guards | `c3-native-python-byte-parity.txt`; `c3-native-python-byte-parity-s24.txt`; `c3-native-python-byte-parity-final-s24.txt`; green control `c8-native-green-run.txt` | **PRESENT** | 11 passed / 0 skipped (canonical and s24); final-freeze `C3-VERDICT=PASS`; green control 81 passed, exit 0. |
| 5 | Determinism | `c5-codec-determinism-s24.txt` | **PRESENT (local-only)** | Exact criterion-5 command; 4 passed, 0 skipped, `exit_code=0`; HEAD `64fae9b`. The 16-cell matrix name is not required. |
| 6 | Loader contract | `c6-loader-pipeline-parity-s24.txt` | **PRESENT (local-only)** | 12 passed in 11.59s, `Exit code: 0`. The 16-cell matrix name is not required. |
| 7 | Opt-out leg | `c7-optout-leg-s24.txt` | **PRESENT (local-only)** | 16 passed in 14.72s, `Exit Code: 0`. The 8-cell matrix name is not required. |
| 9 | No numeric tolerance | `c9-no-tolerance-grep.txt` | **PRESENT** | Exact criterion-9 command with inverted `!` and the verbatim file set (`tests/test_*parity*.py tests/test_codec_parity_matrix.py tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs`); tool/host/UTC header present; exit 0, empty match set. |
| 10 | No `_PyMC` authority | `c10-no-pymc-grep.txt` | **PRESENT** | Exact criterion-10 command with inverted `!`; tool/host/UTC header present; exit 0, empty output. |
| 12 | Rust verification loop | `c12-rust-verification-loop.txt` (canonical); `c12-rust-verification-loop-pre-toolchain-fix-s24.txt` (historical, toolchain 1.100.1) | **PRESENT** | Loop refreshed 2026-12-17T07:46:29Z on pinned 1.85.0; fmt/clippy/test/machete/deny/maturin/pytest all `exit 0`; `# C12-VERDICT=PASS`. |
| 15 | Docs/test filename set equality | `c15-parity-doc-set-equality.txt` | **PRESENT** | Tool/host/UTC header present; both-direction set equality PASS; forbidden-wording grep empty. |
| 16 | No divergent shipped path / exception | `c16-divergence-review.md` | **PRESENT (incomplete, truncated)** | 15,496 B / 243 lines, ends mid-D5; file and committed `HEAD:` blob are identical in size, so no complete version exists in Git; recorded at older HEAD `c1ec536`. Not acceptance-grade; a complete rerun is required before exit. |
```

Rows 4, 8, 11, 13, 14 are **not** edited. Row 11's file already carries a complete header; only the stale bullet below is removed (E4).

### 4.3 E3 — delete two obsolete summary sections (lines 37–47)

Delete lines 37–47: both the "Present but needs redo/header" block (37–42) and the "Present but not
green / incomplete" block (44–46), including the blank separators. Their subjects are now answered by the rows
above: c2 macOS is not required (Local-only), c9/c10/c15 headers are present, c12 passes.

### 4.4 E4 — replace the "Missing / not acceptable (summary)" section (lines 48–55)

```markdown
## Missing / not acceptable (summary)

- **Required files missing locally: none.** c5, c6, c7, c9, c10 and c15 are present with headers (all Local-only criteria).
- **c13 (CI-only):** no local artifact expected; evidence lives under `ci/<run-id>/`.
- **c16 (incomplete):** `c16-divergence-review.md` is truncated mid-D5 (15,496 B) and recorded at HEAD `c1ec536`; criterion 16 is not proven until a complete review is rerun. No exception is approved.
- **Stale files (6):** retained and labelled STALE, not evidence; deletion is a separate authorized action.
- **c12:** complete as local evidence (`# C12-VERDICT=PASS`); the earlier "tools not installed" text is withdrawn.
```

### 4.5 E5 — replace the "Evidence headers present" section (lines 57–70)

```markdown
## Evidence headers present

✅ **c1, c2, c3, c5, c6, c7, c8, c9, c10, c11, c12, c15:** tool versions, host OS, UTC timestamp, exact command, working directory and exit code (c5/c6/c7 carry them in `key=value` or aligned form; c9/c10/c11/c15 carry `Tool version` / `Host OS` / `UTC timestamp` lines).
✅ **c14:** JSON fixture with fixture paths, checks and verdicts (structured header).
⚠️ **c16:** Markdown review, not a header-bearing log; truncated, needs a complete rerun.
```

### 4.6 E6 — replace the "Next steps" section (lines 77–83)

```markdown
## Next steps

1. **c16:** rerun the manual divergence review to a complete file (the current artifact is truncated mid-D5 at older HEAD `c1ec536`); no exception is approved.
2. **c13:** capture the CI matrix run per `work-p5-c13-access-s23.md`.
3. **Stale files:** delete the six `c12-raw-*.txt` only after a separate authorized retention decision; INDEX keeps them labelled STALE meanwhile.
```

### 4.7 E7 — append supporting-files and snapshot sections (after "Next steps")

```markdown
## Supporting files (not acceptance evidence)

| # | File | Purpose | Status |
|---|---|---|---|
| S1 | `source-snapshot-s24/manifest.json` | determinism snapshot manifest (referenced by c5 evidence) | **PRESENT** — sha256 `dbaf5a1d4f64b6e7f6b83588ea549fa0f49d7a9a402a2ca83fce0d6db1a5cd91` |
| S2 | `source-snapshot-s24-provenance-amendment-01.json` | snapshot provenance amendment | **PRESENT** — sha256 `a84a5cf77a0cb97ba093e750471dd6e425897e59ab1815698a273ff6765018a5` |
| S3 | `source-snapshot-s24-provenance-amendment-01.sha256` | checksum for S2 | **PRESENT** — matches S2 |
| S4 | `source-snapshot-s24-verify-v2.py` | snapshot verifier | **PRESENT** |

## Snapshot archives (top level only; `tree/` contents are not indexed)

| Directory | Files | Note |
|---|---:|---|
| `source-snapshot-s24/` | 697 | stable snapshot; its 690-file `tree/` copy is not an evidence row |
| `source-snapshot-final-s24/` | 1,548 | final freeze; its 1,541-file `tree/` copy is not an evidence row |
```

### 4.8 E8 — append raw-run / tooling section (non-evidence)

```markdown
## Raw runs and audit tooling (not acceptance evidence)

- `c12-raw-final-s23/`, `c12-raw-final-s23-retry2/`, `c12-raw-final-s24/`, `c12-raw-final-s24-fix/`, `c12-raw-final-s24-fix2/`, `c12-raw-final-s24-toolchain-fix/` — raw C12 run logs; the canonical evidence is `c12-rust-verification-loop.txt`.
- `audit_index.py`, `audit_index_fix.py` — read-only audit helpers; not evidence.
```

### 4.9 Sections kept byte-exact

Lines 1–4, 7–9 (title/status legend), the stale-file list at 28–35, and the rerun-checklist reference
at 72–75 stay unchanged. The stale list stays because deletion is outside a read-only proposal.

---

## 5. Post-edit completeness

After E1–E8 every top-level entry has exactly one classification:

| Class | Entries | Count |
|---|---|---:|
| Criterion evidence files | rows 1–16 (12 already named + 12 newly named, `c2-byte_parity-ubuntu.txt` counted once) | **24** |
| Supporting files | U15–U17 | **3** |
| Snapshot archive directories | U24, U25 | **2** |
| Raw C12 run directories | U18–U23 | **6** |
| Audit tooling | U1, U2 | **2** |
| Stale files retained | six `c12-raw-*.txt` | **6** |
| Meta | `INDEX.md`, `local-evidence.md` | **2** |
| **Total** | | **45** |

**45/45 classified, 0 unlisted, 0 unexpected missing.** The two `tree/` copies remain intentionally
unindexed.

---

## 6. Verification (read-only; re-runnable)

```bash
cd /home/node/work/memdio
python3 - <<'PY'
import os, hashlib
R='phase5-results'
E=sorted(os.listdir(R)); F=[e for e in E if os.path.isfile(os.path.join(R,e))]; D=[e for e in E if os.path.isdir(os.path.join(R,e))]
idx=open(os.path.join(R,'INDEX.md')).read()
assert (len(E),len(F),len(D))==(45,37,8), (len(E),len(F),len(D))
listed=[e for e in E if e in idx]; assert len(listed)==20 and len(E)-len(listed)==25
proposed=['audit_index.py','audit_index_fix.py','c1-goldens-check-final-s24.txt','c1-goldens-check-s24.txt',
'c12-rust-verification-loop-pre-toolchain-fix-s24.txt','c2-byte-parity-final-s24.txt','c2-byte-parity-s24.txt',
'c2-byte_parity-ubuntu.txt','c3-native-python-byte-parity-final-s24.txt','c3-native-python-byte-parity-s24.txt',
'c5-codec-determinism-s24.txt','c6-loader-pipeline-parity-s24.txt','c7-optout-leg-s24.txt','c8-native-green-run.txt',
'source-snapshot-s24-provenance-amendment-01.json','source-snapshot-s24-provenance-amendment-01.sha256',
'source-snapshot-s24-verify-v2.py','c12-raw-final-s23','c12-raw-final-s23-retry2','c12-raw-final-s24',
'c12-raw-final-s24-fix','c12-raw-final-s24-fix2','c12-raw-final-s24-toolchain-fix','source-snapshot-s24',
'source-snapshot-final-s24']
missing=[p for p in proposed if not os.path.exists(os.path.join(R,p))]; assert not missing, missing
for p in proposed:
    q=os.path.join(R,p)
    print('FILE' if os.path.isfile(q) else 'DIR ', (hashlib.sha256(open(q,'rb').read()).hexdigest()[:16] if os.path.isfile(q) else sum(len(fs) for _,_,fs in os.walk(q))), p)
print('PASS entries=45 files=37 dirs=8 listed=20 unlisted=25 proposed=25')
PY
```

Observed at `2026-12-17T08:52:34Z`: assertions pass, all 25 proposed paths exist, and the printed
hashes equal §3.1. No `__pycache__` was created (the script parses INDEX.md directly and does not
import the audit helpers).

---

## 7. Reconciliation with the two prior documents

| Prior statement | Live check | Treatment |
|---|---|---|
| audit §1.1: 31 files on disk, 18 listed, 13 unlisted | live 37 files + 8 dirs = 45; 20 listed; 25 unlisted | corrected in §1.2; audit counted its own duplicate rows and omitted all directories |
| audit §2.1/§7.1: delete the six `-s24` variants and the six stale files | files still present and cited | **not adopted** (read-only proposal); variants are listed as historical evidence, stale files stay labelled |
| audit: `source-snapshot-s24-*` are "supporting" | true | adopted as §4.7 |
| fix proposal §3.1 hashes/sizes | re-verified identical at 08:52Z | adopted |
| fix proposal row 16: "243-line D1–D5 review with verdicts" | the file ends mid-D5; 15,496 B and truncated, committed as such | **corrected** in §4.2 E2: PRESENT (incomplete, truncated) |
| fix proposal §1.1: helper reports 28 listed / 9 missing / 26 unlisted | token-level counts, not entry counts; reconciled in that document's §1.2 | kept as context; this proposal uses direct literal counts instead |
| fix proposal §5 arithmetic | recomputed in §5; totals 45 | consistent |

---

## 8. Gaps and limits

1. **C16 cannot pass.** The only required c16 artifact is truncated mid-D5; no complete version is in
   Git (`HEAD:` blob = working file = 15,496 B). The row says so instead of claiming PRESENT.
2. **Stale files and raw directories are not deleted.** Removal needs an explicit authorization; this
   proposal only classifies them.
3. **Counts drift.** The tree is shared; every figure is stamped `2026-12-17T08:52:34Z`. Re-run §6
   immediately before applying the edits.
4. **Snapshot `tree/` copies stay unindexed.** INDEX remains a top-level evidence inventory.
5. **c13 is outside this directory.** Its evidence is CI-produced; no local row can turn it green.

---

## 9. What this task did not do

It did not edit `phase5-results/INDEX.md`, any evidence file, source, plan, config, or Git ref. It did
not delete stale files or raw-run directories, did not rerun pytest/cargo/maturin, and did not run a
benchmark. The only repository write is this proposal file.
