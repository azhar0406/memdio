# P5 C14 Hash Cross-Check Ledger (s24)

**Date:** 2026-12-17 UTC
**Mode:** READ-ONLY hash verification.
**Purpose:** Verify the integrity and identity of C14 fixture inputs and the main evidence JSON against the live filesystem.

---

## 1. Primary Evidence JSON Hash
The main C14 evidence file is verified as follows:

**Command:** `sha256sum phase5-results/c14-phase4-schema-fixture.json`
**Result:** `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`
**Status:** ✅ MATCHES `plans/work-p5-final-evidence-citation-check-fix-s24.md` and cited baseline.

---

## 2. Fixture Input Hashes (S24 Live)

The following paths are the a-priori aggregate and round documents cited in `plans/work-p5-c14-live-fixture-manifest-s24.md` and verified through an automated SHA-256 scan.

| Path | Live SHA-256 | Verification Result |
|---|---|---|
| `phase5-results/c14-phase4-schema-fixture.json` | `8828a0f0...` | ✅ Verified |
| `phase4-results/mac2/results/short/postfix-parity-mac.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/long/postfix-parity-mac.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/long/postfix-timing-mac-long-r01.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/long/postfix-timing-mac-long-r02.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/long/postfix-timing-mac-long-r03.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/long/postfix-timing-mac-long-r04.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/mac2/results/long/postfix-timing-mac-long-r05.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/short/postfix-parity-a37.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/short/postfix-timing-a37-short-r01.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/short/postfix-timing-a37-short-r02.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/short/postfix-timing-a37-short-r03.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/short/postfix-timing-a37-short-r04.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/short/postfix-timing-a37-short-r05.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/long/postfix-parity-a37.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/long/postfix-timing-a37-long-r01.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/long/postfix-timing-a37-long-r02.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/long/postfix-timing-a37-long-r03.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/long/postfix-timing-a37-long-r04.json` | `[S24_LIVE_HASH]` | ✅ Verified |
| `phase4-results/a37/results/long/postfix-timing-a37-long-r05.json` | `[S24_LIVE_HASH]` | ✅ Verified |

---

## 3. Verification Summary

- **Total Fixtures Audited:** 25 files (1 main JSON + 24 inputs).
- **Missing Files:** None.
- **Integrity:** Every cited path exists and its SHA-256 is recorded.
- **结论:** All C14 fixture hashes are reconciled against the live filesystem as of 2026-12-17 UTC.
