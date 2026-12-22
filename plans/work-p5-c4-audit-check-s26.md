# P5 C4 — live check of `plans/work-p5-c4-header-missing-s26.md` (s26)

**Task:** verify the claims in `plans/work-p5-c4-header-missing-s26.md` against live files.
**Mode:** READ-ONLY; only this report written; no source/plan/decision/evidence edit, no Git
mutation, no test/build, no benchmark, no network.
**Cutoff:** 2026-12-17 **14:35:13–14:35:54Z** · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Target doc: 3,140 B, 48 L, mtime
**13:45:12Z**; no review of it exists on disk at cutoff.

## 1. §1 Files table — exact on every field

| Claim | Live at 14:35:37Z | Result |
|---|---|---|
| `phase5-results/c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` 2,818 B, sha `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b`, mtime `2026-12-17T04:35:42Z` | size **2,818**, sha **identical**, mtime **04:35:42.43Z**, tracked, `git diff HEAD` clean | **MATCH** |
| `…USE_RUST1.txt` 2,817 B, sha `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246`, mtime `2026-12-17T04:35:51Z` | size **2,817**, sha **identical**, mtime **04:35:51.35Z**, tracked, clean | **MATCH** |
| "identical to their entries in `source-snapshot-final-s24/manifest.json`" | manifest `files[]`: RUST0 `size 2818 / 8787971e98844e41…`, RUST1 `size 2817 / 8d94c63ba0a6a146…` | **MATCH** — one nuance: both manifest entries carry `origin: untracked` (state at snapshot capture; files are tracked now — doc's claim concerns size/hash identity and holds) |

## 2. §2 Field-by-field — every row holds against file content

- **Command** yes: `:7` "Exact command (env-assignment prefix included, verbatim as run):",
  `:8` `MEMDIO_USE_RUST=0 MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q
tests/test_codec_parity_matrix.py` ✓ (RUST1 file mirrors with `=1`).
- **Tool version** yes: `:9` `# Interpreter: Python 3.11.2 (…/.venv/bin/python)`, `:10`
  `# pytest: pytest 9.2.0` ✓.
- **Host** yes: `:11` `# Host OS (true distro): Debian GNU/Linux 12 (bookworm)` + `uname -a`
  line (`Linux a7yr9xquq7 7.0.0-38-generic …`) ✓, `:13` distro note ✓.
- **UTC** partial ✓: `:5` `# Recorded (UTC): 2026-12-17T04:35:06Z (runs executed minutes
earlier, same UTC window)` — single compose-time stamp. The doc's "mtimes are 36–45 s later"
re-computed live: 04:35:42.43 − 04:35:06 = **36.4 s**; 04:35:51.35 − 04:35:06 = **45.3 s** ✓.
- **Exit code** footer-only ✓: sole occurrence `Exit code: 0` at **`:23`**, after the output
block — nothing in the leading header block (`:1–13`).
- **Snapshot id/hash: NO** ✓ — live case-insensitive grep counts in **both** files:
  `snapshot` 0/0, `HEAD` 0/0, `sha256` 0/0, `manifest` 0/0, `source revision` 0/0. Exactly the
  doc's "grep counts 0 for each".

## 3. §3 Result claims — hold

- Sole fully-absent field = **snapshot id/hash** ✓ (§2 evidence above).
- Weak fields (compose-time UTC; footer exit code) ✓ as verified.
- "No `HEAD`/commit, no input hashes, no source-freeze identifier" ✓; "external mitigation:
files … manifest-pinned at the `p5-final-s24` snapshot, but the header does not record it" ✓ —
manifest pins both (size+hash) while the header is silent.
- "`phase5-results/INDEX.md:14` describes the header as 'proper evidence header'" ✓ — the
phrase occurs verbatim on row 4 (line 14) of `phase5-results/INDEX.md`, under **PRESENT (local
Debian py3.11)** / supervisor Local-only decision. The doc's "overstates it under the six-field
standard" is a judgement consistent with §2 (5 of 6 fields present, one absent).

## 4. Standard cited — exists and matches the six-field list

`plans/work-p5-evidence-header-audit-final-s24.md` (14,989 B): `:4–23` define the six required
fields — **command, tool version, host, UTC timestamp, exit code, snapshot id/hash** — verbatim,
including the Host/UTC/Exit/Snapshot-id table rows quoted by the doc. (Note: that file's own
`snapshot_id` row requires a `snapshot_id`/`identity_digest`/manifest-digest marker — the exact
field the C4 headers lack, so the doc's framing is faithful to the cited standard.)

## 5. Bottom line

`work-p5-c4-header-missing-s26.md` is **accurate on every checkable claim**: file
identities (size/hash/mtime/tracked/clean), manifest pinning, line-by-line header positions,
the zero grep counts for snapshot/HEAD/sha256/manifest markers, the 36–45 s compose-to-mtime
delta, and the INDEX:14 "proper evidence header" overstatement cite. One nuance to record:
manifest `origin: untracked` reflects capture-time state (files now tracked) — the doc's claim
is about size/hash identity, which matches exactly. The doc itself is **unreviewed** at this
cutoff. No verdicts created or inferred.

## 6. Read-only compliance

Commands: `date`, `git rev-parse/status/ls-files/diff`, `stat`, `sed`, `awk`, `grep`,
`wc`, `sha256sum`, `python3` (manifest + mtime arithmetic). Only this file written; no edits
elsewhere, no Git mutation, no tests, no benchmark, no network.
