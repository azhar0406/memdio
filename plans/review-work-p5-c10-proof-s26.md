# Review — P5 C10 proof facts (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c10-proof-s26.md` (14,436 B / 211 lines; SHA-256
`acd748a57f88855284b110195e0d83fab48cd64950da9a7d051cc12ac8958b2a`) against the live criterion,
raw/filtered/negated commands, artifact, cited reviews/manifest, INDEX, and creation-time review and
report inventories.

## Required changes

1. **Correct the capture window at report `:8` and the related time-bound wording at `:201–204`.**
   The report was created at 14:52:42Z and last modified at **14:53:10Z**, so it cannot record a
   capture through **14:58Z**. Use the actual window (approximately 14:51–14:53Z) and derive the
   inventories at that cutoff. The live command result itself is independently reproduced.

2. **Include the omitted approved C9/C10/C11 exit-marker review in the approval/census analysis.**
   `plans/review-work-p5-c91011-exits-s26.md` (14:36:41Z, 918 B) is **APPROVED** at `:3`; its
   `:7–9` explicitly reruns C10 and confirms shell exit 0, empty output, and the recorded scope. It
   predates this report and directly restates the C10 proof. Add it to §4.2 and to §5's group-review
   scope: the expanded census is **14 reviews / 4 APPROVED / 10 CHANGES_REQUESTED**, not 13 / 3 / 10.
   The stated 13/3/10 arithmetic is valid only for the report's hand-selected patterns, not a
   complete criterion-10 review scope. Update `:85,:133–142` accordingly. The newest overall verdict
   remains the 14:42:30Z CR, and the newest-three table need not change.

3. **Repair the associated s26-document statements at `:154–156,:176–184`.** Either:
   - qualify “only three … all three … CR” as applying only to direct `work-p5-c10-*` documents; or
   - account for C10-bearing group documents, including the approved C9/C10/C11 exit report.
   Also add `work-p5-ev-c10-identity-s26.md` (14:39:24Z) to the actual-cutoff unreviewed inventory,
   or explicitly limit that inventory by filename. Its APPROVED review was created only at 18:40:39Z
   and does not alter its unreviewed status at this report's capture.

## Independently verified

- The raw grep exits 0 with exactly two lines, `PARITY.md:20` and `:46`, both containing DSP. The
  un-negated DSP filter exits 1 with no output; the exact negated criterion exits **0 with zero
  stdout and zero stderr**. The four-file set, duplicate matrix operand, excluded DSP test's 11
  occurrences and cited line ranges all match.
- The artifact is the sole top-level `c10*` file: **447 B / 9 newline-terminated lines**, SHA-256
  `311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c`, tracked and clean as blob
  `d86eb476…`, last/only commit `dfdef82`. Manifest `:59` binds the same hash. All nine header/output
  rows and the separate-stderr limitation are accurate.
- RevA/RevB/RevC/RevD verdicts, timestamps, sizes, and quoted C10 statements match. No APPROVED
  review at the actual cutoff binds both artifact size and hash, and none supplies a criterion-
  closure verdict. The three newest table rows, required-change summary, target identities, and
  INDEX discrepancies reproduce.

The local PASS conclusion and primary proof facts need no reversal. No test bodies, builds,
benchmarks, network calls, source edits, evidence edits, or Git mutations were performed. Only this
review file was written.
