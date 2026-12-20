# P5-C14-FIXTURE-PATHS-Y-S26 Verification Report

**Task:** List fixture paths inside `c14-phase4-schema-fixture.json` live with line numbers.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.

## Fixture Path Extraction
The file `phase5-results/c14-phase4-schema-fixture.json` contains lists of paths to JSON files used for schema verification. These are located in `aggregate_path` and `round_docs` fields.

### 1. Mac2 Short Run
- **Aggregate Path (Line 23)**: `phase4-results/mac2/results/short/postfix-parity-mac.json`
- **Round Docs (Lines 25-29)**:
    - Line 25: `phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json`
    - Line 26: `phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json`
    - Line 27: `phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json`
    - Line 28: `phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json`
    - Line 29: `phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json`

### 2. Mac2 Long Run
- **Aggregate Path (Line 86)**: `phase4-results/mac2/results/long/postfix-parity-mac.json`
- **Round Docs (Lines 88-92)**:
    - Line 88: `phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json`
    - Line 89: `phase4-results/mac2/results/long/postfix-timing-mac-long-r02.json`
    - Line 90: `phase4-results/mac2/results/long/postfix-timing-mac-long-r03.json`
    - Line 91: `phase4-results/mac2/results/long/postfix-timing-mac-long-r04.json`
    - Line 92: `phase4-results/mac2/results/long/postfix-timing-mac-long-r05.json`

### 3. A37 Short Run
- **Aggregate Path (Line 149)**: `phase4-results/a37/results/short/postfix-parity-a37.json`
- **Round Docs (Lines 151-155)**:
    - Line 151: `phase4-results/a37/results/short/postfix-timing-a37-short-r01.json`
    - Line 152: `phase4-results/a37/results/short/postfix-timing-a37-short-r02.json`
    - Line 153: `phase4-results/a37/results/short/postfix-timing-a37-short-r03.json`
    - Line 154: `phase4-results/a37/results/short/postfix-timing-a37-short-r04.json`
    - Line 155: `phase4-results/a37/results/short/postfix-timing-a37-short-r05.json`

### 4. A37 Long Run
- **Aggregate Path (Line 212)**: `phase4-results/a37/results/long/postfix-parity-a37.json`
- **Round Docs (Lines 214-218)**:
    - Line 214: `phase4-results/a37/results/long/postfix-timing-a37-long-r01.json`
    - Line 215: `phase4-results/a37/results/long/postfix-timing-a37-long-r02.json`
    - Line 216: `phase4-results/a37/results/long/postfix-timing-a37-long-r03.json`
    - Line 217: `phase4-results/a37/results/long/postfix-timing-a37-long-r04.json`
    - Line 218: `phase4-results/a37/results/long/postfix-timing-a37-long-r05.json`

## Conclusion
The fixture paths in `phase5-results/c14-phase4-schema-fixture.json` have been listed with their corresponding line numbers. The file contains references to aggregate results and round-trip documents for two machines (mac2 and a37) across two workloads (short and long).
