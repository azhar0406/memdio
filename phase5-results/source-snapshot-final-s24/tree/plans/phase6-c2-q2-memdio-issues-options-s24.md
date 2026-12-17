Keep-Root Option Implementation Checklist (Q2):
1. Exact Files/Lines: memdio-issues.md is at the root. References are scattered across 15 files, with 75 total references across the project.
2. CRC Item Handling: Not explicitly mentioned in the read-only audit plans. CRC handling details are not present in the provided reference audit documentation.
3. Risks: Main risk is requiring updates across ~75 references if Option B (Archive) is chosen, not if Option A (Keep Root) is chosen. Keeping it at root avoids immediate refactoring cost.
Decision: Keep at root (Option A) for minimal immediate disruption, pending further review of CRC handling.