# P5-C16-EVIDENCE-LINES-F-S26

**Revision:** applies `plans/review-work-p5-c16-evidence-lines-f-s26.md` (CHANGES_REQUESTED, 3 changes);
supersedes the s26 original. Verified facts unchanged. — size, lines and sha256 of the C16 divergence review

**Task:** record, live and read-only, the size, line count and SHA-256 of
`phase5-results/c16-divergence-review.md`.
**Mode:** READ-ONLY. Only this report was written. No source, evidence, plan or INDEX file was
edited; no Git-mutating command; no benchmark, build or test.
**Capture:** 2026-12-17T15:11:23Z (UTC, s26) · root `/home/node/work/memdio` · branch
`phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Recorded values

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| **Bytes** | **15,496** (`wc -c` = `stat` size = `len(open(...,'rb').read())`) |
| **Lines** | **243** newline-terminated (`wc -l` = 243, `\n` count = 243) **+ 1 unterminated line** → **244 logical lines** (`len(bytes.splitlines())` = 244); **no trailing newline**, LF only, no CR |
| **SHA-256** | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** |
| MD5 (cross-reference) | `254e44a34d997bb437710ac6a0c842df` |
| Non-ASCII bytes | 232 (em dashes, arrows, typographic quotes/marks in the prose) |
| Git blob | `5c941869a5bed11544ccabb68090d2b9f5bef388`, `100644 blob` in the `dfdef82` tree |
| Git | tracked (`git ls-files --error-unmatch -- <path>` succeeds), clean (`git status --porcelain -- <path>` = 0 lines; `phase5-results` dirty = 0); last commit `dfdef82` 2026-12-17T08:28:07Z |
| mtime | `2026-12-17 04:28:24.225946642Z`, mode 644 |
| birth time | `2026-12-17 04:24:03.894934228Z` (first written 4 min 20 s before the final mtime) |
| Snapshot copies | three byte-identical copies (15,496 B / `f8c77bdc…c1da`) under `source-snapshot-final-s24/tree/phase5-results/`, `source-snapshot-s24/tree/phase5-results/`, and the nested `source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/phase5-results/` |

## 2. Line accounting (the number to quote carefully)

`wc -l` reports **243** because it counts `\n` bytes, and this file does **not** end with a newline:
its final content line (L244) runs to EOF.

- 243 `\n` bytes → 243 terminated lines (L1–L243).
- L244 is **unterminated**: the last 11 bytes, in hex, are `31 2d 37 33 35 60 20 28 60 23 5b` (the
  end of the source-path text followed by the opening attribute fragment `` (`#[ ``), and there is
  no `\n` after it.
- `bytes.splitlines()` gives 244, which is the number of logical text lines.

So: **243 newline-terminated lines, 244 logical lines, 15,496 bytes, no trailing newline.** A report
that says "243 lines" is correct only in the `wc -l` sense; the file has 244 lines of text of which
the last is incomplete.

## 3. Structure map (243 terminated lines + truncated L244)

| Line(s) | Content |
|---|---|
| 1 | `# CRITERION-16 DIVERGENCE REVIEW — Python fallback vs Rust native` |
| 3 | `Date: 2026-12-17 · Repo: /home/node/work/memdio · Branch phase5-parity (HEAD c1ec536)` |
| 4–7 | verbatim criterion-16 quotation from `plans/phase5-exit-criteria.md` |
| 9–10 | read-only mode statement (this file is the only created artifact) |
| 12–26 | `## Governing rulings consulted` — Rulings B and A, the 2026-12-13 supervisor scope decision, `PARITY.md` §1.2/§1.3, `plans/phase5-exception-ledger.md` |
| 28–36 | `## Deviation register` with the status legend (APPROVED / STALE-CLOSED / UNDOCUMENTED-DEVIATION) |
| 38–75 | `### D1` — MEM3 signal: Rust `encode()` frames no ECC/zlib, Python fallback does — **UNDOCUMENTED-DEVIATION** |
| 76–79 | `### D1′` — the `_encode_bytes`/`_decode_bytes` pair question — `**NOT a real divergence**` |
| 80–109 | `### D2` — MEM3+MC3M decode FFT zero-padding / bin resolution — **APPROVED (N1)** |
| 110–177 | `### D3` — Rust `ReedSolomonECC::decode` trailing-partial-block silent fallback — **UNDOCUMENTED-DEVIATION (severe)** |
| 178–241 | `### D4` — reedsolo `ImportError` substitution — **UNDOCUMENTED-DEVIATION (severe, load-bearing)**; the section's own closing paragraph **rescinds D4** ("pre-H8 artifact … the H8 diff applied") |
| 242–244 | `### D5` — `encode_to_signal_py` / `mc3m_bytes_to_slots` / `mc3m_slots_to_bytes` absent from `memdia_rs` — **UNDOCUMENTED-DEVIATION (intentional)**; **cut off mid-sentence at L244** |

