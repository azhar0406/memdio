# P5 C14 hash-fix verification prep (s24)

**Task:** read `plans/review-work-p5-c14-hash-crosscheck-s24.md` (12 lines,
**CHANGES_REQUESTED**, 2 RCs) and prepare exact read-only hash checks for the reviewer:
24 fixture files (full SHA-256), the evidence JSON (`8828a0f0…`), and the rerun-checklist
hash (`1b37e275…`) as a **distinct** file.

**Mode:** READ-ONLY preparation. Only this prep file was written. No source, fixture,
evidence, checklist, plan, or Git file was modified; no reaggregation, test or benchmark was
run. Commands below were executed read-only **this prep** at `2026-12-17T10:31:34Z` to
produce the expected results; the reviewer must re-run them at review time (hashes are
content-based, so HEAD drift does not change them unless file bytes change).

**Prep-time HEAD:** `0eb083c806df6d4daab6f57c52421e053c8c89dd` (branch `phase5-parity`).
OS: Linux x86_64. The fix file's own capture header says `3c78fc24…` at `10:30:17Z` —
re-anchor, do not copy that short hash as current.

---

## 0. What the reviewer is verifying (the two RCs)

| RC | Review requirement (`review-work-p5-c14-hash-crosscheck-s24.md`) | Target to verify |
|---|---|---|
| **RC1** (`:7`) | Replace all 24 `[S24_LIVE_HASH]` placeholders with actual full SHA-256 results; include exact reproducible read-only hashing/selection command, capture time, and per-path comparisons against the manifest; report discrepancies/missing files explicitly; do not mark placeholders verified or claim every hash was recorded | `plans/work-p5-c14-hash-crosscheck-fix-s24.md` (220 lines) §2 |
| **RC2** (`:8`) | Cross-check the separately cited rerun-checklist hash as a **different file** from the evidence JSON, with exact values and paths; no implied hash mismatch; state hashes establish file identity at capture, **not** that the JSON's recorded reaggregation ran on those bytes; English conclusion | fix §1, §3, §4 |

**Objects:**
- Target ledger under review: `plans/work-p5-c14-hash-crosscheck-s24.md` (57 lines) — still has
  **23 `[S24_LIVE_HASH]` placeholders** (`:25–48`), one truncated `8828a0f0...` (`:24`), and a
  non-English conclusion (`结论:` at `:57`). It should **not** be accepted as-is.
- Fix to verify: `plans/work-p5-c14-hash-crosscheck-fix-s24.md` (220 lines) — supersedes the ledger.
  **Note:** this fix file is currently **uncommitted / worktree-modified** (`git status` shows `M`;
  6 insertions / 6 deletions, wording-only — removal of literal placeholder tokens). Verify the
  on-disk bytes, not a cached/committed copy.

---

## 1. CHECK 1 — primary evidence JSON hash (fix §1)

Reproducible read-only command (run from repo root):

```bash
sha256sum phase5-results/c14-phase4-schema-fixture.json
```

**Expected (reproduced live this prep):**

| Path | Size (B) | Full SHA-256 |
|---|---:|---|
| `phase5-results/c14-phase4-schema-fixture.json` | 9,403 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |

Matches fix `:48` and review `:12`. Verdict: **reproduces**.

---

## 2. CHECK 2 — rerun-checklist hash is a DIFFERENT file (RC2; fix §3.1)

Combined command (proves the two digests belong to two different files):

```bash
sha256sum phase5-results/c14-phase4-schema-fixture.json plans/work-p5-rerun-checklist-s23.md
stat -c '%s %n' phase5-results/c14-phase4-schema-fixture.json plans/work-p5-rerun-checklist-s23.md
```

**Expected (reproduced live this prep):**

| Path | Size (B) | Full SHA-256 | Role |
|---|---:|---|---|
| `phase5-results/c14-phase4-schema-fixture.json` | 9,403 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | C14 evidence JSON |
| `plans/work-p5-rerun-checklist-s23.md` | 25,880 | `1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7` | separate rerun-checklist document |

- The two digests differ **because the files differ** — this is **not** a hash mismatch. The earlier
  "mismatch" framing is withdrawn (fix §3.2; corroborated by
  `plans/work-p5-c14-hash-audit-s24.md:93–95` and
  `plans/work-p5-final-evidence-citation-check-fix-s24.md:41–48,110`).
- `1b37e275…` is documented as the checklist's own hash at
  `plans/work-p5-c14-command-check-s23.md:210–214` (checklist 268 lines, mtime `03:55:58Z`).
- **Qualification the reviewer must confirm present** (fix §3.3/§4): these hashes establish present
  file identity at capture only — they do **not** prove the `run_repeats.aggregate` reaggregation
  recorded in the JSON ran on these bytes, nor that its PASS verdicts still match the round
  documents. No fixture/aggregate was modified or re-run.

