# Review — P5 C16 crosscheck audit, s24

**Verdict: CHANGES_REQUESTED.** The mandatory-E6 warning, neutral resolution paths and most review corrections are accurate, but two attributions overstate the source documents.

## Required changes

1. **Correct the D4 historical claim** (`plans/work-p5-c16-crosscheck-audit-s24.md:24`). The primary review *claims* the silent substitution was pre-H8 and rescinds D4; `work-p5-c16-deviation-disposition-fix-s24.md:152–157` explicitly says the historical claim has not been independently grounded in a commit/blob. Attribute it as an unverified historical allegation, distinguish the current-path findings, and do not state the pre-H8 condition as established fact.
2. **Attribute the H8-not-landed statement to its actual source** (`:26`). The cited crosscheck `:64–74` reproduces E2 as OPEN but does not itself say “H8 has not landed”; that assertion is in `plans/phase5-exception-ledger.md:10,18`. Separate the crosscheck's stale OPEN reporting from the ledger's historical rationale, while retaining the distinction between symbol presence and verified parity/closure.

## Verified

The rejected crosscheck proposes a prefilled approved E6 and claims N2 approval; its review requests neutral paths and rejects unsupported D3/D5 conclusions. D2 corrected arithmetic, primary review truncation, and the companion-plan reference reproduce. C16 remains pending. Read-only: no source/evidence edits, Git mutation, tests or benchmarks.