## 4. Header fields checked against live facts

| Claim | Live check | Result |
|---|---|:---:|
| `Date: 2026-12-17` | file mtime is 2026-12-17T04:28Z | ✅ |
| `Repo: /home/node/work/memdio` | this is the repo root | ✅ |
| `Branch phase5-parity` | current branch is `phase5-parity` | ✅ |
| `HEAD c1ec536` | `c1ec536` is a real commit (`git cat-file -t` → `commit`, 2026-12-13T01:03:25+05:30) and an ancestor of `dfdef82`; it was not the tip at the file's 04:28Z mtime window in this branch's history (two commits `8a16bad`, `64fae9b` sit between it and `dfdef82`), but a detached/worker worktree HEAD at capture is not reconstructible now | ⚠ capture-time claim, plausible, unverifiable |
| criterion quote (`:4–7`) | textual wording matches criterion 16 at `plans/phase5-exit-criteria.md:20` modulo line wrapping (reflowed over four lines) and omitted Markdown emphasis (the artifact strips the bold markers around the opening requirement and `Local-only.`) | ✅ wording match (not verbatim) |

## 5. Truncation — known, already tracked (stated here so the numbers are not misread)

The file ends mid-token: L244 stops partway through its final text with no closing text and
no trailing newline, so D5 is incomplete. This is **already a known open item**, not a new finding:

- `plans/phase5-c16-truncation-companion-draft-s24.md` pins exactly these facts
  (`15,496 B`, `wc -l 243` → "243 newline-terminated lines + 1 unterminated L244",
  sha256 `f8c77bdc…c1da`, last 5 bytes `` (`#[ ``, tracked, clean) and drafts a forward companion
  without touching the original; the companion write is behind an authorization gate.
- `plans/work-p5-c16-completion-plan-s24.md` (A–H spec) and
  `plans/work-p5-c16-truncation-repair-plan-fix2-s24.md` are the repair plans; C16 stays
  PENDING until the companion exists.
- The prior count report `plans/work-p5-c16-lines-s26.md` recorded the same 243 / 15,496 B / sha
  `f8c77bdc…c1da`; it matches this measurement but does not mention the unterminated L244.

Nothing in this file may be treated as a completed criterion-16 record: D1, D3 and D5 are marked
UNDOCUMENTED-DEVIATION in its own text, D4 is rescinded inside the file, and D5 is truncated.

## 6. Note on `phase5-results/INDEX.md` (not part of this evidence file)

- `INDEX.md:26` row 16 — "**PENDING** … Needs rerun after source fixes land" — consistent with the
  truncated/incomplete state above.
- `INDEX.md:50` — "**Entirely missing (5):** c5, c6, c7, c13, c16" — false live: c16 is present
  (15,496 B, tracked, clean), merely truncated.
- `INDEX.md:55`, `:79` — "PENDING rerun … c16" — consistent with the pending repair.

Correcting the INDEX is INDEX-owner work; the evidence file itself was not edited.

## 7. Read-only statement

Only this report was written. No source, evidence, plan or INDEX file was edited; no Git-mutating
command; no network call; no `pytest`, `cargo`, build or benchmark. Facts came from `ls`, `wc`,
`sha256sum`, `md5sum`, `stat`, `nl`, `grep`, `tail`/`od`, `git ls-files`, `git status`, `git log`,
`git cat-file`, `git hash-object`, `git ls-tree`, `git merge-base`, `find`, and an in-memory byte
read/split with `.venv/bin/python`.

---

*Read-only at HEAD `e1b9066` on 2026-12-17T15:11:23Z; values are capture-time.*