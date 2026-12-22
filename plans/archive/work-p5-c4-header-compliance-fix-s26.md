# P5-C4-HEADER-COMPLIANCE-FIX-S26 — corrected C4 header assessment

**Task:** rewrite `plans/work-p5-c4-header-compliance-s26.md` (SHA-256 `f937637b…f25736`) per
`plans/review-work-p5-c4-header-compliance-s26.md` (CHANGES_REQUESTED, 3 required changes).
**Mode:** READ-ONLY. Only this revised report was written. No source, evidence, plan, review or INDEX
file was edited; no Git-mutating command; no test, build or benchmark; no network call.
**Capture:** **2026-12-17T16:41Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. What changed versus the reviewed report

| # | Review item | Old text | Correction in this report |
|---:|---|---|---|
| 1 | Withdraw the false tool-version gap (`:22`) | “**Missing explicit Tool version** … no dedicated `# tool` header line” | **Withdrawn.** Tool versions are present at L9/L10 and satisfy the audit's tool rule; tool moves to the present-field list (§2). |
| 2 | Replace the gap list with the standard-specific assessment (`:18–25`) | “non-compliant … lacks a precise byte-level anchor” | Replaced by a per-field six-field matrix (**5/6**), UTC qualification, footer-exit note, and separate absent-HEAD/input-hash notes (§2–§4). |
| 3 | Rewrite the conclusion and attribution; remove `"la- la"` | “This confirms the " la- la " discrepancy noted in recent re-checks …” | Deleted; conclusion now cites the recheck `:79–83` and the approved recheck-fix, with a precise historical-vs-current statement (§5). |

## 1. Artifacts examined (live, read-only)

| Artifact | Size | Lines | SHA-256 | Git |
|---|---:|---:|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B** | 34 | **`8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`** | tracked, clean |
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B** | 34 | **`8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`** | tracked, clean |

Both are 34-line files: L1–L14 are leading `#` header groups, L15 the `--- BEGIN FULL OUTPUT ---`
delimiter, L16–L21 the captured pytest output, L22 the end delimiter, L23 `Exit code: 0`, and L25–L34
the result/test-set/skip-policy footer. Births/mtimes: USE_RUST0 `04:35:34.063967138Z` /
`04:35:42.434967537Z`; USE_RUST1 `04:35:51.347967962Z` (identical birth and mtime) — both on
2026-12-17.

## 2. Six-field compliance, assessed per the established audit

Standard applied: `plans/work-p5-evidence-header-audit-final-s24.md:4–5` (field set) and `:16–23` (what
counts as present). Its own rows for these files are `:82–83`, both marked “**current C4**,
nonconforming”.

| # | Field (audit `:16–23`) | USE_RUST0 | USE_RUST1 | Verdict |
|---:|---|---|---|---|
| 1 | **Command** — exact line incl. env-assignment prefix (`:18`) | L7–L8: `# Exact command …` + `#   MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | L7–L8, same with `MEMDIO_USE_RUST=1` | ✅ present |
| 2 | **Tool** — at least one explicit version, “not merely a path or component name” (`:19`) | L9 `# Interpreter: Python 3.11.2 (…/.venv/bin/python)`; L10 `# pytest: pytest 9.2.0` | L9–L10, identical | ✅ present |
| 3 | **Host** — distro and/or `uname` (`:20`) | L11 `Debian GNU/Linux 12 (bookworm)` via `/etc/os-release`; L12 `uname -a: Linux a7yr9xquq7 7.0.0-38-generic … x86_64` | L11–L13, identical | ✅ present |
| 4 | **UTC** — absolute `YYYY-MM-DDTHH:MM:SSZ` (`:21`) | L5 `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` | L5, identical | ✅ present (single stamp — see §3) |
| 5 | **Exit** — header **or** body/footer block, location noted (`:22`) | L23 `Exit code: 0` (footer) | L23, identical | ✅ present (footer-only) |
| 6 | **Snapshot id/hash** — `snapshot_id`/`identity_digest`/manifest sha (`:23`) | none | none | ❌ **absent** |
| | **Score** | **5/6** | **5/6** | |

**Correction of the reviewed report:** the old `:22` “Missing explicit Tool version” claim is false. The
audit's tool rule (`:19`) requires “at least one explicit tool version (`python --version`, `pytest x.y`,
…)”, not a literal `# tool` label; `# pytest: pytest 9.2.0` (L10) and `# Interpreter: Python 3.11.2` (L9)
are exactly that. Being `#`-prefixed comment lines does not make them absent — the whole header block is
comments. Tool version is therefore a **present** field, and the only wholly absent field of the six is
**snapshot id/hash**.

## 3. How UTC and exit-code presence must be qualified

- **UTC is a compose-time stamp, not per-run start/end.** L5 records one value, `2026-12-17T04:35:06Z`,
  and says the runs happened “minutes earlier, same UTC window”. The files' births are 04:35:34Z and
  04:35:51Z, i.e. 28 s and 45 s **after** the recorded stamp. `plans/work-p5-rerun-checklist-s23.md:38`
  asks for “host, **UTC start/end**, exact command, working directory and exit code”, so the UTC field is
  *present but partial* against S3: one stamp, no start/end pair. It still satisfies the six-field audit,
  which accepts “an absolute UTC timestamp” (`:21`) without requiring a pair.
