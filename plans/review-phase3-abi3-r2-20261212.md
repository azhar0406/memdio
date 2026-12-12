CHANGES_REQUESTED

R-2c review of the updated `plans/phase3-abi3-decision.md` against the supervisor’s authoritative release decision: 6 native release wheels (cp311/cp312/cp313 on Linux x86_64 and macOS arm64) plus 1 pure-Python wheel, with 8 CI runtime cells and cp314 CI/fallback-only. The matrix wording is now consistent with that decision. The report below closes or keeps open each material R-2 finding. The authoritative cp311-Linux manifest byte prefix is `1becd96c...`; the superseded `11fbf171...` value is not used as evidence here.

## Finding status

1. **Artifact/runtime-cell arithmetic — CLOSED** (`plans/phase3-abi3-decision.md:3-9,66-80,100-103`).
   The revision defines “release artifact” and “runtime cell,” states 7 release artifacts, and separates 6 native cells from 2 cp314 fallback cells. It matches the supervisor’s 6 native + 1 pure release matrix.

2. **cp314 release-versus-CI status — CLOSED** (`plans/phase3-abi3-decision.md:75-91`).
   The revision explicitly says cp314 is fallback-only and that the four-minor workflow is build/test coverage rather than a release-wheel set. This matches the authoritative decision that cp314 wheels are CI-buildability artifacts only.

3. **ABI3 active-interpreter/tag claim — OPEN** (`plans/phase3-abi3-decision.md:56-60,105`).
   The document still asserts that using a cp312 interpreter can produce an `abi3-py311` tag “from a cp312 interpreter’s header,” and calls matching the active interpreter to cp311 a required build-side condition. The cited text does not establish that behavior. PyO3 0.26.0’s manifest proves the feature chain (`abi3-py311` → `abi3-py312` → `abi3-py313` → `abi3-py314` → `abi3`), but not this exact maturin/PyO3 tagging or header rule. Cite a PyO3/maturin source or captured build metadata, or rewrite the requirement as verification of the resulting wheel tag and runtime imports.

4. **Upstream feature wording — OPEN, reduced** (`plans/phase3-abi3-decision.md:11,17-19,31-48`).
   The revision correctly lists the upstream ABI3 features, but line 11 still says the premise “PyO3 0.26 declares no abi3 feature” is correct “as far as our dependency graph goes.” The manifest proves the project does not enable ABI3; it does not prove a feature-level dependency graph assertion unless feature resolution output is cited. Use the precise wording “the project manifest does not enable an ABI3 feature; PyO3 0.26.0 declares ABI3 features upstream.”

5. **Approved platform/evidence scope — CLOSED for matrix arithmetic; OPEN for evidence completeness** (`plans/phase3-abi3-decision.md:66-73,100-103,125`).
   The Linux x86_64/macOS arm64 platform set and 3+3 native release arithmetic are now explicit and correct. However, line 125 still says the evidence already exists for the policy while line 73 acknowledges that existing evidence has only cp311–cp313 Linux and cp312 macOS. The claim should be narrowed to “policy/matrix is defined; existing artifact evidence is partial,” unless cp311 and cp313 macOS evidence is cited.

6. **Lockfile and criterion graph claims — OPEN** (`plans/phase3-abi3-decision.md:19,50,58`).
   The document still says the lock resolves with “no abi3 variant selected” and claims a criterion 0.5 → clap 1.1.2 graph pinning to Rust 1.75+. The checked-in `Cargo.toml` declares PyO3 0.26 without ABI3, but `Cargo.lock` does not record feature selections; the local lock graph shows `clap_lex 0.7.7`, not 1.1.2. Cite `cargo tree -e features` and the exact lockfile/package evidence, or remove/rewrite these unsupported specifics.

7. **Existing validation coverage — OPEN** (`plans/phase3-abi3-decision.md:25,109,121-129`).
   The matrix decision itself is now correct, but the recommendation still calls the per-minor audit procedure and evidence established while the document only identifies cp311-manylinux and cp312-macOS evidence. Distinguish “workflow has four-minor CI cells” from “release artifacts and link audits are evidenced for all six native release cells.”

8. **Authoritative cp311-Linux release bytes — OPEN evidence omission** (`plans/phase3-abi3-decision.md:13-25,121-129`).
   The updated decision does not cite the authoritative cp311-Linux manifest entry beginning `1becd96c...`, and it does not mention the superseded `11fbf171...` value. This does not contradict the matrix, but the release decision should cite the authoritative manifest entry when relying on cp311-Linux artifact evidence, so the superseded bytes cannot be reused downstream.

## Confirmed good changes

- The top-level decision now states exactly 7 release artifacts and 8 tested runtime cells (`:3-9`).
- The release table enumerates three native Linux wheels, three native macOS wheels, and one pure-Python wheel (`:66-71`).
- cp314 is explicitly fallback-only and excluded from the published native release set (`:84-90`).
- The per-minor recommendation remains aligned with the supervisor’s release matrix (`:100-103,119-129`).
