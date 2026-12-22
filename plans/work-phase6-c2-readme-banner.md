# Phase 6 C2 — README UNVERIFIED banner

## Path edited
- `README.md` only (git status: ` M README.md`). No other files touched by this task.

## Exact diff
```diff
diff --git a/README.md b/README.md
index 2c47831..87fb8c6 100644
--- a/README.md
+++ b/README.md
@@ -17,6 +17,8 @@ Everything lives in one SQLite database per user. No external services, no separ
 
 ## Performance
 
+> **UNVERIFIED — needs Phase 4 benchmark data confirmed.**
+
 | Operation | Time |
 |-----------|------|
 | Store memory | 67ms¹ |
```

## Verification
- `rg -n 'UNVERIFIED' README.md` → line 20: `> **UNVERIFIED — needs Phase 4 benchmark data confirmed.**`
- Performance table numbers (L24–28) unchanged; footnote (now L30) unchanged; no `1.3x` claim present (`rg -n '1\.3x' README.md` → none).
- Relative links in README: only external Markdown link (L131 LongMemEval); no relative `docs/` link affected. `docs/` untouched.
- GEMINI.md not recreated (absent); `memdio-issues.md` untouched at root.
