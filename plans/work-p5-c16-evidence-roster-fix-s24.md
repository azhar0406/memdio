# P5 C16 Evidence Roster — Fix (s24)

**Task:** correct the three required changes in
`plans/review-work-p5-c16-evidence-roster-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c16-evidence-roster-s24.md`.

**Mode:** Read-only forward correction. This note changes no source, evidence, decision, ledger, or
Git state; no tests, builds, benchmarks, or network actions were performed. It corrects the
roster's claims without deciding criterion 16 or authorizing a deviation.

**Capture boundary:** the roster's 09:57:51Z census is a historical, mtime-filtered 32-file
inventory; its stated 254,017 bytes and 3,715 split lines reproduce only for that capture rule and
are not an atomic snapshot. This correction uses content-based review discovery and labels
unsearched/ambiguous coverage as unknown; it does not claim an exhaustive tracked-path census.

## RC1 — Review coverage and version binding

### Corrected evidence method

The original roster's matching rule—`plans/review-<name>.md`, with a missing conventional filename
treated as “none”—is insufficient. A missing conventionally named review proves only that no file
with that exact path was found. It does **not** establish that the target was never reviewed, that
an indirect review does not exist, or that its version was not reviewed under another report name.

For each target below, separate:

1. **Directly named review:** a review whose `Reviewed:` line names that exact artifact (when
   present).
2. **Content-based coverage:** other review reports that discuss or quote the target's distinctive
   content. This is supporting coverage, not automatically a direct verdict on that target.
3. **Verdict and version identity:** record the review's stated verdict separately from whether the
   reviewed bytes are demonstrably identical to the current file. Do not infer byte identity from
   a title, basename, conventionally expected filename, or matching topic.

Unless the review identifies a hash, precise byte count/line count, or reviewable commit/blob and
those identifiers are checked, report **version binding unknown**. A separate review can examine
the same evidence without approving a roster entry or a later artifact version.

### Concrete review coverage corrections

- **Primary evidence was reviewed despite truncation.**
  `plans/review-p5-final-evidence-citation-check-s24.md:7` directly identifies
  `phase5-results/c16-divergence-review.md` and confirms that the primary review ends mid-D5, lacks
  completed D5 analysis/verdict, and has contradictory D1/D4 headings. The roster's
  `:131` statement “cannot be ‘reviewed’ while truncated” is false. Correct state: the primary
  evidence has been examined by that review, but it is incomplete; review coverage does not make
  it complete or establish C16 PASS. The citation-check review itself is **CHANGES_REQUESTED**
  (`plans/review-p5-final-evidence-citation-check-s24.md:3`), so it is not an approval of the
  evidence.
- **Options review is about a different reported version count.**
  `plans/review-p5-c16-decision-options-s24.md:4` says it reviewed
  `plans/work-p5-c16-decision-options-s24.md` at **134 lines**. The current file has **206** lines.
  The review's textual statements can be attributed to its 134-line reviewed artifact, but not
  unqualifiedly to the present 206-line file. The review may still be relevant to unchanged
  portions; establish byte-level or line-level continuity before claiming coverage of current
  sections.
- **Truncation audit review is about a different reported version count.**
  `plans/review-p5-c16-truncation-audit-s24.md:4` says it reviewed
  `plans/work-p5-c16-truncation-audit-s24.md` at **123 lines**. The current file has **141** lines.
  Attribute the APPROVED verdict to the reviewed 123-line artifact only. It confirms the quoted
  truncation facts in its review, but must not be reported as approval of every byte/claim in the
  141-line current file without version comparison.
- **Do not infer “16 work files unreviewed” from missing matching filenames.** The roster's
  §4.2 and §4.1 counts use exact names and a limited matching convention. Mark each such case
  “no direct conventional review located; indirect/content review not yet exhaustively assessed”
  unless a content-based search establishes more. Conversely, content mention alone does not
  turn a review into a direct approval of the target.
