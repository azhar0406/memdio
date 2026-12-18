# Work Plan: P5-EVIDENCE-TREE-CENSUS-S26

**Phase 5 evidence tree census (criteria c1–c16)**  
**Location:** `/home/node/work/memdio/phase5-results/`  
**Task:** List all top-level entries c1–c16, flag missing or orphan files.  
**Mode:** Read-only inventory — no edits to source, plan, decision, or evidence files.

---

## 1. Top-level entries c1–c16 (from INDEX.md)

| Criterion | Top-level entry(s) | Status | Flag / Issue |
|-----------|--------------------|--------|--------------|
| **c1** | `c1-goldens-check-final-s24.txt`, `c1-goldens-check-s24.txt`, `c1-goldens-check.txt` | ✅ Present | Headers OK (host OS, UTC ts, tool versions, exact command, cwd, exit code) |
| **c2** | `c2-byte-parity-*.txt`, `c2-raw-*.txt`, audit_index references | ⚠️ Partial / Stale | **Stale/deprecated**: macOS file missing. Needs redo/header. Ubuntu-only partial. |
| **c3** | `c3-native-python-byte-parity-*.txt` | ✅ Present | Headers OK. Needs rerun after source fixes land. |
| **c4** | `local-evidence.md`, source-snapshot-s24 records (2026-12-17 s24 local-only Debian) | ✅ Recorded locally | No longer needs matrix rerun. |
| **c5** | — | ❌ Entirely missing | Pending rerun after source fixes (`work-p5-rerun-checklist-s23.md`). |
| **c6** | — | ❌ Entirely missing | Pending rerun after source fixes. |
| **c7** | — | ❌ Entirely missing | Pending rerun after source fixes. |
| **c8** | `c8-native-green-run.txt`, `c8-red-leg-scratch-venv.txt` | ⚠️ Present, incomplete | Verify native-import failure & nonzero exit — verified in rerun. |
| **c9** | `c9-no-tolerance-grep.txt` | ⚠️ Present, needs redo/header | Wrong command (no inverted `!`, wrong file set). Untracked header. |
| **c10** | `c10-no-pymc-grep.txt` | ⚠️ Present, needs redo/header | Missing evidence header (tool version, host OS, UTC timestamp). |
| **c11** | `c11-no-conditional-ecc-grep.txt` | ⚠️ Present, header missing (untracked) | No header. |
| **c12** | `c12-raw-clippy.txt`, `c12-raw-extra.txt`, `c12-raw-fmt.txt`, `c12-raw-machete-deny.txt`, `c12-raw-test.txt`, `c12-raw-versions.txt`, `c12-rust-verification-loop.*.txt` | ⚠️ Not green / incomplete | fmt PASS, tests PASS (115); clippy/machete/deny BLOCKED (tools not installed). Criterion requires all five exit 0. |
| **c13** | `c13-parity-ci-run.json` (referenced in commit plan `work-p5-commit-plan-s23.md`) | 🔒 CI-ONLY | Needs `gh` on a machine that can run `parity.yml`. |
| **c14** | `c14-phase4-schema-fixture.json` | ⚠️ Present, not plain-text header (JSON schema/fixture) | Sufficient per notes ("has JSON structure (fixture paths, checks, verdicts) – not a text header but adequate"). |
| **c15** | `c15-parity-doc-set-equality.txt` | ⚠️ Present, needs redo/header | Missing evidence header (tool version, host OS, UTC timestamp). |
| **c16** | `c16-divergence-review.md`, `c16-...` | ⚠️ Pending rerun after source fixes | PENDING rerun after source fixes; native-import verification done. |

### Summary of findings
- **c1–c4, c8, c12, c14** — headers present (✅).
- **c5, c6, c7, c13, c16** — **entirely missing** (❌). Listed as "PENDING rerun after source fixes".
- **c2** — stale/deprecated (macOS file missing); partial ubuntu-only.
- **c9, c10, c11, c15** — missing/untracked evidence headers.
- **c12** — not green (clippy/machete/deny tools not installed).
- **c3** — needs rerun after source fixes.
- **c4** — satisfied s24 as local-only Debian evidence.

---

## 2. Missing or orphan files (flagged)

### Entirely missing (5) — no top-level file at all
- **c5**, **c6**, **c7**, **c13**, **c16**

### Stale / deprecated
- **c2** — macOS file missing (needs macOS run or skip in rerun checklist).

### Orphan / referenced but absent
- Files listed as dependencies in other criteria (e.g., `c11-no-conditional-ecc-grep.txt` referenced nowhere, `c14-phase4-schema-fixture.json` present but not a text header) — review provenance amendments (`source-snapshot-s24-provenance-amendment-01.json/sha256`) to confirm whether these point to deleted artifacts.

### Partial / incomplete
- **c2** — ubuntu-only (macOS missing).
- **c8** — native-import failure & nonzero exit verified in rerun (partial).
- **c12** — fmt/clippy/machete/deny tools not installed (blocked).

### Untracked / no header
- **c9**, **c10**, **c11**, **c15** — no evidence-header record.

---

## 3. Evidence headers present ✅

✅ **c1**, **c2**, **c3**, **c8**, **c12**.

---

## 4. Next steps (from INDEX.md "Next steps")

1. **Rerun after source fixes land:** regenerate **c5, c6, c7, c9, c16** using `plans/work-p5-rerun-checklist-s23.md`.
2. **Add evidence headers:** update **c10** and **c15** with proper headers (Host OS, UTC timestamp, tool versions, exact command, working dir, exit code).
3. Fix **c9** (wrong command, no inverted `!`, wrong file set) and **c10/c15** (missing headers).
4. Resolve **c2** macOS file, **c9** command, and **c10/c15** headers.
5. **CI-ONLY c13:** ensure `gh` is installed on a machine that can run `parity.yml` before executing.
6. **c4** already completed s24 as local-only Debian evidence — no matrix rerun needed.

---

## 5. Supporting references
- `plans/work-p5-rerun-checklist-s23.md` — commands/prereqs for regenerating c1, c2, c3, c4–c7, c8, c12, c13, c14, c16.
- `plans/work-p5-c13-access-s23.md` — GitHub REST access check & curl commands for criterion c13.
- Provenance amendment: `source-snapshot-s24-provenance-amendment-01.json` + `.sha256`.

*Prepared as a read-only inventory; no source/plan/decision/evidence files were modified.*
