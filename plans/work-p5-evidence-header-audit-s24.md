# P5-EVIDENCE-HEADER-AUDIT — session 24 (captured 2026-12-17T06:56:24Z)

**Task:** audit every file in `phase5-results/` for a plan-S3 header (exact
command, tool/interpreter version, host OS, UTC timestamp) plus exit code, and
produce a table of files and missing header fields.
**Mode:** READ-ONLY. No evidence file was edited, moved, created or deleted;
the only file written is this report (`plans/work-p5-evidence-header-audit-s24.md`).
**Normal definition:** `plans/phase5-ci-evidence-plan.md` §3 L73–75: "Every
evidence file must begin with: the exact command line, the tool version
(`python --version` / `cargo --version` / `rustc --version`), the host OS, and
the UTC timestamp". The task adds **exit code** as a fifth required item.
**Capture:** `phase5-results/` held **747 files** at 2026-12-17T06:56:24Z:
**50 non-snapshot files** audited individually below, plus **697 files** in the
untracked `phase5-results/source-snapshot-s24/` tree (accounted for in §4; it is
a source snapshot, not evidence output). Enumeration:
`find phase5-results -type f -not -path 'phase5-results/source-snapshot-s24/*' -printf '%P\n' | sort`.

Legend: **Cmd** = exact command line; **Ver** = tool/interpreter version; **Host**
= host OS/host; **UTC** = UTC timestamp; **Exit** = exit code(s). ✓ = explicitly
present as a labelled header field (for Exit: an explicit exit status anywhere,
normally in the output footer); ✗ = absent. For non-evidence files, fields are
still shown for completeness, but plan-S3 conformance is only assessed for
standalone evidence files.

---

## 1. Summary — plan-S3 conformance

| Group | files | complete (all 5) | missing fields |
|---|---:|---:|---|
| Standalone evidence files (Table 1a) | 18 | 15 | **3** files / 12 field instances |
| Pre-S3 narrative report: `local-evidence.md` (Table 1b) | 1 | 0 | 1 file / 4 field instances (Cmd, Ver, Host, UTC) |
| Supporting raw logs / metadata (Table 2) | 29 | — | not standalone evidence; no S3 header expected (see §2) |
| Index + helper script (Table 2) | 2 | — | not evidence (see §2) |
| `source-snapshot-s24/` (not evidence; §4) | 697 | — | n/a (snapshot container/tooling + tree copies) |
| **Total under `phase5-results/`** | **747** | | |

**Standalone evidence files with missing header fields (18-file scope):**

1. `c8-native-green-run.txt` — **missing Ver, Host** (Cmd, UTC, Exit present).
2. `c14-phase4-schema-fixture.json` — **missing Cmd, Ver, Host, UTC, Exit** (all 5).
3. `c16-divergence-review.md` — **missing Cmd, Ver, Host, UTC, Exit** (all 5).

Field-level missing counts across the 18 standalone evidence files: Cmd 2
(`c14`, `c16`), Ver 3 (`c8-native-green-run`, `c14`, `c16`), Host 3 (same),
UTC 2 (`c14`, `c16`), Exit 2 (`c14`, `c16`). Including `local-evidence.md`:
Cmd 3, Ver 4, Host 4, UTC 3, Exit 2.

---

## 2. Table 2 preamble — why raw/meta files are not standalone evidence

`c12-rust-verification-loop.txt` is the single refreshed criterion-12 evidence
file and carries the complete S3 header (and references the raw logs by name).
The `c12-raw-*` files/directories are its supporting raw stdout/stderr logs and
metadata; they are not named in the plan-S3 naming summary as standalone
`c12-{fmt,clippy,test,machete,deny}.txt` evidence files (and the top-level
`c12-raw-*.txt` set is a stale pre-fix run). Their missing plan-S3 header is
therefore **not** counted as an evidence conformance defect, but every file is
listed below with the fields it actually carries.

---

## 3. Table 1 — evidence and report files (19 files)

