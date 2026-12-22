# memdio issues log
## 2026-12-11 (session 4)
- Worker `8de604c6` reported `memdio decode 35087515` (prior E6 review record) fails with a **CRC mismatch**. New records encode/decode fine (`275d5431`, `26646fe3`). Possible corruption in that one stored object; not reproduced by the supervisor. No secrets involved.
- Not a blocker; flagged for a future store-integrity check.
## 2026-12-17 (session 26)
- Multiple workers reported `memdio decode` failing with CRC errors on stored records during task handoff (e.g., `e11d383d`, `5b7b0b83` notes: "Memo decode CRC-failed (not used)"). Reports continued; not a blocker for verification tasks. Flagged for store-integrity follow-up.
## 2026-12-18 (session 30)
- Many workers reported memdio encode failing/timeout with SQLite "database is locked" (da3db066, 2217a608, c7bea748, 9ed88568). No data loss: findings are in files and status.md; encode notes may be missing.
## 2026-12-18 (session 31)
- Supervisor `memdio encode` timed out (exit 124 after 25s) on the session-31 summary; no error text returned. Findings remain in status.md and files.
- 2026-12-19 (session 33)
- Reviewer `memdio encode` timed out after 60s (task tooling issue); non-secret review note later found via memdio search. No blocker.
- 2026-12-19 s38: memdio encode timed out at 60s with no output; continued without it.
- 2026-12-20 Session-39: `memdio encode` timed out after 60s with no memory ID; reviewer reported `memdio search` fails with "database is locked". Verdicts based on direct repo/command evidence.
- 2026-12-20 Session-40: reviewer 3913b128 reported memdio decode CRC mismatch and backgrounded encode during amendment r3 review; review continued without memdio (source of truth remains files).
- 2026-12-21 Session-42: reviewer 116082cb reported memdio encode failed (database locked) during release-readiness review; review unaffected. (Supervisor memdio encode earlier also risked lock; source of truth remains files.)
- 2026-12-21 Session-45: `memdio encode` failed with "database is locked"; continued without memory layer; status.md/files remain source of truth.
