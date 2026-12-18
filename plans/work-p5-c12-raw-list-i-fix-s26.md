# P5-C12-RAW-LIST-I-FIX-S26 — Revised Verification Report

**Task:** List files under `phase5-results/c12-raw-final-s24` (specifically the canonical `fix2` run) with sizes and SHA-256 hashes.
**Mode:** READ-ONLY. No source edits, no git mutations, no benchmarks.
**Revised from:** `plans/work-p5-c12-raw-list-i-s26.md` per `plans/review-work-p5-c12-raw-list-i-s26.md` (1 change). All other size/hash facts are unchanged from the original report; only the `results.tsv` SHA-256 transcription was corrected.

## Canonical Raw Log Set Audit
The audit targeted the directory `phase5-results/c12-raw-final-s24-fix2/`, which serves as the log-trail for the canonical C12 record.

| File Name | Size (Bytes) | SHA-256 Hash |
| :--- | :---: | :--- |
| `clippy.log` | 137 | `278182eeee038983a485a2ab9e9de0c8931384c94b5677a70f236cf31d8ba5ba` |
| `deny.log` | 638 | `53558af9d3e6a55105a513e218cba691663bb1c7d6d8630dc86464f7ec2dabad` |
| `end_utc.txt` | 21 | `9e97e43641c6b1bd178deb97a856b5c75b76d73c529d5b711b54fbbfc4d8f719` |
| `fmt.log` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `input-hashes.txt` | 1,090 | `edfb510f3e986efa614b76f681be5e5a09eba1ef2310a9245b678ea8809acb0a` |
| `machete.log` | 139 | `17df39991aecc87a6a60263e0759e8e8d09559c2e7e27fa29219b7bbb7f15a64` |
| `maturin-develop.log` | 459 | `60e77b7d87c82695d54f59d9cdf8a7f80c412ae547c3c3222f90cb0becf1a6f4` |
| `native-provenance.txt` | 377 | `0f719d6a8e26ee63f97be8773a2fdf0ad085dbc2a8993f80e15106a643fd7873` |
| `pytest-native-parity.log` | 793 | `444934e358e28d6564a8c87d5c4632cc6af6d9f3204f57ed85606a9073763adc` |
| `results.tsv` | 352 | `283d66a7fe05a339e2efab7a31ccf88113bb830630ee4db069ce37468fadaf50` |
| `start_utc.txt` | 21 | `72994d59985be1e839452512f4acd97813e52be5146a59846c27f77f22bc4b41` |
| `test.log` | 6,549 | `4403629f26da4b71b9cd4fce5422ad64a4d7e40b0519b1fcb2e614aea110d306` |
| `versions.txt` | 195 | `9bfff425aa3c4b63d1b8d9f20b1d3b528e7497a6570e0309bec56ecd045879a0` |

## Correction note
Per review `plans/review-work-p5-c12-raw-list-i-s26.md`, the `results.tsv` SHA-256 shown in the original
report contained non-hex characters in the hex digest (and did not match the live file). The live digest
is `283d66a7fe05a339e2efab7a31ccf88113bb830630ee4db069ce37468fadaf50` (verified live by
`sha256sum` on `phase5-results/c12-raw-final-s24-fix2/results.tsv` at capture time). The table above
uses this correct value; the remaining 12 size/hash entries were re-verified live and are unchanged.

## Conclusion
A total of 13 files were identified in the canonical raw log directory `phase5-results/c12-raw-final-s24-fix2/`. All files and their respective identity markers (size and SHA-256) have been recorded.
