# P6 C4 Validator Route Draft Verification — Fix (s24)

**Task:** address the four `CHANGES_REQUESTED` findings in
`plans/review-work-p6-c4-validator-route-draft-verify-s24.md`: route authority, A0 sufficiency,
working-tree input identity, and the later consolidated-fix2 source.

**Mode:** Read-only review and hashing. No plan/source/evidence file or Git metadata was modified;
no validator, tests, or benchmarks were run. This report is the only write.

## 1. Route authority and Route 3

The options note `plans/work-p6-c4-validator-options-s24.md` is expressly neutral. It describes
two conditional options, not a ranked recommendation:

1. Use only a corrected embedded validator that has received explicit review/authorization; an
   unmodified validator is forbidden for signoff.
2. An independent supplement is possible only after it is fully specified, all signoff language
   is reconciled, and the scope/path is formally authorized. The note does not call this route
   “least recommended.”

Accordingly, the verifier's Route 3 assessment at its §2.3/§4 is withdrawn. The draft's statement
that Route 3 is valid with explicit **plan-owner** scope approval alone is not enough to establish
authority to alter the acceptance rule. Before any supplement could substitute for the corrected
validator path, the authority that owns the C4 acceptance criterion must explicitly approve that
alternative; the full signoff and scope conflict must be reconciled in reviewed, controlling plan
text; the exact supplement and its evidence/validation obligations must be documented; and the
decision must be recorded. No such acceptance-authority decision or authorization is evidenced
here. Route 3 remains an unselected, unapproved conditional option.

The later `plans/work-p6-c4-consolidated-fix2-s24.md` takes a different and stricter position: its
Gate 4 says the **corrected validator is the sole acceptance path**, and supplementary checks may
only be diagnostic. That note is new, untracked, and has no located review in the current tree. Its
content must be reconciled by the controlling decision owner and an appropriate review before it
is treated as authority; neither the options note nor the later unreviewed planning note authorizes
a route.

## 2. Route 2 scope, A0, and gate-table correction

The two Route 2 paths—`plans/phase6-c4-validator/validator.py` and
`plans/phase6-c4-validator/tests/`—are proposed write locations, **not authorized paths**. Both
are absent in the current tree. The draft itself says no directory creation or edits are allowed
until authorization, and any additional paths require separate authorization. Therefore the
verifier's claims “explicitly limited” and “fixed a-priori scope” are withdrawn as statements of
current authority; they describe only the proposed scope if it is later expressly authorized.

Gate A0 (recorded role-holder assignments) is only an initial prerequisite, not sufficient to
unblock implementation, validator acceptance, or C4. Before preparation, the designated authority
must record actual named roles **and** explicitly authorize the exact write paths and any permitted
additional paths. Then the remaining prerequisites still apply: authorized preparation; complete
positive, negative, missing-path, access-error, date, exact-byte/addendum, duplicate/misplaced,
section/decision, and unrelated-substring fixtures; retained commands, tool/version or hashes,
inputs, outputs and exit statuses; independent review; any necessary controlling-plan amendment
and acceptance-rule reconciliation; and acceptance by the named C4 decision authority. Other C4
gates remain independently required. The validator and C4 gates remain **BLOCKED** absent the
complete applicable records and evidence.

The original draft's comparison table is internally contradictory and must not be relied on:

- Route 2 says “2 authorized paths” although its prose says the paths are proposals awaiting
  authorization.
- It says its current blocker is “A0” alone, omitting path authorization, preparation/fixture
  evidence, independent review, acceptance, and the plan amendment.
- Route 1 says “none beyond A0,” which similarly collapses its remaining work into the initial
  assignment gate.

These are defects in the draft's reporting, not evidence that authorization or preparation has
occurred. The table should be corrected to call paths “proposed, not yet authorized,” and to show
the complete remaining gates for each route. Route 2 also needs a controlling-plan amendment to
replace the approved checklist's embedded-validator reference; merely creating the standalone
files would not change the acceptance requirement.

## 3. Input identity: HEAD is not a byte freeze

