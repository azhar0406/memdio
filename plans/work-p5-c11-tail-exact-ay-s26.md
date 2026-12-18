# P5-C11-TAIL-EXACT-AY-S26 — L5–L9 of `c11-no-conditional-ecc-grep.txt`, verbatim

**Task:** quote lines 5–9 verbatim of `c11-no-conditional-ecc-grep.txt`.
**Mode:** READ-ONLY. Only this report file was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command; no benchmark, build or test; no network call.
**Capture:** **2026-12-17T17:19Z** (UTC, s26) · root `/home/node/work/memdio` · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). Baseline tracked changes: ` M memdio-issues.md`,
` M status.md` (neither touched here).

## 0. Path resolution (stated up front)

The assigned name `c11-no-conditional-ecc-grep.txt` has **no root-level file**; the single file in the
tree with that basename is `phase5-results/c11-no-conditional-ecc-grep.txt`, the canonical C11 evidence
file cited by every prior C11 report (`plans/work-p5-c11-evidence-facts-aq-s26.md:4`,
`plans/work-p5-c11-evidence-name-s26.md:11–12`). The match is unique, so this report quotes that file and
names the full path in every table. No file was created, moved or renamed.

## 1. File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c11-no-conditional-ecc-grep.txt` |
| Size | **399 bytes** |
| Lines | **9** (9 LF, 0 CR, final `\n` present) |
| SHA-256 | **`8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e`** |
| MD5 | `5c49a476b86662ec935668f3568a9afa` |
| Git | tracked, clean (`git status --porcelain` empty for the path); single add `dfdef82` (2026-12-17T08:28:07Z) |
| HEAD blob | **`004f8a83f6d800016d71de4d8e8e76616075dcbd`** |
| birth / mtime / mode | `2026-12-16 18:24:28.629067873Z` / `2026-12-16 18:45:20.384127561Z` / `644` |
| Non-ASCII | exactly **1** × `—` U+2014, on L9 (inside the quoted window) |

The file is 9 lines total, so **L5–L9 are its last five lines** — the requested window is the file's
tail, not just a mid segment. Snapshot provenance: both the final-s24 manifest (1,542 entries, which also
lists the nested stable copy) and the stable-s24 manifest (691 entries) record this path at 399 B /
`8c002f6e9789…` / mode `0o644` / origin `untracked`; both tree copies are **byte-identical** to the live
file (`cmp`). The `untracked` origin is capture-time state — the file is tracked now (single `dfdef82`
add at 08:28Z).

## 2. L5–L9, verbatim (byte-exact block)

