# P5-C4-PINS-S26 — header pin absence in both C4 evidence files, verified live

**Task:** verify, live and read-only, that the two criterion-4 evidence files carry no header
"pin" — i.e. that the latest C4 reports' assertions of missing HEAD/source-revision and snapshot
identity are correct.
**Mode:** READ-ONLY. Only this report was written. No source, plan, decision, index or evidence file
was edited; no Git-mutating command; no test, build or benchmark run. Checks used `cat`, `sed`,
`grep`, `wc`, `stat`, `sha256sum`, `cmp`, `diff`, `find`, `git ls-files`/`log`/`status`, and
read-only Python JSON parsing.
**Capture:** 2026-12-17 (UTC, session 26; latest C4 header report 14:06Z) · root
`/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Verdict: pin absence is confirmed in both files.** Neither file contains the words `HEAD`,
`commit`, `revision`, `git`, `snapshot`, `sha256`, `blob` or `hash` anywhere (0 hits, whole file, any
case); neither contains a 40-hex commit id or a 64-hex digest; no `rev-parse` output, no branch name
and no snapshot id are recorded. The only `pin`-family strings are **`norm pin`** (line 1, meaning the
signal-normalization pin) and **`test_mem3_signal_normalization_pinned`** (line 31) — a normalization
test name, not a source pin. The two files also have no per-run start/end timestamp. External
pinning does exist and verifies (the final snapshot manifest records both files with their exact
sha256), but it is **not written into the headers**, which is exactly the gap the reports describe.
Three defects in the surrounding reports are recorded below (wrong byte sizes, a false "missing tool
version" gap, and an overstated "all required fields" completeness claim).

---

## 1. Claims under test

| Source (mtime) | Claim |
|---|---|
| `work-p5-c4-headers-s26.md` (13:59Z) | Six-field standard (command, tool version, host, UTC, exit, **snapshot id/hash**); both files: 4 fully present, UTC weak, **snapshot id/hash ❌ "Nothing."** Also "No commit or input hash … neither file records `HEAD`" |
| `work-p5-c4-header-compliance-s26.md` (14:06Z) | "**Missing HEAD pin:** Neither file records the Git commit hash (HEAD)"; "**Missing Snapshot pin:** Neither file records a link or hash to a specific source snapshot"; also a third gap: "Missing explicit Tool version" |
| `work-p5-c4567-recheck-s26.md` / `…-fix-s26.md` | "C4 header lacks HEAD and snapshot pin"; "The C4 headers do not state a HEAD" |
| `review-work-p5-c4-recheck-fix-s25.md` (APPROVED) | "The C4 files have the former fields [first four] and footer exit results, but no snapshot identity" |
| `work-p5-c4-header-lines-s26.md` (14:06Z) / `work-p5-c4-evidence-header-s26.md` (13:59Z) | Both files 2,835 B, 34 lines, identical structures; evidence-header also says "all required fields" / "BOTH COMPLETE" |
| `phase5-results/INDEX.md:14` | Row 4 says "proper evidence header" |

## 2. Evidence identity (live)

| Property | `…USE_RUST0.txt` | `…USE_RUST1.txt` |
|---|---|---|
| Bytes / lines | **2,818 / 34** | **2,817 / 34** |
| SHA-256 | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` |
| Git blob | `46270b042a10f257a6221623ad6e6a1615c42d98` | `0b56d602425c1a3d287835d11d46760c93f09717` |
| Mode / mtime | 644 / 2026-12-17 04:35:42Z | 644 / 2026-12-17 04:35:51Z |
| Git | tracked, clean, single commit `dfdef82` 2026-12-17T08:28:07Z | tracked, clean, same commit |
| Copies outside `.git` | 2, both byte-identical (live + `source-snapshot-final-s24/tree/…`), `cmp` clean | 2, byte-identical |

Exactly two C4 evidence artifacts exist (`ls phase5-results | grep -i c4` returns only these).

## 3. Pin absence — direct scans (all fail-closed, rc checked)

