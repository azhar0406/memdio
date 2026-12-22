# memdio issues log
## 2026-12-11 (session 4)
- Worker `8de604c6` reported `memdio decode 35087515` (prior E6 review record) fails with a **CRC mismatch**. New records encode/decode fine (`275d5431`, `26646fe3`). Possible corruption in that one stored object; not reproduced by the supervisor. No secrets involved.
- Not a blocker; flagged for a future store-integrity check.