| # | File (under `phase5-results/`) | Type | Cmd | Ver | Host | UTC | Exit | Missing fields / notes |
|---:|---|---|:-:|:-:|:-:|:-:|:-:|---|
| 1 | `c1-goldens-check.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–34: Host L4, UTC L5, interpreter/versions L27–30, exact command L31, exit L33. |
| 2 | `c10-no-pymc-grep.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–8: command L1–2, tool version L3, host L4, UTC L5, exit L7. (`INDEX.md:20` "INCOMPLETE HEADER" is stale — current file has all fields.) |
| 3 | `c11-no-conditional-ecc-grep.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–8: same full set as c10 (exit L7). |
| 4 | `c12-rust-verification-loop.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–41: command L5/L44, host L6/L31, UTC L10–15, tool versions L36–41, per-step exits L10–15 and section exits (e.g. L281, L283, L454, L459). |
| 5 | `c14-phase4-schema-fixture.json` | evidence (JSON) | ✗ | ✗ | ✗ | ✗ | ✗ | **ALL 5.** No S3 header block; JSON starts with `criterion`/`plan`/fixture data. Has per-check `invocation` strings and verdicts (`"overall": "PASS"`) but no top-level command, tool version, host, UTC or exit code. |
| 6 | `c15-parity-doc-set-equality.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Commands L1–22; tool versions L23; host L24; UTC L25; exit codes L34 (command 1 = 0) and L38 (command 2 = 1, expected grep no-match). |
| 7 | `c16-divergence-review.md` | evidence (manual review) | ✗ | ✗ | ✗ | ✗ | ✗ | **ALL 5.** L3 `Date: 2026-12-17` only (no time/UTC designator); repo path only, no host OS; no command, tool version or exit code. |
| 8 | `c2-byte-parity-s24.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–15: command L3, UTC L5–6, cargo/rustc versions L7–8, host/uname L9–10; `EXIT CODE: 0` at L102 (footer). Non-S3 `-s24` filename suffix. |
| 9 | `c2-byte_parity-ubuntu.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–35: host L4, UTC L6, tool versions L27–28, exact command L29, exit L31. |
| 10 | `c3-native-python-byte-parity-s24.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–16: command L4, host L6, UTC L7, Python/pytest L9–10, `EXIT CODE: 0` L27. Non-S3 `-s24` filename suffix. |
| 11 | `c3-native-python-byte-parity.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Command L7–8; tool versions L12–13; host L14; UTC L15; exit L56. |
| 12 | `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–14: command L7–8, interpreter/pytest L9–10, host L11–12, UTC L5; exit L23. Filename differs from the S3 skeleton. |
| 13 | `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–14: command L7–8, interpreter/pytest L9–10, host L11–12, UTC L5; exit L23. Filename differs from the S3 skeleton. |
| 14 | `c5-codec-determinism-s24.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–12: command L1, UTC L3–4, host/uname L8–9, Python/pytest L10–11; `exit_code=0` L18. Non-S3 `-s24` filename. |
| 15 | `c7-optout-leg-s24.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–6: command L1, versions L2, host L3, UTC L4; `Exit Code: 0` L16. Non-S3 `-s24` filename. |
| 16 | `c8-native-green-run.txt` | evidence | ✓ | ✗ | ✗ | ✓ | ✓ | **Ver, Host.** 11-line file: UTC L1, CMD L2, exit L11. No tool/interpreter version and no host OS anywhere. |
| 17 | `c8-red-leg-scratch-venv.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. UTC L1; commands L4–7; host L18; Python/pytest/numpy/reedsolo L26–30; per-leg exits L107, L421, L437, L449. |
| 18 | `c9-no-tolerance-grep.txt` | evidence | ✓ | ✓ | ✓ | ✓ | ✓ | None. Header L1–8: command L1–2, tool version L3, host L4, UTC L5, exit L7. |
| 19 | `local-evidence.md` | pre-S3 QA report (tracked) | ✗ | ✗ | ✗ | ✗ | ✓ | **Cmd, Ver, Host, UTC.** Date `2026-12-13` only (L3, no time/Z); per-step commands in body table L13–19 (some abbreviated), no tool-version or host-OS header (Python 3.14.6/macOS arm64 appears only in golden-generation context L219); exit codes L10/L112 present. Self-described "QA-of-action artifact, not the exit-gate artifact" (L5–6). |

*Counts in Table 1:* standalone evidence 18 = 15 complete + 3 incomplete;
pre-S3 report 1 (4 fields missing).

---

## 4. Table 2 — supporting logs, metadata, index and helper (31 files)

All header fields absent unless shown; these files are not standalone plan-S3
evidence files. "Fields" shows what the file itself contains.

