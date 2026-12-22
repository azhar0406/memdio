# P5-C4 Header Claims Verify (s26)

**Task:** Verify the C4 header claims in `plans/work-p5-c4-header-verify-s26.md` live, read-only.
**Mode:** Read-only. No source, plan, decision or evidence file edited; no Git mutation; no benchmark. Only this report written.
**Capture:** 2026-12-17T14:19Z UTC (approx.); root `/home/node/work/memdio`; HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Evidence files (live)

| File | Size | SHA-256 | Git |
|---|---:|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | 2,818 B | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | tracked, clean |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | 2,817 B | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | tracked, clean |

These sizes and hashes match `plans/work-p5-c4567-recheck-s26.md:26–27` (APPROVED via `plans/review-p5-c4-evidence-s24.md`).

## 2. The header-verify report's claims

`plans/work-p5-c4-header-verify-s26.md` (1,694 B) tests the 4-field requirement and concludes: Tool **missing** in both files → **FAIL / non-compliant, 3 of 4**.

| Field | Its claim | Live | Correct? |
|---|---|---|:---:|
| Command | present | L7 `# Exact command (env-assignment prefix included, verbatim as run):` + L8 | YES |
| Host | present | L12 `# uname -a: Linux a7yr9xquq7 7.0.0-38-generic …` (plus L11 `Host OS (true distro): Debian …`) | YES |
| UTC | present | L5 `# Recorded (UTC): 2026-12-17T04:35:06Z` | YES |
| **Tool** | **missing** | **L9 `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)`; L10 `# pytest: pytest 9.2.0`** | **NO** |

## 3. Why the Tool claim is wrong

The 4-field requirement (`plans/phase5-ci-evidence-plan.md:73–75`) asks for "the tool version (`python --version` / `cargo --version` / `rustc --version`)". Both files record the interpreter version (Python 3.11.2) and the test runner version (pytest 9.2.0) at L9–L10. The approved audit `plans/work-p5-evidence-header-audit-final-fix2-s24.md:69–70` classifies both files **Compliant** with the tool field at **L9–L10 (Python, pytest)**. The header-verify report's narrower definition (a dedicated `# tool` line) is not the repo's requirement, and its conclusion "non-compliant … 3 of 4" contradicts the approved audit: it is **4/4**.

What *is* genuinely absent from both files is HEAD pinning and snapshot pinning (no commit hash, no manifest identity) — that is the gap noted by the recheck/INDEX context, and it is a *separate* six-field style criterion, not one of the four required fields. The companion report `plans/work-p5-c4-header-compliance-s26.md` states this correctly.

## 4. Verdict

**Changes needed in the verified report:** its Command/Host/UTC findings are correct, but the Tool row and the conclusion are wrong. Both C4 evidence files satisfy the 4-field requirement (tool versions at L9–L10) per the approved audit; the real open gap is the missing HEAD/snapshot pin, which is outside the 4-field requirement.
