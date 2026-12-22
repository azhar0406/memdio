# P5 C12 Documentation Link/Path Check — Fix (s24)

**Task:** correct the three required changes in
`plans/review-work-p5-c12-doc-link-check-s24.md` (CHANGES_REQUESTED) against
`plans/work-p5-c12-doc-link-check-s24.md`.

**Mode:** Read-only correction. No source, evidence, reviewed document, or Git state was changed;
no tests, builds, benchmarks, or network actions were performed.

## RC1 — Reproducible 22-document capture

### Capture boundary and unique input manifest

The original report's `2026-12-17T10:0xZ` is not a reproducible timestamp, and its scope statement
double-counts `work-p5-c12-final-check-s24.md`: that path is already included by
`plans/work-p5-c12-*.md`. The intended 22 distinct paths are enumerated below. This is the input
manifest used for the **corrective recheck at 2026-12-17T10:17:32Z UTC** (capture window begins
10:17:32Z and ends at 10:17:32Z for the path and link inventory checks). It is not a claim that
these exact files, bytes, or counts were the inputs to the earlier 10:0x report: the original
report did not preserve its manifest or exact time. A single-pass current glob/read is a
concurrent capture, not an atomic tree snapshot.

1. `plans/work-p5-c12-advisory-disposition-s23.md`
2. `plans/work-p5-c12-evidence-header-check-fix-s24.md`
3. `plans/work-p5-c12-evidence-header-check-fix2-s24.md`
4. `plans/work-p5-c12-evidence-header-check-s24.md`
5. `plans/work-p5-c12-evidence-review-s23.md`
6. `plans/work-p5-c12-final-check-s24.md`
7. `plans/work-p5-c12-final-prep-claim-check-s24.md`
8. `plans/work-p5-c12-final-review-prep-s24.md`
9. `plans/work-p5-c12-finish-s24.md`
10. `plans/work-p5-c12-lock-toolchain-crosscheck-s24.md`
11. `plans/work-p5-c12-loop-final-s23.md`
12. `plans/work-p5-c12-replayability-check-fix-s24.md`
13. `plans/work-p5-c12-replayability-check-s24.md`
14. `plans/work-p5-c12-run-citations-s24.md`
15. `plans/work-p5-c12-source-s23.md`
16. `plans/work-p5-c12-toolchain-fix-s24.md`
17. `plans/work-p5-c12-tools-s23.md`
18. `plans/work-p5-c12-versions-reconcile-fix-s24.md`
19. `plans/work-p5-c12-versions-reconcile-s24.md`
20. `plans/work-p5-versions-provenance-digest-s24.md`
21. `plans/work-p5-versions-provenance-digest-fix-s24.md`
22. `plans/review-versions-provenance-digest-s24.md`

All 22 listed paths existed at the corrective recheck; they are unique. The `work-p5-c12-*` glob
contributes the first 19 documents **except** the link-check report itself; the C12 final-check is
already among those glob matches. The final three provenance documents are supplemental paths,
not duplicates. The original report's input set cannot be recovered exactly from its prose. At the
time of this recheck, later additions matching the work glob included
`plans/work-p5-c12-approval-claims-check-s24.md`,
`plans/work-p5-c12-approvals-consolidation-s24.md`,
`plans/work-p5-c12-approvals-consolidation-fix-s24.md`,
`plans/work-p5-c12-finish-fix2-proposal-s24.md`, and
`plans/work-p5-c12-replayability-recheck-s24.md`; they are not silently folded into this
22-document corrective manifest. Any other C12-related file outside the stated manifest/glob,
including reviews other than the named provenance review, is outside its scope.

### Extraction and classification reproducibility

The former `369 / 271 / 86 / 12` totals are **not reproduced** by the old description. It does not
define a complete token grammar, deduplication key, an unambiguous split of “shorthand” versus
“flagged”, or per-reference output. Its categories also mix root resolution, contextual
resolution, and review status. Do not continue to cite them as exhaustive current counts.

For a new capture, use a path-and-line manifest: extract each backtick code span independently,
retain the exact `(source path, line, token)` occurrence, strip enclosing Markdown punctuation only
under an explicit documented rule, and deduplicate **only for target-resolution summaries**, not
for source occurrence counts. Keep actual Markdown link destinations in a separate stream and
never count fenced code, inline code, or a backticked path citation as a Markdown link. For
contextual path resolution, record the source document, the candidate base directory and rationale,
the normalized candidate target, existence/type, and ambiguous or unresolved result. Do not
silently search multiple unrelated directories until some path happens to exist.

No new numeric count of all path-like backticks is asserted here: deciding which code spans are
file paths rather than commands, package names, URL schemes, Rust symbols, version labels, or
illustrative shorthand requires a documented classifier. Instead, the reproducible results from
this corrective check are:

