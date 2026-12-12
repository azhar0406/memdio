# Phase 3 workflow verification plan

## Purpose

Verify that `.github/workflows/rust.yml` really produces one wheel for each of
the eight `rust-wheel` cells:

| Runner | Python minors | Expected native wheel ABI tags |
|---|---|---|
| `ubuntu-latest` | 3.11, 3.12, 3.13, 3.14 | `cp311`, `cp312`, `cp313`, `cp314` |
| `macos-latest` | 3.11, 3.12, 3.13, 3.14 | `cp311`, `cp312`, `cp313`, `cp314` |

The expected result is eight distinct `(OS, Python minor, wheel filename tag)`
tuples. The separate `rust-test` four minor Ubuntu matrix must be counted
separately; its green jobs do not prove wheel coverage.

This is a read-only check. It does not build wheels, contact CI, access a
remote host, or modify the workflow. Agent37 instance creation, start, and
deletion are not authorized and require explicit user approval. Any Mac Mini
SSH activity remains read-only inspection unless a task explicitly authorizes
a build.

## Offline workflow simulation

Save the following as `/tmp/check_phase3_workflow.py` and run it from the
repository root with `python /tmp/check_phase3_workflow.py`. It uses only the
Python standard library and parses the workflow text directly, so it works
without PyYAML or network access. The assertions cover the matrix arithmetic,
job naming, setup-python wiring, the interpreter guard, and use of the exact
verified executable by maturin.

```python
from pathlib import Path
import re

workflow = Path(".github/workflows/rust.yml").read_text(encoding="utf-8")
wheel = workflow[workflow.index("  rust-wheel:"):]

def require(pattern, label):
    if not re.search(pattern, wheel, re.MULTILINE):
        raise AssertionError(f"missing {label}: {pattern}")

require(r"^  rust-wheel:\s*$", "rust-wheel job")
require(r"^\s+os:\s+\[ubuntu-latest, macos-latest\]$", "two OS matrix values")
require(r'^\s+python-version:\s+\["3\.11", "3\.12", "3\.13", "3\.14"\]$',
        "four Python matrix values")
require(r"^\s+name: build wheel \(maturin, \$\{\{ matrix\.os \}\}, Python \$\{\{ matrix\.python-version \}\}\)$",
        "OS and minor in wheel job name")
require(r"uses: actions/setup-python@v5", "setup-python")
require(r"python-version: \$\{\{ matrix\.python-version \}\}",
        "setup-python matrix input")
require(r"expected=\"\$\{\{ matrix\.python-version \}\}\"", "expected minor guard")
require(r"actual=\"\$\(python -c .*sys\.version_info\.major.*sys\.version_info\.minor.*\)\"",
        "observed minor guard")
require(r'if \[ "\$actual" != "\$expected" \]; then', "mismatch failure")
require(r"interpreter=\$interpreter.*GITHUB_OUTPUT", "captured executable output")
require(r"--interpreter \"?\$\{\{ steps\.python-guard\.outputs\.interpreter \}\}\"?",
        "maturin exact python-guard executable")
job_name_pattern = re.compile(
    r"^build wheel \(maturin, (ubuntu-latest|macos-latest), "
    r"Python (3\.11|3\.12|3\.13|3\.14)\)$"
)
require(r"^\s+name: build wheel \(maturin, \$\{\{ matrix\.os \}\}, "
        r"Python \$\{\{ matrix\.python-version \}\}\)$",
        "exact rendered wheel job-name pattern")

os_match = re.search(r"^\s+os:\s+\[(.*?)\]$", wheel, re.MULTILINE)
minor_match = re.search(r'^\s+python-version:\s+\[(.*?)\]$', wheel, re.MULTILINE)
matrix_os = [item.strip() for item in os_match.group(1).split(",")]
matrix_minors = [item.strip().strip('"') for item in minor_match.group(1).split(",")]
assert matrix_os == ["ubuntu-latest", "macos-latest"]
assert matrix_minors == ["3.11", "3.12", "3.13", "3.14"]
expected_cells = {(os_name, minor) for os_name in matrix_os
                  for minor in matrix_minors}
assert len(matrix_os) == 2
assert len(matrix_minors) == 4
assert len(expected_cells) == 8
expected_job_names = {
    f"build wheel (maturin, {os_name}, Python {minor})"
    for os_name, minor in expected_cells
}
assert len(expected_job_names) == 8
assert {job_name_pattern.match(name).groups() for name in expected_job_names} == expected_cells

def guard(expected, actual):
    """Model the shell guard: a wrong setup-python selection must fail."""
    if actual != expected:
        raise RuntimeError(f"interpreter mismatch: expected {expected}, got {actual}")
    return True

assert guard("3.11", "3.11")
assert guard("3.12", "3.12")
try:
    guard("3.12", "3.13")
except RuntimeError:
    pass
else:
    raise AssertionError("wrong interpreter simulation did not fail")

print("PASS: workflow declares 8 wheel cells and fail-closed interpreter wiring")
```

