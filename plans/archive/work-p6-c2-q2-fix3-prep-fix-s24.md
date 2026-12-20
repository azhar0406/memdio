# P6 C2 Q2 Fix3 Review Prep — Correction (s24)

**Task:** correct the two required changes in
`plans/review-work-p6-c2-q2-fix3-prep-s24.md` (CHANGES_REQUESTED) against
`plans/work-p6-c2-q2-fix3-prep-s24.md`.

**Mode:** Read-only correction. No source, option, review or evidence file was changed; no Git
mutation, test, benchmark or network action was performed.

## RC1 — Qualify inbound-link parser results and require edge controls

### Correct interpretation of the reported zero

The prep's `0 inbound targets` is the number of targets **recognized by the described ad hoc
parser** in its two declared scans. It is not proof that the target has zero inbound Markdown
links. The original conclusion at `plans/work-p6-c2-q2-fix3-prep-s24.md:23,35–37,44` says the
parser “covers inline, reference, `href` and wiki targets” but omits meaningful syntax and
resolution forms; its only positive control is one ordinary inline Markdown link in
`decisions.md`. The parser's zero result should be restated as:

> At the recorded capture, this script found zero targets among the link forms and target
> resolutions it recognizes in the named tracked-`*.md` and filtered working-tree-`*.md` scopes.
> This is not a complete inbound-Markdown-target audit. The tested positive control demonstrates
> only one ordinary inline-link case. Unrecognized syntax or URL/path normalization can produce
> false negatives.

Do not use the parser's exit 0 as universal proof of no inbound references, or call RC2 closed on
that result alone. The separate repository `check_relative_links.py` is an outbound checker and
does not replace a complete inbound scan.

### Specific parser limits to disclose

The code printed in fix3's appendix (`plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md:294–347`)
has these limitations:

| Input form | Why the current parser can miss a real target | Required edge test / handling |
|---|---|---|
| Inline or reference destination with query, e.g. `memdio-issues.md?view=1` | `resolves_to_target` strips a fragment with `split("#", 1)` but leaves `?view=1`; filesystem resolution then does not equal `TARGET`. | Positive control: exact target plus query and fragment; parse URL components, distinguish path from query/fragment, and document which forms count as an inbound target. |
| URL-encoded path, e.g. `memdio%2Dissues.md` or encoded characters in a target name | The parser does no percent-decoding before resolution. | Positive control with percent-encoded basename/path; decode exactly once under a documented URL rule and reject/retain ambiguous encodings explicitly. |
| Repository-root-relative `/memdio-issues.md` or another root-relative target | It joins every destination to `src_file.parent`; leading slash is interpreted as filesystem-root absolute, not repository-root relative. | Positive control from a nested source; resolve leading-slash targets against the repository root if that syntax is in scope. |
| Markdown image `![alt](memdio-issues.md)` | `INLINE` begins `(?<!!)` and intentionally excludes the image marker. Images have destinations and may target the file. | Positive image control; scan image destinations separately from inline links and report kind. |
| Wiki path/alias form such as `[[folder/memdio-issues]]`, `[[memdio-issues.md|label]]`, or aliases with slash/extension | The wiki test accepts only the exact stripped strings `memdio-issues` and `memdio-issues.md`; it does not parse aliases, path components or alternate target spellings. | Positive controls for path, `.md`, alias (`|`), and any configured `[[alias->target]]` syntax; resolve target identity rather than comparing display text. |

Also test reference definitions, reference uses, angle-bracket destinations, escaped delimiters,
whitespace/title variants, uppercase/lowercase if filesystem semantics require it, HTML `href`
with query/encoding, and code/fence exclusion. For every parser rule include both a positive
control that must be recognized and a negative control that must not resolve to the target.
Maintain a control fixture containing all supported forms and assert the expected hit count per
kind. Record parser errors separately from “no match”; a zero count must not conceal parse
failure.

### Scope and resolution contract for a stronger check

Before any later reviewer treats an inbound result as comprehensive, specify and preserve:

1. The actual scan root and a fresh path inventory; identify tracked, untracked, ignored and
   excluded files separately. The previous parser's `rglob("*.md")` scope excluded `.git`,
   `node_modules` and dot-directories and included untracked drafts; it did not scan every
   Markdown-looking file or every repository path.
