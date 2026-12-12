# Phase 4 Manifest Tooling — Review (P4-RV-MANIFEST)

**Verdict: CHANGES_REQUESTED.** `verify_manifest.py` is correct on the core
contract (parse → re-hash → re-size, absolute/`..` rejection, conflicting-duplicate
detection, exit codes 0/2/3/4), but it has one **blocking** path-safety gap: it
reads files **outside `--root` through an intermediate-directory symlink** and
reports them OK. The README layout is also out of sync with the actual results.

**Reviewer:** reviewer agent. **Date:** 2026-12-12.
**Files:** `memdio-rs/bench/verify_manifest.py` (216 lines),
`memdio-rs/bench/test_verify_manifest.py` (239 lines), `bench-results/README.md`.
**Method:** read all three; ran `pytest` (24 passed), `ruff` (clean), and drove the
verifier on crafted `/tmp/vmfix/` fixtures and the real manifests.

---

## F1 (BLOCKER) — intermediate-directory symlink escapes `--root`

`verify_manifest.py` **L131** rejects a symlink only on the **final** path
component:

```python
if target.is_symlink() or not target.is_file():
    status, detail = "FAIL", "missing file"
```

An intermediate symlinked directory is followed. Proven in `/tmp`:

```
$ mkdir root/sub outside && echo SECRET > outside/secret.txt
$ ln -s /tmp/vmfix/outside root/sub/link
# manifest line: <sha(secret)>  <size>  sub/link/secret.txt  mac  short  r01  …
$ verify_manifest.py --manifest root/postfix-MANIFEST.txt --root root
OK    sub/link/secret.txt      r01  c727ddaab01d…
summary: 1 OK, 0 FAIL, 1 total, root=/private/tmp/vmfix/root
EXIT=0
```

The verifier read and hashed `outside/secret.txt` — outside `--root` — and
reported it **OK**. This violates the docstring's own contract (**L11–12** "stay
inside the root"), the README's claim (**L44** "never reads outside `--root`"), and
the task's "symlink escapes" requirement. The test suite only covers a
final-component symlink (`test_symlink_target_rejected`, **L194–200**).

**Fix:** enforce containment by resolving the target and asserting it is under the
resolved root, e.g. `target.resolve().is_relative_to(root.resolve())`, or walk each
path component and reject any symlink. Add a test with an intermediate symlink.

---

## F2 (MODERATE) — `bench-results/README.md` layout/requirements do not match reality

- **L7–9** documents `bench-results/<YYYYMMDD>-phase4-<host>/`, but the actual
  results live at `phase4-results/mac/results/{short,long}/` (no date prefix, no
  `bench-results/`). `verify_manifest.py`, `compose_parity.py` and
  `results_to_claims.py` operate on the `phase4-results/` layout, not the README's.
- **L18–19** requires `COMMAND.txt`, which **no** committed session directory
  contains (checked `results/short/`, `results/long/`, `archive-pre-rerun-*/`).
- **L13–14** describes a single `postfix-parity-<host>.json` "aggregated parity
  summary", but the current on-disk state has two per-workload files
  (`results/short/postfix-parity-mac.json` and `results/long/postfix-parity-mac.json`),
  while `compose_parity.py` expects **one per-host** file carrying both workloads
  (`--mac MAC_FILE --a37 A37_FILE`, §7.2 shape). The README, the restructure, and
  `compose_parity` are mutually inconsistent.
- **L37–39** example `--root bench-results/<session>/` does not match the manifests'
  `results/…`-prefixed paths, which resolve against `phase4-results/mac/`, not the
  manifest's own directory (see the real-run output below).

**Fix:** rewrite the README to state the actual `phase4-results/<host>/results/<workload>/`
layout (or the per-host merged layout `compose_parity` consumes), drop or actually
produce `COMMAND.txt`, and correct the `--root` example.

---

## F3 (MINOR) — docstring "duplicate paths are rejected" is inaccurate

