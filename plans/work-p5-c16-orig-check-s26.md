# WORK — C16 divergence review: size, hash and truncation (session 26, read-only)

**Task:** verify size, hash and truncation of `phase5-results/c16-divergence-review.md` live.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no benchmark. Only this report was written.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`, HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Live facts

| Property | Live value | Recorded in reports | Verdict |
|---|---|---|---|
| Size | **15,496 B** | 15,496 B (`work-p5-c16-truncation-companion-draft-fix-s24.md:50`, `review-p5-c16-truncation-audit-s24.md:8`) | ✅ |
| sha256 | **`f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da`** | `f8c77bdc…` (same reports; full value in `review-phase5-c16-truncation-companion-draft-s24.md:12`) | ✅ |
| `wc -l` | 243 newline-terminated lines | 243 | ✅ |
| `splitlines()` | **244** lines (unterminated final line) | 244 | ✅ |
| Final newline | **absent**; last byte `0x5b` = `[` | "no final newline (last byte `0x5b`)" (`review-p5-c16-truncation-audit-s24.md:8`) | ✅ |
| Last content | `memdia-rs/src/lib.rs:641-735` (`#[` | same (`:8`) | ✅ |
| Git size at HEAD | `git cat-file -s` = 15,496 | committed, single commit `dfdef82` | ✅ |
| Snapshot copy | `source-snapshot-final-s24/tree/…` byte-identical; manifest size 15,496, sha `f8c77bdc…` | manifest agrees | ✅ |

## 2. Truncation

The file is truncated mid-token: it ends inside a backticked Rust code reference (`\`#\``) with no closing content and no trailing newline. The truncation is committed (HEAD blob is the same 15,496 B) and there is no earlier complete version in git history (single commit `dfdef82`), so it cannot be recovered from the repository. This matches every recorded report.

## 3. Result

Size (15,496 B), hash (`f8c77bdc…`), line counts (243 newlines / 244 splitlines) and the truncation facts (no final newline, last byte `0x5b`, ends mid-token) all reproduce exactly. No defect in the recorded facts; the file itself remains truncated and unrecoverable from history.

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
| `plans/work-p5-c16-orig-check-s26.md` | created (this report) |
