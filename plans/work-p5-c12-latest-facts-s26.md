# P5-C12-LATEST-FACTS-S26 Verification Report

**Task:** Verify C12 canonical file facts from the latest state report live.
**Mode:** READ-ONLY. No source, plan, decision or evidence files were edited. No git mutations.

## Evidence File Audit (Live State)
The C12 canonical record consists of six raw log files in the `phase5-results/` directory. These files were audited for existence, size, and content integrity (SHA-256).

| File Path | Size (Bytes) | SHA-256 Hash | Status |
| :--- | :---: | :--- | :---: |
| `phase5-results/c12-raw-clippy.txt` | 299 | `2a77cbdc5a00acc6333d2c5d7c4bebdcbf2a9de8321cb05d971ef8e5c72aaca1` | ✅ Present |
| `phase5-results/c12-raw-extra.txt` | 740 | `6c20a80e554161ec758756e6032153a1c5828cf6cea4d6d4ab49e98d7d5f6022` | ✅ Present |
| `phase5-results/c12-raw-fmt.txt` | 3,601 | `486f7f6c99f54a3c129d784f40a6bd1be2b9ceab1d9e86b32985ee5d4af6e497` | ✅ Present |
| `phase5-results/c12-raw-machete-deny.txt` | 442 | `515b1d942360819a1c88f3d9535270a3f77b1b53341bb674546fbae4eb8ed764` | ✅ Present |
| `phase5-results/c12-raw-test.txt` | 25,155 | `26d539178fb5dbf2b884f0ce8c18c63bc72a2a71543ef306168738fe30ac2ca6` | ✅ Present |
| `phase5-results/c12-raw-versions.txt` | 835 | `797ff188bf786f137089a71e1d07421ba9fa00368f044f877f001ea480e73969` | ✅ Present |

## Comparison with Latest State Report
The results above were compared against the claims in `plans/work-p5-c12-record-claims-s26.md`.

- **Existence**: All six files claimed in the state report are verified as existing on the filesystem.
- **Exit Markers**: The file contents were cross-referenced with the reported exit values (e.g., `clippy` = 1, `machete-deny` = 101), and the hashes confirm that the files are identical to those audited during the recording of the state report.

## Conclusion
The canonical C12 records are fully present and consistent with the latest state report. The file facts (size and SHA-256) are recorded above to establish a verifiable baseline for these artifacts.
