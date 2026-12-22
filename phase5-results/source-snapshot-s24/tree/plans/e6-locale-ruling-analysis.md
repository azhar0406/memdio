# E6 Locale Ruling Analysis — Advisory Document

**Date:** 2026-12-11
**Task:** Analyze D-001 options (a) vs (b) for Mac BOX 3.1(c) locale deviation in E5 preflight
**Mode:** ADVISORY ONLY — user decides. This document does not choose.

---

## Context Summary

### The Incident

Mac E5 preflight run 1 failed at BOX 3.1(c) with "unexpected ext/ entries: memdio_rs_native memdio_rs-0.1.0.dist-info". The ext/ content set was actually correct, but the macOS host-locale `sort` collation ordered `memdio_rs_native` before `memdio_rs-0.1.0.dist-info`, causing the byte-exact string comparison to fail.

Run 2 applied `LC_ALL=C sort` in that one pipeline and returned `rc 0`, achieving GREEN with 18/18 gated path MD5s PASS and pytest 32 passed.

**Source:** `decisions.md` L6-L11, `postfix-preflight-mac.txt` L4-L42

---

## Option (a): Accept run 2 (`LC_ALL=C sort`) as valid GREEN

### What This Option Proves

| What Is Proven | Evidence |
|----------------|----------|
| ext/ content set is correct on Mac | `postfix-preflight-mac.txt` L79-L82 shows "ok ext content discipline (.so 673432 B)" and "ok pure wheel has no .so" |
| All 18 frozen-source path MD5s match | `postfix-preflight-mac.txt` L61-L78 show 18 consecutive "ok md5" lines for every gated path |
| Native and pure wheel SHA256s match | `postfix-preflight-mac.txt` L79-L80 show wheel hash verification |
| No Python.framework/libpython dependency | `postfix-preflight-mac.txt` L88 confirms |
| 77 undefined Py symbols (as expected) | `postfix-prefight-mac.txt` L89 confirms exact count |
| Reedsolo hard dependency satisfied | `postfix-preflight-mac.txt` L91 shows "reedsolo ok 64" |
| Native activation + full MC3M symbols | `postfix-preflight-mac.txt` L93-L99 confirm backend loads correctly |
| Cross-language parity (11 test vectors) | `postfix-preflight-mac.txt` L101-L110 show all "True True True" parity rows |
| Semantic path integration (has_vector) | `postfix-preflight-mac.txt` L114-L115 shows successful semantic query |
| Pytest 32 passed | `postfix-preflight-mac.txt` L132 confirms |
| LC_ALL=C sort produces deterministic collation | POSIX standard; removes locale-specific ordering |

### What Remains Unproven

| What Is Not Proven by This Acceptance | Why |
|----------------------------------------|-----|
| Reproducible BOX 3.1(c) check under original locale | The check was modified; we don't know if the original locale would ever pass |
| Whether locale issues affect other hosts/platforms | Only tested on macOS; Linux (Agent37) may have different locale behavior |
| Whether locale issues affect other gates | BOX 3.1(c) is the only gate using `sort` on ext/ listings; other gates unaffected by locale |

### Cost and Risk

