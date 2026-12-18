# P5-INDEX-C2-ROW-S26 — INDEX.md row for criterion 2 vs. live C2 evidence identity

**Task:** Compare the INDEX.md row for criterion 2 against live C2 evidence identity and report
mismatches with citations.
**Mode:** READ-ONLY. Only this report file is written. No source edits, no Git mutations, no
network.
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. INDEX.md — the criterion-2 row (L12)

File: `phase5-results/INDEX.md`, 8,095 B / 83 L, **tracked** (committed).

```
| 2 | Rust byte parity | `c2-byte_parity-{ubuntu,macos}.txt` (2) + `ci/<run-id>/byte_parity-{os}.log` | **PRESENT (ubuntu)** | macOS file **PENDING** (needs macOS run). Ubuntu file has proper evidence header. |
```

Other L2-related rows in the INDEX:

- L39: `- **c2:** macOS file missing (needs macOS run or skip in rerun checklist)`
- L51: `- **Present but needs redo/header:** c2 (macos file missing), …`
- L53: `- **Partial:** c2 (ubuntu only), …`
- L60: `✅ **c2:** Host OS, UTC timestamp, tool versions, exact command, working dir, exit code`
- L83: `5. **macOS run for c2:** Either run c2 on macOS or mark c2 as macOS-only …`

**The C2 row carries no byte-counts, line-counts, or SHA-256** — only filenames, a status token
(`PRESENT (ubuntu)`), and a note that the macOS file is PENDING. It is therefore not a
byte-identity claim; it is an existence/naming/status claim. There are **0** C2 byte-count
references anywhere in INDEX.md (`grep -c "4,5|4538|4,2|4249|7,5|7551"` ⇒ 0).

## 2. Live C2 evidence files (all three)

| File (as present live) | Bytes | Lines | SHA-256 (16-hex) | mtime | git |
|---|---:|---:|---|---|---|
| `c2-byte_parity-ubuntu.txt` (the INDEX-named file) | 4,538 | 92 | `f93049874d5ddde4` | 2026-12-17 03:28:32Z | tracked |
| `c2-byte-parity-s24.txt` (superseding s24 capture) | 4,249 | 102 | `4d16dd2fdad8…` | 2026-12-17 06:51:53Z | tracked |
| `c2-byte-parity-final-s24.txt` (final, C2-VERDICT=PASS) | 7,551 | 148 | `b3edf050087c…` | 2026-12-17 07:52:13Z | tracked |

`c2-byte_parity-macos.txt` — **ABSENT** (the INDEX correctly says PENDING, needs macOS run).

## 3. Row-by-row mismatch check against live

| # | INDEX row claim (L12 + corollaries) | Live | Mismatch? |
|---|---|---|---|
| 1 | File name `c2-byte_parity-ubuntu.txt` | present, 4,538 B / 92 L / sha `f9304987…`, tracked | **NO** — exact name match, file present |
| 2 | `PRESENT (ubuntu)` | ubuntu file exists | **NO** — consistent |
| 3 | macOS file `PENDING` (needs macOS run) | `c2-byte_parity-macos.txt` absent | **NO** — consistent |
| 4 | `Ubuntu file has proper evidence header` | `c2-byte_parity-ubuntu.txt` carries Host OS, UTC, tool versions, command (L60 header-check also ✅ c2) | **NO** — but see M3 |
| 5 | `c2-byte_parity-{ubuntu,macos}.txt` (2) — exactly 2 files | **3** live C2 `c2-*` files; the two named in the row: ubuntu present, macos absent | **NO (for the two named)** — see M1 |
| 6 | `ci/<run-id>/byte_parity-{os}.log` | no `phase5-results/ci/` directory (source-generated, not file-evidence) | **NO** — as expected for local-only evidence; not a file-existence claim for local runs |
| 7 | Header-field completeness (L60) | header present in all 3 live C2 files | **NO** — consistent |

## 4. Mismatches found

### M1 — the live C2 `ubuntu` evidence file is the older of three; the row does not name the two newer superseding files

- INDEX L12 names **only** `c2-byte_parity-ubuntu.txt` (and the absent `…macos.txt`).
- Live C2 has **three** `c2-*` files. The two newer ones — `c2-byte-parity-s24.txt` (4,249 B /
  102 L, sha `4d16dd2f…`, 06:51:53Z) and `c2-byte-parity-final-s24.txt` (7,551 B / 148 L,
  sha `b3edf050…`, 07:52:13Z, ending `C2-VERDICT=PASS`) — are **not named in the INDEX row**.
- The INDEX tracks the C2 evidence at a single-file granularity (the first ubuntu capture) and
  does not record the s24 superseding pair. **The row is not wrong, but it is a stale,
  single-file view** — it omits the two newer C2 captures (including the final `C2-VERDICT=PASS`
  record). The ubuntu file the row cites is a valid, present, header-complete file.
- **Severity:** LOW (completeness, not accuracy). No byte-identity or sha claim is contradicted;
  the named file exists and is header-complete. This is an index-refresh gap, not a mis-statement.

### M2 — the missing `macos` file is correctly flagged PENDING (no mismatch)

- `c2-byte_parity-macos.txt` is absent; the row correctly says `macOS file PENDING`. **No
  mismatch** — recorded for completeness.

### M3 — no index-level C2 byte/line/sha to compare against

- The row carries **no** byte-count, line-count, or SHA-256; the absence of such identity fields in
  INDEX.md means the row is an existence/status claim, not a byte-identity claim. There is
  **nothing to diff at the byte level** from the row itself. If a downstream consumer relies on
  the INDEX row for byte identity, that identity must come from the live files (recorded in §2
  above), not from the row. **Not a mismatch; a reminder that the INDEX row is not an identity
  authority.**

## 5. Bottom line

- The INDEX C2 row (L12) is **accurate in everything it affirmatively states**: `c2-byte_parity-ubuntu.txt`
  exists (4,538 B / 92 L / sha `f9304987…`), has a proper header, is named correctly, and the macos
  half is correctly flagged PENDING/absent.
- **One mismatch of type completeness (low severity):** the row names a single C2 file whereas the
  live tree holds three `c2-*` evidence files; the INDEX omits the two newer superseding C2
  captures (`c2-byte-parity-s24.txt`, `c2-byte-parity-final-s24.txt`). The final capture carries
  `C2-VERDICT=PASS` and is the more representative live identity.
- No byte-level identity claim in the row is contradicted; the row is an existence/status record,
  and on that basis it is unbroken. The staleness is an index-refresh omission, not a false
  statement.

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network;
no benchmark.*