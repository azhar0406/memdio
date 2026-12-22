# Review — P6-C1 relative-link baseline (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Record the scan scope, timestamp, and command result.** The baseline gives counts but no capture time, repository/HEAD, or exit status. Re-running the stated command at 2026-12-17T14:38:39Z returned exit 2, which is expected when broken links are present according to the checker contract. Include this so the baseline is reproducible and its nonzero exit is not ambiguous.

2. **Correct the scanned-file count.** The report claims 2,634 Markdown files; the live checker currently reports **3,001** scanned Markdown files. The other reported totals reproduce exactly: 890 relative targets, 531 OK, 0 WARN, and 359 FAIL. Update the count if this report is intended to represent the current live baseline, or provide a dated capture and retained output proving 2,634 was the count at its stated historical time. The report currently has no capture metadata, so its counts cannot be distinguished from a current claim.

## Verified

- `scripts/check_relative_links.py` is the checker named in the report; its human output labels scanned files, relative links, and OK/WARN/FAIL separately.
- The live rerun produced `Scanned 3001 Markdown files, 890 relative link(s).` and `OK=531 WARN=0 FAIL=359`; exit status was 2 because failures exist.
- The review was read-only; no source or evidence file was changed, and no benchmark was run.
