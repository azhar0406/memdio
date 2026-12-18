# P5-LOW-MEMDIO-ISSUES-LINES-Q-S26 — memdio-issues.md size and line count

**Task:** Record the size and line count of `memdio-issues.md` if present, else its absence.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. Only this report file was written.
**Capture:** 2026-12-17 (UTC), repo `/home/node/work/memdio`, branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. File presence

`memdio-issues.md` **exists** at the repo root (`/home/node/work/memdio/memdio-issues.md`).

## 2. Live file facts

| Field | Value |
|---|---|
| Bytes | **376** |
| Lines (`wc -l`) | **4** |
| File type | ASCII text |
| Mode | **0644** (`-rw-r--r--`) |
| mtime | 2026-12-16 12:27:45 (UTC, `2026-12-16 12:27:45.379033206 +0000`) |
| `md5sum` | `cddcc384698f72732b1579b51f3e28bc` |
| `sha256sum` | `dacc93c80d54e85ad667a11f4ffb3b4f727799974f94c025cb21f37b474e6b0f` |
| Git tracked | yes (`git ls-files memdio-issues.md` → `memdio-issues.md`) |
| Git diff / status | none — clean, no unstaged/staged changes (full `git status --porcelain` shows only the pre-existing ` M status.md`, shared-worktree baseline, untouched by this task) |
| Last commit touching the file | `ad91c42 feat(phase4): Mac repeat results, per-cell layout, parity tooling and phase plans` |
| HEAD at capture | `e1b9066` (`wip(s24): final worker outputs and status before close`) |

## 3. Content summary (informational, not a fact certification)

The file is a short issues log (ASCII) dated 2026-12-11 (session 4): it records a `memdio decode`
CRC mismatch for prior E6 review record `35087515` (not reproduced by the supervisor; not a blocker),
flagged for a future store-integrity check, and notes that new records encode/decode fine
(`275d5431`, `26646fe3`). No secrets are present in the file.

## 4. Observation — nested copies (not the target file)

`phase5-results/` contains three nested snapshot copies of `memdio-issues.md`
(`phase5-results/source-snapshot-s24/tree/memdio-issues.md`,
`phase5-results/source-snapshot-final-s24/tree/memdio-issues.md`, and the nested
`phase5-results/source-snapshot-final-s24/tree/phase5-results/source-snapshot-s24/tree/memdio-issues.md`).
These are snapshot artifacts under `phase5-results/`, not the root file; they are noted here only as
ambient context and are **not** measured or certified by this report.

## 5. Read-only confirmation

No source, plan, decision or evidence file was modified; no Git-mutating command was run. The only
new artifact is this report file.

## 6. Conclusion

`memdio-issues.md` is **present** at the repo root: **376 bytes / 4 lines**, mode 0644, mtime
2026-12-16 12:27:45Z, tracked and clean, last touched by `ad91c42`, at HEAD `e1b9066`. Size and line
count verified live via `wc`/`stat`/`git`; byte-level md5/sha256 recorded. No source edits, no Git
mutations, no benchmarks.

---

**Report file:** `plans/work-p5-low-memdio-issues-lines-q-s26.md`
