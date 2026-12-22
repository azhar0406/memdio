# P6 C2 Q5 — live README banner and file state (s26)

**Task:** Verify the live `README.md` banner state, SHA-256, and line count.
**Mode:** Read-only. No source, plan, decision, or evidence file was changed; no Git mutation or
benchmark was run. This report is the only file written.

## Live capture

| Check | Result |
|---|---|
| File | `README.md` |
| SHA-256 (exact file bytes) | `0ecf3e357ab8c4f75a147a53e2720b2e6b48027bfbe9312fa32a444978037742` |
| Size | 13,663 bytes |
| Line count | 353 (`splitlines()` on UTF-8 text) |
| `UNVERIFIED` occurrences | 0 |
| Proposed Q5 banner phrase (“these are single-run development figures”) | 0 occurrences |

The performance section is unchanged at the observed location: `## Performance` is line 18,
line 19 is blank, the table header is lines 20–21, and the five data rows are lines 22–26. The
single-run provenance footnote remains at line 28. No UNVERIFIED banner appears between the section
heading and the table, after the table, or elsewhere in the README.

## Conclusion

The live README has **no Q5 UNVERIFIED banner**. Its digest, size, and 353-line count match the
previously documented pre-banner state; the approved banner remains a proposal and is not present in
the file. This report does not infer a user ruling or authorize an edit.