- **`Exit code: 0` sits at footer L23**, after the output delimiters. The six-field audit explicitly
  permits this: “Recorded in the leading header **or** a body/footer verification block; the location is
  noted where it is footer-only” (`:22`). Footer placement is therefore compliant, not a gap.
- The 12-pass claim is corroborated by the output (`12 passed in 14.66s` / `12 passed in 9.34s`, L21) and
  the footer result block (L25–L27), with the 12 test names listed at L28–L32.

## 4. Fields outside the six that are also absent

Verified by direct grep over both files (count 0 in each): `snapshot`, `HEAD`, `sha256`, `manifest`,
`commit`, `revision`, `digest`.

- **HEAD commit: absent.** No `git rev-parse HEAD` value is recorded. Under the six-field standard this is
  **not** an extra missing field — `:23` says a bare `HEAD` “is **not** a snapshot identity (reported as
  missing, with the weaker identifier noted)”. It is reported here as a **weaker identifier that is also
  missing**, not as a seventh field.
- **Reviewed input/source hashes: absent.** No per-input SHA-256 block and no modified/untracked path
  list. `plans/work-p5-rerun-checklist-s23.md:36` asks each evidence artifact to “Record the
  review-approved input snapshot (HEAD plus modified/untracked paths and hashes)” — an S3-level
  expectation that these files do not meet.
- **Six-field snapshot requirement vs “every standard needs HEAD + snapshot hash”:** these are two
  different rules. The six-field audit requires **one** source-freeze identifier (snapshot id/hash), and
  by `:23` explicitly declines to accept a bare HEAD in its place. S3 (`:36`) separately expects the
  reviewed input snapshot, which naturally includes HEAD *and* hashes but is not the six-field set. Do not
  merge them into a single “missing HEAD and snapshot” field.

## 5. Conclusion and attribution (rewritten)

**Presence.** The four basic fields the CI evidence plan mandates — exact command, tool version, host OS,
UTC timestamp (`plans/phase5-ci-evidence-plan.md:72–75`) — are all present in both files, as are exit code
and full output.

**Against the newer convention.** The files are **nonconforming with the newer six-field
snapshot/source-freeze convention**: 5/6, with snapshot id/hash the only wholly absent field, no HEAD and
no input hashes. They are also **incomplete against the stricter S3 expectations** of per-run UTC
start/end (`work-p5-rerun-checklist-s23.md:38`) and a recorded reviewed-input pin (HEAD plus
modified/untracked path hashes, `:36`).

**Attribution.** This is the assessment already recorded in `plans/work-p5-c4567-recheck-s26.md:79–83`,
which states that C4's header is “**substantively complete against its own approved review standard**”
(the C4 evidence review required “exact command, Python 3.11.2, pytest 9.2.0, Debian 12 bookworm via
/etc/os-release, UTC window, working dir” — all present) and that the missing HEAD/snapshot pin “is a
consistency gap relative to the newer header convention, **not a violation of the C4 review's stated
criteria**”. The follow-on `plans/review-work-p5-c4567-recheck-s26.md` (CHANGES_REQUESTED) required
historical/provenance caution rather than retracting that reading, and the approved fix review
`plans/review-work-p5-c4567-recheck-fix-s26.md:3,9,19–20` accepts the result: C4 is kept as a
**historical observation without fresh current acceptance**. The approved
`plans/review-work-p5-c4-header-missing-s26.md:3,9–11` reaches the same 5/6 field analysis independently,
and `plans/review-p5-c4-evidence-s24.md:3` records the historical s24 **APPROVED** evidence verdict.

**Therefore:** this header finding alone **neither invalidates the historical C4 evidence approval nor
establishes fresh current-HEAD acceptance**. It is a documentation-convention and reproducibility gap,
not a global non-compliance verdict. The reviewed report's “non-compliant … discrepancy” framing and its
placeholder phrase are withdrawn entirely — that phrase has no referent in any cited file (§0, row 3).

## 6. Per-field summary table (final)

| Field | Status | Basis |
|---|---|---|
| Command (exact, with env prefix) | ✅ | L7–L8 |
| Tool version | ✅ | L9 (Python 3.11.2), L10 (pytest 9.2.0) |
| Host OS + uname | ✅ | L11–L13 |
| Absolute UTC | ✅ present / ⚠ partial vs S3 start+end | L5 (compose stamp), S3 `:38` |
| Exit code | ✅ (footer L23, permitted) | audit `:22` |
| Snapshot id/hash | ❌ absent | audit `:23` |
| HEAD commit (weaker identifier) | ❌ absent | audit `:23` |
| Reviewed input/source hashes | ❌ absent | S3 `:36` |
| **Six-field score** | **5/6** | |

## 7. Scope and method

- Read-only commands: `cat -n`, `sed -n`, `awk`, `grep -c`, `grep -n`, `wc -l -c`, `sha256sum`, `stat`,
  `git status --porcelain`, `git ls-files --error-unmatch`, `git rev-parse`.
- No `pytest`, `cargo`, build or benchmark was run; the recorded exit 0 and pass counts are read from the
  evidence bytes, not reproduced.
- The two evidence files and all cited reviews/plans were read only.

## 8. Read-only statement

Only `plans/work-p5-c4-header-compliance-fix-s26.md` was written. No source, evidence, plan, review or
INDEX file was edited; no Git-mutating command was run.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T16:41Z; sizes, hashes and Git states are capture-time.*