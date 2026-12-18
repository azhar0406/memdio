# P5 Criterion 4 local evidence recheck — corrected (s25)

**Purpose:** Correct `plans/work-p5-c4-recheck-s25.md` against
`plans/review-work-p5-c4-recheck-s25.md` (CHANGES_REQUESTED). This revision qualifies what the
preserved C4 records establish, their source/native provenance, the header-status claim, the prior
review's scope, and adjacent C12 status.

**Mode:** Read-only correction. Only this report is written. No source, evidence, INDEX, decision,
or other plan file was changed; no Git mutation, test, build, or benchmark was run. Reported current
source/file comparisons below refer to the recorded review snapshot and should not be read as
independent proof of the historical runs' exact runtime inputs.

## 1. C4 artifacts and what their records establish

The two preserved evidence files are:

| File | SHA-256 | Size | Recorded result |
|---|---|---:|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | 2,818 B | `12 passed in 14.66s`; exit 0; records 0 skipped. |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | 2,817 B | `12 passed in 9.34s`; exit 0; records 0 skipped. |

These are intact historical records of two runs captured at approximately 04:35Z on 2026-12-17.
They record the exact `USE_RUST=0/1` commands, Python 3.11.2, pytest 9.2.0, Debian GNU/Linux 12,
the `MEMDIO_PARITY_REQUIRE=1` hard gate, 12 named test cases, output, and exit codes. The header's
`Recorded (UTC): 04:35:06Z` is metadata-capture time: the files' mtimes are 04:35:42Z and 04:35:51Z,
and the files give durations but no per-run start/end timestamps. These facts support that the
records themselves say both runs passed; they do not establish the exact source, runtime, or native
binary that produced those results.

**C4 disposition:** The recorded two-leg results remain intact and are consistent with each
file's contents. They are **not proven reproducible on the live source tree**, and the available
provenance does not justify an unqualified claim that criterion 4 currently passes against the
live source/runtime. Source-tied acceptance remains unresolved pending appropriate independently
reviewed provenance, or a separately authorized source-tied rerun. This report authorizes no rerun.

## 2. Provenance limitation: the final snapshot is preservation, not execution identity

The final snapshot `phase5-results/source-snapshot-final-s24/` was captured at 07:51:12Z, after the
two C4 records. Its manifest lists byte-identical copies of both evidence files and the then-current
test file. It is a later preservation snapshot; it does **not** show which source or native binary
was loaded when the earlier 04:35 runs executed. A matching `tests/test_codec_parity_matrix.py`
hash alone does not bind the runtime, the rest of the inputs, or the native extension to that test
file or to the live source.

The earlier snapshot `phase5-results/source-snapshot-s24/manifest.json:45–51,101–103` records a
native binary built at 03:38:16Z and explicitly warns that it was stale relative to Rust source
edited at 04:08Z. The manifest's captured `memdio-rs/src/lib.rs` differs from both the final
snapshot and the reviewed live file. The final snapshot later records a distinct native binary
and matching then-current Rust source, but that later state cannot retroactively identify the
binary used in the earlier C4 runs. Therefore:

- Do not present the 07:51 preservation snapshot as proof of historical execution identity.
- Do not use only the test-file hash to claim all runtime and native inputs matched current source.
- Preserve the stale-binary warning from the earlier manifest.
- Leave source-tied C4 acceptance unresolved until there is independently reviewed provenance or
  a separately authorized rerun whose captured inputs genuinely establish the relationship. Do
  not attach a later snapshot identity to the old evidence as if it were contemporaneous.

The hashes, sizes, exit codes, 12-pass summaries, final-snapshot entries, and 2,310 tracked-path
count cited above reproduce in the recheck's reviewed artifacts. Those checks establish the
integrity of the records and later copies, not historical execution identity.

## 3. Header completeness and `INDEX.md` row 4

Both evidence files include the four leading fields required by
`plans/phase5-ci-evidence-plan.md:72–75`: exact command, tool versions, host OS, and UTC timestamp.
They also include a footer exit code. The timestamp is compose-time metadata with no individual
run interval, as qualified above. Neither file names a source snapshot identity or manifest digest.