`verify_manifest.py` **L12** says *"duplicate paths are rejected"*, but the code
(**L98–104**) **warns** on identical-content duplicates and only **fails** on
conflicting-content duplicates (the latter is the correct §7.4 collision behaviour).
The README (**L43–44**) states it correctly ("rejects … conflicting duplicate
entries"); align the docstring.

---

## F4 (MINOR) — dead code and ambiguous/untested exit 4

- `VALID_ROLES = {"summary"}` (**L28**) is never used; role validation is re-inlined
  at **L53–55**.
- Exit **4** is documented (**L15**) as "empty manifest", but the code also returns
  4 for "manifest not found" (**L164–166**); that path has no test (only
  `test_empty_manifest` exercises exit 4).

---

## Check 5 — real-manifest run (paste)

The pre-vote collision manifest was restructured into per-workload dirs; the
specified `phase4-results/mac/results/postfix-MANIFEST.txt` no longer exists. Ran
on the three manifests present, with `--root phase4-results/mac` (the base the
manifest paths are written against):

**`results/short/postfix-MANIFEST.txt` (fresh re-run) — correct:**
```
OK    results/short/postfix-timing-mac-short-r01.json      r01  51a0c39382a6…
… (r02–r05 OK)
OK    results/short/postfix-parity-mac.json            summary  3cdbbfa57256…
OK    results/short/postfix-parity-summary.md          summary  833e9c31624b…
summary: 7 OK, 0 FAIL, 7 total, root=…/phase4-results/mac
EXIT=0
```

**`results/long/postfix-MANIFEST.txt` (stale paths) — correctly FAILs:**
```
FAIL  results/postfix-timing-mac-long-r01.json      r01  4089f544e8b7…  (missing file)
… (r02–r05 FAIL)
FAIL  results/postfix-parity-mac.json           summary  110db8754f69…  (missing file)
FAIL  results/postfix-parity-summary.md         summary  f4d657ecc618…  (missing file)
summary: 0 OK, 7 FAIL, 7 total, root=…/phase4-results/mac
EXIT=2
```

**Overwritten-aggregate collision (clean `/tmp` reproduction) — correctly FAILs:**
```
FAIL  postfix-parity-mac.json  summary  2d318aec387e…  (sha256 mismatch)
OK    postfix-parity-mac.json  summary  8cf7ee20227f…
summary: 1 OK, 1 FAIL, 2 total, root=/private/tmp/vmfix/coll
EXIT=2
```

**Answer to check 5:** the verifier reports the overwritten short aggregate as a
**FAILURE (`sha256 mismatch`), exit 2 — not a silent pass.** The duplicate-detection
(L82–97) plus re-hash (L134–140) both independently catch it. (The current long
manifest fails as "missing file" only because the restructure moved the long files
to `results/long/` without updating the manifest's `results/…` paths — a
restructure incompleteness, not a verifier defect; the verifier correctly refuses
to pass it.)

---

## Confirmed correct

- **Parse + re-hash + re-size (check 1):** `_parse_line` splits on two spaces,
  enforces 7 fields, 64-hex sha, non-negative size; `verify()` re-hashes every file
  (`_hash_and_size`, L112–119) and checks size. `pytest` 24/24 green.
- **Path safety (check 2):** absolute paths (**L48–49**) and `..` (**L51–52**)
  rejected at parse; final-component symlink rejected (**L131**); conflicting
  duplicate rejected. **Gap:** intermediate symlink (F1).
- **Exit codes (check 3):** 0/2/3/4 all exercised and correct (see tests
  `test_all_match`, `test_hash_mismatch`, `test_size_mismatch`, `test_missing_file`,
  `test_absolute_path_rejected`, `test_traversal_rejected`, `test_malformed_line`,
  `test_empty_manifest`, `test_bad_role_rejected`, `test_bad_sha_rejected`,
  `test_cli_exit_codes_via_subprocess`).
- **README append-only + secrets (check 4):** append-only rule (L26–27) and
  credential/Agent37-id exclusion (L52–56) are correctly documented.
- `ruff check` clean on both files.

---

## Verdict

**CHANGES_REQUESTED.** Blocking: **F1** (intermediate-directory symlink escape —
reads outside `--root` and reports OK). Required before merge: **F2** (README
layout/requirements vs. reality). Should-fix: **F3** (docstring wording), **F4**
(dead `VALID_ROLES`, exit-4 ambiguity/coverage).