- **Review verdict inventory needs scope labels.** “Three APPROVED and five CHANGES_REQUESTED”
  describes the eight review files enumerated at that capture, not all C16-related reports, all
  target documents, or C16 status. The three approvals are approvals of method/plan artifacts; the
  reviewed reports themselves keep C16 open. Keep count, target, version, and substantive criterion
  status distinct.

### Primary evidence identity

At the roster's capture the primary `phase5-results/c16-divergence-review.md` was 15,496 bytes,
244 split lines and SHA-256
`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`; it terminates at the
unfinished D5 source reference (`#[`). Its byte-identical files are exactly **four files total**:

1. primary: `phase5-results/c16-divergence-review.md`;
2. snapshot copy: `phase5-results/source-snapshot-s24/tree/phase5-results/c16-divergence-review.md`;
3. snapshot copy: `phase5-results/source-snapshot-final-s24/tree/phase5-results/c16-divergence-review.md`;
4. nested snapshot copy: `phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/c16-divergence-review.md`.

Thus there are **three snapshot copies plus the primary**, not four snapshot copies in addition
to the primary. The hash equality records identity at the comparison time; it does not imply the
copies are separately authored reviews or separately reviewed evidence.

## RC2 — Blocker governance and source attribution

### Preserve remedy neutrality; remove universal G1/G2 gates

The roster's G1 (`:168`) incorrectly treats choosing between a fix and an exception as a universal
prerequisite; G2 (`:169`) incorrectly makes a missing exception entry a universal blocker. Both
lean on the unreviewed `plans/work-p5-c16-evidence-sync-s24.md`, which repeats the rejected
pre-authorized E6 prescription (“D3 approved entry … blocks C16,” sync `:18,22,25–27`). Do not use
that sync note as an authoritative criterion interpretation or convert its proposed E6 into a
requirement.

The governing evidence is the **APPROVED** completion-plan review and its three distinct paths:

- `plans/work-p5-c16-completion-plan-s24.md:184–207` keeps C16 **PENDING** and does not choose or
  pre-authorize an exception.
- `:194–204` distinguishes: (1) corrective parity fix plus verification; (2) a reviewed finding
  of no divergence; or (3) a **separately user-approved** exception, which then requires an
  approved `decisions.md` entry plus Phase 5 evidence.
- The exception entry is required **only on path 3**. No user choice between a fix and an
  exception is a universal gate: a corrective fix or reviewed no-divergence finding remains a
  distinct route. Do not say the exception is selected, approved, or required absent that choice.

Accordingly, replace the roster's G1/G2 framing with neutral wording:

> C16 remains pending because the substantive evidence is incomplete/unresolved. If the authorized
> disposition is an exception, that route requires explicit user approval and a corresponding
> `decisions.md` entry plus Phase 5 evidence. The exception record is not a prerequisite to the
> corrective-fix or reviewed-no-divergence routes, and no exception is pre-authorized.

This does not mean the criterion is satisfied: the approved completion plan leaves D3/D5 unresolved
and C16 pending (`:186–207`).

### Qualify D3-ECC and keep D3 corrupt-block analysis separate

