# Phase 5 golden/Ruff fix review — s23

**Verdict: APPROVED**

## Required changes / blockers

None. The three scoped fixes are ready to commit for the CI parity-matrix run.

## Scope

Reviewed the uncommitted changes on `phase5-parity` in:

- `memdio-rs/tests/gen_parity_goldens.py`
- `tests/test_codec_determinism.py`
- `tests/test_native_python_byte_parity.py`

Unrelated pre-existing dirty worktree paths were not reviewed or altered. No source files or golden artifacts were modified by this review.

## Findings

### Golden stability projection is sound

`stable_document()` retains every consumer-visible parity input: `vectors`, `signal_refs`, `bench`, and the `generator`, `signal_sidecar`, and `signals_sha256` metadata. The omitted `platform`, `python_version`, and `zlib_version` values are provenance only; repository searches found no parity-test consumers of those three fields. The parity tests consume the retained sidecar path/hash and fail closed on sidecar or slice drift.

This does **not** hide byte drift. Python/zlib behavior is expressed in the retained exact vector surfaces, while signal bytes remain covered by exact sidecar bytes, `signals_sha256`, and retained per-signal references. A host that produces different compressed, framed, ECC, or signal bytes will therefore still fail `--check`.

A regeneration comparison on this Linux/Python 3.11/zlib 1.2.13 host against the committed macOS/Python 3.14/zlib 1.2.12 document found differences only in the three omitted provenance fields. The full stable projection matched: 46 vector entries, 2 signal references, bench data, and stable metadata. In-memory mutation probes also confirmed that a `FRAMED` byte change and a `signals_sha256` change are detected, while host-only metadata changes are ignored.

### Rust token comparison preserves semantic drift detection

The generated Rust is compared without comments/whitespace and without trailing commas immediately before `]`. Those are semantically neutral formatting differences. Numeric byte mutations, SHA-string mutations, and sidecar-path mutations were all detected by in-memory probes. Array trailing-comma normalization and non-trailing-comma drift behaved as intended.

### Ruff import removals are correct

The removed `hashlib`, `string`, and `numpy as np` imports are unused at module scope. The `hashlib` import inside the fresh-process script string in `test_codec_determinism.py` remains intact and is the import used by that subprocess. No runtime behavior changes were introduced by these removals.

## Local verification

- `uv run python memdio-rs/tests/gen_parity_goldens.py --check` — run 1: exit 0, `--check OK: no drift`.
- `uv run python memdio-rs/tests/gen_parity_goldens.py --check` — run 2: exit 0, `--check OK: no drift`.
- `uvx ruff check .` — exit 0, `All checks passed!`.
- Scoped `git diff --check` — exit 0.
- Additional read-only regeneration/mutation probes — passed as described above.

The external CI matrix remains the authority for the other OS/Python/Rust combinations; no local benchmarks were run.

## Review tooling note

Memdio recall returned the earlier golden-fix note. Decoding the separate Ruff-fix note failed with a CRC mismatch, so review continued from the actual diff and local verification; no memdio content was treated as evidence for approval.
