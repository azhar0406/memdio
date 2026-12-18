# Review — P5 C14 median-speedup measures facts (s26)

**Verdict: APPROVED**

## Verified

- Independently loaded all four aggregate JSONs and their five artifact-referenced round documents. Each aggregate `speedup.per_round` equals the ordered five `gate_snapshot.codec.speedup` values exactly.
- `statistics.median(per_round)` exactly equals the reported `median_of_rounds` in all four cases: mac2/short 0.9710127329896368; mac2/long 0.9700022028564146; a37/short 1.2577068955445934; a37/long 0.9385577780568831. Thus the 20-value exact-match and four-median claims hold.
- The distinct `speedup.median` values also match the report (0.9751053389721112, 0.9682738323980042, 1.3368439902900107, 0.7852852551383576) and differ from `median_of_rounds` in every fixture. The aggregates describe `median_of_rounds` as the median of round means, supporting the distinction.
- The referenced measures report contains the same four constants and sequences; aggregate sizes and SHA-256 prefixes in that report also reproduce.
- No fixture, round document, source, evidence, or Git state was changed; no benchmark was run. Only this review file was written.