---

## 3. CHECK 3 — all 24 fixture files, full SHA-256 vs manifest (RC1; fix §2.1)

**Use the fix's primary comparison command** (path **and** hash on the same manifest line →
exactly 24 rows):

```bash
python3 - <<'PY'
import hashlib, re
from pathlib import Path
root = Path('.')
manifest = Path('plans/work-p5-c14-live-fixture-manifest-s24.md').read_text()
rows = []
for line in manifest.splitlines():
    m = re.search(r'`(phase4-results/[^`]+)`', line)
    h = re.search(r'`([0-9a-f]{64})`', line)
    if m and h:
        rows.append((m.group(1), h.group(1)))
assert len(rows) == 24, f'expected 24 manifest fixture rows, got {len(rows)}'
for path, expected in rows:
    p = root / path
    if not p.is_file():
        print(f'MISSING\t{path}\tmanifest={expected}'); continue
    actual = hashlib.sha256(p.read_bytes()).hexdigest()
    print(f'{"MATCH" if actual==expected else "MISMATCH"}\t{path}\t'
          f'actual={actual}\tmanifest={expected}\tbytes={p.stat().st_size}')
PY
```

**Expected result:** assertion passes (`len(rows) == 24`); **24 `MATCH`, 0 `MISSING`, 0
`MISMATCH`**. Full per-path values (reproduced live this prep, identical live vs manifest):

| # | Path | Full SHA-256 (= manifest) | Size (B) |
|---:|---|---|---:|
| 1 | `phase4-results/mac2/results/short/postfix-parity-mac.json` | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` | 9,628 |
| 2 | `phase4-results/mac2/results/long/postfix-parity-mac.json` | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` | 9,622 |
| 3 | `phase4-results/a37/results/short/postfix-parity-a37.json` | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` | 9,735 |
| 4 | `phase4-results/a37/results/long/postfix-parity-a37.json` | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` | 9,713 |
| 5 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json` | `8b1a758b699cd4970d471eaccd5470dee1eeafb7f96e9b30f59dbdae0b560fa0` | 4,522 |
| 6 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json` | `0edd65f61627896d0664cbe1e52d64fd476c0465775911a326acf7193c29e787` | 4,519 |
| 7 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json` | `9780810ac9ac0aa2a3fb81634730ac834c834d9771b13671b8a43a8fd976cdb1` | 4,521 |
| 8 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json` | `52dcaa2ccda1022b49c218cf35edaff9475bd66da57ba248a83b12dd58451ade` | 4,516 |
| 9 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json` | `cbdc338f05099180f7acee1ea302c08ef68cff8e9fe0344ed59346b7b03d37bd` | 4,520 |
| 10 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json` | `98682d5012bde63bf3372c61b1dd5dd9defaa7992b35b9f4ac57565ba51f7456` | 4,524 |
| 11 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r02.json` | `7e32e62329c64c429ac178a4d15d567566b997b36a37d333e95bc6fd6fd2a75b` | 4,523 |
| 12 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r03.json` | `293d52884e604b2fbccbf396e290311cc1360fc98b447c0d85d34ff3d4cb7b97` | 4,518 |
| 13 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r04.json` | `2cbe6de51984c4732429e5540fdd73626e7532e6c0c7eb05e66a781449b331e8` | 4,525 |
| 14 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r05.json` | `ecfd2271fdb5d6e1c6c1783a3d88387d3198ad239c5cbf9f32516e0b98f2b21d` | 4,520 |
| 15 | `phase4-results/a37/results/short/postfix-timing-a37-short-r01.json` | `fa141f0fa63c1ad6d56c175215e26cfee7bd3fb98d1e77e9854e22c22def7583` | 4,564 |
| 16 | `phase4-results/a37/results/short/postfix-timing-a37-short-r02.json` | `b8250f134d33745bc3530ad2e564642540c22212874687f1f870e426bd059deb` | 4,558 |
| 17 | `phase4-results/a37/results/short/postfix-timing-a37-short-r03.json` | `145b770659ec7c5670f0736154e490adfdaf67dd898e8a743f20ebd7bed5065d` | 4,565 |
| 18 | `phase4-results/a37/results/short/postfix-timing-a37-short-r04.json` | `d782860b633dccf5ee14eaa9b86e841463db3bd875bfdc75d7e5427e37f3bdd6` | 4,563 |
| 19 | `phase4-results/a37/results/short/postfix-timing-a37-short-r05.json` | `8242835bfecdd36e4fb63e7b294286dc181f6d2e322119d13c229cc7e7da3728` | 4,559 |
| 20 | `phase4-results/a37/results/long/postfix-timing-a37-long-r01.json` | `a3ebf22133a42d84847d8d4dbc7899a68dd6864b143495d71e23e7d0b39c2a3f` | 4,561 |
| 21 | `phase4-results/a37/results/long/postfix-timing-a37-long-r02.json` | `2bf46149ff22835d8acc362599703b71a6d8479cf29b233b7bf2af2fc0b9332b` | 4,562 |
| 22 | `phase4-results/a37/results/long/postfix-timing-a37-long-r03.json` | `aca3cfd3a6fddd39bbc6ece063f85b283f0c1370192ba0e57d5ecbf2fa115ea7` | 4,567 |
| 23 | `phase4-results/a37/results/long/postfix-timing-a37-long-r04.json` | `1d01b92853ad6685efd16044456fb74025e2b660fd976d718812c51ada549690` | 4,564 |
| 24 | `phase4-results/a37/results/long/postfix-timing-a37-long-r05.json` | `2df8c4a60866e654e4e52882eee5beb8dae1e7774a59a5de5e7a93b9f613a48e` | 4,563 |

These equal rows 1–24 of fix §2.2 exactly (4 aggregates + 20 round documents). The primary JSON
is the 25th file (CHECK 1), not part of these 24.

---

## 4. CHECK 4 — placeholder absence / conclusion language (RC1 + RC2)

```bash
# must be EMPTY in the fix (no unfilled placeholders):
grep -nE '\[S24_LIVE_HASH\]|8828a0f0\.\.\.' plans/work-p5-c14-hash-crosscheck-fix-s24.md
# fix conclusion must be English (no CJK):
grep -nP '[\x{4e00}-\x{9fff}]' plans/work-p5-c14-hash-crosscheck-fix-s24.md
# original ledger (under review) still carries placeholders + non-English conclusion:
grep -c '\[S24_LIVE_HASH\]' plans/work-p5-c14-hash-crosscheck-s24.md   # expect 23
```

**Expected:** both greps on the fix file return **no lines**; the ledger shows **23** placeholder
lines (confirming the fix is the correct object to accept, not the ledger). Fix §4 conclusion is
English and carries the qualification of §3.3.

---

## 5. Caveats to surface to the reviewer (found during prep)

1. **The fix's "equivalent direct digest command" is not equivalent** (fix `:92–103`). Its
   path-only regex selects **28** paths, not 24: four extra rows are round-doc **globs** in the
   manifest (`:45–48`, e.g. `phase4-results/mac2/results/short/postfix-timing-mac-short-r*.json`)
   which have no same-line 64-hex hash and do **not** exist as literal files — piping them to
   `sha256sum` yields "No such file or directory" for each. The reviewer should use the primary
   comparison command in §3 above (path+hash → 24 rows, 24/24 MATCH) and flag the second command as
   defective, or ask for it to be withdrawn/corrected. This does not change the verified result;
   it is a reproducibility defect in the fix document.
2. **Fix file is uncommitted / HEAD drifted.** `git status` shows the fix file `M` (wording-only
   diff; hash values unchanged), and HEAD has moved from the fix's captured `3c78fc24…` to
   `0eb083c…`. Verify on-disk bytes; re-record HEAD/short hash at review time.
3. **Time-scoped.** All results are from `2026-12-17T10:31:34Z`. Re-run before signing off; if any
   file bytes changed, the hash tables above are stale.
4. **Identity ≠ reaggregation** (RC2): passing these checks confirms only current file identity
   and manifest agreement — it does not re-execute or validate the JSON's recorded aggregate
   reaggregation.

---

## 6. Reviewer pass/fail criteria

| RC | Pass requires | Fail if |
|---|---|---|
| RC1 | Fix §2 shows exact selection/hash command, capture time, full 64-hex for all 24, per-path MATCH table; CHECK 3 reproduces 24/24 MATCH; CHECK 4 shows no placeholders in fix | Any placeholder/truncated hash survives; fewer than 24 rows; any MISMATCH/MISSING; no reproducible command; defect in §5.1 left unaddressed without note |
| RC2 | CHECK 2 reproduces both hashes; fix names them as different files, states "no mismatch", qualifies identity-only, English conclusion | "hash mismatch" framing retained; digests attributed to wrong files; reaggregation claim implied; non-English conclusion |

**Prep result:** all three hash checks reproduce (evidence JSON `8828a0f0…`, checklist
`1b37e275…` as a distinct file, 24/24 fixtures MATCH). The two caveats in §5 (defective
"equivalent" command; uncommitted fix/HEAD drift) are flagged for the reviewer's attention.
Read-only; no benchmark, reaggregation, or mutation.

---

*Prepared for P5-C14-HASH-FIX-VERIFY-PREP (s24). Read-only; no benchmark.*
