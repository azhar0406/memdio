# P5-C8-EVIDENCE-LS-FIX-S26 — C8 evidence file listing (revised after review)

**Task:** inventory the C8 evidence files (names, sizes, hashes, presence) live and read-only, and
revise `plans/work-p5-c8-evidence-ls-s26.md` per the five required changes in
`plans/review-work-p5-c8-evidence-ls-s26.md` (verdict **CHANGES_REQUESTED**).
**Supersedes:** `plans/work-p5-c8-evidence-ls-s26.md` (270 lines, SHA-256
`1d48c8fa205f1b93eb63d0c82b4a330f4339dec53370e7f1e2c2ae3ad97899fa` — the exact revision the review
names). That file is left untouched; this is the corrected successor.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan, INDEX or review file
was edited; no Git-mutating command; no benchmark, build or test.
**Capture:** 2026-12-17T15:20:40Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 0. What changed against the reviewed revision

| # | Review item | Correction in this revision |
|---:|---|---|
| 1 | Withdraw the false header-compliance matrix | The "✅ PROPER, all seven fields" matrix and its five repetitions are **withdrawn**. The corrected statement is: the native green file meets **2 of the 4** required leading fields and **3 of 6** on the six-field presence test; the red leg has **4 of 4** leading fields present but with a documented strict-ordering caveat (§4). |
| 2 | Correct snapshot scope and totals | Not "4 files / 2 copies". The live recursive count is **8 files = 2 primary + 6 snapshot copies** (§2), and every total is reconciled to the sizes actually shown (§2.3). |
| 3 | Remove the unsupported C8 certification; correct the pairing claim | No "C8 criterion met / fully satisfied" statement. The plan names `c8-red-leg-scratch-venv.txt` **paired with c3** (`plans/phase5-ci-evidence-plan.md:31`); `c8-native-green-run.txt` is **supporting extra evidence, not the plan-named c3 artifact**. The final-acceptance hold is preserved in §6. |
| 4 | Correct or remove timestamps | The invented `03:35:00` / `03:45:00` creation/modification values are **replaced with live `stat` values** (§1.2), and the birth-time anomalies are explained. |
| 5 | Fix phase label and INDEX representation | Title is **Phase 5 / Criterion 8**, not "Phase 8". The INDEX row is **quoted literally** (`phase5-results/INDEX.md:18`), and the earlier multi-line block is identified as a **paraphrase** (§5). |

## 1. Primary C8 evidence files (2)

### 1.1 Names, sizes, hashes

| File | Bytes | Lines | SHA-256 | Git |
|---|---:|---:|---|---|
| `phase5-results/c8-native-green-run.txt` | **1,212** | 11 | `49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f` | tracked, clean (`git status --porcelain` = 0) |
| `phase5-results/c8-red-leg-scratch-venv.txt` | **35,134** | 634 | `c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46` | tracked, clean |
| **primary total** | **36,346** | 645 | — | — |

These sizes and hashes reproduce exactly; they also match the review's "Verified" section
(`plans/review-work-p5-c8-evidence-ls-s26.md:12–15`).

### 1.2 Filesystem timestamps (live `stat`, UTC — replaces the removed `03:35:00` / `03:45:00` rows)

| File | Birth (creation) | mtime (last write) | Mode |
|---|---|---|---|
| `c8-native-green-run.txt` | `2026-12-17 03:32:48.817058817 +0000` | `2026-12-17 03:35:21.456066096 +0000` | 644 |
| `c8-red-leg-scratch-venv.txt` | `2026-12-16 18:48:21.578136201 +0000` | `2026-12-17 03:45:28.117095023 +0000` | 644 |

Consistency notes: the green file's own `#UTC` header (`L1`) is `2026-12-17T03:34:42Z`, which sits
inside its birth→mtime window (03:32:48 → 03:35:21). The red file's birth (2026-12-16 18:48Z) is more
than 8 hours before its header `#UTC 2026-12-17T03:44:22Z` and its mtime 03:45:28Z — i.e. the file
was created earlier and **rewritten** by the later rerun; the header timestamp and mtime agree
(11 s apart), so the content in place is the 03:44Z run.

## 2. Snapshot copies (6) and totals

### 2.1 Complete live inventory

A recursive `find phase5-results -type f -name 'c8*.txt'` returns **8 files** — the 2 primary files
plus **6 snapshot copies**, in three snapshot trees (each tree holds one copy of each file):

