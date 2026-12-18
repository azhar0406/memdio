# P5-C4-HEADER-VERIFY-FIX-S26 — Revised header verification (per review)

**Task:** fix `plans/work-p5-c4-header-verify-s26.md` per `plans/review-work-p5-c4-header-verify-s26.md`
(Verdict: CHANGES_REQUESTED). Three corrections are applied below: the **Tool** row is corrected from
❌ Missing / FAIL to **PASS** (citing `:9` and `:10` in both files); the **Conclusion** is corrected
from "3 out of 4 / non-compliant" to **4/4 compliant**; and the false "pytest is mentioned within the
output logs" sentence is removed and replaced. All other text (Command / Host / UTC rows) is retained
unchanged because the review verified those as correct.

**Mode:** READ-ONLY. Only this revised report was written. No source, test, evidence, plan, review,
index, decision or fixture file was edited; no Git mutation; no benchmark. The recorded commands were
not re-executed.

**Capture:** 2026-12-17T17:03:02Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

**Note on target path:** this path previously held an earlier fix draft citing a *different* review
(`work-p5-c4-header-claims-s26.md`). This rewrite supersedes it and follows the review actually
assigned (`review-work-p5-c4-header-verify-s26.md`).

## Evidence Audit
The audit targeted the two evidence files for Criterion 4:
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt`
- `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt`

Both are git-tracked, clean, last committed at `dfdef82`; sizes 2,818 B / 2,817 B; 34 lines each;
SHA-256 `8787971e…48b` / `8d94c63b…246` (re-measured live, consistent with
`work-p5-c4-evidence-facts-s26.md:13–16` and `work-p5-c4-files-s26.md:13–14`).

## Requirement Baseline
The standard 4-field evidence header requirement for Phase 5 consists of:
1. **Tool**: the specific tool and version used (`python --version` / `cargo --version` /
   `rustc --version`).
2. **Command**: the exact verbatim command executed.
3. **Host**: host identification (typically via `uname -a`).
4. **UTC**: the timestamp of the recording in UTC.

The requirement source is `plans/phase5-ci-evidence-plan.md:73–74`: "Every evidence file must begin
with: the exact command line, the tool version (`python --version` / `cargo --version` /
`rustc --version`), the host OS, and the UTC timestamp — so a later reader can re-run it bit-for-bit."
It requires the **tool version**, **not** a line literally labelled `# tool`. A missing literal
`# tool` string is therefore not a field failure.

## Live Verification Results (revised)

| Field | `USE_RUST0.txt` Status | `USE_RUST1.txt` Status | Verdict |
| :--- | :---: | :---: | :---: |
| **Tool** | ✅ Present (`:9`, `:10`) | ✅ Present (`:9`, `:10`) | **PASS** |
| **Command** | ✅ Present (`:7–8`) | ✅ Present (`:7–8`) | **PASS** |
| **Host** | ✅ Present (`:11–12`) | ✅ Present (`:11–12`) | **PASS** |
| **UTC** | ✅ Present (`:5`) | ✅ Present (`:5`) | **PASS** |

### Detailed Findings (corrected)
- **Tool (CORRECTED — change 1)**: Present in **both** files. At **`:9`**
  `# Interpreter: Python 3.11.2 (/home/node/work/memdio/.venv/bin/python)` and at **`:10`**
  `# pytest: pytest 9.2.0`. These satisfy the tool-version requirement at
  `phase5-ci-evidence-plan.md:73–74`. The original "❌ Missing / FAIL" verdict used a too-narrow test
  (searching for a dedicated `# tool` label) that is **not** the requirement; `grep -n '# tool'`
  indeed returns no match in either file, but that literal string is not mandated. **PASS.**
- **Command** (unchanged — verified correct by review:16): both files contain
  `:7` `# Exact command (env-assignment prefix included, verbatim as run):` and the full command at
  `:8` (`MEMDIO_USE_RUST={0,1} MEMDIO_PARITY_REQUIRE=1 … pytest -q tests/test_codec_parity_matrix.py`).
- **Host** (unchanged — verified correct by review:17): both files contain `:11`
  `# Host OS (true distro): Debian GNU/Linux 12 (bookworm)` and `:12`
  `# uname -a: Linux a7yr9xquq7 7.0.0-38-generic … x86_64 GNU/Linux`.
- **UTC** (unchanged — verified correct by review:18): both files contain `:5`
  `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)`.

### Correction 3 — removal of the "output logs" claim
The original Detailed Findings stated: "While `pytest` is mentioned within the output logs, the
metadata header is absent." That sentence is **withdrawn**: it is factually wrong. The tool versions
are in the **header** at `:9`–`:10` (see change 1), not in the output logs (the `--- BEGIN/END FULL
OUTPUT ---` block, `:15`–`:22`). `pytest` does appear in that block only incidentally via the
`pytest_asyncio` deprecation warning path, which is not where the tool version is recorded. The same
defect was previously recorded at **`plans/work-p5-c4-header-compliance-s26.md:22`**, which claims a
"Missing explicit Tool version … there is no dedicated `# tool` header line"; that claim is likewise
incorrect for the same reason and is not reproduced here.

## Conclusion (corrected — change 2)
Both C4 evidence files **satisfy the 4-field evidence header requirement — 4/4 fields present and
compliant** (Command `:7–8`, Tool `:9–10`, Host `:11–12`, UTC `:5`). The original report's
"non-compliant … 3 out of the 4" conclusion is **withdrawn** as a mis-measurement of the Tool field
against a literal `# tool` label the requirement does not impose.

## Note — a separate gap, outside this 4-field check
What *is* genuinely absent from both files is a **HEAD pin / snapshot pin** (no commit hash or
manifest identity in the header; `grep` for `snapshot`, `HEAD`, `sha256`, `manifest` returns 0). That
is a provenance concern, **not** one of the four required header fields, so it does not change the
4/4 verdict above. It is recorded only so this compliance statement is not read as a provenance
statement (consistent with `work-p5-c4-evidence-facts-s26.md` §2 and
`review-work-p5-c4567-recheck-fix-s26.md:19`).

## Verdict
The three required corrections from `review-work-p5-c4-header-verify-s26.md` are applied: Tool row →
**PASS** (`:9`/`:10` in both files); Conclusion → **4/4 compliant**; "pytest is mentioned within the
output logs" sentence → removed/replaced, with `work-p5-c4-header-compliance-s26.md:22` flagged as
carrying the same defect. Command/Host/UTC rows retained as verified. Read-only — no source,
evidence, plan or review file was edited; no Git mutation; no test, build or benchmark run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-header-verify-fix-s26.md` | created (this revised report; overwrote an earlier draft at this path) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