- **22** unique input documents in the enumerated manifest; none missing at the capture.
- **0 actual inline Markdown links** found outside fenced and inline code spans. The scan used
  Markdown link form `[label](destination)` and excluded image form `![alt](destination)`; it does
  not establish absence of reference-style links, HTML links, or links outside the manifest.
- **0 links were therefore resolution-tested.** This says nothing about whether backticked path
  citations resolve; those require contextual validation separately.
- The original 12 “flagged refs” were individually reconsidered below. They are not treated as 12
  Markdown links.

### Read-only reproduction command for the path/link checks

Run from repository root. It verifies the manifest is unique/present and counts Markdown inline
links only after removing fenced and inline code, preventing citations in backticks from being
misclassified. The command prints the new capture time and path results; it does **not** reproduce
the old 369/271/86/12 counts, for which the original classifier and exact input set were not
recorded.

```sh
python3 - <<'PY'
from datetime import datetime, timezone
from pathlib import Path
import re

paths = [
    "plans/work-p5-c12-advisory-disposition-s23.md",
    "plans/work-p5-c12-evidence-header-check-fix-s24.md",
    "plans/work-p5-c12-evidence-header-check-fix2-s24.md",
    "plans/work-p5-c12-evidence-header-check-s24.md",
    "plans/work-p5-c12-evidence-review-s23.md",
    "plans/work-p5-c12-final-check-s24.md",
    "plans/work-p5-c12-final-prep-claim-check-s24.md",
    "plans/work-p5-c12-final-review-prep-s24.md",
    "plans/work-p5-c12-finish-s24.md",
    "plans/work-p5-c12-lock-toolchain-crosscheck-s24.md",
    "plans/work-p5-c12-loop-final-s23.md",
    "plans/work-p5-c12-replayability-check-fix-s24.md",
    "plans/work-p5-c12-replayability-check-s24.md",
    "plans/work-p5-c12-run-citations-s24.md",
    "plans/work-p5-c12-source-s23.md",
    "plans/work-p5-c12-toolchain-fix-s24.md",
    "plans/work-p5-c12-tools-s23.md",
    "plans/work-p5-c12-versions-reconcile-fix-s24.md",
    "plans/work-p5-c12-versions-reconcile-s24.md",
    "plans/work-p5-versions-provenance-digest-s24.md",
    "plans/work-p5-versions-provenance-digest-fix-s24.md",
    "plans/review-versions-provenance-digest-s24.md",
]
print("capture_utc", datetime.now(timezone.utc).isoformat(timespec="seconds"))
print("manifest_count", len(paths), "unique", len(set(paths)))
missing = [p for p in paths if not Path(p).is_file()]
print("missing", missing)
link_count = 0
for name in paths:
    text = Path(name).read_text(errors="replace")
    text = re.sub(r"(?ms)^```.*?^```\s*", "", text)
    text = re.sub(r"(?<!`)`[^`\n]*`(?!`)", "", text)
    found = list(re.finditer(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)", text))
    link_count += len(found)
    for match in found:
        print("LINK", name, repr(match.group(1)), repr(match.group(2)))
print("inline_markdown_links_outside_code", link_count)
PY
```

For a future complete citation audit, extend this command to preserve each backtick's source line
and apply a published path-token grammar; do not infer an old count from the present tree.

## RC2 — Actual Markdown links versus cited paths

The original report's method scanned backticked tokens, which are code spans/citations, not
Markdown links. The corrective scan parsed inline `[label](destination)` syntax outside code spans
and fenced code for the 22 paths above. **None were found**, so there are no inline link targets to
resolve in this checked scope. Reference-style links (`[label][id]` plus definitions), raw HTML
anchors, autolinks, and material outside the manifest were not included; “no Markdown links” must
not be generalized beyond the syntax and document scope actually scanned.

Backticked path citations need a distinct resolution rule:

1. Resolve a full repository-relative path from the repository root as written.
2. Resolve a relative path from the source document's directory only when the text explicitly
   indicates a relative link/path or context (for example, “relative to
   `phase5-results/c12-raw-final-s24-fix2/`”).
3. For an explicitly stated abbreviation, resolve only against the named base and record the
   abbreviation expansion. Do not search a fallback list of unrelated directories and call a
   match valid merely because some file with that name exists elsewhere.
4. Keep `…`, braces, omitted prefixes, and trailing-slash directory references as **shorthand**;
   expand only when the document supplies a unique contextual base and range. Otherwise mark
   ambiguous/unresolved. Distinguish “exists” from being the correct capture/version.
5. For a negative citation, validate the exact absent path in the claimed base and separately
   validate any asserted alternative. Absence may be the intended result, not a dead link.

The prior 12 flagged items therefore divide as follows:

| Citation group | Contextual result | Qualification |
|---|---|---|
| `fix2/versions.txt`, `fix2/start_utc.txt`, `fix2/end_utc.txt` at `plans/work-p5-c12-evidence-header-check-fix2-s24.md:57–60` | The explicit base is `phase5-results/c12-raw-final-s24-fix2/`; all three files exist there. | Valid contextual citations to the 07:46 run; they are not links. `versions.txt` is bare version data without host/OS; see source `:57–60`, so presence alone is not provenance completeness. |
| `start/end_utc.txt` at the same report `:145` | The base refers to the stated raw-run directory context; separate `start_utc.txt` and `end_utc.txt` exist in the evidence directories. | Shorthand for two filenames. Resolve only if the intended run directory is named; otherwise ambiguous. |
| `fix2/deny.log`, `fix2/clippy.log`, `toolchain-fix/deny.log`, `toolchain-fix/pytest_native.log` at `plans/work-p5-c12-run-citations-s24.md:201–203` | In the explicitly named `phase5-results/c12-raw-final-s24-` run-family context, the expanded targets exist. | Directory-prefix shorthand; the filenames are verified, but the two deny logs are byte-identical and the two captures are different runs. Preserve their run identities, do not conflate them. |
| `memdio-rs/tests/test_native_python_byte_parity.py` at `plans/work-p5-c12-run-citations-s24.md:113–117,235` | This exact nested path is absent; `tests/test_native_python_byte_parity.py` at repository root exists. | This is an intentional negative diagnostic citation. It is not evidence of a broken Markdown link. The “no broken path” summary must still mention the separate broken recorded command below. |
| `-fix/versions.txt`, `-fix2/versions.txt` at `plans/work-p5-c12-versions-reconcile-fix-s24.md:28–29,88–112` | Context supplies `phase5-results/c12-raw-final-s24-` as prefix; both expanded files exist and are byte-identical in the stated evidence. | `-fix/versions.txt` mtime 07:45:19Z postdates its run window (07:43:32–07:44:14Z); its write/capture time and copy/backfill mechanism are unknown. Do not infer provenance from path existence or hash identity. |

Other cited paths are only “resolved” when a source/base and intended artifact are supported by
local context. The earlier broad fallback search across `phase5-results/`, `memdio-rs/`, `plans/`,
`tests/`, `memdio-rs/tests/`, `scripts/`, and `.github/workflows/` is not a sound validity rule;
remove any universal zero-dead-path conclusion based on it.

## RC3 — Preserve the actual 07:46 working-directory defect

The negative citation and the recorded command are two different facts:

- The **citation** `memdio-rs/tests/test_native_python_byte_parity.py` in
  `plans/work-p5-c12-run-citations-s24.md:113–117,235` intentionally demonstrates that no test
  file is present beneath `memdio-rs/tests/`; the actual Python test is at
  `tests/test_native_python_byte_parity.py` from repository root. This citation is correct as a
  defect report.
- The **recorded 07:46 command defect** is in `phase5-results/c12-rust-verification-loop.txt:53–60`:
  the header says all commands are “from memdio-rs/”, and the pytest command is
  `MEMDIO_PARITY_REQUIRE=1 ../.venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py`.
  With that working directory, the relative test argument resolves to the absent
  `memdio-rs/tests/test_native_python_byte_parity.py`, not the root-level test. The record does not
  establish that this step changed directory before running.
- The loop and `phase5-results/c12-raw-final-s24-fix2/results.tsv` record exit 0 for pytest at
  `07:46:10–07:46:11Z`, and the loop was generated at 07:46:29Z per
  `plans/work-p5-c12-evidence-header-check-fix2-s24.md:57–61`. Preserve this as a **recorded
  command/cwd inconsistency**, not proof of what filesystem path pytest actually opened. An exit
  code and a successful later run do not repair the earlier command's path contract.
- A distinct 07:47 capture records the root-relative pytest command with
  `pwd=/home/node/work/memdio` (`plans/work-p5-c12-evidence-header-check-fix2-s24.md:158–161`;
  details in `plans/work-p5-c12-run-citations-s24.md:152`). That is evidence for the later run
  only; do not use it to erase or backfill the 07:46 defect.

Thus the old summary “no broken Markdown links and no dead path citations” cannot stand as a
general statement. The scoped inline-link check found zero links, the deliberate negative citation
is valid, and the recorded 07:46 command has a separate working-directory defect. Presence of
evidence files or a later passing invocation is not successful replay of that defective command.

## Corrected conclusion

The old 369/271/86/12 backtick-derived totals are not reproducible from the method as written and
must be treated as withdrawn, not refreshed. This correction gives a 22-path unique manifest for a
new capture, a reproducible scoped inline-Markdown-link check (zero links; therefore no link
resolution results), and contextual findings for the previously flagged citations. It also
preserves the 07:46 cwd/pytest path defect while distinguishing it from the accurate negative
citation. Nothing here changes the recorded exits, evidence, or criterion status.

**Read-only close:** only this correction note was written. No original report, source, raw
evidence, test file, or Git state was modified; no tests/builds/benchmarks or network actions were
performed.
