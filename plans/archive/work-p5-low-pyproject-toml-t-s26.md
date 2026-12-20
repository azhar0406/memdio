# P5-LOW-PYPROJECT-TOML-T-S26 — [project] name/version lines (live verify)

**Task:** Print the `[project]` name/version lines of `pyproject.toml` verbatim.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. Only this report was written.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## Verdict

`pyproject.toml` exists at repo root and is tracked. The `[project]` section's name and version
lines are, verbatim, with no leading/trailing whitespace beyond the newline:

```
name = "memdio"
version = "0.2.0"
```

Line 6: `name = "memdio"`
Line 7: `version = "0.2.0"`

The `[project]` header is on line 5; the two lines directly follow it. Byte-verified with
`cat -A`/`od -c`: the lines contain no trailing spaces, no tabs, no CR characters — each is
terminated by a single LF.

## Live metadata

- Path: `pyproject.toml` (repo root)
- Size: 1,612 B
- Lines: 79
- Permissions: 644
- mtime: 2026-12-16 12:27:45 (UTC)
- Tracked: yes (`git ls-files pyproject.toml` → `pyproject.toml`)
- Last touched: `753805d fix(ci): restore Python CI without touching workflows`
- Unmodified relative to HEAD `e1b9066` (`git status --porcelain` for the file is empty; the only
  tracked working-tree change in the whole repo is the pre-existing ` M status.md`).
- sha256: `67d66590680aac0066e66882839460d1cb48f7de6976305a66ab6fac41887b4a`

Note on the scope: this is a verbatim-lines existence/metadata record only — it confers no
certification that the version number is correct or that it is consistent with any other project
artifact.

---

**Report file:** `plans/work-p5-low-pyproject-toml-t-s26.md`
