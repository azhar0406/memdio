# Manifest verification — phase-4 committed artifacts

Verifier: `memdio-rs/bench/verify_manifest.py` (read-only, no edits to tool, artifacts, or manifests).
Command form: `.venv/bin/python memdio-rs/bench/verify_manifest.py --manifest <manifest> --root <root>`
Exit codes: 0 = all verified; 2 = hash/size mismatch / missing file / symlink escape; 3 = malformed line; 4 = manifest not found or empty.

## Trees present

- `phase4-results/mac/` — present (Mac committed artifacts).
- `phase4-results/a37/` — **does not exist**. No Agent37 phase-4 tree to verify.
- `.cao-tasks/20261212-phase4-mac/` — present but **empty** (no fresh per-cell runner dry-run manifests to fall back to).

## Workload: mac / short

Command line:
```
.venv/bin/python memdio-rs/bench/verify_manifest.py --manifest phase4-results/mac/results/short/postfix-MANIFEST.txt --root phase4-results/mac
```

Exit code: **0**

Per-manifest file counts: 7 entries in manifest; 7 OK; 0 FAIL; 7 total.

Mismatches or missing files: none.

Verdict: **CLEAN**

Full verifier output:
```
OK    results/short/postfix-timing-mac-short-r01.json      r01  51a0c39382a6…
OK    results/short/postfix-timing-mac-short-r02.json      r02  8ea666af38ab…
OK    results/short/postfix-timing-mac-short-r03.json      r03  5899cab8bf9e…
OK    results/short/postfix-timing-mac-short-r04.json      r04  5e825e85db2a…
OK    results/short/postfix-timing-mac-short-r05.json      r05  e8c52693150d…
OK    results/short/postfix-parity-mac.json            summary  3cdbbfa57256…
OK    results/short/postfix-parity-summary.md          summary  833e9c31624b…
summary: 7 OK, 0 FAIL, 7 total, root=/Users/azhar/Documents/E-Drive/Projects/memdio/phase4-results/mac
```

## Workload: mac / long

Command line:
```
.venv/bin/python memdio-rs/bench/verify_manifest.py --manifest phase4-results/mac/results/long/postfix-MANIFEST.txt --root phase4-results/mac
```

Exit code: **2**

Per-manifest file counts: 7 entries in manifest; 0 OK; 7 FAIL; 7 total.

Mismatches or missing files (all 7 entries FAIL with "missing file"):

| Manifest path (as written) | Status | Detail |
|---|---|---|
| `results/postfix-timing-mac-long-r01.json` | FAIL | missing file |
| `results/postfix-timing-mac-long-r02.json` | FAIL | missing file |
| `results/postfix-timing-mac-long-r03.json` | FAIL | missing file |
| `results/postfix-timing-mac-long-r04.json` | FAIL | missing file |
| `results/postfix-timing-mac-long-r05.json` | FAIL | missing file |
| `results/postfix-parity-mac.json` | FAIL | missing file |
| `results/postfix-parity-summary.md` | FAIL | missing file |

Root cause: the long manifest references paths without the `long/` cell component (e.g. `results/postfix-timing-mac-long-r01.json`), but the committed artifacts actually live under `results/long/postfix-timing-mac-long-r01.json`. Relative to `--root phase4-results/mac`, every referenced path is missing.

Verdict: **NOT-CLEAN** (exit 2; all 7 referenced files missing relative to root).

Full verifier output:
```
FAIL  results/postfix-timing-mac-long-r01.json      r01  4089f544e8b7…  (missing file)
FAIL  results/postfix-timing-mac-long-r02.json      r02  45da3ecec2f9…  (missing file)
FAIL  results/postfix-timing-mac-long-r03.json      r03  9e41900d187e…  (missing file)
FAIL  results/postfix-timing-mac-long-r04.json      r04  71a4558ce9cf…  (missing file)
FAIL  results/postfix-timing-mac-long-r05.json      r05  dcfe8fb45026…  (missing file)
FAIL  results/postfix-parity-mac.json           summary  110db8754f69…  (missing file)
FAIL  results/postfix-parity-summary.md         summary  f4d657ecc618…  (missing file)
summary: 0 OK, 7 FAIL, 7 total, root=/Users/azhar/Documents/E-Drive/Projects/memdio/phase4-results/mac
```

## Summary verdict

| Host | Workload | Exit code | OK | FAIL | Verdict |
|---|---|---|---|---|---|
| mac | short | 0 | 7 | 0 | CLEAN |
| mac | long | 2 | 0 | 7 | NOT-CLEAN |

No Agent37 (a37) tree exists and no dry-run manifests are present under `.cao-tasks`, so nothing further was verified.
