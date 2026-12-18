# P5 C11 EVIDENCE SIZE (s26, read-only)

**Date:** 2026-12-17 · **Branch:** `phase5-parity` @ current HEAD `e1b9066` (file tracked at `dfdef82`)
**Mode:** READ-ONLY. No source/evidence/plan edit, no git mutation, no benchmark.
**Task:** Record the size and SHA-256 of the C11 evidence file.

---

## 1. Criterion 11

From `plans/phase5-exit-criteria.md` line 15:

> **11. No conditional ECC wire-format path remains.** Proof: `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0; parity tests above pass. **Local-only.**

Canonical evidence file (per `plans/work-p5-c11-conditional-check-s25.md`, §2):

- `phase5-results/c11-no-conditional-ecc-grep.txt`

## 2. Verification (2026-12-17, read-only)

| Check | Result |
|---|---|
| File exists | ✅ present (`phase5-results/c11-no-conditional-ecc-grep.txt`) |
| Size | **399 bytes** |
| Lines | 9 |
| SHA-256 | `8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e` |
| mtime | 2026-12-16 18:45 |
| git status | clean (no short-status output) |
| git tracked | ✅ `git ls-files` lists the file; added in `dfdef82 wip(s24): preserve session 24 work, final snapshot evidence and phase6 prep plans` |

File contents (verbatim, 9 lines):

```
Exact command (run from /home/node/work/memdio):
    ! grep -n 'except ImportError' memdio/core/encoder.py
Tool version: grep (GNU grep) 3.8; GNU bash 5.2.15(1)-release (x86_64-pc-linux-gnu)
Host OS: Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64
UTC timestamp: 2026-12-16T18:45:09Z

Exit code: 0 (expected: inverted grep found no matches)
Output:
    (no output — empty match set)
```

## 3. Context note

Per `plans/work-p5-c11-conditional-check-s25.md` (s25), this file covers only the **grep sub-component** of criterion 11; the full criterion additionally requires the parity tests (criteria 3–8) to pass. As of the s25/s24 status rechecks, the live verdict is **grep PASS; full criterion CONDITIONAL / UNVERIFIED**. The file's header is also flagged as incomplete per plan S3 (required block — tool version, host OS, UTC timestamp, exact command, working dir, exit code — is not in the standard header layout). The file is nevertheless the canonical C11 evidence artifact and the requested size/hash are recorded here.

*Read-only: no edit, no git mutation, no benchmark. Single new file: `plans/work-p5-c11-evidence-size-s26.md` (this file).*