The script independently checks the literal matrix and the live
`steps.python-guard.outputs.interpreter` expression. It also tests the guard's
acceptance and failure behavior without claiming to prove that setup-python
actually selected those interpreters. A regression that removes the `actual`
comparison, changes the expected value, or stops passing the captured
executable will fail locally. The rendered-name simulation covers exactly the
eight expected `build wheel (maturin, <os>, Python <minor>)` names. Only a real
CI run can prove that all eight jobs selected the intended interpreters and
emitted eight distinct wheel tags.
If YAML formatting changes, update the anchored patterns together with the
workflow review; do not weaken them to a substring that could match the
`rust-test` job.

## Deterministic wheel-tag check

### First real matrix proof

CI run `48961154296` is the first real matrix proof: it produced eight
successful jobs named `build wheel (maturin, <os>, Python <minor>)`, covering
each combination of `ubuntu-latest` and `macos-latest` with Python 3.11, 3.12,
3.13, and 3.14. This confirms the expected eight rendered job names and the
complete OS/minor job matrix in an actual run.

The run does not complete distinct-wheel-tag proof. The workflow has no
`actions/upload-artifact` step, so the eight wheel files, internal `WHEEL`
tags, and SHA-256 values were not retained as per-cell evidence for
post-run comparison. Treat run `48961154296` as matrix/job evidence only; a
future run with retained wheel evidence is still required to prove eight
distinct wheel tag tuples.

For a real CI run, select one commit SHA and one run ID. From each successful
`rust-wheel` job, collect:

1. the job's OS and Python minor from the rendered job name;
2. the guard line showing the verified interpreter path and full version;
3. the exact native wheel filename produced by `maturin`; and
4. the wheel's internal `WHEEL` metadata (`Tag:` lines), plus the artifact
   SHA-256.

Normalize each native wheel to a record with these fields:

```text
source_sha, run_id, runner_os, python_minor, wheel_filename,
python_tag, abi_tag, platform_tag, sha256
```

Then apply these assertions in a small offline checker (shell, Python, or a CI
summary job):

```python
expected = {
    (os_name, minor)
    for os_name in ("ubuntu-latest", "macos-latest")
    for minor in ("3.11", "3.12", "3.13", "3.14")
}
observed = {(row["runner_os"], row["python_minor"]) for row in rows}
assert observed == expected
assert len(rows) == 8
assert len({(r["python_tag"], r["abi_tag"], r["platform_tag"]) for r in rows}) == 8
assert len({r["sha256"] for r in rows}) == 8
for row in rows:
    minor_tag = "cp" + row["python_minor"].replace(".", "")
    assert row["python_tag"] == minor_tag
    assert row["abi_tag"] == minor_tag
```

The platform tag must also match the runner family and the actual filename;
accept the concrete tag emitted by that run rather than assuming a platform
floor. For example, a Linux row is expected to contain a `manylinux_*_x86_64`
tag and a macOS row a `macosx_*` tag. Parse the filename and internal metadata
from the same wheel, and inspect the exact file associated with that job.

The current workflow does not include an `actions/upload-artifact` step. A
real CI verification run therefore needs an approved evidence collection
change or an equivalent retained job artifact before the eight wheel files and
hashes can be checked after the run. A green job count alone is insufficient,
and this offline script cannot establish distinct wheel tags. If evidence is
collected by a future workflow step, key every artifact by OS and Python minor
and make duplicate or missing keys fatal.

## Wrong-interpreter acceptance test

The real CI proof must include a deliberate negative test in an offline harness
that feeds each expected minor paired with a different observed minor (for
example expected `3.12`, observed `3.13`) into the same guard logic. It must
exit nonzero and produce a message containing both values. This demonstrates
that the guard blocks wheel construction before maturin runs. Do not falsify a
live CI job's setup result; the negative case belongs in the checker or a
reviewable unit test of the guard logic.

## Real CI review checklist

For one candidate SHA and run ID, mark the verification failed if any item is
missing or inconsistent:

- exactly eight `rust-wheel` jobs exist, with distinct OS/minor names;
- every job's setup result is CPython and its observed major/minor equals the
  matrix minor;
- every job reaches maturin only after the guard passes and uses the captured
  executable;
- every expected `(OS, minor)` key occurs once, with no duplicate or skipped
  cell;
- every native wheel has matching filename and internal `cpNN-cpNN` tags;
- the four `cpNN` pairs are represented on each OS, giving eight distinct
  wheel tag tuples;
- wheel hashes and source SHA are recorded, and the retained files can be
  re-read after the run; and
- the four `rust-test` jobs are reported separately from wheel evidence.

The final record should include the offline simulation output, the negative
guard result, the run URL/ID, source SHA, all eight job IDs, interpreter
versions, wheel filenames, internal tags, platform tags, and hashes. A run
with eight green jobs but only one Python minor per OS fails this plan.