2. Which source forms count: Markdown inline links, images, reference definitions/usages, HTML
   links, wiki links/aliases, autolinks, and any repo-specific syntax. Do not claim forms not
   tested.
3. A repository-aware target resolver that handles relative paths, root-relative paths, query
   and fragment separation, URL decoding, normalization, case rules, symlinks, aliases, and
   extension/index conventions explicitly. Save each occurrence with source path/line, kind,
   raw destination, normalized target, resolved path and status.
4. Both positive and negative edge controls in each syntax category above, including paths with
   `?query`, `%XX` encodings, leading `/`, Markdown image destinations and wiki path/alias forms.
   Test more than the single ordinary inline link in `decisions.md`.
5. Report exact command/version, root, time, path-set identity and output. Label the result as
   “recognized targets under tested grammar” unless a parser/resolver with demonstrated full
   coverage supports a broader claim.

The prep's old `1002/233` tracked grep count is unrelated to this parser coverage: matching a text
token with `git grep` neither discovers nor resolves all inbound links.

## RC2 — Review provenance and grep-count scope

### The fix3 review predated the prep capture

`plans/review-phase6-c2-q2-memdio-issues-options-fix3-s24.md` was already present at
**08:54:40Z** (filesystem mtime) and has **APPROVED** at line 3. It explicitly reviews
`plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` at line 4. The fix3 prep identifies its
own capture as **09:54Z**, HEAD `6a8e587` (`plans/work-p6-c2-q2-fix3-prep-s24.md:5,15`). Thus the
APPROVED review existed before the prep's stated capture; it is not a review that appeared later.
Its verdict approves the **Q2 options fix3 artifact**, not the later prep report and not an
independent inbound-link audit.

For scope clarity:

- Fix3 options document: captured 08:20:43–08:22:02Z at HEAD `64fae9b`; review
  `review-phase6-c2-q2-memdio-issues-options-fix3-s24.md` APPROVED 08:54:40Z.
- Fix3 review-prep report: stated capture 09:54Z at HEAD `6a8e587`; the prep's own assessment is
  separate from the prior approval.
- Fix3-prep review: `review-work-p6-c2-q2-fix3-prep-s24.md`, verdict
  CHANGES_REQUESTED at line 3, identifies the two residuals addressed here.

Do not present the existence of the APPROVED fix3 review as evidence that the prep was reviewed
or that the link parser's scope is adequate.

### Relabel the 1,002/233 census

At the prep's 09:54Z capture, `git grep memdio-issues` reported **1,002 matching lines in 233
files among tracked paths searched in the working tree**. This is a tracked-path working-tree
search; it is neither a count over all working-tree files nor a HEAD-tree census. `git grep`
searches working-tree contents for tracked paths, so tracked paths can reflect uncommitted edits,
while untracked and ignored files are omitted. The count included non-Markdown paths, including
snapshot status/manifest files, and should not be described as 233 Markdown files.

The prep's own breakdown attributes those 1,002 lines to 508 in snapshot paths, 486 in live plan
files (94 files), and 8 in `status.md` (`:29`). The count is capture-time and command/scope
specific. The index/HEAD result must remain a separate query and separately time-labeled; do not
state “same as working tree, no diff” as a universal fact without the exact comparison scope and
output. The independent current recheck later in this session produced 1,120 lines in 247
tracked paths at HEAD `2f3bebbad5f9fc2877848d064a3a177c08becbc0`; this later value demonstrates
drift and must not overwrite the prep's historical 09:54 result.

## Corrected conclusion

Fix3 remains the APPROVED recommendation document with Q2 OPEN and no move/keep authorization.
The existing 09:54 prep's grep totals are historical counts over tracked working-tree paths,
including non-Markdown files. Its zero recognized parser hits are not proof of zero inbound
Markdown targets because query strings, URL-encoded paths, repo-root-relative targets, Markdown
images and wiki path/alias links are not adequately covered; the sole positive control tests only
one ordinary inline link. A broader conclusion requires the explicit grammar, resolver rules,
positive/negative edge controls and scoped occurrence inventory described above.

**Read-only close:** only this correction note was written. No source, Q2 option or review was
changed; no Git mutation, test, benchmark or network action was performed.
