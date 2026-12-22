# WORK — C16 divergence review: size, hash and truncation (session 26, read-only) — FIX

**Task:** verify size, hash and truncation of `phase5-results/c16-divergence-review.md` live.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

> **Revision note (this file):** This is a fix of `plans/work-p5-c16-orig-check-s26.md` (SHA-256
> `5f47ce1d571245817638a8b4e802a383d47f5eb1de74398f3fa9b5ce08c8f465`). Per
> `plans/review-work-p5-c16-orig-check-s26.md` (CHANGES_REQUESTED), the **single required change** is applied:
> the malformed terminal-text quotation in the §2 truncation prose is corrected to quote the **full,
> byte-exact** live final logical line. All other facts, §1 table, §3 conclusion, §4 commands and §5 files
> are **verbatim unchanged** from the original report. The committed-truncation and no-earlier-version
> conclusions remain unchanged.

## 1. Live facts

| Property | Live value | Recorded in reports | Verdict |
|---|---|---|---|
| Size | **15,496 B** | 15,496 B (`work-p5-c16-truncation-companion-draft-fix-s24.md:50`, `review-p5-c16-truncation-audit-s24.md:8`) | ✅ |
| sha256 | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** | `f8c77bdc…` (same reports; full value in `review-phase5-c16-truncation-companion-draft-s24.md:12`) | ✅ |
| `wc -l` | 243 newline-terminated lines | 243 | ✅ |
| `splitlines()` | **244** lines (unterminated final line) | 244 | ✅ |
| Final newline | **absent**; last byte `0x5b` = `[` | "no final newline (last byte `0x5b`)" (`review-p5-c16-truncation-audit-s24.md:8`) | ✅ |
| Last content | <code>`memdia-rs/src/lib.rs:641-735` (`#[</code> | same (`:8`) | ✅ |
| Git size at HEAD | `git cat-file -s` = 15,496 | committed, single commit `dfdef82` | ✅ |
| Snapshot copy | `source-snapshot-final-s24/tree/…` byte-identical; manifest size 15,496, sha `f8c77bdc…` | manifest agrees | ✅ |

## 2. Truncation

The file is truncated mid-token: it ends inside a backticked Rust code reference whose final logical
line is **byte-exact, with no trailing newline**:

```text
`memdia-rs/src/lib.rs:641-735` (`#[
```

The line carries **three** backtick characters: one opening the Rust-path code span
(`` `memdia-rs/src/lib.rs:641-735` ``), one opening a second code span, and the **last byte `0x5b` =
`[`** — the file terminates mid-expression (`` `#[ `` — backtick, hash, open-bracket) with no closing
content and no trailing newline. The truncation is committed (HEAD blob is the same 15,496 B) and there
is no earlier complete version in git history (single commit `dfdef82`), so it cannot be recovered from
the repository. This matches every recorded report.

## 3. Result

Size (15,496 B), hash (`f8c77bdc…`), line counts (243 newlines / 244 splitlines) and the truncation
facts (no final newline, last byte `0x5b`, ends mid-token) all reproduce exactly. No defect in the
recorded facts; the file itself remains truncated and unrecoverable from history.

## 4. Commands used (read-only)

```bash
wc -l -c phase5-results/c16-divergence-review.md; sha256sum <same>
python3 - <<'PY'  # len, endswith newline, last byte, splitlines
PY
git cat-file -s HEAD:phase5-results/c16-divergence-review.md; git log --oneline -- <same>
cmp <same> phase5-results/source-snapshot-final-s24/tree/<same>
grep -rn 'c16-divergence-review' plans/*.md
```

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c16-orig-check-s26.md` | created (this report's predecessor; superseded) |
| `plans/work-p5-c16-orig-check-fix-s26.md` | created (this fix) |

## 6. Correction applied (vs. `plans/work-p5-c16-orig-check-s26.md`)

The §2 truncation quotation is corrected.

| Aspect | Original (defect) | Fix (byte-exact) |
|---|---|---|
| Quoted final line | An escaped inline fragment showing only the closing `` `#[` `` with the terminal **`[`** omitted | Full byte-exact final logical line: <code>`memdia-rs/src/lib.rs:641-735` (`#[</code> |
| Consistency with §1 / last-byte claim | **contradicted** (omitted `[` vs. claimed last byte `0x5b`) | **consistent**: the last character of the quoted line **is** `[` (`0x5b`) |

All other content is verbatim unchanged. The committed-truncation and no-earlier-version conclusions
remain as recorded. The final logical line is quoted in a fenced `text` block (the file's actual last
line, with no trailing newline).

*Read-only. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark.
Only this fix report was written.*