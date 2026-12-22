# P5 C14 Hash Sweep 2 — Independent Verification (s24)

**Requested check:** independently recompute SHA-256 for the 24 fixture files listed by the C14
fixture JSON and compare with the recorded hashes in
`plans/work-p5-c14-live-fixture-manifest-s24.md`; list mismatches.

**Mode:** read-only; no benchmark, reaggregation, tests, or source/evidence mutation.

## Method

1. Parsed `phase5-results/c14-phase4-schema-fixture.json` and formed the set from each fixture's
   `aggregate_path` plus all `round_docs`.
2. Compared that set with the path/hash/size rows in the live fixture manifest.
3. Read each file as raw bytes, computed `hashlib.sha256(data).hexdigest()`, and compared both
   digest and byte length with the manifest row. This verification is independent of the earlier
   sweep's listed results; it does not rerun `run_repeats.aggregate`.

## Result

- JSON reference set: **24 distinct fixture files** (4 aggregate JSONs + 20 round JSONs).
- Manifest set: **24 paths**, exactly matching the JSON-derived set; no missing or extra manifest
  paths.
- Independently recomputed: **24/24 hashes match** and **24/24 byte sizes match**.
- Missing fixture files: **0**.
- Hash or size mismatches: **0**.

### Mismatches

**None.** No fixture path differed in SHA-256 or size.

## Comparison with the hash-sweep report

`plans/work-p5-c14-hash-sweep2-s24.md:13–14,81–98` reports zero mismatches among the 24 fixture
files and its additional JSON evidence-file hash. The independent 24-fixture comparison agrees.
The original sweep also hashed the JSON evidence file itself as a 25th file; that JSON-file hash
was not counted as one of the 24 requested fixture hashes. Its current size/hash were separately
confirmed as 9,403 bytes and
`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`.

This confirms present file identity only; it does not independently verify the historical
reaggregation/accuracy outcome, benchmark results, or future file stability.

**Read-only close:** only this verification note was written. No benchmark or aggregation was run.
