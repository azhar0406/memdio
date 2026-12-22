# Phase 5 Rerun Checklist Review Fix — Session 23

## Deliverable and scope

Revised `plans/work-p5-rerun-checklist-s23.md` only; did not modify the review, source files, workflow, or evidence files. This report was created as requested. No git-mutating commands were run. The checklist remains a procedure, not an executed validation, and requires authorization for builds, scratch setup, evidence writes, and CI artifact downloads.

## Review findings addressed

- **Stable input identity:** Replaced the misleading `git status`-is-clean test with a reviewed snapshot procedure covering tracked/untracked paths, relevant diffs and SHA-256 input hashes; requires before/after drift review. Explicitly does not claim evidence is committed.
- **Native setup:** Requires activating/setting the intended venv for `maturin develop --locked`, then verifies import and the actual parity locator with the absolute selected interpreter. Clarifies when native rebuilds are needed.
- **c14:** Replaced the invalid top-level `accuracy` script and nonexistent aggregate CLI assumption. The embedded executable Python check addresses all four exact fixture/workload paths (`workloads.short|long.accuracy`), verifies the six required values and absence of flat `decode_errors_total`, checks the actual `--help` CLI contract, and emits valid JSON including inputs, metadata, verdict and exit code. It specifies exact reaggregation equality if that alternate route is later used.
- **c8 causal isolation:** Removed fixed scratch paths and destructive `rm -rf`. Requires a fresh unique scratch root/home/venv; complete relevant config/test copy and hashes; exclusion of wheels, build targets and installed native artifacts; sanitization of Python/user-site/venv discovery; both `find_spec` and actual locator probes; targeted and whole-file red tests with the specific `NativeExtensionRequired` cause; an unset-flag skip control; and paired c3 green evidence. Cleanup is separate and authorized only.
- **c12 gate:** Makes fmt, clippy, locked tests, machete and deny all mandatory zero-exit gates. Records all versions/commands/exits and classifies failures accurately; includes wrapper/concurrency diagnosis guidance. Records the currently observed clippy source diagnostics and invalid `deny.toml` license expression as unresolved, with no source/config edits and no green claim.
- **c13 gate:** Replaces `gh run list --limit 1` with authenticated lookup pinned to the reviewed SHA, full run/job JSON, validation of exactly 16 unique OS/Python/rust cells, artifact inspection, immutable run metadata and valid JSON capture. Missing access/evidence is blocked, not green.
- **Matrix/dependencies:** Distinguishes an actual local tuple from hosted matrix evidence, explicitly sets `MEMDIO_USE_RUST`, rejects fabricated cells, avoids asserting that opt-out excludes all direct native calls, and gives a conservative dependency map covering native rebuilds, tests, c1–c8, c12–c16, fixtures, workflow and fresh matching CI as applicable.
- **Evidence capture/safety:** Adds no-clobber, unique-file capture preserving stdout/stderr and command exit status; valid JSON handling; index update only after review; clear read-only versus state-changing actions; no claims about commits; and preserves old evidence without destructive cleanup.

## Verification performed

- Compiled the embedded c14 Python heredoc with Python's `compile()`; syntax passed.
- Ran `uv run python memdio-rs/bench/run_repeats.py --help` read-only; the actual options show no `aggregate` subcommand.
- Confirmed checklist/report files exist and ran `git diff --check` on the checklist. No execution of validation, build, scratch, evidence-write, or CI-download procedures was performed.