| Check | Command | `RUST0` | `RUST1` |
|---|---|---|---|
| Any pin/HEAD vocabulary, whole file, any case | `grep -inE '\bhead\b\|commit\|revision\|\bgit\b\|snapshot\|sha-?256\|blob\|hash'` | **0 hits (rc 1)** | **0 hits (rc 1)** |
| Same, restricted to header block (lines 1–15) | `sed -n '1,15p' … \| grep -inE 'head\|commit\|revision\|git\|snapshot\|sha\|blob\|hash\|pin'` | only line 1 "**norm pin**" | only line 1 "**norm pin**" |
| 40-hex commit id | `grep -nE '\b[0-9a-f]{40}\b'` | **none** | **none** |
| 64-hex digest | `grep -nE '\b[0-9a-f]{64}\b'` | **none** | **none** |
| Any hex token ≥ 7 chars | `grep -nE '\b[0-9a-f]{7,}\b'` | **none** | **none** |
| `rev-parse`, HEAD/branch tokens (`e1b9066`, `dfdef82`, …) | `grep -nE 'rev-parse\|e1b9066\|dfdef82\|[0-9a-f]{7,}'` | **none (rc 1)** | **none (rc 1)** |
| `pin` with context | `grep -n -o -i -E '.{0,30}pin.{0,30}'` | line 1 `norm pin`; line 31 `test_mem3_signal_normalization_pinned` | identical |

So "no HEAD pin, no snapshot pin" is correct, and stronger than the reports state: there is **no
source-identity token of any kind** in either file, and the word "pin" itself appears only in its
signal-normalization sense. A reader grepping for `pin` would get two hits that are **not** revision
pins — worth stating so a superficial read does not mistake line 1 for provenance.

**Timestamp scope:** the only time recorded is `# Recorded (UTC): 2026-12-17T04:35:06Z` (compose
time; mtimes 36 s / 45 s later). No per-run start/end stamp, no duration beyond the pytest summary
(14.66 s / 9.34 s).

## 4. What the standards actually mandate

| Standard | Fields | Source |
|---|---|---|
| Local evidence plan (mandatory) | exact command, tool version, host OS, UTC timestamp | `plans/phase5-ci-evidence-plan.md:72–75`: "Every evidence file must begin with: the exact command line, the tool version (`python --version` / `cargo --version` / `rustc --version`), the host OS, and the UTC timestamp" |
| Six-field audit (extra) | above + exit code + **snapshot id/hash** — a `snapshot_id`, `identity_digest`, snapshot-manifest sha256 or equivalent; "a bare HEAD commit, file hash or lockfile hash does not count" | `plans/work-p5-evidence-header-audit-final-s24.md:4–26` |

Consequences, verified against the files:

- **Tool version is present** — `# Interpreter: Python 3.11.2 (…/.venv/bin/python)` (L9) and
  `# pytest: pytest 9.2.0` (L10). The compliance report's claim of a "Missing explicit Tool version"
  is **false** under either standard (see D2).
- **Snapshot id/hash is absent** — the six-field failure is real.
- **HEAD / source revision is not a required field in either standard.** Neither the four-field plan
  requirement nor the six-field audit mandates a `HEAD` line; the audit calls a source revision
  desirable ("and ideally per-run timestamps and the source revision") but explicitly rules a bare
  HEAD out as a *substitute* for snapshot identity. The compliance report's framing "non-compliant
  with the strict requirement for HEAD and snapshot pinning" therefore **merges a real gap (snapshot
  identity) with a non-requirement (HEAD pin)** (see D4).

## 5. External pinning — real, and verified (but not in the headers)

The headers' gap is mitigated outside the files, exactly as `work-p5-c4-headers-s26.md` states:

- `phase5-results/source-snapshot-final-s24/manifest.json` contains both entries —
  `files[336]` = `…USE_RUST0.txt`, `size 2818`, sha256 `8787971e…42b748b`;
  `files[337]` = `…USE_RUST1.txt`, `size 2817`, sha256 `8d94c63b…85f246` — matching the live bytes
  **exactly**.
- Manifest identity: `snapshot_id = p5-final-s24-20261217T075112Z-faa149c6`,
  `identity_digest = faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88`;
  manifest sha256 `b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` (matches the
  `b3944c7e…` prefix cited by the headers report).
- The earlier `phase5-results/source-snapshot-s24/manifest.json` mentions `c4-codec` **0 times** —
  the "absent from the earlier snapshot" claim reproduces.

Both snapshot-tree copies are byte-identical to the live files (`cmp` clean), so preserving the
absence of a pin in the copy is not in doubt. Note also that the manifest records
`"origin": "untracked"` — true at snapshot time; the files were committed later in `dfdef82`.

## 6. Header content as it actually stands (both legs identical, diff-verified)

`diff` of the two files differs only at lines 1, 2, 8 (leg label/path/command) and 21 (duration), so
the header structure is shared. Leading block (L1–15): title/`norm pin`/`USE_RUST` leg (L1), evidence
path (L2), criterion reference (L3–4), `Recorded (UTC)` (L5), working directory (L6), command label
(L7), exact command (L8), interpreter (L9), pytest (L10), host OS (L11), `uname -a` (L12), OS note
(L13), gate note (L14). Then output block (L15–22), `Exit code: 0` (L23), result PASS (L25), the
12-test list (L27–32), skip-policy verdict (L33–34).

