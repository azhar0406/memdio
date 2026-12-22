# P5-C14 fixture census — FIX (session 25, read-only)

**Task:** apply the required change in `plans/review-work-p5-c14-fixture-census-s25.md`
(CHANGES_REQUESTED) to `plans/work-p5-c14-fixture-census-s25.md`; this file is the revised report
and supersedes the original where they differ.

**Mode:** READ-ONLY. Only this report file was written; no source, evidence, JSON, plan or Git
mutation; no network or credential action; no benchmark. The revised script was executed read-only
for this fix.

**Capture:** 2026-12-17T13:05–13:06Z · **HEAD:**
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 0. Review change applied

The review confirmed the census values, the 24 paths/sizes/hashes, the snapshot identity, and the
`d424815f…` attribution; the single required change is the reproduction command in §2 (original
lines 31–49). The original script printed `MATCH`/`MISMATCH` for live files only and always exited
0, so it did not independently reproduce the snapshot-copy claim or fail on mismatch.

**Correction:** the §2 command now (a) checks **both** the live repo-root file and its
snapshot-tree copy against the manifest entry, (b) asserts 24 expected unique paths and the stated
129,532-byte live total, (c) fails nonzero on any mismatch, missing file or missing manifest
entry (and on any identity-digest mismatch), and (d) remains read-only. Live execution of the
revised command for this fix: **exit 0**, 24/24 paths `MATCH live+snapshot`, live total
`129532 B`, manifest `1542` entries, digest
`faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`. The checked-in census
values are unchanged and re-confirmed.

---

## 1. What the 24 files are, and what the comparison baseline is

The set is **not** a directory glob (`phase4-results/` holds 84 JSON files, and
`phase5-results/` holds 296). It is the exact list of paths inside the evidence file
`phase5-results/c14-phase4-schema-fixture.json` (9,403 B, sha256
`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`, `overall: PASS`):

- 4 aggregate files (`fixtures[i].aggregate_path`), and
- 20 round-document files (`fixtures[i].round_docs`, 5 per aggregate)

= **24 unique fixture paths**, all under `phase4-results/{mac2,a37}/results/{short,long}/`.

The evidence JSON records **paths and per-check verdicts, not hashes**. The only in-repo
authoritative hash/size record for these paths is the snapshot manifest
`phase5-results/source-snapshot-final-s24/manifest.json` — snapshot id
`p5-final-s24-20261217T075112Z-faa149c6`, captured 2026-12-17T07:51:12Z from base commit
`64fae9be…`, 1,542 `files[]` entries each with `path`, `size`, `sha256`. Each fixture also has a
copy under `phase5-results/source-snapshot-final-s24/tree/` at the same relative path; both the
live repo-root file and the snapshot copy are compared to the manifest entry by the command below.

## 2. Reproducible command (read-only, from repo root)

The command checks the 24 evidence-referenced paths against the manifest, compares both the live
file and the snapshot-tree copy (size + sha256), asserts the expected path count and total bytes,
recomputes the manifest identity digest, and exits **1** if any check fails (else **0**). It prints
`MATCH live+snapshot` per path only when both copies match; errors are listed on stderr.

```bash
cd /home/node/work/memdio
git rev-parse HEAD
python3 - <<'PY'
import json, hashlib, pathlib, sys

ROOT = pathlib.Path('.')
SNAP = pathlib.Path('phase5-results/source-snapshot-final-s24/tree')
EXPECTED_PATHS = 24
EXPECTED_TOTAL = 129532

ev = json.load(open('phase5-results/c14-phase4-schema-fixture.json'))
paths = [f['aggregate_path'] for f in ev['fixtures']]
paths += [d for f in ev['fixtures'] for d in f['round_docs']]
unique_paths = sorted(set(paths))

errors = []
if len(paths) != EXPECTED_PATHS or len(unique_paths) != EXPECTED_PATHS:
    errors.append(
        f'EXPECTED {EXPECTED_PATHS} entries / {EXPECTED_PATHS} unique paths, '
        f'got {len(paths)} / {len(unique_paths)}'
    )

man = json.load(open('phase5-results/source-snapshot-final-s24/manifest.json'))
by = {e['path']: e for e in man['files']}
total = 0

for p in unique_paths:
    m = by.get(p)
    row_errors = []
    if m is None:
        row_errors.append(f'MISSING MANIFEST ENTRY: {p}')
    else:
        for label, base in (('live', ROOT), ('snapshot', SNAP)):
            f = base / p
            if not f.is_file():
                row_errors.append(f'MISSING {label}: {p}')
                continue
            b = f.read_bytes()
            h = hashlib.sha256(b).hexdigest()
            if (len(b), h) != (m['size'], m['sha256']):
                row_errors.append(
                    f'MISMATCH {label}: {p} size={len(b)} sha256={h} '
                    f'expected=({m["size"]},{m["sha256"]})'
                )
            if label == 'live':
                total += len(b)
    errors.extend(row_errors)
    print(p, 'MATCH live+snapshot' if not row_errors else 'ERROR: ' + '; '.join(row_errors))

if total != EXPECTED_TOTAL:
    errors.append(f'TOTAL SIZE MISMATCH: {total} != {EXPECTED_TOTAL}')

digest = hashlib.sha256(
    ''.join(f"{e['path']}\t{e['sha256']}\n" for e in sorted(man['files'], key=lambda e: e['path'])).encode()
).hexdigest()
if digest != man.get('identity_digest'):
    errors.append(f'IDENTITY DIGEST MISMATCH: {digest} != {man.get("identity_digest")}')

print(
    f'checked {len(unique_paths)} unique paths; live total={total} B; '
    f'manifest entries={len(man["files"])}; identity_digest={digest}'
)
for e in errors:
    print(e, file=sys.stderr)
sys.exit(1 if errors else 0)
PY
echo "exit_status=$?"
```

