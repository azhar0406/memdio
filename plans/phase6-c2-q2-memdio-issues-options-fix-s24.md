# Q2 memdio-issues options — FIX (session 24)

**Task:** revise `plans/phase6-c2-q2-memdio-issues-options-s24.md` to satisfy all three required
changes in `plans/review-phase6-c2-q2-memdio-issues-options-s24.md` (**CHANGES_REQUESTED**).
**Mode:** READ-ONLY. No source edit, no git-mutating command, no benchmark. This is the only file written.
**Capture:** 2026-12-17T08:05Z, branch `phase5-parity` @ `64fae9b`.

**Review-change map**

| Required change | Fixed in |
|---|---|
| 1. Correct the reference count to a reproducible figure with stated scope, not "75" | §1 |
| 2. Cite the existing CRC analysis instead of claiming CRC handling is absent | §2 |
| 3. Ground the keep-root decision in the content analysis, not "minimal disruption" | §3, §5 |

**Corrected fact:** `memdio-issues.md` **is tracked** and unchanged at HEAD
(`git ls-files --error-unmatch memdio-issues.md` succeeds; no porcelain entry). The earlier
"untracked" note is withdrawn.

---

## 1. Reference counts (corrected, reproducible)

The claim "75 total references across the project" is **stale and unreproducible**: its only
source is a grep-derived count in `plans/phase6-execution-plan.md:72` with no stated scope.
Do not use it. Use one of these scoped measurements instead:

| Method (reproducible) | Scope | Files | Line matches |
|---|---|---:|---:|
| S23 ref-audit (`plans/phase6-c2-mem-dio-issues-ref-audit-s23.md` §1) | tracked files, point-in-time s23 | **15** | **35** |
| `git grep -n memdio-issues -- ':!memdio-issues.md'` (HEAD `64fae9b`, 2026-12-17T08:05Z) | tracked files, excluding the file itself | **15** | **37** |
| `grep -rIn --include='*.md' --exclude-dir=.git --exclude-dir=.venv --exclude-dir=.venv_d2test --exclude-dir=node_modules --exclude-dir=target --exclude-dir=.cao-tasks --exclude-dir=phase5-results memdio-issues .` minus the file itself | whole working tree, markdown only, documented exclusions | **67** | **270** |

Scope note on the third row: it is dominated by the s23/s24 disposition-analysis chain
(`phase6-c2-vote-prep-fix-s24.md` 32, `phase6-c2-disposition-analysis-fix-s24.md` 21,
`...-fix2-s24.md` 19, `...-fix3-s24.md` 18, `...-s23.md` 14, …), i.e. historical records that
quote the filename and would **not** need updating if the file moved.

**Reference-update cost for Option B: ~15 tracked files / 37 lines** (plus a status note),
not ~75. That is the only figure a decision should rely on.
