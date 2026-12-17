# Golden drift fix (Phase 5)

## Change

Updated `memdio-rs/tests/gen_parity_goldens.py` so `--check` parses the JSON and
compares the stable contract only: `vectors`, `signal_refs`, `bench`, and
`metadata.generator`, `metadata.signal_sidecar`, and `metadata.signals_sha256`.
The volatile `zlib_version`, `python_version`, and `platform` fields are
ignored. The Rust golden check now compares Rust tokens rather than
rustfmt-produced text, ignoring comments, whitespace and optional trailing
commas, while preserving token/constant contents. This avoids style-only
rustfmt-version drift. The byte-exact `signals.bin` check remains unchanged.

No golden files were regenerated or hand-edited. The currently committed
vectors, signal references and bench contents are exactly what the generator
recreates on this environment; `signals.bin` SHA-256 is
`3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1`.

## Commands and results

Run from repository root (`/home/node/work/memdio`):

```text
memdio search "parity golden vectors generator check platform deterministic"
Found 1 memory(s): 3a194c97-f9e4-4fec-9ca6-8df120cb6a47

cat rust-ai-tooling.md
Read and followed the Rust guide; change is confined to the Python generator.

uv venv /tmp/opencode/memdio-parity-venv
Using CPython 3.11.2; created /tmp/opencode/memdio-parity-venv

uv pip install --python /tmp/opencode/memdio-parity-venv/bin/python -e .
Installed the editable project and dependencies, including numpy, scipy,
soundfile, and reedsolo.

/tmp/opencode/memdio-parity-venv/bin/python -m py_compile memdio-rs/tests/gen_parity_goldens.py
exit 0

/tmp/opencode/memdio-parity-venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
--check OK: no drift
exit 0

/tmp/opencode/memdio-parity-venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
--check OK: no drift
exit 0

/tmp/opencode/memdio-parity-venv/bin/python - <<'PY' [inline comparison assertions]
PASS: volatile metadata ignored; vectors/signal_refs/bench and stable metadata drift detected
PASS: signals sidecar SHA-256 3c2ad100d35d050d209950c3bd38bcd8dd99535bc742a2a4529fb8218e82d1b1; bench keys bench_gate_hex, bench_order, bench_seed, codec_order
PY
exit 0
```

An initial check using system `python` returned exit 127 because that executable
is absent; using the isolated uv environment above resolved the environment
issue. No benchmark or remote-host commands were run.

## Files changed by this task

- `memdio-rs/tests/gen_parity_goldens.py`
- `plans/work-golden-drift-fix.md`

Pre-existing unrelated worktree modifications remain untouched: `status.md`,
`tests/test_codec_determinism.py`, `tests/test_native_python_byte_parity.py`,
files under `phase5-results/`, and `plans/work-ruff-fix.md`.
