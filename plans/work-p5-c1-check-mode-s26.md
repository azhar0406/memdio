# P5-C1 Check-Mode Re-run (s26)

**Task:** Re-run the C1 `--check` command and record the exit code and message.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
benchmark. Only this report was written.
**Capture:** 2026-12-17 (UTC), root `/home/node/work/memdio`, HEAD `e1b9066`
(`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`).

## 1. The C1 --check command

Phase 5 exit criteria, **Criterion 1 — "Golden vectors are stable"** (`plans/phase5-exit-criteria.md`
L5), proof:

```bash
python memdio-rs/tests/gen_parity_goldens.py --check   # exits 0  (Local-only)
```

`--check` is a drift/verification pass (it compares current golden vectors against the committed ones
and writes nothing when stable); it is not a benchmark.

## 2. Interpreter note

The criterion's `python` maps to the project virtualenv. On this host:

- `python` → `command not found` (not on PATH),
- `python3` → `ModuleNotFoundError: No module named 'numpy'` (system interpreter lacks the project
  dependencies),
- `.venv/bin/python` → the correct interpreter (numpy and the Rust extension are installed here).

All three invocations below were run under `.venv/bin/python`.

## 3. Re-run result

```bash
.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
```

- **Exit code: 0**
- **Message:** `--check OK: no drift`

This reproduces the Criterion 1 expectation (`--check` exits 0, golden vectors stable).

## 4. Read-only confirmation

`git status --porcelain` captured immediately before and immediately after the `--check` run differs
only by unrelated concurrently-created untracked files; no tracked file was created or modified by
this `--check` run. The only tracked change present is the pre-existing `M status.md`, which was
modified before this task and is not attributable to `gen_parity_goldens.py --check` (its output
message "no drift" indicates no golden files were rewritten).

---

| Item | Value |
|---|---|
| Command | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` |
| Exit code | `0` |
| Message | `--check OK: no drift` |
| Criterion 1 expectation | exits `0` ✅ |
| Tracked-file mutation from run | none |