| # | Path | Bytes | SHA-256 |
|---:|---|---:|---|
| 1 | `phase5-results/c8-native-green-run.txt` (primary) | 1,212 | `49e12730…d057f` |
| 2 | `phase5-results/c8-red-leg-scratch-venv.txt` (primary) | 35,134 | `c2c29cfb…69a46` |
| 3 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c8-native-green-run.txt` | 1,212 | `49e12730…d057f` |
| 4 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt` | 35,134 | `c2c29cfb…69a46` |
| 5 | `phase5-results/source-snapshot-s24/tree/phase5-results/c8-native-green-run.txt` | 1,212 | `49e12730…d057f` |
| 6 | `phase5-results/source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt` | 35,134 | `c2c29cfb…69a46` |
| 7 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c8-native-green-run.txt` | 1,212 | `49e12730…d057f` |
| 8 | `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c8-red-leg-scratch-venv.txt` | 35,134 | `c2c29cfb…69a46` |

All six copies are **byte-identical** to their primary counterparts (same size, same SHA-256), so the
snapshot layers preserve the content exactly. The `source-snapshot-final-s24/manifest.json` lists the
two final-snapshot copies (rows 3–4) and the nested s24 copies (rows 7–8) — four `files[]` entries,
sizes 1,212 + 35,134 twice — confirming the same content in the freeze.

### 2.2 Counts

| Metric | Value |
|---|---:|
| Primary evidence files | **2** |
| Snapshot copies (all trees) | **6** |
| **Total `c8*.txt` files found** | **8** |
| Files in `source-snapshot-final-s24/tree/…` | 2 |
| Files in `source-snapshot-s24/tree/…` | 2 |
| Files in the nested `…/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/…` | 2 |

### 2.3 Size reconciliation (fixes "File sizes recorded | 2")

| Scope | Files | Arithmetic | Bytes |
|---|---:|---|---:|
| Primary only | 2 | 1,212 + 35,134 | **36,346** |
| One snapshot tree (per tree) | 2 | 1,212 + 35,134 | 36,346 |
| All six snapshot copies | 6 | 3 × 36,346 | **109,038** |
| **All 8 `c8*.txt` files** | 8 | 36,346 + 109,038 = 4 × 36,346 | **145,384** |
| Per file name, all copies | 4 each | green 4 × 1,212 = 4,848; red 4 × 35,134 = 140,536 | 145,384 |

## 3. Criterion-8 requirement (quote)

`plans/phase5-exit-criteria.md:12`:

> **8.** Native-required gate fails when native extension is absent. Proof: run `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_native_python_byte_parity.py` in a scratch venv without the built wheel; require nonzero exit and retain the result alongside the successful native run. **Local-only.**

What the two artifacts actually show (content read only — nothing was re-executed):

- `c8-red-leg-scratch-venv.txt` records the whole-file command (`L5`), a scratch venv/repo/HOME setup
  (`L8–L16`), the `NativeExtensionRequired` diagnostic and `# exit: 1 (red_full_rc=1; nonzero as
  required)` (`L421`), a flag-unset control `neg_rc=0` (`L437`), and an in-file paired green control
  `green_rc=0`, 11 passed (`L449`).
- `c8-native-green-run.txt` records a **five-file** pytest command (`L2`) against the repo `.venv`
  with the wheel installed, `81 passed in 38.12s` (`L10`) and `# exit: 0` (`L11`).

## 4. Header status — corrected (the withdrawn "7/7 PROPER" matrix)

Governing requirement: `plans/phase5-ci-evidence-plan.md:73–75` — "Every evidence file must begin
with: the exact command line, the tool version …, the host OS, and the UTC timestamp." That is **four
required leading fields**. A separate six-field presence test (adds exit code and snapshot id/hash,
presence anywhere) is recorded in `plans/work-p5-evidence-header-audit-final-fix-s24.md:30–38`.
This matches the approved header review `plans/review-work-p5-c8-evidence-header-s26.md`.

| Field (leading requirement) | `c8-native-green-run.txt` | `c8-red-leg-scratch-venv.txt` |
|---|:---:|:---:|
| Exact command line | ✅ `L2` | ✅ `L4–L7` (four commands) |
| Tool version | ❌ absent (the `python3.11` mention at `L4` is a warning path, not a version declaration) | ✅ `L26–L30` (Python 3.11.2, pytest 9.2.0, numpy 2.4.6, reedsolo 1.7.0) |
| Host OS | ❌ absent | ✅ `L18` |
| UTC timestamp | ✅ `L1` | ✅ `L1` |
| **Leading-field result** | **2 / 4** | **4 / 4 present, ordering caveat** |
| Six-field presence (adds exit, snapshot) | **3 / 6** — command, UTC, `# exit: 0` (`L11`); missing tool version, host OS, snapshot id/hash | exit results present in body/machine-readable block (`L456–L460`, `L617–L621`); snapshot id/hash absent |

