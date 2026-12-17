# WORK — P6 C1 README zero-link proof (session 24)

**Task:** re-run the read-only checker / `check_root` scan over the current root README and produce target counts (OK/WARN/FAIL) counting successful targets, not broken-only.
**Mode:** READ-ONLY. No document was edited; no Git-mutating command was run.
**Date:** 2026-12-17T09:53:06Z · **Branch:** `phase5-parity` @ `6a8e587` · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Method

`scripts/check_relative_links.py:181` `check_root()` counts **every** relative target: `total_targets += 1` for each non-external finding, then `ok` / `warn` / `fail` by resolution. The human line `Scanned N Markdown files, T relative link(s). / OK=.. WARN=.. FAIL=..` therefore already includes successful targets. I re-ran the exact same functions (`scan_file`, `is_external`, `resolve`, `is_warn_dir`) over `README.md` rather than reading a broken-only listing, and also ran the documented CLI over a root containing only the README.

## 2. Commands and results

```bash
# documented CLI, root containing only README.md
python3 scripts/check_relative_links.py --root /tmp/opencode/readme-root --strict
# Scanned 1 Markdown files, 0 relative link(s).
# OK=0  WARN=0  FAIL=0   exit 0
```

```bash
# same CLI without --strict: identical, exit 0
# check_root-equivalent per-target classification over the real README.md
# {'external(skipped)': 1}
```

| Target | Line | Kind | Status |
|---|---:|---|---|
| `https://github.com/xiaowu0162/LongMemEval` | 129 | link | external — skipped, not counted |

## 3. Target counts for root README

| Metric | Count |
|---|---:|
| Relative (local) targets | **0** |
| OK | **0** |
| WARN | **0** |
| FAIL | **0** |
| External targets (skipped) | 1 |

## 4. Interpretation

- The README has **one** Markdown link and it is an absolute `https://` URL; the checker classifies external targets and skips them (`is_external`). No `href`/`src` HTML links exist. There are no relative targets to succeed or fail.
- "Zero link" means zero *relative* targets, not zero links: the single external URL is not counted in OK/WARN/FAIL. This is the same definition the workspace-wide run uses, where README.md contributes 0 of the 359 FAILs.
- Any future local link added to README.md would be counted; a proof re-run is needed if the file changes.
- The workspace-wide strict run at this time remains `OK=531 WARN=0 FAIL=359`, exit 2 (all failures in `plans/` trees, none in README.md).

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p6-c1-readme-zero-link-proof-s24.md` | This report (new) |
| `README.md`, `scripts/check_relative_links.py` | Read only |
| `/tmp/opencode/readme-root/README.md` | Scratch copy used for the CLI run |

Read-only. No source edit, no Git mutation.
