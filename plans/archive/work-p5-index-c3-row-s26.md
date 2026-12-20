# WORK — P5 INDEX.md criterion-3 row vs live C3 evidence identity (s26)

**Task:** compare the `phase5-results/INDEX.md` row for criterion 3 against live C3 evidence
identity and report mismatches with citations.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks read files/bytes
(`stat`, `wc`, `sha256sum`, `git ls-files/hash-object/log`, `find`, in-memory Python). No source,
test, evidence, plan, decision or review file was edited; no Git-mutating command; no benchmark or
test run.

**Capture:** 2026-12-17T14:42:59Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Only tracked change is the pre-existing
` M status.md`.

## The row under test — `phase5-results/INDEX.md:13`

```
| 3 | Native/Python byte parity + guards | `c3-native-python-byte-parity.txt` + `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log` | **PRESENT** | Proper evidence header; must pair with c8 red leg. |
```

Related INDEX claims: `:5` (tracking), `:61` (c3 header list), `:74` (rerun-checklist reference).

## 1. Live C3 evidence identity

`phase5-results/c3-native-python-byte-parity.txt` (the local file named by the row):

| Property | Live |
|---|---|
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **4,562 bytes** (`stat` = `wc -c`) |
| Lines | **71** (`wc -l` = `splitlines()`; newline-terminated) |
| SHA-256 | **`e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711`** (Python = `sha256sum`) |
| Git blob / commit | `25637f058c167ac5e91f3a6d60708f097c2ebfb0` / `dfdef82` |
| Mode / mtime | `0o644` / 2026-12-17T03:46:03Z |

Identity matches the canonical figure in `review-work-p5-c3-hash-s26.md:7`,
`work-p5-c3-approval-status-s26.md:64`, `work-p5-c3-final-approval-s26.md:64`, and
`work-p5-evidence-hash-inventory-s26.md:52` — all 4,562 B / `e4b223e6…`.

## 2. Row elements that match live

- **Criterion short name**: "Native/Python byte parity + guards" ≈ `phase5-exit-criteria.md:7`
  "Python/native byte parity and authority/ECC guards pass" and `phase5-ci-evidence-plan.md:26`
  "Python/native byte parity + authority/ECC guards" — consistent (word order only).
- **Local evidence file**: named file exists with the identity above; `plan :56` names the same file.
- **"Proper evidence header"** (and `:61` "Host OS, UTC timestamp, tool versions, exact command,
  working dir, exit code, environment preconditions"): all present — command L7–8, tool versions
  L12–13, host OS L14, UTC L15, working dir L7, exit code L56 (`Exit code: 0`), environment
  preconditions L9–11/L36–39. Result `11 passed in 68.27s` (L59), PASS (L68). ✓
- **"must pair with c8 red leg"**: the file itself carries the pairing note at L69–71 naming
  `c8-red-leg-scratch-venv.txt` as the independent red leg and itself as the positive half; that C8
  file exists (tracked, 35,134 B). ✓ (The note is a requirement, not a claim that final-acceptance
  pairing is verified — `work-p5-c8-ready-check-s23.md:38` rates it OBSERVED/PARTIAL.)
- **`:74` rerun-checklist reference**: `plans/work-p5-rerun-checklist-s23.md` exists. ✓

## 3. Mismatches

**M1 — CI log named by the row does not exist.** The row lists
`ci/<run-id>/native-byte-parity-py3<minor>-<os>.log` as expected evidence, but there is **no `ci/`
directory under `phase5-results/` and no `native-byte-parity-py3*` file anywhere** (`find` returned
nothing). The row's **PRESENT** status is supported only by the local file. Note criterion 3 is
**Local-only** (`phase5-exit-criteria.md:7`), so no CI record is owed for acceptance — but the row
still lists an absent CI artifact as expected evidence. Citation: `INDEX.md:13`.

**M2 — tracking claim at `:5` is stale and contradicts the row's local file.** `:5` says
"`git ls-files phase5-results` shows only `local-evidence.md` and `INDEX.md` committed; c9/c10/c11/c12/c14/c15 are untracked." Live: **all** of c9, c10, c11, c12, c14, c15 are tracked, as is
`c3-native-python-byte-parity.txt` itself; 34 non-snapshot top-level files under `phase5-results/`
are tracked. The row's c3 file is therefore committed, contrary to the inventory line's implication.
Citation: `INDEX.md:5` vs `:13`.

**M3 — duplicate C3 artifacts are not reflected in the row.** Besides the canonical file,
`c3-native-python-byte-parity-s24.txt` and `c3-native-python-byte-parity-final-s24.txt` exist and are
tracked; `INDEX.md:13` names only the canonical one. `work-p5-index-audit-fix-s24.md:40–41,207–209`
already proposed documenting these two s24 variants, but the live row does not. Citation:
`INDEX.md:13` vs `work-p5-index-audit-fix-s24.md:40–41,207–209`.

## 4. Adjacent finding (not a defect of the INDEX row)

`plans/work-p5-c3-files-s26.md:128,234` records the canonical C3 file as **4,538 bytes**, while the
live file and every other cited report say **4,562 bytes** — an unrelated report error, noted only
because it concerns the same file's identity. The INDEX row states no size, so this is not an INDEX
mismatch.

## 5. Verdict

The C3 row's local-file identity, header claim, pairing note, criterion name and rerun reference all
hold. Three mismatches are recorded: an absent CI log still listed as expected evidence (M1), the
stale tracking line `:5` contradicted by the tracked C3 file and other committed files (M2), and two
unnamed duplicate C3 artifacts (M3). The INDEX file was not edited.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-index-c3-row-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
` M status.md`.
