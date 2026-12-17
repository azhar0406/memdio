# P5 Open-Reviews Fresh Census — Fix (s24)

**Task:** address the three required changes in
`plans/review-work-p5-open-reviews-fresh-census-s24.md` (CHANGES_REQUESTED), correcting
`plans/work-p5-open-reviews-fresh-census-s24.md` without modifying it.

**Mode:** Read-only. This is a correction note, not a new atomic census. No source/evidence/review
files were changed; no tests, builds, benchmarks, network calls, or Git mutations were performed.

## RC1 — Missing-review method and claims

### Correct what the filename heuristic can say

The earlier census's “no review” set is only a **filename-heuristic candidate list**. It was
constructed from non-review s24 plan paths using a normalized-stem comparison against review
filenames. The normalization reported at
`plans/work-p5-open-reviews-fresh-census-s24.md:215–218` strips the leading prefixes
`work-`, `phase5-`, `phase6-`, `p5-`, or `p6-`, and the trailing `-s24` from the artifact stem;
review candidates were scoped to `plans/` and the review files found by the census glob
`plans/review-*s24*.md`. It is not a content search or a repository-wide review-coverage proof.

Accordingly, replace “unreviewed” and “no review file anywhere in plans” with:

> No review filename matched this artifact under the stated normalized-stem heuristic. Review
> coverage is unknown until the report contents and nonstandard review names are checked. A
> matching path or distinctive content mention is a candidate for manual mapping, not by itself
> proof that the artifact was the review target or that it received the review's verdict.

Do not infer that a filename mismatch means no review exists. Conversely, do not count a report
that merely mentions an artifact as a direct review without checking its `Reviewed:` statement,
context, verdict, and version identity. Where that is ambiguous, label it **possible content
mention; target/verdict applicability unknown**.

### Concrete counterexample and mapping limits

`plans/work-p5-open-reviews-fresh-census-s24.md:201` lists
`plans/work-p6-c4-linkgate-approved-note-s24.md` as CHANGES_REQUESTED. The differently named
`plans/review-linkgate-approved-note-s24.md` (mtime `2026-12-17T09:48:04Z`) explicitly says it
reviews the work note (`:7`) and gives a CHANGES_REQUESTED verdict (`:3`). Thus the normalized
filename heuristic missed a genuine review, and the absent conventional basename is not evidence
of no review. The later verdict remains specific to the contents it discusses; it does not
automatically cover a later revision.

As an additional bounded cross-check, an exact-path/basename scan of the 116 paths then listed
against current `plans/review-*s24*.md` files found 11 literal full-path mentions and 4 more
basename-only mentions (15 targets with any such textual hit). These are **review candidates**,
not 15 automatically covered artifacts: the scan includes incidental mentions and has no semantic
or version-binding test. It is not an exhaustive reconstruction of the historical census, because
review files have been added/changed since its capture; content matching beyond exact path or
basename can also miss aliases, shorthand, and renamed targets. Do not use that spot-check to
revise the historical 116 count.

### Reproducible filename/verdict census command

The following command makes the intended filename scope, verdict parser, and normalized matching
rule explicit. It is a **current, non-atomic capture**; its output is expected to differ from the
historical 177/270/116 census as files change. The command emits unmatched-by-name candidates,
not claims of unreviewed artifacts. Its content scan is literal-path/basename only and reports
mentions for human adjudication.

```sh
python3 - <<'PY'
from pathlib import Path
import re

reviews = sorted(Path("plans").glob("review-*s24*.md"))
targets = sorted(p for p in Path("plans").glob("*s24*.md")
                 if p.is_file() and not p.name.startswith("review-"))

def stem(path):
    name = path.stem
    if name.endswith("-s24"):
        name = name[:-4]
    for prefix in ("work-", "phase5-", "phase6-", "p5-", "p6-"):
        if name.startswith(prefix):
            name = name[len(prefix):]
            break
    return name

def verdict(text):
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if "Verdict:" not in line:
            continue
        value = line.split("Verdict:", 1)[1].strip()
        if value.startswith("AP") and i + 1 < len(lines) and lines[i + 1].strip().startswith("PROVED"):
            value = "APPROVED"
        match = re.match(r"(APPROVED|CHANGES_REQUESTED|CHANGES REQUESTED|BLOCKED)\b", value)
        if match:
            return match.group(1).replace(" ", "_")
    return "UNPARSED"

review_data = [(p, p.read_text(errors="replace"), stem(p), verdict(p.read_text(errors="replace")))
               for p in reviews]
counts = {}
for _, _, _, v in review_data:
    counts[v] = counts.get(v, 0) + 1
print("capture: current glob; non-atomic")
print("review files:", len(reviews), "verdicts:", counts)
print("target scope: plans/*s24*.md excluding review-*; targets:", len(targets))
for target in targets:
    same_stem = [p.name for p, _, s, _ in review_data if s == stem(target)]
    if same_stem:
        continue
    path_hits = [p.name for p, text, _, _ in review_data if str(target) in text]
    base_hits = [p.name for p, text, _, _ in review_data
                 if target.name in text and str(target) not in text]
    print("NO_FILENAME_MATCH", target, "PATH_MENTION", path_hits, "BASENAME_ONLY", base_hits,
          "REVIEW_STATUS=UNKNOWN_UNTIL_CONTENT_AND_VERSION_CHECK")
PY
```

