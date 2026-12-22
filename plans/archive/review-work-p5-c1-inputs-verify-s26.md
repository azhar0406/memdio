# Review — P5 C1 input-hash verification (s26)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c1-inputs-verify-s26.md` (SHA-256
`f8d3efb56c46987faee339b6db8b9439cb81c5a4c8a1070d1b7f706d34353586`) read-only against its cited
source report and the 11 live files at HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- `plans/work-p5-c1-inputs-fix-s25.md:162–175` contains exactly the same 11-path copy-ready manifest:
  one generator, six repository Python modules, vendored `reedsolo.py`, and three golden comparison
  targets. The source report expressly includes those goldens as comparison-target inputs, so the new
  report's 11-file scope is faithful rather than an invented inventory.
- Fresh `sha256sum` results match every full manifest digest and every claimed prefix/suffix in the
  review target, including the empty package marker hash `e3b0c442…b855` and vendored
  `.venv/lib/python3.11/site-packages/reedsolo.py` hash `8cafe0ce…4e4e4`.
- The ten repository files are Git-tracked with empty path-scoped status; the vendored dependency was
  correctly checked directly on disk rather than represented as a Git-tracked repository file.
- The conclusion is limited to the requested live hash equality. It does not claim that a fresh
  generator run was performed, that hash inspection alone proves every runtime property, or that the
  unrelated earlier check-mode caveats were re-reviewed.

No required changes. No source, golden, evidence, plan input, or Git state was modified; no generator,
test, build, or benchmark was run. This review file is the only file written.
