# Review — P5 C7 status fix3 (s25)

**Verdict: APPROVED**

Reviewed `plans/work-p5-c7-status-fix3-s25.md` (SHA-256
`8fb21a3b337ff45268e1d9760b2ca7077763f0098e9b8db4c4c9b6da7053f2c0`) read-only against all three
required changes in `plans/review-work-p5-c7-status-fix-s25.md`, the evidence, Git history, both
snapshots, live test/gate code, and cited reviews/status tables at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Required changes resolved

1. **Source provenance corrected.** Fresh `git diff --name-status 64fae9b e1b9066` returns **3,047**
   paths, including the three named Rust sources, `tests/_parity_native.py`, and the one-line
   `import hashlib` removal from `tests/test_codec_determinism.py`; `64fae9b` is 30 commits behind and
   an ancestor. The snapshot table reproduces exactly: helper and determinism files are identical,
   while `lib.rs`, `multichannel.rs`, and the native `.so` differ with the stated sizes/hashes. Fix3
   correctly labels these commit/snapshot observations and leaves the 06:51Z run-time inputs unproven.
2. **Native-required semantics corrected.** The artifact's command includes both `USE_RUST=0` and
   `PARITY_REQUIRE=1`. Live matrix/determinism code calls `require_native()` and compares native
   MC3M/zlib/RS/CRC/ECC/encode outputs at the cited locations. The helper makes required-but-missing
   native a hard `NativeExtensionRequired` failure. The revised text accurately limits the result to
   the recorded Python-leg/native-comparison run and withdraws general “without Rust” fallback proof.
3. **Approval/rerun conclusions corrected.** The narrow mapping review's APPROVED scope, explicit
   non-approval of C7, and 04:26:37Z timestamp match. G8 at `work-p5-exit-table-s26.md:231–240` says
   rerun **“if a fresh stamp is wanted”**, not unconditionally; line 73 separately records the local
   PASS, narrow review, and no rerun. Fix3's bounded, time-scoped review claim and open questions do
   not invent a mandatory closure route or global uniqueness.

The underlying evidence also reproduces: 16 lines, 1,256 B, SHA-256 `7cf06505…ca58`, the exact command,
`16 passed in 14.72s`, and exit 0. The report properly carries that run forward without claiming fresh
validation at `e1b9066` or criterion-level approval. No required changes.

No source, evidence, plan input, or Git state was modified; no test, build, or benchmark was run. This
review file is the only file written.
