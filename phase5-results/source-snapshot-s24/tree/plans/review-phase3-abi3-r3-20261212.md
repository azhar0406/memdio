CHANGES_REQUESTED

R-2d re-review of `plans/phase3-abi3-decision.md` against every R-2c item. The supervisor-confirmed release matrix is now represented correctly: 6 native release wheels (cp311/cp312/cp313 on Linux x86_64 and macOS arm64) plus 1 pure-Python wheel, 8 CI runtime cells, and cp314 wheels used only for CI buildability while 3.14 users receive the pure-Python fallback. No reviewed source was modified; no benchmarks, remote hosts, or Agent37 instances were used.

## R-2c finding status

1. **Artifact/runtime-cell arithmetic — CLOSED** (`plans/phase3-abi3-decision.md:2,5-9,66-82,102-105`).
   The decision now explicitly defines release artifacts and runtime cells and gives the authoritative 6 native + 1 pure release count. It separates the 8 CI cells from the 7 published files.

2. **cp314 release-versus-CI status — CLOSED** (`plans/phase3-abi3-decision.md:2,77-93,102-105`).
   The document states that cp314 native wheels are CI-buildability evidence only, are never published, and that 3.14 users install the pure-Python fallback. This matches the supervisor’s release decision.

3. **ABI3 active-interpreter/tag claim — OPEN** (`plans/phase3-abi3-decision.md:56-60,107`).
   The decision still claims that building with a cp312 interpreter can yield an `abi3-py311` tag “from a cp312 interpreter’s header,” and treats matching the active interpreter to cp311 as a required condition. The cited PyO3 feature list establishes the ABI3 feature chain, but does not establish this exact maturin/PyO3 tag or header behavior. Add a precise PyO3/maturin source citation or captured build metadata, or rewrite this as a requirement to verify the produced tag and imports across supported runtimes.

4. **Upstream feature wording — OPEN** (`plans/phase3-abi3-decision.md:11,17-20`).
   The document now lists the upstream ABI3 features, but line 11 still says the premise that “PyO3 0.26 declares no abi3 feature” is correct “as far as our dependency graph goes.” `Cargo.toml:39` proves that this project does not enable ABI3; it does not by itself prove a resolved dependency-graph feature claim. Use the precise formulation: “the project manifest does not enable an ABI3 feature; PyO3 0.26.0 declares ABI3 features upstream.”

5. **Platform and evidence scope — OPEN, matrix portion closed** (`plans/phase3-abi3-decision.md:68-75,123-131`).
   The platform set and 3+3 release arithmetic are correct, and line 75 now acknowledges that cp311/cp313 macOS receipts remain to be gathered. However, line 127 still says the configuration’s evidence “already exists” while the same section says two native macOS cells are still evidence-collection work. Narrow the claim to the policy and partial evidence currently established.

6. **Lockfile and criterion graph claims — OPEN** (`plans/phase3-abi3-decision.md:19,50,57-58`).
   The decision still asserts that Cargo.lock has no ABI3 variant selected and repeats the criterion 0.5 → clap 1.1.2 / Rust 1.75 graph claim. A lockfile records resolved packages, not all Cargo feature selections; the checked-in lock graph has `clap_lex 0.7.7`, so the 1.1.2 statement is stale or requires a different, explicitly identified graph. Cite feature-resolution output and exact dependency evidence, or remove/rewrite these claims.

7. **Existing validation coverage — OPEN** (`plans/phase3-abi3-decision.md:25,73-75,84,123-131`).
   The updated document correctly distinguishes CI cells from release artifacts, but the recommendation still describes the policy’s evidence as already existing while acknowledging only partial macOS release evidence. Also, CI matrix presence does not itself prove release-wheel link/install receipts. State which claims are CI configuration, which are recorded receipts, and which remain pending.

8. **Authoritative cp311-Linux release bytes — CLOSED** (`plans/phase3-abi3-decision.md:2-3,68-75`).
   The decision now records the authoritative SHA256 beginning `1becd96c...`, cites `postfix-SOURCE_HASHES.txt`, gives the 329,668-byte artifact size, and explicitly marks `11fbf171...` as superseded. This satisfies the supervisor’s byte ruling.

## Verdict rationale

The supervisor’s release matrix is no longer contradicted, and the authoritative cp311-Linux byte selection is now explicit. The report remains **CHANGES_REQUESTED** because four substantive documentation issues remain open: an unsupported ABI3 interpreter/tag assertion, imprecise project-versus-upstream feature wording, stale or uncited lock/criterion graph claims, and overstated completeness of existing release validation evidence.