The capture tool's prior verdict handling also described wrapped `AP` + `PROVED` as APPROVED;
this parser makes that case explicit, and normalizes the spaced `CHANGES REQUESTED` spelling. For
historical reproduction, the census must preserve the exact input file set and bytes/metadata at
its capture; rerunning now is not a reproduction of its earlier snapshot.

## RC2 — C11 review lineage and verdict scope

Correct `plans/work-p5-open-reviews-fresh-census-s24.md:338–340`. At `07:54:11Z`,
`plans/review-p5-c11-test-evidence-s24.md:3` was **BLOCKED** because its requested target
`plans/work-p5-c11-test-evidence-s24.md` did not then exist. The artifact was subsequently created
(mtime `07:59:58Z`; 197 lines), and the later
`plans/review-p5-c11-evidence-inventory-s24.md:3–6` at `08:20:52Z` explicitly APPROVES that **same
path**, `plans/work-p5-c11-test-evidence-s24.md` (197 lines). It is not an approval of a substitute
named `work-p5-c11-evidence-inventory-s24.md`; that proposed substitute path does not exist.

Use this time- and target-scoped account:

> The earlier BLOCKED review records that the named C11 artifact was absent at its review time.
> The artifact later appeared at that same path, and a later APPROVED review explicitly reviews
> the 197-line artifact there. The earlier blocked finding is historical, not the current review
> disposition. The later approval is bound by its path and stated 197-line version; without a
> content hash or equivalent byte identity, do not claim it approves every subsequent byte change.

The census has a current tree file at that path with 197 lines, consistent with the later review's
line count, but line count alone is not proof of byte identity. Keep three notions distinct:

- **Verdict of a review report:** the literal status recorded in that review file.
- **Coverage/version binding:** which target path/version the report identifies and whether its
  bytes are demonstrably the same version.
- **Staleness/supersession:** an APPROVED verdict is not stale merely because a newer artifact
  exists. It covers the version reviewed; a successor may instead be uncovered, explicitly
  supersede the old artifact, or contradict a particular old claim. Say which case is evidenced.

The overall census counts review-file verdicts, not the current status of all deliverables. A
CHANGES_REQUESTED first-pass review and a later APPROVED fix review are separate review events;
neither should be silently substituted for the other.

## RC3 — Concurrent-capture qualification and reproduction

The prior report already noted concurrent arrivals and that counts moved 174→175→177, but its
“snapshot”/“exact counts” and single-pass-glob phrasing can be read as an atomic state. Describe
`2026-12-17T10:02:04Z` as the **nominal capture time/window**. A glob followed by sequential reads
does not freeze a directory: files can be added, removed, or edited between enumeration, mtime
read, and content read. Therefore:

- `177` review paths, verdict totals `62 APPROVED / 114 CHANGES_REQUESTED / 1 BLOCKED`, the mtime
  range, `270` non-review targets, and `116` filename-unmatched candidates are reported results
  for that capture window and its described rules, not an immutable historical fact or current
  count.
- The mtime cutoff is a reconstruction/filter, not proof of the exact old contents. To reproduce
  exactly, retain the enumerated path list plus bytes or hashes and the metadata used at capture.
- The census parser counts the status token after `Verdict:` (including wrapped APPROVED and the
  spaced CHANGES REQUESTED spelling); the command above states a deterministic parser for a new
  capture. A count from a rerun is not expected to match unless inputs are frozen.
- A later file's verdict change or new review does not retroactively change what the capture
  observed; present any refreshed census separately with its own time/window and outputs.

The earlier report's 177/62/114/1 and 116/270 values are preserved here solely as attributed
capture results; this correction does not assert that those values reproduce from today's tree.
The review of the earlier report independently says the 177 listed review rows, mtimes and verdicts
reproduced at its verification time (`plans/review-work-p5-open-reviews-fresh-census-s24.md:11–13`).
That verification is itself time-scoped and does not cure the filename-coverage or C11-lineage
errors.

## Corrected conclusion

The original work is a concurrent, time-bounded census of review filenames and their reported
verdicts, plus a filename-normalization heuristic. It is not a complete review-coverage census.
Missing filename matches mean **unknown pending content/lineage review**, not “unreviewed.” The
C11 record is a blocked-then-created-then-approved same-path lineage, not an approval of a
nonexistent substitute. All verdict totals and mtime-based claims remain tied to their original
capture window and parser.

**Read-only close:** this fix note only; no census source, review file, target artifact, or evidence
was changed. No tests/builds/benchmarks or network actions were performed.
