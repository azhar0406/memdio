# REVIEW — work-p5-c14-round-check-s26.md (developer b19f1c0b)

**Verdict: APPROVED**

Reviewed read-only at HEAD e1b9066 (branch phase5-parity). Only this review file was written; no source edit, git mutation or benchmark.

## Claims re-verified independently (all hold)

### 20 round JSONs — live sizes and SHA-256
All 20 files under `phase4-results/{mac2,a37}/results/{short,long}/` exist. Every size and SHA-256 short prefix matches the report's §2 table exactly:

| Group | Sizes | SHAs |
|---|---|---|
| mac-short r01–r05 | 4522, 4519, 4521, 4516, 4520 | `8b1a758b…`, `0edd65f6…`, `9780810a…`, `52dcaa2c…`, `cbdc338f…` ✓ |
| mac-long r01–r05 | 4524, 4523, 4518, 4525, 4520 | `98682d50…`, `7e32e623…`, `293d5288…`, `2cbe6de5…`, `ecfd2271…` ✓ |
| a37-short r01–r05 | 4564, 4558, 4565, 4563, 4559 | `fa141f0f…`, `b8250f13…`, `145b7706…`, `d782860b…`, `8242835b…` ✓ |
| a37-long r01–r05 | 4561, 4562, 4567, 4564, 4563 | `a3ebf221…`, `2bf46149…`, `aca3cfd3…`, `1d01b928…`, `2df8c4a6…` ✓ |

### Cross-check against all three report forms
I parsed each report form and compared its recorded size + SHA-256 against the live file for all 20 rounds:

| Report form | Checks | All pass |
|---|---:|:---:|
| Fixture `postfix-parity-{mac,a37}.json` `artifacts[]` | 20 | ✓ |
| `postfix-MANIFEST.txt` | 20 | ✓ |
| `postfix-parity-summary.md` embedded manifest block | 20 | ✓ |

### Aggregate fixtures match their own manifests
| Directory | Fixture SHA-256 (short) | Report's claim | Match |
|---|---|---|:---:|
| mac2/short | `8c3ddcdf…` | `8c3ddcdf…` | ✓ |
| mac2/long | `dda42798…` | `dda42798…` | ✓ |
| a37/short | `c1ff374a…` | `c1ff374a…` | ✓ |
| a37/long | `150d596e…` | `150d596e…` | ✓ |

All four fixture hashes match their manifest entries.

### Manifest round-entry counts
Each of the 4 `postfix-MANIFEST.txt` files carries exactly 5 round entries — no missing or extra.

## Required changes

None. All 20 round JSONs match every report form on size and SHA-256, the 4 aggregate fixtures match their manifests, and manifest round-entry counts are correct.
