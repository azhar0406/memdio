# WORK — P5 C4 evidence files: snapshot and header claims, live (s26)

**Task:** verify C4 evidence files match their snapshot and header claims, live.

**Mode:** READ-ONLY. Only this report file was written in the workspace. All checks read files and
parsed JSON; no source, test, plan, decision or evidence file was edited; no Git-mutating command;
no benchmark or test rerun.

**Capture:** 2026-12-17T14:20:17Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. The two C4 evidence files — identity and snapshot match

| File | Size | SHA-256 | git | mtime |
|---|---:|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B** | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` | tracked, clean | 2026-12-17T04:35:42Z |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B** | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` | tracked, clean | 2026-12-17T04:35:51Z |

Sizes/hashes reproduce `work-p5-c4-files-s26.md:13–14` (APPROVED by `review-work-p5-c4-files-s26.md:9`)
and `work-p5-c4-header-missing-s26.md:12–13`; last touching commit is `dfdef82` (`:16`, confirmed:
2026-12-17 08:28:07Z).

**Snapshot match.** Both files' copies under `phase5-results/source-snapshot-final-s24/tree/` exist
and are **byte-identical** to the live files. The final snapshot's `manifest.json` lists both with
matching `size`, `sha256`, `mode 0o644`, `origin=untracked` and `snapshot_path` under that tree;
snapshot id `p5-final-s24-20261217T075112Z-faa149c6`, identity digest `faa149c6…88`. Neither file
exists in the **older** `source-snapshot-s24/tree/` — consistent with their 04:35Z capture and the
07:51Z final snapshot. `phase4-results` is unaffected; `phase5-results/INDEX.md:14` records C4 as
PRESENT (local Debian py3.11), both legs exit 0, 12/12 passed, 0 skipped — matches the files.

## 2. Header fields — exact live lines (identical in both files)

| Field | Line(s) | Present |
|---|---|---|
| Command | **L7–8** `# Exact command (env-assignment prefix included, verbatim as run):` / `MEMDIO_USE_RUST={0,1} MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py` | yes |
| Tool version | **L9** `# Interpreter: Python 3.11.2 (…/.venv/bin/python)`; **L10** `# pytest: pytest 9.2.0` | **yes** |
| Host | **L11** `# Host OS (true distro): Debian GNU/Linux 12 (bookworm)` …; **L12** `# uname -a: Linux a7yr9xquq7 7.0.0-38-generic … x86_64 GNU/Linux`; L13 kernel-string caveat | yes |
| UTC timestamp | **L5** `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes earlier, same UTC window)` | yes (single compose-time stamp) |
| Exit code | **L23** `Exit code: 0` | yes (footer, after `--- END FULL OUTPUT ---` L22) |
| Snapshot id/hash | **none** — grep for `snapshot`, `HEAD`, `sha256`, `manifest` returns **0** in both files | **absent** |

Result lines: L20 twelve dots `[100%]`; L21 `12 passed in 14.66s` (USE_RUST0) / `12 passed in 9.34s`
(USE_RUST1); L25 `12 passed / 0 failed / 0 skipped / 0 errored`; L33–34 skip-policy verdict.

## 3. Reconciling conflicting header claims

- **Correct / confirmed**: `work-p5-evidence-header-audit-final-fix2-s24.md:69–70` marks both
  **Compliant** (command L7–8, tool L9–10, host L11–12, UTC L5, body L15) — matches live under the
  leading-header-boundary rule. `work-p5-c4-header-missing-s26.md:19–33` is correct: the **only
  fully absent** six-field item is snapshot id/hash; UTC is a single compose-time stamp and exit
  sits in the footer. `work-p5-evidence-header-audit-final-fix-s24.md:102–103` (**5/6**, missing
  snapshot id/hash and HEAD) matches the zero grep counts. `fields-leading-check-s24.md:94–95`
  (**FAIL 1/4** — only UTC L5 within the first five lines) also matches.
- **Incorrect claim — Tool version**: `plans/work-p5-c4-header-verify-s26.md:22,28–29,34` says the
  **Tool** field is **missing** (❌) and concludes non-compliance (3/4). Live L9–10 are dedicated
  `# Interpreter:` and `# pytest:` version lines — the field **is present**. The same error appears
  in `plans/work-p5-c4-header-compliance-s26.md:22` ("Missing explicit Tool version: While the
  `pytest` version is mentioned in a comment, there is no dedicated `# tool` header line").
  The requirement is a tool *version*, not a literal `# tool` label; both reports are wrong on this
  point. Note their other claim — missing HEAD/snapshot pin (`:20–21` of the compliance report) —
  **is** correct.
- The approved `work-p5-c4-files-s26.md:20` ("interpreter Python 3.11.2, pytest 9.2.0, host OS
  Debian 12, UTC …") is correct on every field.

No source files were edited in this task; these are findings about reports on disk.

## 4. Verdict

**Snapshot claims all hold**: both files are tracked-clean with recorded sizes/hashes, byte-identical
to the final-snapshot copies and manifest entries. **Header claims split**: the four-field set and
the six-field 5/6 classification reproduce, except that two recent reports wrongly assert a missing
Tool version field — it is present at L9–10. The genuine gap remains the absent snapshot/HEAD
pin. No test rerun, acceptance assessment or criterion-closure claim was made.

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c4-evidence-facts-s26.md` | created (this report) |

No other workspace file was created or changed; the only tracked modification is the pre-existing
`M status.md`.