The green file also declares **no working directory and no scratch setup** (its 11 lines carry a UTC
line, a repo-relative five-file command, pytest output and an exit line only), so the predecessor's
ticks for "working directory" and "scratch setup" were unsupported as well, not just the tool/host
ticks.

**Strict-ordering caveat for the red leg (retained, not an unqualified pass):** the four fields exist
before the first run output at `L32`, but the file's physical order is UTC (`L1`) → commands
(`L4–L7`) → scratch setup (`L8–L16`) → host OS (`L18`) → tool versions (`L26–L30`). A literal
first-lines reading therefore sees host/tool **after** commands and setup;
`plans/work-p5-evidence-fields-leading-check-s24.md:100` marks exactly this as **FAIL 2/4,
ordering-only**, so an unqualified "4/4 compliant" claim is not made here either. Resolving the
strict-order vs leading-block definitional conflict is an owner decision, not this inventory's.

**No compliance certification is implied by this section.** Presence of fields is metadata; it is
not a statement that the evidence is complete, current or accepted.

## 5. INDEX representation and pairing claim (corrected)

Literal INDEX row (`phase5-results/INDEX.md:18`):

```
| 8 | Red leg without wheel | `c8-red-leg-scratch-venv.txt` | **PRESENT** | Native-import failure AND exit ≠ 0; paired with c3 as the plan requires. Proper evidence header. |
```

The earlier report's multi-line "Criterion 8: … Expected: … Status: PRESENT …" block was a
**paraphrase**, not file content; the literal single-line row above replaces it.

Pairing, per the plan (`plans/phase5-ci-evidence-plan.md:31`): criterion 8's named artifact is
`c8-red-leg-scratch-venv.txt`, "paired with c3 as the plan requires". Therefore:

| File | Plan role | Present |
|---|---|:---:|
| `c8-red-leg-scratch-venv.txt` | plan-named criterion-8 artifact, paired with c3 | ✅ |
| `c8-native-green-run.txt` | **supporting extra evidence** (repo-venv green run); **not** the plan-named c3 artifact | ✅ |

The INDEX remark "Proper evidence header" is accurate for the red leg under the leading-block
interpretation and inaccurate for the green file, which meets only 2/4 leading fields (§4). This is
recorded as an INDEX observation; no INDEX edit was made.

## 6. Status — file presence only; acceptance hold preserved

| Check (this report's scope) | Result |
|---|---|
| Plan-named red-leg artifact exists | ✅ 35,134 B, tracked, clean |
| Supporting green artifact exists | ✅ 1,212 B, tracked, clean |
| Snapshot copies exist and are byte-identical | ✅ 6 of 6 |
| Names listed match the live `c8*.txt` set | ✅ 8 of 8 |

**This is a name/metadata inventory, not criterion certification.** `review-work-p5-c8-evidence-exist-s26.md:8` explicitly prohibits presenting such a check as proof that C8 passes, and
`review-p5-c8-ready-check-fix4-s24.md:20` preserves the **final-acceptance hold** for contemporaneous
source + build/binary provenance on both legs. That hold stands: no statement here certifies C8, and
no exit code was re-executed in this task.

## 7. Scope and method (so the totals above are reproducible)

- **Scope:** all files named `c8*.txt` under `phase5-results/`, recursively — 8 files, all
  enumerated (§2.1). Nothing outside `phase5-results/` was included.
- **Commands used (read-only):** `find phase5-results -type f -name 'c8*.txt'`, `wc -c`, `wc -l`,
  `sha256sum`, `stat`, `nl`, `sed`, `grep`, `git ls-files --error-unmatch -- …`,
  `git status --porcelain -- …`, and a `json` read of `source-snapshot-final-s24/manifest.json`.
- **Not used:** `pytest`, any build, any benchmark, any Git-mutating command.
- **Capture:** 2026-12-17T15:20:40Z, HEAD `e1b9066`; all sizes/hashes are capture-time.

## 8. Read-only statement

Only this report was written. No source, evidence, plan, INDEX or review file was edited; no
Git-mutating command; no network call; no test, build or benchmark. The reviewed predecessor
`plans/work-p5-c8-evidence-ls-s26.md` (SHA-256 `1d48c8fa…99fa`) remains byte-identical on disk and is
not modified by this revision.

---

*Revised read-only inventory at HEAD `e1b9066` on 2026-12-17T15:20:40Z; values are capture-time.*