| # | File (under `phase5-results/`) | Kind | Cmd | Ver | Host | UTC | Exit | Fields / notes |
|---:|---|---|:-:|:-:|:-:|:-:|:-:|---|
| 1 | `INDEX.md` | evidence index | ✗ | ✗ | ✗ | ✗ | ✗ | Presence table only; Date 2026-12-17 in L3 (date, not UTC time). Not evidence. |
| 2 | `audit_index.py` | helper script | ✗ | ✗ | ✗ | ✗ | ✗ | Index-audit helper; no plan-S3 header. Not evidence. |
| 3 | `c12-raw-clippy.txt` | stale raw log | ✓ | ✗ | ✗ | ✗ | ✓ | `$ cargo clippy ...` + `[exit code: 1]`; no version/host/UTC (toolchain id in error only). |
| 4 | `c12-raw-extra.txt` | stale raw log | ✓ | ✗ | ✗ | ✗ | ✓ | availability commands + exits; no version/host/UTC. |
| 5 | `c12-raw-fmt.txt` | stale raw log | ✓ | ✗ | ✗ | ✗ | ✓ | env block + `$ cargo fmt --check` + exit 0; component names only, no versions/host/UTC. |
| 6 | `c12-raw-machete-deny.txt` | stale raw log | ✓ | ✗ | ✗ | ✗ | ✓ | commands + exit 101 each; no version/host/UTC. |
| 7 | `c12-raw-test.txt` | stale raw log | ✓ | ✗ | ✗ | ✗ | ✓ | `$ cargo test --locked` + exit 0 at L642; no version/host/UTC. |
| 8 | `c12-raw-versions.txt` | stale versions log | ✗ | ✓ | ✗ | ✗ | ✓ | rustc/cargo/rustfmt/... versions + per-probe exits; no run command/host/UTC. |
| 9 | `c12-raw-final-s23/clippy.log` | raw log (stale run) | ✗ | ✗ | ✗ | ✗ | ✗ | raw stderr; exit 101 in sibling `results.tsv`. |
| 10 | `c12-raw-final-s23/deny.log` | raw log (stale run) | ✗ | ✗ | ✗ | ✗ | ✗ | config error output; exit 1 in sibling `results.tsv`; datestamp inside log only. |
| 11 | `c12-raw-final-s23/fmt.log` | raw log (empty) | ✗ | ✗ | ✗ | ✗ | ✗ | 0 bytes; exit 0 in sibling `results.tsv`. |
| 12 | `c12-raw-final-s23/machete.log` | raw log (stale run) | ✗ | ✗ | ✗ | ✗ | ✗ | machete output; exit 0 in sibling `results.tsv`. |
| 13 | `c12-raw-final-s23/results.tsv` | results metadata | ✗ | ✗ | ✗ | ✗ | ✓ | Per-step exits: fmt 0, clippy 101, test 0, machete 0, deny 1; no command/version/host/UTC. |
| 14 | `c12-raw-final-s23/test.log` | raw log (stale run) | ✗ | ✗ | ✗ | ✗ | ✗ | cargo test output; exit 0 in sibling `results.tsv`. |
| 15 | `c12-raw-final-s23-retry2/clippy.log` | raw log (stale run) | ✗ | ✗ | ✗ | ✗ | ✗ | raw stderr; exit 101 in sibling `results.tsv`. |
| 16 | `c12-raw-final-s23-retry2/deny.log` | raw log (stale run) | ✗ | ✗ | ✗ | ✗ | ✗ | deny output tail "advisories FAILED"; exit 1 in sibling `results.tsv`. |
| 17 | `c12-raw-final-s23-retry2/fmt.log` | raw log (empty) | ✗ | ✗ | ✗ | ✗ | ✗ | 0 bytes; exit 0 in sibling `results.tsv`. |
| 18 | `c12-raw-final-s23-retry2/machete.log` | raw log (stale run) | ✗ | ✗ | ✗ | ✗ | ✗ | machete output; exit 0 in sibling `results.tsv`. |
| 19 | `c12-raw-final-s23-retry2/results.tsv` | results metadata | ✗ | ✗ | ✗ | ✗ | ✓ | Per-step exits: fmt 0, clippy 101, test 0, machete 0, deny 1; no other fields. |
| 20 | `c12-raw-final-s23-retry2/test.log` | raw log (stale run) | ✗ | ✗ | ✗ | ✗ | ✗ | cargo test output; exit 0 in sibling `results.tsv`. |
| 21 | `c12-raw-final-s24/chain.log` | raw log (current) | ✗ | ✗ | ✗ | ✗ | ✗ | chained output only; metadata in sibling files below. |
| 22 | `c12-raw-final-s24/chain_meta.txt` | metadata (current) | ✗ | ✗ | ✗ | ✓ | ✓ | `chain exit=0 start=2026-12-17T04:35:39Z end=2026-12-17T04:35:43Z`. |
| 23 | `c12-raw-final-s24/clippy.log` | raw log (current) | ✗ | ✗ | ✗ | ✗ | ✗ | cargo output; exit 0 in sibling `results.tsv`. |
| 24 | `c12-raw-final-s24/deny.log` | raw log (current) | ✗ | ✗ | ✗ | ✗ | ✗ | deny output; exit 0 in sibling `results.tsv`. |
| 25 | `c12-raw-final-s24/end_utc.txt` | UTC metadata | ✗ | ✗ | ✗ | ✓ | ✗ | `2026-12-17T04:35:31Z` only. |
| 26 | `c12-raw-final-s24/fmt.log` | raw log (empty) | ✗ | ✗ | ✗ | ✗ | ✗ | 0 bytes; exit 0 in sibling `results.tsv`. |
| 27 | `c12-raw-final-s24/machete.log` | raw log (current) | ✗ | ✗ | ✗ | ✗ | ✗ | machete output; exit 0 in sibling `results.tsv`. |
| 28 | `c12-raw-final-s24/results.tsv` | metadata (current) | ✗ | ✗ | ✗ | ✓ | ✓ | Header `step/start_utc/end_utc/exit`; all 5 steps + chain exit 0 with UTC ranges. |
| 29 | `c12-raw-final-s24/start_utc.txt` | UTC metadata | ✗ | ✗ | ✗ | ✓ | ✗ | `2026-12-17T04:35:18Z` only. |
| 30 | `c12-raw-final-s24/test.log` | raw log (current) | ✗ | ✗ | ✗ | ✗ | ✗ | cargo test output; exit 0 in sibling `results.tsv`. |
| 31 | `c12-raw-final-s24/versions.txt` | host/version metadata | ✗ | ✓ | ✓ | ✗ | ✗ | host/uname/PRETTY_NAME + rustc/cargo/rustfmt/clippy/machete/deny versions. |