Present: command ✅, tool version ✅, host ✅, UTC ⚠ (compose-time only), exit ✅ (footer). Missing:
snapshot id/hash ❌. Not present (and not mandated): HEAD/commit, branch, input/test-file hash.

## 7. Defects found while checking

**D1 — wrong byte sizes (low–medium).** `work-p5-c4-header-lines-s26.md` (L31, L69, L163) and
`work-p5-c4-evidence-header-s26.md` (L31, L68, L158, L232–233) state **2,835 B** per file and
**5,670 B** total. Live: **2,818** and **2,817** → **5,635** total. The line count (34) and the
"identical structure" conclusion are right; only the sizes are wrong. (The approved s25 review
already cited the correct sizes.)

**D2 — false "missing tool version" gap (medium).** `work-p5-c4-header-compliance-s26.md:22` says
"Missing explicit Tool version: While the `pytest` version is mentioned in a comment, there is no
dedicated `# tool` header line." The files carry **two** tool-version lines (L9 interpreter, L10
pytest), and `work-p5-c4-headers-s26.md` correctly marks tool version ✅. The gap is about the label
`# tool`, not about presence; as written the claim is false and contradicts the other report.

**D3 — "all required fields" / "BOTH COMPLETE" overstated (medium).**
`work-p5-c4-evidence-header-s26.md` says "headers with all required fields" (L10), "Header
completeness ✅ BOTH COMPLETE" (L17), "✅ 100% (all required fields present)" (L150), "include all
required fields. No changes needed" (L205) and "Criterion 4 is fully satisfied. Both evidence files
have complete, consistent headers with all required fields" (L224). Under the six-field standard used
by the same session's audit, completeness is **5/6** — snapshot identity is missing — and the approved
s25 review leaves source-tied C4 acceptance unresolved, so "fully satisfied" is an overclaim. True
only for the four-field plan minimum, which the report does not say. Related: that report's "Total
header fields" is given as 10 in the summary (L18) but 18 at L148/L235, and
`work-p5-c4-header-lines-s26.md` says 18 (L17) but 19 at L245. Internal count inconsistency, low
severity.

**D4 — HEAD pin treated as a requirement (low).** `work-p5-c4-header-compliance-s26.md:25` calls the
files "non-compliant with the strict requirement for HEAD and snapshot pinning". Snapshot pinning is
a genuine six-field gap; a HEAD pin is **not** in the four-field plan requirement or the six-field
audit (which explicitly excludes a bare HEAD as snapshot identity). Also `INDEX.md:14` still says
"proper evidence header", which the six-field audit contradicts (already noted by the headers report);
and the compliance report's closing phrase contains a garbled fragment ("the \" la- la \"
discrepancy"), an editorial defect.

No defect was found in the central pin-absence assertions themselves: `work-p5-c4-headers-s26.md`
("Nothing"), `work-p5-c4-header-compliance-s26.md` (missing HEAD/snapshot), the recheck reports and
the approved s25 review all state the absence correctly.

## 8. Result

| Question | Live answer |
|---|---|
| Does either C4 evidence file record a HEAD / commit / revision pin? | **No** — 0 hits for `head`, `commit`, `revision`, `git`; no 40-hex or 64-hex token; `rev-parse` absent |
| Does either record a snapshot id/hash or manifest digest? | **No** — 0 hits for `snapshot`, `sha`, `blob`, `hash`; only `norm pin` / `…normalization_pinned` use the word "pin" |
| Is the absence consistent with the four-field plan requirement? | Yes — the plan mandates command/tool/host/UTC only; both files have those four |
| Is it a six-field audit gap? | Yes — snapshot id/hash (field 6) is missing; exit is present as a footer |
| Is the evidence externally pinned anyway? | Yes — `source-snapshot-final-s24` manifest lists both with exact sizes/sha256 (`p5-final-s24-20261217T075112Z-faa149c6`, identity `faa149c6…`, manifest `b3944c7e…`); earlier `source-snapshot-s24` has 0 mentions |
| Do the latest reports' pin-absence claims reproduce? | Yes, all of them |
| Other report defects | D1 wrong sizes (2,835 vs 2,818/2,817), D2 false tool-version gap, D3 "all required fields" overstatement + field-count inconsistency, D4 HEAD treated as mandated + garbled phrase + stale INDEX row |

Read-only respected: only this report was written; no file edited, no scratch file created, no Git
mutation, no test or benchmark run.

---

*Read-only verification. Values are capture-time facts at HEAD `e1b9066` on the shared worktree.*