`plans/work-p5-evidence-header-audit-final-s24.md:14–29` applies a broader six-field audit
standard: the four locally mandated fields plus exit code and snapshot id/hash. Under that audit
standard the C4 files lack the snapshot-id/hash field. The snapshot-id/hash is an additional audit
field; it is **not** one of the first-four C4 evidence-plan requirements. A bare file hash or
later snapshot copy does not repair the absent source/runtime linkage in the original header.

Consequently the unqualified phrase **“proper evidence header”** in `phase5-results/INDEX.md:14`
is too broad. The other row facts (file names, local Debian/Python label, recorded two-leg results,
and cited supersession) reproduce, but the header status needs qualification: it meets the four
leading evidence-plan fields and records exit results; it lacks the additional snapshot identity
field in the six-field audit and does not bind the historical run to a source snapshot. This
report does not edit the INDEX. Any later correction must preserve the original evidence and
establish genuine historical run provenance; it must not attach the 07:51 preservation snapshot as
proof of which build ran at 04:35.

## 4. What the prior C4 review approved—and did not verify

`plans/review-p5-c4-evidence-s24.md:3–18` is **APPROVED** for the recorded C4 local evidence as
reviewed then. It states that the reviewer checked the original raw captures under
`/tmp/opencode/p5c4/{base,rust0,rust1}.out`, their recorded exit statuses and durations, the
preserved evidence text, host/tool metadata, and the collected test set. Its live test check was
`pytest --collect-only`; it did **not** report an independent execution/rerun of the C4 test suite.
The approval and those checks do not establish the exact source/native runtime used in the
historical executions, nor do they remove the provenance limitation identified later. State this
as the review's scope; do not attribute to it an independent test rerun.

## 5. Adjacent C12 status: stale INDEX wording, not unconditional approval

`plans/work-p5-c12-status-s25.md:74–76,83–89` says the canonical 07:46 C12 record supports local
PASS evidence while the overall criterion remains pending review/approval and has open review
issues. The stale C12 wording in `phase5-results/INDEX.md:22` should therefore be described as
stale **against the recorded results**; do not imply C12 has unconditional approved closure.
This C12 observation is adjacent context only and does not change C4's provenance status.

## 6. Corrected conclusions

1. The two C4 files preserve 12-pass, exit-0 results with zero skips as recorded. Their file hashes,
   content, and later preservation copies are intact.
2. The historic results are not proven reproducible on the live tree. The earlier snapshot warns
   that its native binary was stale relative to source edited before the C4 runs; the later final
   snapshot does not prove which binary or source produced those runs. Source-tied C4 acceptance
   remains unresolved pending independently reviewed provenance or a separately authorized,
   properly bound rerun.
3. The files meet the four required leading-header fields from the evidence plan and contain
   footer exit records. They lack the additional snapshot-id/hash field in the broader header
   audit, and their UTC stamp is compose-time rather than per-run timing. `INDEX.md`'s “proper
   evidence header” claim is therefore unqualified and should be separately corrected, without
   treating the audit-only snapshot field as a criterion-4 requirement.
4. The historical C4 review approved the submitted local evidence based on raw-capture inspection
   and a collect-only check; it did not independently rerun the test suite or resolve provenance.
5. The adjacent C12 INDEX row is stale against the recorded 07:46 result, while overall C12
   approval remains pending. No C4 or C12 source, evidence, or INDEX file was changed here.

**Sources:** `plans/review-work-p5-c4-recheck-s25.md`; the two C4 evidence files; `plans/review-p5-c4-evidence-s24.md:3–18`;
`plans/work-p5-evidence-header-audit-final-s24.md:14–29`; `plans/work-p5-c4-headers-s26.md:27–48`;
`phase5-results/source-snapshot-s24/manifest.json:45–51,101–103`;
`phase5-results/source-snapshot-final-s24/manifest.json`; `plans/work-p5-c12-status-s25.md:74–76,83–89`.
