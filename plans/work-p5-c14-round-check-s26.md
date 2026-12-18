# WORK — P5 C14 round JSON sizes and hashes vs reports (session 26, read-only)

**Task:** verify sizes and hashes of the 20 C14 round JSONs against the reports.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).
**Round JSONs:** `postfix-timing-{mac|a37}-{short|long}-r0N.json`, N=1..5, under `phase4-results/{mac2,a37}/results/{short,long}/`.
**Reports compared:** the four aggregate fixtures `postfix-parity-{mac,a37}.json` (`artifacts[]` byte/sha256), the four `postfix-MANIFEST.txt`, and the four `postfix-parity-summary.md` (embedded manifest block).

## 1. Result per directory

| Directory | Rounds | fixture artifacts size/sha | MANIFEST size/sha | summary.md size/sha |
|---|---:|---:|---:|---:|
| `phase4-results/mac2/results/short` | 5 | 5/5 | 5/5 | 5/5 |
| `phase4-results/mac2/results/long` | 5 | 5/5 | 5/5 | 5/5 |
| `phase4-results/a37/results/short` | 5 | 5/5 | 5/5 | 5/5 |
| `phase4-results/a37/results/long` | 5 | 5/5 | 5/5 | 5/5 |
| **Total** | **20** | **20/20** | **20/20** | **20/20** |

Every round JSON exists, and for each one its live size and sha256 equal the values recorded in all three report forms. No mismatch was found.

## 2. The 20 rounds (live)

| File | Size | sha256 (first 16 hex) |
|---|---:|---|
| mac-short r01–r05 | 4522, 4519, 4521, 4516, 4520 | `8b1a758b…`, `0edd65f6…`, `9780810a…`, `52dcaa2c…`, `cbdc338f…` |
| mac-long r01–r05 | 4524, 4523, 4518, 4525, 4520 | `98682d50…`, `7e32e623…`, `293d5288…`, `2cbe6de5…`, `ecfd2271…` |
| a37-short r01–r05 | 4564, 4558, 4565, 4563, 4559 | `fa141f0f…`, `b8250f13…`, `145b7706…`, `d782860b…`, `8242835b…` |
| a37-long r01–r05 | 4561, 4562, 4567, 4564, 4563 | `a3ebf221…`, `2bf46149…`, `aca3cfd3…`, `1d01b928…`, `2df8c4a6…` |

## 3. Also checked

- The four aggregate fixtures themselves match their own `postfix-MANIFEST.txt` entries (`8c3ddcdf…` mac-short, `dda42798…` mac-long, `c1ff374a…` a37-short, `150d596e…` a37-long), so the reports that list the rounds are themselves intact.
- The manifests carry exactly 5 round entries per directory (no missing or extra round).

## 4. Result

20 of 20 round JSONs match every report (fixture artifacts, manifest, summary) on both size and sha256. No defect.

## 5. Commands used (read-only)

```bash
python3 - <<'PY'  # for each fixture: artifacts[] size/sha256 vs live file
PY
python3 - <<'PY'  # MANIFEST and summary.md embedded records vs live file
PY
sha256sum phase4-results/{mac2,a37}/results/{short,long}/postfix-parity-*.json
```

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c14-round-check-s26.md` | created (this report) |