The draft's description of `plans/phase-plan.md` and
`plans/stale-claims-recheck.md` as byte-exact “at the capture HEAD” is not supported by HEAD alone.
HEAD identifies committed content; it does not identify uncommitted working-tree bytes or dirty
state in a shared worktree. Hashes are required for the actual bytes read and used, not merely
inferred from the commit identifier.

For every preparation, fixture, review, and acceptance run, the evidence record must bind:

- full repository HEAD and branch, plus the relevant working-tree/index state (including dirty
  status and any relevant staged or untracked inputs);
- path, byte length, and SHA-256 of each actual input file read, including the two named C4 inputs,
  controlling checklist/plan text, authorization decision, validator, and fixture/test files;
- the exact validator and fixture bytes used for that run, preserved as immutable evidence or an
  equivalent content-addressed capture, along with command, environment/tool version, stdout,
  stderr, and exit status.

Re-run the affected preparation, fixture, independent review, and acceptance checks whenever a
relevant input, validator, authorization, fixture, test, controlling plan, or acceptance rule
changes. A later HEAD or matching HEAD identifier does not substitute for confirming captured
working-tree bytes.

At this verification's own filesystem capture (`2026-12-17T11:49:13Z`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`), the relevant source identities were:

| Input | Filesystem state at capture | SHA-256 |
|---|---|---|
| `plans/phase6-c4-validator-route-draft-s24.md` | tracked, 6,038 bytes | `7df94d9f0b10dd9d45689145d3c2a0cc8fc8f91aec3b99f873789817bb01ff2f` |
| `plans/work-p6-c4-validator-options-s24.md` | tracked, 1,063 bytes | `797db1f6817b3c9baac9f89c811dd048e29b899a6d21ff55dafcc62ecd6c5276` |
| `plans/work-p6-c4-consolidated-fix2-s24.md` | untracked, 24,091 bytes | `83681699eeb93f8c0a0c981849496d95af3f6ac82af62a794b53adec5b84f360` |
| `plans/work-p6-c4-consolidated-fix-s24.md` | tracked, 20,228 bytes | `666c9cf1f7252fa7fe2934db4e78c0cc9fb5254a604513935289e93feeff7c89` |
| `plans/phase6-c4-execution-checklist-fix-s24.md` | tracked, 18,034 bytes | `e7ade60d3552d350b7aeab06d8595f7b507d4dafbbdfb8db5f6bc03a8897d8f2` |
| `plans/phase6-c4-execution-checklist-rewrite-fix3-s24.md` | tracked, 15,250 bytes | `b16ce472a8cb5332114b757b921028d39a757ea07cb6969cf0738289af9e2fac` |

These are hashes at this report's read time, not proof of the bytes used by earlier runs. The
authorization record, exact fixture bytes, and accepted validator artifact were not located; no
frozen run-input bundle or acceptance evidence is established by this audit.

## 4. Time-bounded source reconciliation and current status

The original verifier's “Confirmed Absent” statement about
`plans/work-p6-c4-consolidated-fix2-s24.md` can only describe its stated 10:31 capture. It must not
be presented as current. The file now exists as an untracked 177-line planning note, created after
that capture. Its contents revise the prior consolidated plan to a corrected-validator-only
acceptance route. This is later planning context and a source-drift fact, **not** authorization:
it has no located review, does not assign actual role-holders or grant write scope, and does not
provide a validator, fixtures, test results, or acceptance record.

The initial approved checklist contains an embedded validator, but the present Route 2 standalone
paths do not exist. No relevant validator-specific authorization record or Route 2 path was found
in this read-only check. Therefore A0 and all later preparation/review/acceptance gates remain
unproven; the C4 validator gate remains **BLOCKED**. No route, path, role, or acceptance-rule
substitution is authorized by this verification.

## Disposition

All four review findings are addressed: Route 3 authority is corrected; proposed Route 2 paths and
the insufficiency of A0 are explicit; the table contradictions are identified; frozen inputs are
defined by captured working-tree bytes and dirty state rather than HEAD alone; and the missing
source claim is time-bounded and reconciled with the later unreviewed consolidated-fix2 note.
Nothing here clears the original route draft for execution or unblocks C4.
