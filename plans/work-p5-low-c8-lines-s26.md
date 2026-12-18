# P5-LOW-C8-LINES-S26 — live line/size count of the C8 status live report

**Task:** record the live size and line count of `plans/work-p5-c8-status-live-s26.md`.
**Mode:** READ-ONLY. Only this report was written: no source, plan, decision or evidence file edited; no Git mutation; no benchmark.
**Capture:** 2026-12-17, `/home/node/work/memdio`, branch `phase5-parity`.

## 1. Live facts

| Item | Live value |
|---|---|
| Path | `plans/work-p5-c8-status-live-s26.md` |
| Size | **1,912 bytes** (1,912 B, raw) |
| Lines | **36 lines** (`wc -l` = 36) |
| mtime | 2026-12-17 13:54:14 (UTC) |
| sha256 | `5dde243f35283c060e6275f65beb9ecd36b3e9578f3797ba46445675b6d71be8` |

## 2. Verification method

- `wc -l -c plans/work-p5-c8-status-live-s26.md` → `36 1912` (lines, bytes).
- `stat -c 'mtime: %y  size: %s'` → `2026-12-17 13:54:14.375231787 +0000 1912`.
- `sha256sum` → value above (convenience only; size and line count are the recorded facts).

## 3. Scope

- No claims about the claims inside the C8 status report itself (its content says the `work-p5-c8-status-fix2-s25.md` target never existed; that BLOCKED verdict is the source document's own finding, not a verification by this task).
- This task recorded size and line count, not the contents.

## 4. What this task did not do

- No edits to any source, plan, decision, or evidence file.
- No Git mutation; no commit, branch change, or push.
- No benchmarks; no network calls; no vote lookups.