The roster's B2 (`:159`) overstates the installed-pair probe as a source-attributed, universal
fallback/native defect. The ECC matrix's own provenance (`plans/work-p5-c16-ecc-test-matrix-s24.md:
18–23`) identifies the installed native `.so` hash and mtime, the fallback interpreter/module, and
source commit `dfdef82e`, but does not establish that the loaded native binary was built from that
exact source state. Describe the result as an **installed Python/native pair observation** with
unresolved source-matched native-build provenance. Do not assert attribution to a particular
shipped source version without that binding.

Also distinguish:

- **D3-ECC valid-codeword probe:** the installed pair's observed 37-byte output-length difference
  documented in `plans/work-p5-c16-ecc-test-matrix-s24.md:40` onward; it is not the same question as
  the corrupt partial-block caller behavior.
- **D3 corrupt-block decision boundary:** unresolved caller/CRC/ECC behavior, as the approved
  completion plan says at `:113–122` and decision options at
  `plans/work-p5-c16-decision-options-s24.md:126–152`. Do not merge the two into one proven
  source-level mismatch or claim one probe resolves both.

### Do not call blockers independently established when their findings were not re-run

The original roster §6 (`:197–200`) expressly says B2, B4 and B5 findings were quoted, not re-run.
Therefore its §5 “five substantive blockers” and G1/G2 are not all independently established by
that roster. Label quoted findings as **reported in named source; not independently revalidated by
the roster**, and separately identify which supported facts the roster itself measured (file bytes,
hashes, review text). Preserve C16=PENDING as the completion-plan disposition, not as a new
technical verdict produced by the roster.

## RC3 — File-specific status and provenance corrections

### ECC matrix status

`plans/work-p5-c16-ecc-test-matrix-s24.md:1–7` calls itself a “Draft Read-Only Test Matrix” and
states **“DRAFT — read-only; no code edits.”** It does **not** say it is “BLOCKED pending D3
decisions.md entry.” The roster table at `:83` incorrectly attributes that blocked status. Quote
the file's own status exactly: **DRAFT/read-only**. Separately report that it proposes E6 at
`:143`, which is a proposal in an unreviewed draft, not approved governance, not an issued user
ruling, and not proof that a D3 exception is mandatory.

### Exact matching copies and timestamp provenance

- Fix roster `:158`'s “4 byte-identical copies exist in `source-snapshot-s24/` and
  `source-snapshot-final-s24/` (nested twice)” to **four identical files total: primary + three
  snapshot copies**, enumerated in §1 above.
- The roster's 09:57:51Z mtime filter (`:8–13`) is a capture-time selection rule, not file
  authorship or an atomic repository snapshot. Retain the review's caution that file mtimes can
  drift and the tree changed concurrently; do not generalize the 32-file tally to a repo-wide or
  current census.
- Exact support for file state: primary evidence path, size, line count, mtime and hash are the
  roster's `:70`; the ECC matrix's self-status and proposal are matrix `:1–7,143`; copy list and
  equality are roster `:158,172`. Cite each claim to its actual file/line. Do not say “four
  snapshot-tree copies” or cite a bare file count without the primary-vs-copy split.

### E2/H8 source attribution

The roster §5.3 (`:176–188`) observes the FFT butterfly's `ang.cos()` / `ang.sin()` at
`memdio-rs/src/dsp.rs:174–175` and suggests this partly validates the historical E2/H8 claim. That
is not evidence for **encode-side signal generation**: the unrelated FFT twiddle path does not
establish or partly validate the H8 claim. The approved completion plan says the exception ledger's
E2 “H8 has not landed” text is stale because the shared polynomial is present in live Rust and
Python sources (`plans/work-p5-c16-completion-plan-s24.md:245–247,276–277`), but stale historical
wording alone does not establish E2 closure or overall C16 PASS.

If restating H8, cite the actual encode-side implementation from the approved completion review:
`memdio-rs/src/dsp.rs:109` (`sincos_poly` and `poly_sin`/`poly_cos`) and
`memdio_rs/__init__.py:220` (`_sincos_poly`); verify the checked-out source/version before
reusing those historical line anchors. Keep E2 ledger reconciliation separate from D3/D5
criterion disposition.

## Corrected conclusion

The roster is a useful **capture-time inventory**, but its direct-review counts, G1/G2 governance,
ECC matrix status, ECC source attribution, and snapshot-copy wording must be corrected as above.
The approved completion plan keeps C16 **PENDING**; it does not make an exception the only route,
and the sync note's E6 prescription is not an authority. The primary manual review exists and has
been independently examined, yet remains truncated/incomplete. This correction does not upgrade
any unreviewed file, approve the ECC matrix, select a resolution, or declare C16 PASS.

**Read-only close:** only this correction note was written. No source/evidence/decision/ledger or
primary review was modified; no Git mutation, test, build, benchmark, or network action was taken.
