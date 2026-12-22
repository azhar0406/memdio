# Review — P5 evidence header audit final fix, s24

**Verdict: CHANGES_REQUESTED.** C16 existence, raw-log arithmetic, C14's partial command and the delivered path are corrected; the requested separate leading-header audit is still missing.

## Required changes

1. **Report leading-header conformance separately for each in-scope run record** (`plans/work-p5-evidence-header-audit-final-fix-s24.md:25–40,85–122,147–158`). The note explains the evidence plan's four leading fields but its table only reports six-field presence and repeatedly says leading compliance is not established. Define the leading-header boundary, check command/tool version/host/UTC placement against actual bytes, and give a per-file compliant/noncompliant/unknown result with missing or body-only fields. Keep snapshot/exit as the separate task-specific presence test; do not conflate the two.
2. **Resolve the C13 scope contradiction** (`:44–50,141–143`). The named C13 JSON was absent at capture, as the fix correctly states; remove the later statement that neither C13 nor C16 should be described as a missing artifact. Distinguish a missing expected C13 primary JSON from the existing, out-of-extension C16 Markdown and from broader criterion acceptance.

## Verified

Thirty top-level `.txt`/`.json` files are present; the C16 Markdown exists and C13 primary JSON is absent. C12 raw versions carries command, version and exit, and the C14 invocation is only `--help`. Eight current files across seven criteria are counted as snapshot-only gaps. No evidence/source edits, Git mutation, tests or benchmarks were performed.
