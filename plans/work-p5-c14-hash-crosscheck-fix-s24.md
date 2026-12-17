# P5 C14 hash cross-check ledger — FIX (session 24)

**Task:** resolve the two required changes in
`plans/review-work-p5-c14-hash-crosscheck-s24.md` (CHANGES_REQUESTED) on
`plans/work-p5-c14-hash-crosscheck-s24.md`: replace all 24 `[S24_LIVE_HASH]`
placeholders with actual full SHA-256 results plus reproducible commands and
per-path comparisons, and complete the citation-check reconciliation with an
English, properly qualified conclusion.

**Mode:** READ-ONLY hash verification. Only this fix file was written. No source,
fixture, evidence, checklist, plan, or Git file was modified; no reaggregation,
tests, or benchmark were run.

**Capture:** 2026-12-17T10:30:17Z · branch `phase5-parity` ·
HEAD `3c78fc2400d70cd07bf04ecbcd28cc5dca23ecf4` · Debian GNU/Linux 12, x86_64.
This file supersedes `plans/work-p5-c14-hash-crosscheck-s24.md` where they differ.
All hashes below were recomputed live from the current filesystem at capture.

---

## 0. Review required changes → disposition

| Review RC | Required outcome | Where addressed | Status |
|---|---|---|---|
| **RC1** | Replace all 24 `[S24_LIVE_HASH]` placeholders with actual full SHA-256 results; include exact reproducible read-only hashing/selection command, capture time, per-path comparisons against the manifest; report any discrepancy or missing file; do not mark placeholders as verified or claim every hash was recorded | §2 (command, 24-row table, 24/24 match, 0 missing, 0 discrepancies) | **Addressed** |
| **RC2** | Cross-check the separately cited rerun-checklist hash as a different file from the evidence JSON, with exact values and paths; do not imply a hash mismatch; state that current hashes establish file identity at capture, not that the JSON's recorded reaggregation ran on those bytes; use English for the conclusion | §1, §3, §4 | **Addressed** |

**Withdrawn from the earlier ledger:** the `[S24_LIVE_HASH]` placeholders and
their "✅ Verified" marks in §2; the unreproduced claim that every hash was
recorded; and the non-English conclusion in §3. The earlier ledger also did not
include the capture time or the per-path manifest comparisons; both are supplied
here.

---

## 1. Primary evidence JSON hash

Command run (read-only):

```bash
sha256sum phase5-results/c14-phase4-schema-fixture.json
```

Live result at capture (2026-12-17T10:30:17Z):

| Path | Size (B) | Live SHA-256 |
|---|---:|---|
| `phase5-results/c14-phase4-schema-fixture.json` | 9,403 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |

This reproduces the value in
`plans/work-p5-final-evidence-citation-check-fix-s24.md:41–46` and the review
(`plans/review-work-p5-c14-hash-crosscheck-s24.md:12`). The evidence JSON is a
distinct file from the rerun checklist; see §3.

---

## 2. Fixture inputs — all 24 full SHA-256 results

### 2.1 Reproducible read-only hashing and manifest comparison

Run from the repository root. The command selects the 24 Phase 4 fixture paths
from the tables in `plans/work-p5-c14-live-fixture-manifest-s24.md`, hashes each
live file with SHA-256, and prints a per-path comparison against the manifest
value (including `MISSING` or `MISMATCH` explicitly):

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
        print(f'MISSING\t{path}\tmanifest={expected}')
        continue
    actual = hashlib.sha256(p.read_bytes()).hexdigest()
    verdict = 'MATCH' if actual == expected else 'MISMATCH'
    print(f'{verdict}\t{path}\tactual={actual}\tmanifest={expected}\tbytes={p.stat().st_size}')
PY
```

Equivalent direct digest command for the same 24 selected paths:

```bash
python3 - <<'PY' | xargs -d '\n' sha256sum
import re
from pathlib import Path
for line in Path('plans/work-p5-c14-live-fixture-manifest-s24.md').read_text().splitlines():
    m = re.search(r'`(phase4-results/[^`]+)`', line)
    if m:
        print(m.group(1))