---

## 5. `source-snapshot-s24/` accounting (697 files — not evidence output)

| Snapshot component | files | Plan-S3 header status |
|---|---:|---|
| Snapshot infrastructure: `README.md`, `git-info.txt`, `git-status-porcelain.txt`, `manifest.json`, `manifest.sha256`, `verify_snapshot.py`, `native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so` | 7 | Not evidence; n/a (manifest/README metadata, snapshot tooling, binary). |
| `tree/` copies | 690 | Repo source/doc/evidence copies, not submitted evidence; no separate S3 conformance verdict. |
| ↳ `tree/phase5-results/` (copies of phase5-results files) | 22 | 20 byte-identical to live originals (inherit Table 1 status); **2 differ**: `INDEX.md` and `c12-rust-verification-loop.txt` (snapshot captured 2026-12-17T04:34:00Z, before those later updates). |
| ↳ other `tree/` copies (`plans/` 331, `phase4-results/` 153, `tests/` 43, `memdio-rs/` 31, `benchmarks/` 22, `memdio/` 21, other 68) | 668 | Not evidence files; n/a. |
| **Total** | **697** | |

`phase5-results/` total = 50 non-snapshot files + 697 snapshot files = **747**.
The snapshot directory is untracked; it is a source snapshot, not an evidence
deliverable, and was not edited by this audit.

---

## 6. Non-header observations (for the owner; no edits made)

- **Stale INDEX entry:** `INDEX.md:20` calls `c10-no-pymc-grep.txt` "INCOMPLETE
  HEADER — missing tool version/host/UTC", but the current c10 file has command,
  tool version, host, UTC and exit code (Table 1 row 2).
- **Naming vs plan §3 skeleton:** `c2-byte-parity-s24.txt`,
  `c3-native-python-byte-parity-s24.txt`, `c5-codec-determinism-s24.txt`,
  `c7-optout-leg-s24.txt` carry non-skeleton `-s24` names, and the c4 files use
  `...-local-debian-py3.11-USE_RUST{0,1}.txt` instead of the skeleton ordering.
  Header completeness is unaffected; only naming conformance is noted.
- **Duplicate c2/c3 evidence pairs:** the older `c2-byte_parity-ubuntu.txt` /
  `c3-native-python-byte-parity.txt` and newer `-s24` files both have complete
  headers; the `-s24` pair records the later UTC/toolchain state.
- **c12 toolchain drift:** `c12-raw-versions.txt` records rustc/cargo 1.79.0
  (stale), while the refreshed `c12-rust-verification-loop.txt` and
  `c12-raw-final-s24/versions.txt` record 1.100.1; the refreshed evidence is
  internally consistent.
- **c16 is an acceptance-review document, not a command capture:** even allowing
  that, a UTC time, host OS, tool version and exit status are absent, and the
  date is only `2026-12-17`.
- Exit codes for most files are in the output footer rather than the leading
  header block (`c2-parity-s24.txt:102`, `c4*:23`, `c5:18`, `c7:16`,
  `c8-native-green-run.txt:11`, `c9/c10/c11:7`, `c15:34,38`). They are counted
  present above; if "header" is interpreted strictly as the top block only,
  those files would move Exit into the missing column.