Any missing file, missing manifest entry, size/sha256 mismatch in either live or snapshot copy,
wrong path count, wrong total or wrong manifest digest prints an error and makes the command exit
nonzero (and `exit_status` prints `1`). It writes nothing.

Equivalent shell spot-check for any row:
`sha256sum phase4-results/mac2/results/short/postfix-parity-mac.json` and
`wc -c < phase4-results/mac2/results/short/postfix-parity-mac.json`.

## 3. Result — all 24 fixtures

`MATCH` means **both** size and sha256 of the live repo-root file **and** its snapshot-tree copy
equal the manifest entry. The revised §2 command was run read-only for this fix: 24/24 rows
`MATCH live+snapshot`, exit 0.

| # | Fixture path | Size (B) | SHA-256 | Manifest (live + snapshot) |
|---:|---|---:|---|---|
| 1 | `phase4-results/mac2/results/short/postfix-parity-mac.json` | 9,628 | `8c3ddcdff8f6e16d0a721eecee531bb07d6f251a6c67f766bdf6e7642023ccc5` | MATCH |
| 2 | `phase4-results/mac2/results/long/postfix-parity-mac.json` | 9,622 | `dda42798da1331c84f8fb7dde319fed39f8a9c231b3d64305dbc57584ac66f40` | MATCH |
| 3 | `phase4-results/a37/results/short/postfix-parity-a37.json` | 9,735 | `c1ff374a9706835c17e4def45dc85e7af9624bf90a0bce73d4f2e028b8262ee6` | MATCH |
| 4 | `phase4-results/a37/results/long/postfix-parity-a37.json` | 9,713 | `150d596ec7da98aafd5522dd3a9e86808d01a68282c399459d4b8e67631922a0` | MATCH |
| 5 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json` | 4,522 | `8b1a758b699cd4970d471eaccd5470dee1eeafb7f96e9b30f59dbdae0b560fa0` | MATCH |
| 6 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json` | 4,519 | `0edd65f61627896d0664cbe1e52d64fd476c0465775911a326acf7193c29e787` | MATCH |
| 7 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json` | 4,521 | `9780810ac9ac0aa2a3fb81634730ac834c834d9771b13671b8a43a8fd976cdb1` | MATCH |
| 8 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json` | 4,516 | `52dcaa2ccda1022b49c218cf35edaff9475bd66da57ba248a83b12dd58451ade` | MATCH |
| 9 | `phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json` | 4,520 | `cbdc338f05099180f7acee1ea302c08ef68cff8e9fe0344ed59346b7b03d37bd` | MATCH |
| 10 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json` | 4,524 | `98682d5012bde63bf3372c61b1dd5dd9defaa7992b35b9f4ac57565ba51f7456` | MATCH |
| 11 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r02.json` | 4,523 | `7e32e62329c64c429ac178a4d15d567566b997b36a37d333e95bc6fd6fd2a75b` | MATCH |
| 12 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r03.json` | 4,518 | `293d52884e604b2fbccbf396e290311cc1360fc98b447c0d85d34ff3d4cb7b97` | MATCH |
| 13 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r04.json` | 4,525 | `2cbe6de51984c4732429e5540fdd73626e7532e6c0c7eb05e66a781449b331e8` | MATCH |
| 14 | `phase4-results/mac2/results/long/postfix-timing-mac-long-r05.json` | 4,520 | `ecfd2271fdb5d6e1c6c1783a3d88387d3198ad239c5cbf9f32516e0b98f2b21d` | MATCH |
| 15 | `phase4-results/a37/results/short/postfix-timing-a37-short-r01.json` | 4,564 | `fa141f0fa63c1ad6d56c175215e26cfee7bd3fb98d1e77e9854e22c22def7583` | MATCH |
| 16 | `phase4-results/a37/results/short/postfix-timing-a37-short-r02.json` | 4,558 | `b8250f134d33745bc3530ad2e564642540c22212874687f1f870e426bd059deb` | MATCH |
| 17 | `phase4-results/a37/results/short/postfix-timing-a37-short-r03.json` | 4,565 | `145b770659ec7c5670f0736154e490adfdaf67dd898e8a743f20ebd7bed5065d` | MATCH |
| 18 | `phase4-results/a37/results/short/postfix-timing-a37-short-r04.json` | 4,563 | `d782860b633dccf5ee14eaa9b86e841463db3bd875bfdc75d7e5427e37f3bdd6` | MATCH |
| 19 | `phase4-results/a37/results/short/postfix-timing-a37-short-r05.json` | 4,559 | `8242835bfecdd36e4fb63e7b294286dc181f6d2e322119d13c229cc7e7da3728` | MATCH |
| 20 | `phase4-results/a37/results/long/postfix-timing-a37-long-r01.json` | 4,561 | `a3ebf22133a42d84847d8d4dbc7899a68dd6864b143495d71e23e7d0b39c2a3f` | MATCH |
| 21 | `phase4-results/a37/results/long/postfix-timing-a37-long-r02.json` | 4,562 | `2bf46149ff22835d8acc362599703b71a6d8479cf29b233b7bf2af2fc0b9332b` | MATCH |
| 22 | `phase4-results/a37/results/long/postfix-timing-a37-long-r03.json` | 4,567 | `aca3cfd3a6fddd39bbc6ece063f85b283f0c1370192ba0e57d5ecbf2fa115ea7` | MATCH |
| 23 | `phase4-results/a37/results/long/postfix-timing-a37-long-r04.json` | 4,564 | `1d01b92853ad6685efd16044456fb74025e2b660fd976d718812c51ada549690` | MATCH |
| 24 | `phase4-results/a37/results/long/postfix-timing-a37-long-r05.json` | 4,563 | `2df8c4a60866e654e4e52882eee5beb8dae1e7774a59a5de5e7a93b9f613a48e` | MATCH |