```
UTC timestamp: 2026-12-16T18:45:09Z

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

Line map: L5 UTC stamp · **L6 empty** · L7 exit code with rationale · L8 `Output:` · L9 the
four-space-indented result line containing the em dash. The blank L6 is content; the four leading spaces
on L9 are content.

## 3. Per-line measurements (L5–L9)

| Line | Chars | Bytes | Byte offsets (0-based) | Leading spaces | Trailing spaces |
|---:|---:|---:|---|---:|---:|
| L5 | 35 | 35 | 262–296 | 0 | 0 |
| L6 | 0 | 0 | 298 (empty) | 0 | 0 |
| L7 | 55 | 55 | 299–353 | 0 | 0 |
| L8 | 7 | 7 | 355–361 | 0 | 0 |
| L9 | 33 | **35** | 363–397 | 4 | 0 |

Tail span **bytes 262–397 = 136 bytes** (the five lines joined by four newlines); the L9-terminating
newline sits at byte 398, so the last five lines plus the terminating `\n` are the file's final 137 of
399 bytes (L1–L4 occupy bytes 0–260).

Byte-exactness notes:

- **L9** is **35 bytes for 33 characters** because of one `—` (U+2014, 3 bytes); the sentence is
  `    (no output — empty match set)` with a single space before and after the dash.
- **L6 is empty**; a quote that jumps from the UTC line straight to `Exit code:` loses a line and one
  newline.
- **L9's four leading spaces** are indentation of the recorded output; `cat -A` shows spaces, not tabs.
- The window is **not** pure ASCII: the one em dash in the whole file is exactly this L9 dash, so
  replacing it with `-` or `--` changes both characters and byte count.
- L7's parenthetical `(expected: inverted grep found no matches)` is the file's own rationale for
  `Exit code: 0`; quoting it is not a claim that the grep was re-run here.

## 4. What L5–L9 is (and what it is not)

The window is the file's **provenance tail plus recorded exit**: the UTC stamp (L5), the exit line with
its "inverted grep" rationale (L7), and the `Output:` label with the empty match set (L8–L9).

It is **not** the command or tool header: L1–L4 carry the command
(`! grep -n 'except ImportError' memdio/core/encoder.py`, four-space indented), the tool versions (GNU
grep 3.8; bash 5.2.15), and the host OS (Debian 12, kernel 7.0.0-38-generic). A scope caveat carried by
other documents — not re-verified here — is that the recorded command greps `memdio/core/encoder.py`, not
`memdio_rs/__init__.py` (`plans/phase5-c16-truncation-companion-draft-s24.md:340,455`); the quoted
`(no output — …)` therefore reports the *recorded* path only.

## 5. Consistency with other records

| Record | Claim | Live check |
|---|---|---|
| `plans/work-p5-c11-evidence-facts-aq-s26.md:15–18,59` | 399 B / 9 L (well, 9 L total) / sha `8c002f6e…`; L3 tool, L4 host, L5 UTC `2026-12-16T18:45:09Z`, L7 exit | ✅ identical; L5/L7 content matches §2 |
| `plans/work-p5-c11-evidence-name-s26.md:11–14` | path `phase5-results/…`; 399 bytes; sha `8c002f6e…` | ✅ identical |
| `plans/work-p5-evidence-index-stale-rows-verify-s24.md:26` | header present, tracked, 399 B, L3–L5 tool/host/UTC | ✅ |
| `plans/phase5-c16-truncation-companion-draft-s24.md:340,438` | c11 399 B; D4 closed/rescinded with a scope caveat on the grepped path | ✅ size; scope caveat restated as context (§4), not re-judged |
| `plans/work-p5-phase5-final-report-draft-s24.md:46` | criterion 11 PASS via this file; `review-p5-c10-c11-c15-verify-fix-s24.md` APPROVED | ✅ path/approval reference |
| `phase5-results/INDEX.md:21` (row 11) | `PRESENT`; “`c11-no-conditional-ecc-grep.txt` + pointer to c4” | ✅ file present; row carries no verdict text |
| final-s24 (1,542) / stable-s24 (691) manifests | 399 B, `8c002f6e9789…`, mode `0o644`, origin `untracked` | ✅; both tree copies byte-identical (`cmp`) |

No document states a different size or hash for this path.

## 6. Method and read-only statement

- Read-only commands: `wc -l -c`, `sha256sum`, `md5sum`, `stat`, `ls -l`, `find`, `sed -n`, `cat -A`,
  `cmp`, `grep -n`, `git ls-files --error-unmatch`, `git status --porcelain`, `git rev-parse HEAD:<path>`,
  `git log -1`, plus independent `hashlib` re-hashing, byte splitting, offset arithmetic and codepoint
  census with `.venv/bin/python`.
- The quoted block was extracted from the file's own bytes and compared for exact equality with the live
  L5–L9 (136 bytes, including the empty L6, the four-space L9 indent and the em dash); it was not retyped
  from memory.
- No test, build, benchmark or gate was run; the recorded inverted grep and its `Exit code: 0` were **not**
  re-executed.

Only `plans/work-p5-c11-tail-exact-ay-s26.md` was written. No source, plan, review, decision or evidence
file was edited; no Git-mutating command was run.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c11-tail-exact-ay-s26.md` | created (this report) |

---

*Read-only at HEAD `e1b9066` on 2026-12-17T17:19Z; sizes, hashes, offsets and Git states are capture-time.*