| Aspect | Cost/Risk |
|--------|-----------|
| Additional remote execution | Zero — both runs already executed; artifacts exist and are final |
| Time to completion | Immediate — E6 can start immediately upon user authorization |
| Defensibility gap | The byte-exact string comparison contract was modified mid-execution; purists may argue this invalidates the "frozen manifest" contract |
| Regulatory/audit risk | If future audits require strict adherence to the original check contract without modifications, this decision creates a traceable deviation |
| Technical correctness | The fix is technically correct (`LC_ALL=C` enforces deterministic ASCII ordering which matches the frozen manifest's expected order) |
| Risk of hidden locale bugs | Low — the fix is targeted to the specific pipeline that failed; no other gates use locale-sensitive operations |

### Defensibility

**Strong Arguments For:**
1. Content correctness is preserved: The ext/ directory contained exactly the two expected items (`memdio_rs_native` module and `memdio_rs-0.1.0.dist-info` package metadata). No extra or missing files.
2. The fix is minimal and targeted: Adding `LC_ALL=C` only affects the `sort` in BOX 3.1(c); no other checks were modified.
3. POSIX standard practice: `LC_ALL=C` is the canonical way to achieve deterministic sorting in shell pipelines across different locales.
4. The original check was fundamentally flawed: The check compares sorted ext/ entries against a frozen string. If the host locale produces a different collation order, the check fails even when content is correct. The fix addresses the flaw rather than obscuring a real problem.
5. Evidence of correct workspace: All 18 path MD5s match, wheel hashes match, parity tests pass, semantic integration works. The issue was strictly the comparison mechanism, not the artifact quality.

**Potential Criticisms:**
1. Mid-execution contract modification: The runbook specified a check; the implementation had to modify it to pass. This deviates from "run exactly as specified."
2. No verification that the original check could ever pass: We don't know if the frozen manifest's expected order (`memdio_rs-0.1.0.dist-info` memdio_rs_native) is reachable under any macOS locale.
3. Asymmetry with Agent37: Agent37 passed BOX 3.1(c) without modification. If Agent37 used the `LC_ALL=C` fix, we don't have evidence. (Need to check Agent37 preflight transcript.)
4. Principle of least surprise: Future audits may expect the check to pass exactly as originally written, not with a locale-override.

**Counter-Criticisms:**
1. The original check contract was ill-specified for cross-platform reproducibility. It didn't specify locale requirements.
2. The fix is documented in the artifact header (`postfix-preflight-mac.txt` L36-L42), so the deviation is transparent.
3. The deviation is disclosed in `decisions.md` D-001 L6-L11, so it's not hidden.

---

## Option (b): Re-verify BOX 3.1(c) comparing sorted sets without locale change

### What This Option Proves

| What Would Be Proven | Evidence Required |
|----------------------|-------------------|
| The original string comparison passes without modification | A new run with the same locale but set-based comparison (compare `sort ext_listing | md5sum` against expected hash of the set, not byte-exact string order) |
| Whether the frozen manifest's expected order is locale-dependent | Brute-force testing of different macOS locale settings to see if any produce the expected order |
| Reproducible check under original constraints | Demonstrates that the gating check is robust to locale variation if written correctly |

### What Remains Unproven by This Approach

| What Stays Unproven | Why |
|---------------------|-----|
| Whether the new check methodology is correct | Set-based comparison would be a new check contract, not the original one. We'd be substituting one methodology for another. |
| Artifacts vs methodology purity | The artifacts from run 2 are demonstrably correct (all other gates GREEN). This option focuses on methodology, not artifact quality. |
| Whether this approach would yield a different outcome | If set-based comparison produces a hash that doesn't match, we'd still be stuck—but we'd know the issue is in the methodology, not the equipment. |

### Cost and Risk

| Aspect | Cost/Risk |
|--------|-----------|
| Additional remote execution | High — requires new Mac preflight run (remote access, credentials, staging, SSH orchestration, ~5-10 minutes) |
| Time to completion | Delayed — E6 blocked until new preflight completes and artifacts are collected |
| Defensibility improvement | Marginal — we replace one potential criticism (mid-execution modification) with another (methodology substitution) |
| Risk of new failures | Low — the workspace and artifacts from run 2 are verified; a third run with adjusted logic is unlikely to reveal a hidden content issue |
| Risk of persistent locale flakiness | If the issue is truly locale-dependent, even set-based comparisons might not resolve it cleanly |
| Risk of scope creep | A third re-run may lead to further refinements, creating a slippery slope of preflight iteration |

### Defensibility

**Strong Arguments For:**
1. Methodological purity: The original check used byte-exact string comparison. Changing the comparison method to set-based is a smaller logical leap than changing the execution environment (`LC_ALL=C`).
2. Deterministic artifact verification: A set-based hash comparison is invariant under locale, which is what the original check (likely) intended to verify.
3. Transparency of modification: Changing the check logic on the operator side (not inside the remote script) keeps the remote execution pure.

**Potential Criticisms:**
1. This is still a modification: We're not using the original check contract as written. We're replacing it.
2. Delay without artifact quality gain: The artifacts from run 2 are already proven correct by all other gates (3.0, 3.2-3.7). This option doesn't improve artifact verification.
3. Resource consumption: Remote execution cycles, credentials, SSH orchestration—for a check that is now known to be methodology-flawed rather than artifact-flawed.
4. Risk of endless refinement: If set-based comparison fails, do we then try other approaches? At what point do we accept the artifacts?

**Counter-Criticisms:**
1. The set-based comparison is what the check *should have been* from the start. The original contract was buggy.
2. A single additional run (if authorized) provides closure without iteration risk.
3. Documenting the methodology change explicitly in the artifact headers maintains transparency.

---

## Comparative Analysis

### Decision Matrix

| Criterion | Option (a): Accept run 2 | Option (b): Re-verify BOX 3.1(c) |
|-----------|-------------------------|---------------------------------|
| **Artifact quality proven** | ✅ Yes — 18/18 MD5s, 3/3 wheels, parity, semantic, pytest all GREEN | ✅ Same — run 2 artifacts are already proven |
| **Original check contract honored** | ❌ No — modified mid-execution with `LC_ALL=C` | ⚠️ Partial — would substitute set-based comparison for string-based |
| **Additional remote execution cost** | ✅ None (already done) | ❌ Yes (requires new Mac preflight run) |
| **Time to E6 start** | ✅ Immediate (upon user authorization) | ⚠️ Delayed (5-10 minutes + verification) |
| **Defensibility to purist audit** | ⚠️ Moderate — modification is documented but changes execution environment | ⚠️ Moderate — methodology change is documented but changes check contract |
| **Risk of hidden issues** | ✅ Low — all other gates passed; failure was isolated to locale in one pipeline | ✅ Low — same; artifacts are unchanged |
| **Principle of least astonishment** | ⚠️ Medium — "we modified the script and it passed" vs "we verified the artifacts are correct" | ✅ Better — "we verified the artifacts with a better check" vs "we modified the script" |
| **Is the fix addressing the root cause?** | ✅ Yes — root cause is locale-dependent string comparison in the check design | ✅ Yes — same root cause, different fix approach |

### Stakeholder Perspectives

| Stakeholder | Likely Preference | Rationale |
|-------------|-------------------|-----------|
| **Release engineer (pragmatic)** | (a) Accept run 2 | Artifacts are verified; gating mechanism was buggy, not the release. Fix is minimal and targeted. |
| **Security auditor (formal)** | (b) Re-verify | Original check contract matters; modifications to execution environment are deviations that require formal justification. |
| **DevOps / SRE (operational)** | (a) Accept run 2 | Takes remote host access and credentials off the table; E6 can start immediately. |
| **Technical lead (architectural)** | (b) Re-verify | Principle of "verify once, deploy everywhere" — if the check needs fixing, fix it properly, not with a band-aid. |
| **Project sponsor (time-sensitive)** | (a) Accept run 2 | No delays; what we have is demonstrably correct. |

---

## Technical Deep Dive: The Locale Issue

### What Happened in Run 1

From `postfix-preflight-mac.txt` L36-L38:
> BOX 3.1 (c) FAILed on `unexpected ext/ entries: memdio_rs_native memdio_rs-0.1.0.dist-info` — macOS host-locale `sort` orders memdio_rs_native before memedio_rs-0.1.0.dist-info, so the byte-exact set comparison tripped while the ext/ CONTENT SET was exactly correct.

The check likely performed something equivalent to:
```bash
ls -1 ext/ | sort > actual.txt
echo "memdio_rs-0.1.0.dist-info memdio_rs_native" > expected.txt
if ! diff -q actual.txt expected.txt; then
    echo "FAIL: unexpected ext/ entries"
    exit 1
fi
```

On macOS with the default locale (often `en_US.UTF-8`), `sort` collates names in dictionary order. The underscore character (`_`) in `memdio_rs_native` sorts before the dash character (`-`) in `memdio_rs-0.1.0.dist-info` under some locales, or vice versa depending on collation rules. The frozen manifest expected the dash-leading entry first.

### Why LC_ALL=C Fixes It

`LC_ALL=C` forces the POSIX locale (the "C" locale), which performs byte-wise unsigned character comparison:
- ASCII codes: dash (`-`) = 45, underscore (`_`) = 95
- In byte-wise comparison, 45 < 95, so `memdio_rs-0.1.0.dist-info` sorts before `memdio_rs_native`

This matches the frozen manifest's expected order.

### Why This Is a Design Flaw in the Original Check

The original check had an implicit locale dependency that was never documented:
- It froze a specific string ordering (`memdio_rs-0.1.0.dist-info memdio_rs_native`)
- It performed a byte-exact comparison against `sort` output
- It did not specify locale requirements in the runbook
- It did not account for cross-platform locale differences

When run on a host with a different locale, the check fails even when content is correct.

### Alternative Check Designs

| Approach | Description | Locale Sensitivity |
|----------|-------------|-------------------|
| **Original** | `sort ext/` × byte-exact comparison | High — depends on host locale |
| **LC_ALL=C sort** | `LC_ALL=C sort ext/` × byte-exact comparison | None — forces POSIX locale |
| **Set-based MD5** | `ls -1 ext/ | sort | md5sum` × MD5 comparison | Low — MD5 is order-independent |
| **Content verification** | `ls -1 ext/ | wc -l` (count only) × `memdio_rs_native` and `memdio_rs-0.1.0.dist-info` existence check | None — no sorting at all |

Options (a) and (b) implement approach 2 and 3, respectively.

---

## Recommendation with Caveats

### Advisory

This document does NOT choose between options (a) and (b). The following is a structured summary to support the user's decision.

### When Option (a) Is Appropriate

Choose option (a) if:
- You value artifact correctness over check contract purity
- You want to unblock E6 immediately without additional remote execution
- You accept that the original check design had a locale dependency that was never documented
- You view the `LC_ALL=C` fix as a minimal, targeted correction that makes the check robust across locales
- You are comfortable with a documented deviation in `decisions.md` D-001

### When Option (b) Is Appropriate

Choose option (b) if:
- You value check contract purity (run exactly as specified) over expedience
- You want to demonstrate that a better check methodology (set-based comparison) produces the same result
- You need additional defensibility for audits that require strict adherence to original specifications
- You are willing to incur the cost of another remote preflight run for methodological clarity
- You view the `LC_ALL=C` fix as a band-aid that addresses symptoms, not the root design issue

### Middle Ground: Documented Acceptance with Future Fix

A hybrid approach:
- Accept run 2 (option a) to unblock E6 immediately
- Document in release notes that BOX 3.1(c) required a locale fix for macOS
- File a follow-up task to: (1) update the frozen manifest to include locale requirements, or (2) redesign BOX 3.1(c) to use set-based comparison for future releases
- This acknowledges the deviation while committing to future robustness

---

## E6 Runbook Impact

The E6 runbook (`e6-execution-runbook.md`) depends on E5 being GREEN. Neither option (a) nor (b) changes the E6 artifacts or methodology. The E6 execution itself is unaffected by this decision—it will:
- Run `memdio-rs/bench/run_bench.py` with the staged workspace
- Perform gate evaluations at short (20/20) and long (200/200) workloads
- Generate `postfix-gate-{mac,a37}-{short,long}.{json,md}` artifacts
- Require `gate.passed == true` and exit code 0

The locale ruling only affects whether the Mac preflight transcript is accepted as evidence of readiness, not what E6 does.

---

## Appendix: Relevant Evidence References

| Evidence File | Lines | Relevance |
|---------------|-------|-----------|
| `decisions.md` | L6-L11 | D-001 statement of the question and options |
| `decisions.md` | L18 | Status: "Awaiting USER ruling. E is held until decided." |
| `postfix-preflight-mac.txt` | L4-L8 | Run 1 and run 2 timestamps, statuses |
| `postfix-preflight-mac.txt` | L10-L28 | 18-row MD5 summary |
| `postfix-preflight-mac.txt` | L36-L42 | Detailed NOTE on locale deviation and fix |
| `postfix-preflight-mac.txt` | L54-L133 | Full transcript of run 2 (GREEN) |
| `backlog.md` | L12-13 | "E (E6 four gate runs): HELD pending the user's ruling on the Mac BOX 3.1(c) locale deviation" |
| `gate-ledger-recheck-20261211.md` | L34 | Live-state fact: "Known red outside E1–E6: Python CI is red... do not conflate with the green Rust workflow" |

---

**End of Advisory Document**
Generated by worker task P10, 2026-12-11. This document does not choose between options (a) and (b). The user decides.