**Totals:** 24 files, **129,532 bytes**, **24/24 size+sha256 matches** live, **24/24** snapshot
copies, **0 mismatches**, **0 missing**. Evidence file itself: 9,403 B /
`8828a0f0…defcb`, matches its own manifest entry.

**Manifest integrity:** recomputing the documented identity recipe (sha256 over sorted
`<path>\t<sha256>\n` lines for all 1,542 `files[]` entries) yields
`faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`, identical to the manifest's
`identity_digest`. The §2 command now checks this digest and exits nonzero if it differs.

## 4. Resolving the prior s24 "MISMATCH"

`plans/work-p5-c14-fixture-hash-final-census-s24.md` reported the c14 evidence JSON as having
sha256 `d424815f1702c7a39707ec524725b712bf8404f88d8bed0fc2f687bbc06cea95` (452 B), hence a
"MISMATCH" against its observed `8828a0f0…` / 9,403 B, and left 23 rows "to be filled".

That hash is **not** a c14 evidence hash: it is the sha256 of `memdio-rs/Cargo.lock` (21,749 B),
as recorded in the same manifest and in `phase5-results/c12-raw-final-s24-fix2/input-hashes.txt`
and `phase5-results/c1-goldens-check-final-s24.txt`. The prior file misattributed a Cargo lock hash
as the c14 evidence JSON hash. The live evidence JSON matches the manifest exactly; there is **no
fixture hash discrepancy** at current HEAD. This report supersedes the incomplete s24 census.

## 5. Disposition

**PASS — no discrepancies.** All 24 fixture files referenced by the C14 evidence JSON are present
and byte-identical (size + sha256) to the authoritative snapshot manifest in both live and snapshot
copies, and the manifest's own identity digest verifies. The revised reproduction command enforces
those checks and fails nonzero on any mismatch. This is a hash/size census only; it does not
re-run the C14 schema checks or change any criterion verdict. **Read-only; no files were edited,
moved or committed.**

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-fixture-census-fix-s25.md` | created — revised report (this file) |
| `plans/work-p5-c14-fixture-census-s25.md` | read-only original; superseded where it differs |
| `plans/review-work-p5-c14-fixture-census-s25.md` | read-only review (CHANGES_REQUESTED) |

*Numbers time-scoped to 2026-12-17T13:05–13:06Z; census values re-verified unchanged from the
11:43:13Z capture. This report lives in `plans/`, not `phase5-results/`.*
