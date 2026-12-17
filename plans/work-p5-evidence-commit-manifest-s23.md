# Phase 5 evidence commit manifest (session 23)

Read-only manifest. No `git add`/`commit`/`push`. Compares the current worktree
with `plans/work-p5-commit-plan-s23.md`.
HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e`, branch `phase5-parity`.
Measured 2026-12-17: 15 modified tracked files, 110 untracked paths.

## 1. Delta vs the commit plan

The plan's shape holds (Phase 5 commit A, plans commit B, Phase 6 commit C), but
its counts are stale: it says 97 untracked; now 110 (91 under `plans/`, 18 under
`phase5-results/`, plus `deny.toml`). Tracked-modified count is still 15.

## 2. Commit A - tracked modified files (15, all reviewed Phase 5/6 work)

| File | Diff (stat) |
|---|---|
| .github/workflows/parity.yml | 110 +/- |
| memdio-rs/src/dsp.rs | 2 +/- |
| memdio-rs/src/lib.rs | 5 +/- |
| memdio-rs/tests/byte_parity.rs | 4 +/- |
| memdio-rs/tests/gen_parity_goldens.py | 133 +/- |
| plans/phase5-test-mapping.md | 211 +/- |
| plans/phase6-docs-merge-map.md | 2 +/- (Phase 6 - commit C) |
| plans/phase6-execution-plan.md | 30 +/- (Phase 6 - commit C) |
| scripts/phase5_verify.sh | 335 +/- |
| status.md | 23 +/- |
| tests/_parity_native.py | 131 +/- |
| tests/test_codec_determinism.py | 1 - |
| tests/test_loader_pipeline_parity.py | 111 +/- |
| tests/test_native_python_byte_parity.py | 3 - |
| tests/test_parity_native_locator.py | 85 +/- |

Total: 15 files, 889 insertions, 297 deletions.

sha256 of the key modified files:
- .github/workflows/parity.yml  cbe2e0fbfe61e18e5468870af6c0a624e08c5fba37728b4e0ab4236b8b376707
- memdio-rs/src/dsp.rs          e3ad5e7b345f857ea6fba0f7b339a4d465f0f0715e941d1cdf7bdfbf7c274ce8
- memdio-rs/src/lib.rs          132fdaf80c5c800c36588e05d3506b04639433a4a37b685f9820c1a69032264b
- memdio-rs/tests/byte_parity.rs 1b9e82a6d5496b8ac523d57a4d02297cf114c1aae654705e98063a4f3d8031a6
- memdio-rs/tests/gen_parity_goldens.py 7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a
- scripts/phase5_verify.sh      ba9a9b638f1a54422167ac2cd616c5d0329fd95edd4c7da6230d03e793acfcd7
- tests/_parity_native.py       01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa
- tests/test_parity_native_locator.py 558a16bf8de351b49fb84c46040116c2628249e62a7c14d6941258a99d3baf22

## 3. Commit A part 2 - untracked evidence to stage

`deny.toml` (new, must be staged): sha256 67d2214134415076a5dfca1e8b4f5ad9a6ea4c62523a83b62557cc698d78a483

`phase5-results/` - 18 untracked files (local-evidence.md is already tracked).
sha256:
- INDEX.md                        a33bee3232c9d4ad5d18b40ffafc0095bd5104bc59d8aeb4cc68c24bb8ac9623
- c1-goldens-check.txt            68f5344e85b7760da6f4d4c4496ea1c728fa246e222fdf6882d8e9fe26c5b739
- c2-byte_parity-ubuntu.txt       f93049874d5ddde46d34bdf87fc20b9f7946040acd9c41c683f5b398812143dd
- c3-native-python-byte-parity.txt e4b223e60651416a420dccf5a3c2b9057361597433a87dbc54233789bf875711
- c8-native-green-run.txt         49e12730d1c8706a9e44766fde27efd7a6bd382072d39547572c357b17fd057f
- c8-red-leg-scratch-venv.txt     c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46
- c9-no-tolerance-grep.txt        a3e5cb7486198bbc9132235961a7d9ca12d829e7055d1e0241fa6146a4d09e1d
- c10-no-pymc-grep.txt            311b2b005cb57bc8afa228cee2cd0a7d6f4b352b93bcb328c7b538b2e7e07a4c
- c11-no-conditional-ecc-grep.txt 8c002f6e978978f1d17367750ee029ad54d2cc68972e174e0e594ec7733ad11e
- c12-raw-clippy.txt              2a77cbdc5a00acc6333d2c5d7c4bebdcbf2a9de8321cb05d971ef8e5c72aaca1
- c12-raw-extra.txt               6c20a80e554161ec758756e6032153a1c5828cf6cea4d6d4ab49e98d7d5f6022
- c12-raw-fmt.txt                 486f7f6c99f54a3c129d784f40a6bd1be2b9ceab1d9e86b32985ee5d4af6e497
- c12-raw-machete-deny.txt        515b1d942360819a1c88f3d9535270a3f77b1b53341bb674546fbae4eb8ed764
- c12-raw-test.txt                26d539178fb5dbf2b884f0ce8c18c63bc72a2a71543ef306168738fe30ac2ca6
- c12-raw-versions.txt            797ff188bf786f137089a71e1d07421ba9fa00368f044f877f001ea480e73969
- c12-rust-verification-loop.txt  bf119d46ce560ca3db5070edf28980d270555a5ab19c031cc298565f429f0d6f
- c14-phase4-schema-fixture.json  8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb
- c15-parity-doc-set-equality.txt  5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df

Note: c12 transcripts predate the planned one-line deny.toml license fix
("MIT/Apache-2.0" removal), so they go stale once that edit lands; the plan
(§6.5) already says to regenerate them on the next verify run before staging.

## 4. Commit B - plans records (untracked entries under plans/)

Counts measured twice, minutes apart, and still moving because this shared
worktree has concurrent agents writing plans files (including this document):
first snapshot 91 `?? plans/` entries, latest snapshot 105. Per-status-line
split at the latest snapshot:
- 62 paths matching `p5|phase5` -> Commit B.
- 38 paths matching `phase6` -> **Commit C**.
- 5 OTHER: `plans/archive/` (directory entry; Phase 6 C),
  `plans/work-c12-audit.md`, `plans/work-golden-drift-fix.md`,
  `plans/work-link-check-session21.md`, `plans/work-ruff-fix.md` -> Phase 5 B.

So Commit B ~= 66 paths, Commit C ~= 39 entries (62+5 and 38+1). The tool that
counts these prints substring matches over `?? plans/` lines, so every path is
counted once (verified: zero paths match both tokens). Re-run the split right
before staging; do not trust the numbers in this document as final.

## 5. Excluded (do not stage)

- `memdio-rs/target/`, `.venv/`, `.cao-tasks/`, `.pytest_cache/`, `.ruff_cache/`,
  `*/__pycache__/` - git-ignored (confirmed via `git status --ignored`).
- No `*.tmp`, no stray artifacts outside `plans/`, `phase5-results/`, `deny.toml`
  (`git status --porcelain | grep '^??' | grep -vE '^\\?\\? (plans/|phase5-results/|deny\\.toml$)'` is empty).
- `/tmp/opencode/*` scratch captures (outside the repo).
- `bench-results/`, `phase4-results/` - unchanged, not in `git status`.
- `phase5-results/c8-red-leg-scratch-venv.txt` IS staged on purpose: it is the
  criterion-8 negative-leg evidence, not scratch, despite the name.

## 6. Corrections the plan needs before staging

1. Count refresh: 97 untracked -> 110; phase5-results files 16 -> 18 untracked.
2. `deny.toml` still contains `"MIT/Apache-2.0"` in `[licenses] allow`; cargo-deny
   rejects it. Either apply the plan's one-line fix first (then re-hash deny.toml
   and regenerate the c12 transcripts), or commit as-is knowingly broken.
3. c1/c2 evidence files were regenerated after the plan was written (full-SHA and
   dirty-state headers now present), so the plan's "regenerate later" note for
   those two is already satisfied - checksums above are the post-rerun ones.
4. `plans/phase6-docs-merge-map.md` and `plans/phase6-execution-plan.md` are
   tracked-modified but belong to Commit C, not A.

## 7. Staging commands (not executed)

    git add deny.toml phase5-results/<18 files> \
            .github/workflows/parity.yml memdio-rs/src/{dsp,lib}.rs \
            memdio-rs/tests/{byte_parity.rs,gen_parity_goldens.py} \
            scripts/phase5_verify.sh tests/_parity_native.py \
            tests/test_{codec_determinism,loader_pipeline_parity,native_python_byte_parity,parity_native_locator}.py \
            plans/phase5-test-mapping.md status.md
    git add <64 plans paths from section 4>        # commit B
    git add <37 phase6 paths from section 4>       # commit C

Push boundary is unchanged from the plan: branch push only, no force, no merge.
