# Review — P5 C8 manifest diff AD (s26)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c8-manifest-diff-ad-s26.md` (1,703 B / 30 lines; SHA-256
`fb5eedb439dc7049ed41084a1df7ff03fd5dd93fe6109cb2273f6180ed2dc0a2`) against both parsed manifests,
their snapshot copies, and the corresponding live files.

The earlier s24 manifest (captured 2026-12-17T04:34:00Z) has exactly two `c8*.txt` entries; final-s24
(captured 2026-12-17T07:51:12Z) has exactly four. For both shared original paths, the report's sizes and
full SHA-256 values are exact and unchanged: `c8-native-green-run.txt` is 1,212 B with SHA-256
`49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f`, and
`c8-red-leg-scratch-venv.txt` is 35,134 B with SHA-256
`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`.

The complete entry-set delta is the two final-only nested `source-snapshot-s24/tree/...` paths listed in
the report; neither has a size or hash difference from its earlier source. Every referenced manifest
`snapshot_path` and live path exists with bytes matching its recorded size and digest. Thus the report
both lists the added entries and correctly concludes that the C8 evidence content is unchanged.

No test bodies, builds, benchmarks, network calls, source edits, evidence edits, or Git mutations were
performed. Only this review file was written. `memdio search` succeeded.
