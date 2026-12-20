# Phase 3 wheel and target matrix

**Proposed, planning-only.** Use the approved Phase 1 artifacts as the release baseline — they now exist (`v0.2.0`, tagged `b2467ac`, released 2026-12-11). The Phase 3 scope is inferred, and the target list and ABI policy below require approval before implementation. This task did not build, install, or run anything on a remote host or in CI. [Phase 3 entry and exit](phase-plan-r5.md#L190) · [Scope question](phase-plan-r5.md#L336) · [Planning decision](../decisions.md#L26)

## Proposed release targets

| Platform and architecture | CPython | Expected native tag | Existing evidence |
|---|---|---|---|
| Linux x86_64 | 3.11 | `cp311-cp311-manylinux_2_34_x86_64` | E4 wheel recorded and validated. Re-verify the Phase 3 candidate. |
| Linux x86_64 | 3.12 | `cp312-cp312-manylinux_2_34_x86_64` | Pending wheel, link, and install evidence. |
| Linux x86_64 | 3.13 | `cp313-cp313-manylinux_2_34_x86_64` | Pending wheel, link, and install evidence. |
| macOS arm64 | 3.12 | `cp312-cp312-macosx_11_0_arm64` | E4 wheel recorded and validated. Re-verify the Phase 3 candidate. |
| Pure Python companion | 3.11–3.14 in this plan | `py3-none-any` | E4 wheel recorded. Verify it with the candidate native wheels and dependencies. |

The proposed platform floors follow the recorded E4 wheels. Check the actual platform tags and runtime compatibility before making those claims for new wheels. For Linux, check the final wheel's manylinux policy, external dependencies and versioned ELF symbols, and test on a compatible x86_64 environment at the claimed glibc floor. For macOS, verify the architecture and minimum deployment version in the Mach-O load commands, and run the candidate on the minimum supported macOS version if claiming that floor as runtime-tested. Report the actual runtime OS version used. The other CI cells below cover builds and link checks. Adding them to the release set is a separate scope decision. `E4 wheel inventory` (`../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt#L73`, transient session artifact) · `Linux glibc and link evidence` (`../.cao-tasks/20261205-phase0-resume/e4-execution-result.md#L111`, transient session artifact) · [Python floor and dependencies](../pyproject.toml#L14)

## ABI decision

Recommend retaining per-minor CPython wheels for Phase 3. The current PyO3 0.26 dependency declares `extension-module` and `auto-initialize`, with no `abi3` feature in that declaration. The existing native artifacts have per-minor tags. An `abi3-py311` trial may reduce the number of builds per platform, but each supported runtime still needs installation and behavior checks. [PyO3 feature declaration](../memdio-rs/Cargo.toml#L31) · `Existing native wheel tags` (`../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt#L77`, transient session artifact)

If the user selects an `abi3-py311` trial, verify the pinned PyO3 and maturin configuration against the limited API and audit the built binary for Stable ABI symbol compatibility. Build once per approved platform and architecture and expect a `cp311-abi3-<platform>` tag. Use the identical hashed wheel on CPython 3.11–3.14 for all import, parity, install-order, and fallback checks. Check both the extension's link behavior and the separate Cargo test binaries, which have different linking requirements. Keep the per-minor policy if the trial fails any target or if ABI coverage cannot be shown. [Rust toolchain pin](../memdio-rs/rust-toolchain.toml#L12) · [Test and wheel linking](../.github/workflows/rust.yml#L7) · [Phase 3 ABI question](phase-plan-r5.md#L187)

## Prove the eight CI build cells

The checked workflow declares Ubuntu and macOS × 3.11–3.14 for `rust-wheel`. Its `rust-test` job is a separate four-minor Ubuntu matrix. The archived summary records 12 successful jobs at `6f7ba48`, but the per-job logs for run `48561980378` show four macOS wheels built with 3.13 and four Ubuntu wheels with 3.14. That run demonstrates only the two distinct build cells below. Use the detailed per-job record when reviewing a green job count. [Workflow matrices](../.github/workflows/rust.yml#L23) · [Wheel configuration](../.github/workflows/rust.yml#L58) · `Summary` (`../.cao-tasks/20261205-phase0-resume/ci-status-20261211.md#L73`, transient session artifact) · `Job-level wheel tags and IDs` (`../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md#L38`, transient session artifact)

| Runner | 3.11 / `cp311` | 3.12 / `cp312` | 3.13 / `cp313` | 3.14 / `cp314` |
|---|---|---|---|---|
| `ubuntu-latest` | Pending CI proof | Pending CI proof | Pending CI proof | Observed in historical run |
| `macos-latest` | Pending CI proof | Pending CI proof | Observed in historical run | Pending CI proof |

1. Investigate the repeated effective versions against the workflow at the recorded SHA and the archived per-job setup and build logs. The exact cause is unverified. In the future workflow, name each job with OS and Python minor. Resolve the absolute interpreter selected by setup, capture its full version, implementation and executable, and fail before building if the observed CPython major/minor differs from the assigned cell. Pass that same executable explicitly to maturin. Record runner OS, image and architecture. [Current setup and interpreter selection](../.github/workflows/rust.yml#L67) · `Observed mismatch` (`../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md#L57`, transient session artifact)
2. Give each cell a clean output directory and require exactly one expected native wheel. Parse the wheel filename and internal `WHEEL` tags, check ABI and platform against the cell, and inspect the extension in that exact file. On Ubuntu use `readelf` for undefined CPython symbols and absence of a libpython `DT_NEEDED` entry. On macOS use `nm -u` and `otool -L` for undefined CPython symbols and absence of a libpython or `Python.framework` dependency. Record every check's exit status. [Linux check](../.github/workflows/rust.yml#L89) · [macOS check](../.github/workflows/rust.yml#L132)
3. Archive each wheel and its evidence under a unique OS/minor/architecture key. At one approved source SHA and one CI run attempt, compare the expected set of eight tuples against the observed tuples. Missing, duplicate, skipped, mismatched, or failed cells block the full CI claim. Review job IDs, observed interpreter versions, wheel tags, link receipts, and artifact hashes before accepting the matrix. The historical two cells also need fresh receipts at the candidate SHA. Retain the four Ubuntu Cargo test results separately. If an `abi3` approach is later chosen, retain usable evidence for all eight runtime cells even when those cells consume shared per-platform artifacts. `Historical duplicated cells` (`../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md#L38`, transient session artifact) · [Cargo tests](../.github/workflows/rust.yml#L23)

## Record and verify SHA-256

Use a clean checkout of the approved source SHA and record build inputs, including the lockfiles, workflow revision, pinned Rust toolchain, exact Python and maturin versions, runner or build image, architecture, deployment target and build options. For every final wheel, record the filename, filename and internal tags, byte size, SHA-256, build job ID and artifact location. Hash the final bytes after any wheel repair or repackaging. Publish a `SHA256SUMS` manifest alongside the evidence and verify the bytes after download, before install tests, and before any authorized release upload. A checksum or size mismatch blocks the associated evidence. A changed artifact needs new receipts. `Historical source versus active build lock` (`../.cao-tasks/20261205-phase0-resume/manifest-addendum-20261211.md#L31`, transient session artifact) · `Existing wheel fingerprint format` (`../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt#L73`, transient session artifact)

| Recorded E4 wheel | Bytes | SHA-256 |
|---|---:|---|
| `memdio_rs-0.1.0-cp311-cp311-manylinux_2_34_x86_64.whl` | 329668 | `1becd96cc11da290286448a489f2774e388669696ab932bb74e7f886e67b18d2` |
| `memdio_rs-0.1.0-cp312-cp312-macosx_11_0_arm64.whl` | 291390 | `1b9f8aba6a356b9d1f405ba7231ad4988200852c7f247d17a7edeecf38543fe3` |
| `memdio-0.2.0-py3-none-any.whl` | 61538 | `48e58543ccf3ed0e60dc128ac70e7c2fbad0756069034d1d8f15d8fd1de83df5` |

These are historical fingerprints from the Phase 0 manifest. Phase 3 candidate fingerprints are pending. `Manifest wheel rows` (`../.cao-tasks/20261205-phase0-resume/postfix-SOURCE_HASHES.txt#L77`, transient session artifact)

## Install-order and uninstall matrix

Run both orders for each of the four proposed native targets, using at least eight fresh environments. Use the exact verified wheel files, a prepared compatible dependency set, and a working directory outside the checkout with `PYTHONPATH` unset. Record `pip check`, distribution versions, module locations and backend output. Inspect wheel file ownership to confirm `memdio` supplies the Python `memdio_rs` fallback and the native wheel supplies the separate `memdio_rs_native` import. Use a fresh Python process for each probe so Python's module cache cannot mask a change in the selected backend. [Pure-wheel package list](../pyproject.toml#L62) · [Native namespace](../memdio_rs/_loader.py#L48) · `Prior clean-venv order tests` (`../.cao-tasks/20261205-phase0-resume/distribution-followup-result.md#L71`, transient session artifact)

| Scenario in each target | Intermediate check | After both installs | After native uninstall |
|---|---|---|---|
| Pure wheel → native wheel | Python fallback with and without opt-in | Default Python fallback. Opt-in selects Rust and passes the self-check. | Native import and native distribution are absent. Both modes select the working Python fallback. |
| Native wheel → pure wheel | Direct native import from site-packages | Same backend and functional results as the other order. | Same fallback and package ownership checks as the other order. |

Use `backend()`, `using_rust()`, and `fallback_reason()` to assert the selected backend. Exercise an ASCII and Unicode codec round-trip, a fixed CRC32 result, and zlib round-trip in default, opt-in, and post-uninstall modes. Check that the missing native module is reported after uninstall and the pure package still imports and works. Preserve the historical ECC short-chunk behavior as a separately recorded parity issue if reproduced. File an install receipt keyed by OS, architecture, Python version, order, and both wheel hashes. [Loader selection and probes](../memdio_rs/_loader.py#L72) · `Prior uninstall behavior` (`../.cao-tasks/20261205-phase0-resume/distribution-followup-result.md#L87`, transient session artifact) · `Known ECC observation and CRC/zlib results` (`../.cao-tasks/20261205-phase0-resume/e4-execution-result.md#L131`, transient session artifact)

## Exit and verification limits

Phase 3 is ready for review when the user-approved target and ABI policy are recorded, all eight CI cells have distinct evidence for the candidate SHA, every release wheel has a verified SHA-256 and portability receipt, and both install orders plus uninstall pass on each release target. Hold the affected artifact if a receipt is missing or if a hash, tag, build, link, or runtime check fails. The user can approve a narrower release scope with the corresponding evidence and support claims. The current plan could verify the local workflow and archived reports only. The original cause of the repeated CI interpreters, live CI status, new wheel bytes, candidate install results, and minimum-OS runtime results remain unverified. [Phase 3 exit](phase-plan-r5.md#L191) · `Archived CI caveat` (`../.cao-tasks/20261205-phase0-resume/macos-ci-run-result.md#L57`, transient session artifact)
