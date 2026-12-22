# P5-C1-HEADER-LINES-Q-S26 — lines 1–12 of c1-goldens-check-final-s24.txt + field verification

**Task:** Print lines 1–12 of `phase5-results/c1-goldens-check-final-s24.txt` verbatim, verify the
tool / host / UTC / exit fields live, and record the file's size and SHA-256.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The file was read
statically; the `--check` command was **not** re-executed (the generator `--check` was not run).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File identity (re-measured live)

| Field | Value |
|---|---|
| Path | `phase5-results/c1-goldens-check-final-s24.txt` |
| Lines (`wc -l`) | **80** |
| Bytes (`wc -c`) | **5,093** |
| SHA-256 | `0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea` |
| mtime | 2026-12-17 07:52:11Z |
| mode | 0644 |
| Git | tracked, clean |

## 2. Lines 1–12 verbatim (byte-exact, from `cat -A`)

| Line | Content |
|---:|---|
| 1 | `# CRITERION 1 — PYTHON GOLDENS --CHECK TWICE (FINAL FREEZE s24)` |
| 2 | `# Repo: /home/node/work/memdio` |
| 3 | `# Branch: phase5-parity` |
| 4 | `# HEAD: 64fae9be3e4e729893fcbe87dc66d3e42e71062e (64fae9b)` |
| 5 | `# Host: Linux a7yr9xquq7 7.0.0-38-generic #38-Ubuntu SMP PREEMPT_DYNAMIC Fri Sep  4 09:10:14 UTC 2026 x86_64 GNU/Linux` |
| 6 | `# OS: Debian GNU/Linux 12 (bookworm)` |
| 7 | `# UTC evidence header captured: 2026-12-17T07:52:11Z` |
| 8 | `# Frozen snapshot: phase5-results/source-snapshot-final-s24` |
| 9 | `#   snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` |
| 10 | `#   manifest.json sha256: b3944c7e104ee8cce409534b268f9e3b1b907e71b4f2b302c378eb11dc435808` |
| 11 | `#   manifest.sha256 matches: True` |
| 12 | `#   identity_digest: faa149c6a9bf7737f64632ed40cd8f4f1984f702b7d1a6d3a2b0b4f2df802e88` |

## 3. Required-field verification (live)

| Field | Line(s) | Value recorded | Live verification | Pass |
|---|---|---|---|---|
| **Host** | L5 | `Linux a7yr9xquq7 7.0.0-38-generic … x86_64 GNU/Linux` | full `uname -a` string present (L5) + OS (L6) | ✅ |
| **UTC** | L7 | `2026-12-17T07:52:11Z` (evidence header captured) | ISO-8601 UTC timestamp present; per-run UTC start (L59, L70) and end (L60, L71) all within 07:52:09–07:52:11Z | ✅ |
| **Tool** (versions) | L42–L49 | Python 3.11.2, rustc 1.85.0, cargo 1.85.0, maturin 1.16.0, pytest 9.2.0 | versions block present (L42–L49); `Commands to run` (L50–L52) lists the `--check` command | ✅ |
| **Exit** (both runs) | L61, L72 | `exit code: 0` (RUN 1), `exit code: 0` (RUN 2) | two `exit code: 0` lines + VERIFY SUMMARY confirming `run 1: exit code 0` / `run 2: exit code 0` (L78–L79); both runs output `--check OK: no drift` (L63, L74) | ✅ |

All four required fields are present.

## 4. Provenance pins in the header (L4, L9–L12) — cross-checked live

| Claim in header | Live check | Result |
|---|---|---|
| L4 `HEAD: 64fae9be…` (`64fae9b`) | `git merge-base --is-ancestor 64fae9be3e… HEAD` | **ancestor of HEAD** ✅ |
| L9 `snapshot_id: p5-final-s24-20261217T075112Z-faa149c6` | `manifest.json` `snapshot_id` field | **MATCH** ✅ |
| L10 `manifest.json sha256: b3944c7e104e…35808` | `sha256sum source-snapshot-final-s24/manifest.json` | **MATCH** (`b3944c7e…35808`) ✅ |
| L12 `identity_digest: faa149c6a9bf…` | `manifest.json` `identity_digest` field | **MATCH** ✅ |

The header's frozen-snapshot provenance resolves live to the canonical FINAL manifest
(`phase5-results/source-snapshot-final-s24/manifest.json`, 1,542 files).

## 5. Conclusion

`phase5-results/c1-goldens-check-final-s24.txt` is **5,093 bytes / 80 lines**, SHA-256
`0b8f76d477c18c278fd3c73c7e5f080959c2d1ac627a14c691279b59ee0a6aea`, tracked and clean. Lines 1–12
are recorded verbatim above. All four required header fields — **Host** (L5), **UTC** (L7),
**Tool/versions** (L42–L49), and **Exit** (`exit code: 0` at L61 and L72, both runs `--check OK: no
drift`) — are present and byte-exact. The four provenance pins in the header (HEAD `64fae9b`,
`snapshot_id`, manifest SHA-256, `identity_digest`) all resolve live to the FINAL snapshot
manifest. The header is complete and consistent. **0 defects.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark; the `--check` generator command was not re-run.*