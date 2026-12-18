# Review — P5 INDEX C14 row (s26)

**Verdict: CHANGES_REQUESTED**

## Required changes

1. **Resolve the evidence-header contradiction and revise the row-level verdict.** The report's top line says row 14 matches on presence, but §3 marks its “Proper evidence header” claim ⚠️ and §4/M2 says the INDEX's row-24 wording and “not a text header but sufficient” warning at line 69 cannot both stand. The INDEX defines PRESENT as “file on disk with proper evidence header” (line 7); the evidence-plan base convention requires the exact command, tool version, host OS and UTC timestamp at the start of every evidence file (lines 73–75). The live C14 JSON has none of those runtime fields (it has descriptive invocation strings, fixture paths, checks and verdicts). Therefore, do not conclude the row matches on presence without an authoritative, explicit exception making this JSON format sufficient under the stated convention. Either correct the row/status (e.g. PARTIAL and an accurate header note) or cite the governing exception and reconcile the row with the line-69 warning. Update the report's bottom-line “row matches” statement and M2 accordingly; the current report identifies the defect but does not resolve its effect on the row's PRESENT claim.

## Verified

- INDEX row 24 matches the quoted wording. The current evidence file is 9,403 bytes, SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`, tracked, clean, committed in `dfdef82`; the three cited snapshot copies are byte-identical.
- JSON parses with the five stated top-level keys, four fixture entries and `overall: PASS`; it records the expected six value checks plus an extra “no flat decode_errors_total” check, with re-aggregation in a separate object. The criterion requires six value checks and one exact re-aggregation equality, so the report's M3 distinction is substantially accurate and is not by itself a row mismatch.
- The CLI record states `has_aggregate_subcommand: false` and lists the ten expected options. Criterion 14 text specifies no `aggregate` subcommand and requires the seven checks; the prior approved consistency review and identity report corroborate the fixture/check facts.
- The broader `INDEX.md:5` tracked-state inventory is stale (it says only two files committed / C14 untracked, while C14 is tracked and the evidence tree has 2,310 tracked paths). This is an INDEX-wide defect, not a false assertion in row 14 itself. The JSON has 275 LF characters and 276 `splitlines()` records; report §2's “9,403 B / 275 lines” agrees with `wc -l` convention but should distinguish physical LF count from content-line count if used as an identity citation.
- `memdio search` failed because the memory database was locked; review continued.

Only this review file was written.