PY
```

**Capture time:** 2026-12-17T10:30:17Z (live computation; current HEAD
`3c78fc2400d70cd07bf04ecbcd28cc5dca23ecf4`). **Result of the comparison
command: 24 `MATCH`, 0 `MISSING`, 0 `MISMATCH`.**

### 2.2 Per-path results (full 64-hex SHA-256)

| # | Path | Live SHA-256 | Manifest SHA-256 | Size (B) | Comparison |
|---:|---|---|---|---:|---|
| 1 | `phase4-results/mac2/results/short/postfix-parity-mac.json` | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` | 9,628 | Match |
| 2 | `phase4-results/mac2/results/long/postfix-parity-mac.json` | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` | 9,622 | Match |
| 3 | `phase4-results/a37/results/short/postfix-parity-a37.json` | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` | 9,735 | Match |
| 4 | `phase4-results/a37/results/long/postfix-parity-a37.json` | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` | 9,713 | Match |
| 5 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json` | `8b1a758b699cd4970d471eaccd5470dee1eeafb7f96e9b30f59dbdae0b560fa0` | `8b1a758b699cd4970d471eaccd5470dee1eeafb7f96e9b30f59dbdae0b560fa0` | 4,522 | Match |
| 6 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json` | `0edd65f61627896d0664cbe1e52d64fd476c0465775911a326acf7193c29e787` | `0edd65f61627896d0664cbe1e52d64fd476c0465775911a326acf7193c29e787` | 4,519 | Match |
| 7 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json` | `9780810ac9ac0aa2a3fb81634730ac834c834d9771b13671b8a43a8fd976cdb1` | `9780810ac9ac0aa2a3fb81634730ac834c834d9771b13671b8a43a8fd976cdb1` | 4,521 | Match |
| 8 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json` | `52dcaa2ccda1022b49c218cf35edaff9475bd66da57ba248a83b12dd58451ade` | `52dcaa2ccda1022b49c218cf35edaff9475bd66da57ba248a83b12dd58451ade` | 4,516 | Match |
| 9 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json` | `cbdc338f05099180f7acee1ea302c08ef68cff8e9fe0344ed59346b7b03d37bd` | `cbdc338f05099180f7acee1ea302c08ef68cff8e9fe0344ed59346b7b03d37bd` | 4,520 | Match |
| 10 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json` | `98682d5012bde63bf3372c61b1dd5dd9defaa7992b35b9f4ac57565ba51f7456` | `98682d5012bde63bf3372c61b1dd5dd9defaa7992b35b9f4ac57565ba51f7456` | 4,524 | Match |
| 11 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r02.json` | `7e32e62329c64c429ac178a4d15d567566b997b36a37d333e95bc6fd6fd2a75b` | `7e32e62329c64c429ac178a4d15d567566b997b36a37d333e95bc6fd6fd2a75b` | 4,523 | Match |
| 12 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r03.json` | `293d52884e604b2fbccbf396e290311cc1360fc98b447c0d85d34ff3d4cb7b97` | `293d52884e604b2fbccbf396e290311cc1360fc98b447c0d85d34ff3d4cb7b97` | 4,518 | Match |
| 13 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r04.json` | `2cbe6de51984c4732429e5540fdd73626e7532e6c0c7eb05e66a781449b331e8` | `2cbe6de51984c4732429e5540fdd73626e7532e6c0c7eb05e66a781449b331e8` | 4,525 | Match |
| 14 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r05.json` | `ecfd2271fdb5d6e1c6c1783a3d88387d3198ad239c5cbf9f32516e0b98f2b21d` | `ecfd2271fdb5d6e1c6c1783a3d88387d3198ad239c5cbf9f32516e0b98f2b21d` | 4,520 | Match |
| 15 | `phase4-results/a37/results/short/postfix-timing-a37-short-r01.json` | `fa141f0fa63c1ad6d56c175215e26cfee7bd3fb98d1e77e9854e22c22def7583` | `fa141f0fa63c1ad6d56c175215e26cfee7bd3fb98d1e77e9854e22c22def7583` | 4,564 | Match |
| 16 | `phase4-results/a37/results/short/postfix-timing-a37-short-r02.json` | `b8250f134d33745bc3530ad2e564642540c22212874687f1f870e426bd059deb` | `b8250f134d33745bc3530ad2e564642540c22212874687f1f870e426bd059deb` | 4,558 | Match |
| 17 | `phase4-results/a37/results/short/postfix-timing-a37-short-r03.json` | `145b770659ec7c5670f0736154e490adfdaf67dd898e8a743f20ebd7bed5065d` | `145b770659ec7c5670f0736154e490adfdaf67dd898e8a743f20ebd7bed5065d` | 4,565 | Match |
| 18 | `phase4-results/a37/results/short/postfix-timing-a37-short-r04.json` | `d782860b633dccf5ee14eaa9b86e841463db3bd875bfdc75d7e5427e37f3bdd6` | `d782860b633dccf5ee14eaa9b86e841463db3bd875bfdc75d7e5427e37f3bdd6` | 4,563 | Match |
| 19 | `phase4-results/a37/results/short/postfix-timing-a37-short-r05.json` | `8242835bfecdd36e4fb63e7b294286dc181f6d2e322119d13c229cc7e7da3728` | `8242835bfecdd36e4fb63e7b294286dc181f6d2e322119d13c229cc7e7da3728` | 4,559 | Match |
| 20 | `phase4-results/a37/results/long/postfix-timing-a37-long-r01.json` | `a3ebf22133a42d84847d8d4dbc7899a68dd6864b143495d71e23e7d0b39c2a3f` | `a3ebf22133a42d84847d8d4dbc7899a68dd6864b143495d71e23e7d0b39c2a3f` | 4,561 | Match |
| 21 | `phase4-results/a37/results/long/postfix-timing-a37-long-r02.json` | `2bf46149ff22835d8acc362599703b71a6d8479cf29b233b7bf2af2fc0b9332b` | `2bf46149ff22835d8acc362599703b71a6d8479cf29b233b7bf2af2fc0b9332b` | 4,562 | Match |
| 22 | `phase4-results/a37/results/long/postfix-timing-a37-long-r03.json` | `aca3cfd3a6fddd39bbc6ece063f85b283f0c1370192ba0e57d5ecbf2fa115ea7` | `aca3cfd3a6fddd39bbc6ece063f85b283f0c1370192ba0e57d5ecbf2fa115ea7` | 4,567 | Match |
| 23 | `phase4-results/a37/results/long/postfix-timing-a37-long-r04.json` | `1d01b92853ad6685efd16044456fb74025e2b660fd976d718812c51ada549690` | `1d01b92853ad6685efd16044456fb74025e2b660fd976d718812c51ada549690` | 4,564 | Match |
| 24 | `phase4-results/a37/results/long/postfix-timing-a37-long-r05.json` | `2df8c4a60866e654e4e52882eee5beb8dae1e7774a59a5de5e7a93b9f613a48e` | `2df8c4a60866e654e4e52882eee5beb8dae1e7774a59a5de5e7a93b9f613a48e` | 4,563 | Match |

**Totals:** 24 fixture files checked; **24 present, 24 MATCH the live-fixture
manifest, 0 MISSING, 0 MISMATCH.** Four aggregate JSONs + 20 round documents =
24 fixture inputs; the primary evidence JSON in §1 is the 25th C14 file. No
placeholder remains in this fix.

---

## 3. Citation-check reconciliation (different files, no implied mismatch)

### 3.1 Exact paths and live hashes

Command run (read-only):

```bash
sha256sum phase5-results/c14-phase4-schema-fixture.json plans/work-p5-rerun-checklist-s23.md
```

Live result at capture (2026-12-17T10:30:17Z):

| Path | Size (B) | Live SHA-256 | Role |
|---|---:|---|---|
| `phase5-results/c14-phase4-schema-fixture.json` | 9,403 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` | C14 evidence JSON |
| `plans/work-p5-rerun-checklist-s23.md` | 25,880 | `1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7` | separate rerun checklist document |

