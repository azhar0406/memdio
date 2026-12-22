# Phase 6 C2 — README performance banner

Change: inserted one banner line immediately before the Performance table in README.md
(## Performance window, L18-26):

> **UNVERIFIED — needs Phase 4 benchmark data confirmed.**

No numbers changed, footnote (L28) unchanged, no 1.3x speedup claim reintroduced.

Exact diff (git diff -- README.md):

```
@@ -17,6 +17,8 @@

 ## Performance

+> **UNVERIFIED — needs Phase 4 benchmark data confirmed.**
+
 | Operation | Time |
```

Verification: git diff -- README.md shows banner only (2 insertions, 1 file); rg -n UNVERIFIED README.md -> line 20.
