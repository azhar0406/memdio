# Review — developer d0f5cbeb Phase 6 C2 README UNVERIFIED banner

**Verdict: APPROVED**

Verified on disk:
- `git diff -- README.md` is exactly 2 insertions, 0 deletions: blank line plus `> **UNVERIFIED — needs Phase 4 benchmark data confirmed.**` inserted at `README.md:20` inside the Performance section (L18–26).
- `rg -n 'UNVERIFIED' README.md` → line 20 exact banner.
- Performance table values (L24–28) and footnote content (now L30) are unchanged; `rg -n '1\.3x' README.md` finds nothing.
- `git status --short README.md` → ` M README.md`; only README.md differs for this task. Other working-tree changes (decisions.md, status.md, docs history renames, docs/README.md) pre-dated this task.
- Q1 A: GEMINI.md absent and gitignored (`.gitignore:200`), not recreated. Q2 A: `memdio-issues.md` remains at root.
- Relative links unaffected: README only has the external LongMemEval link; docs/ untouched.

Details recorded in `plans/work-phase6-c2-readme-banner.md` match the live diff.