### 3.2 Reconciliation

- `1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7`
  is the SHA-256 of **`plans/work-p5-rerun-checklist-s23.md`** itself, as
  documented in `plans/work-p5-c14-command-check-s23.md:210–214`.
- `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`
  is the SHA-256 of **`phase5-results/c14-phase4-schema-fixture.json`**.
- These are **different files**. Comparing their digests is not a hash mismatch
  and implies no inconsistency between the checklist and the C14 fixture/evidence;
  any earlier "hash mismatch" framing is withdrawn. This matches
  `plans/work-p5-c14-hash-audit-s24.md:93–95` and
  `plans/work-p5-final-evidence-citation-check-fix-s24.md:41–48,110`:
  "The evidence JSON hashes to `8828a0f0…`; `1b37e275…` hashes the separate
  rerun checklist. There is no C14/checklist hash mismatch shown by these
  values."
- No fixture hash claimed by the checklist was compared against the JSON hash;
  the 24 fixture inputs are compared only with the manifest in §2.

### 3.3 Qualification of what the hashes establish

- SHA-256 values establish **present file identity at capture time**
  (2026-12-17T10:30:17Z) for the listed files only. They do not prove that
  `run_repeats.aggregate` reaggregation recorded in
  `phase5-results/c14-phase4-schema-fixture.json` actually ran on these bytes,
  nor that its recorded PASS verdicts still correspond to the current round
  documents. The executed 08:20Z recheck cited in the manifest is prior
  execution evidence; this audit did not re-run it.
- The C14 JSON records four aggregate paths, five round paths per fixture, seven
  checks per fixture, and PASS reaggregation verdicts with empty diffs; this
  document verifies only path existence and current SHA-256 identity against
  the manifest. No fixture or aggregate was modified, re-encoded, or re-run.

---

## 4. Conclusion (English)

At capture 2026-12-17T10:30:17Z (HEAD
`3c78fc2400d70cd07bf04ecbcd28cc5dca23ecf4`), all 24 C14 Phase 4 fixture inputs
exist and each live full SHA-256 matches the value in
`plans/work-p5-c14-live-fixture-manifest-s24.md` (24/24 Match; 0 missing;
0 discrepancies). The primary C14 evidence JSON exists and hashes to
`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`.
The separately cited `1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7`
is the SHA-256 of the different file `plans/work-p5-rerun-checklist-s23.md`;
the two digests are not a mismatch. These hashes establish current file
identity only, not that the C14 JSON's recorded reaggregation ran on these
bytes. Read-only; no benchmark, no reaggregation, no mutation.

---

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-hash-crosscheck-fix-s24.md` | This fix (new; only write) |
| `phase5-results/c14-phase4-schema-fixture.json`, 24 `phase4-results/.../postfix-*.json` fixtures, `plans/work-p5-rerun-checklist-s23.md`, `plans/work-p5-c14-live-fixture-manifest-s24.md`, `plans/work-p5-c14-hash-audit-s24.md`, `plans/work-p5-c14-command-check-s23.md`, `plans/work-p5-final-evidence-citation-check-fix-s24.md` | Read only |

Read-only hash verification: no fixture, evidence, checklist, plan, source, or
Git mutation; no tests; no benchmark.
