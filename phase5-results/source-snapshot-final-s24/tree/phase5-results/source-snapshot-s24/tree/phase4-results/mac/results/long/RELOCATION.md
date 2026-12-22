# Long-cell artifact relocation — mac / long

Date documented: Sat Dec 12 2026.

## Why the manifest paths differ

`phase4-results/mac/results/long/postfix-MANIFEST.txt` records 7 paths of the form
`results/<file>` (no `long/` component), but the committed long-cell files now live at
`results/long/<file>`.

Reason: the long cell ran at `2026-12-12T12:03:36Z`, before the per-cell out-dir fix
landed, so `run_repeats.py` wrote the manifest against the old flat `results/` layout.
The short cell ran at `2026-12-12T12:21:08Z`, after the fix, so its manifest correctly
uses `results/short/<file>`. The manifest itself was never rewritten after the cell ran,
so it still carries the pre-fix paths.

The MANIFEST, the timing JSONs, and the summary files were **not** edited. This document
only records the relocation; it does not change any artifact.

## Hash re-verification (this date)

Hashes re-verified with:

```
cd phase4-results/mac/results/long && shasum -a 256 \
  postfix-timing-mac-long-r01.json \
  postfix-timing-mac-long-r02.json \
  postfix-timing-mac-long-r03.json \
  postfix-timing-mac-long-r04.json \
  postfix-timing-mac-long-r05.json \
  postfix-parity-mac.json \
  postfix-parity-summary.md
```

Results — every manifest sha256 matches the relocated file exactly:

| Manifest path (as written) | Actual relocated path | sha256 | Match |
|---|---|---|---|
| `results/postfix-timing-mac-long-r01.json` | `results/long/postfix-timing-mac-long-r01.json` | `4089f544e8b7e5cc6dd22607b7c8994afa3d5e474e3a27fee31919f610012847` | yes |
| `results/postfix-timing-mac-long-r02.json` | `results/long/postfix-timing-mac-long-r02.json` | `45da3ecec2f9a0cd53180c25e3be18aa0ecf6c0b1822731f8c5c4d7f4fc396f8` | yes |
| `results/postfix-timing-mac-long-r03.json` | `results/long/postfix-timing-mac-long-r03.json` | `9e41900d187edcda9501c7e5443f634f2dea3d5aa45ec3300b906edcff9826b5` | yes |
| `results/postfix-timing-mac-long-r04.json` | `results/long/postfix-timing-mac-long-r04.json` | `71a4558ce9cf7dc1868239b1be5550d74ed9cdbcb05e0337fa9b4eb9287cad01` | yes |
| `results/postfix-timing-mac-long-r05.json` | `results/long/postfix-timing-mac-long-r05.json` | `dcfe8fb450261465e0e7c3cfcfc22547648e798bd4a234f30791b735db500877` | yes |
| `results/postfix-parity-mac.json` | `results/long/postfix-parity-mac.json` | `110db8754f69b4e5110ea783d80755f1a0c02dff33aaaa09cff39688bd9cdf66` | yes |
| `results/postfix-parity-summary.md` | `results/long/postfix-parity-summary.md` | `f4d657ecc61888c4181846042ff6ffdbc7a0d8551c415286cddb322cc3168f3c` | yes |

All 7 sha256 values match the relocated long-cell files exactly, as do all 7 in
`results/short/`. No mismatch was found. The long manifest fails verification only
because its paths lack the `long/` cell component relative to `--root phase4-results/mac`,
not because the file contents are wrong.
