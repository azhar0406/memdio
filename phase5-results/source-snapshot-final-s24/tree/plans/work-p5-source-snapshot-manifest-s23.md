# P5 source snapshot manifest (session 23) — stable identity for the current Phase 5 fixes

**Task:** capture a recoverable identity of the working tree's Phase 5 fix changes vs HEAD.
**Mode:** read-only on repo source (`git status/diff/show/archive`, `sha256sum`). No git-mutating
command was run; only files written are this manifest and patch copies under `/tmp/opencode/`.
**Date:** 2026-12-17 · capture window 03:58–04:00Z · branch `phase5-parity` ·
HEAD `64fae9be3e4e729893fcbe87dc66d3e42e71062e` (`64fae9b`).

---

## 0. Identity at a glance

| Item | Value |
|---|---|
| Base commit | `64fae9be3e4e729893fcbe87dc66d3e42e71062e` |
| Branch | `phase5-parity` |
| Modified tracked files (working tree vs HEAD) | **15** (12 Phase-5-fix source/workflow/script/test + 3 docs) |
| Insertions/deletions (all 15) | +892 / −297 (docs portion drifts under concurrent edits; source portion stable) |
| Source-only patch (12 files) sha256 | `b3752f96eac74a3fb50cc493b99b856bc4ea977970074a4a62d8dcb79cb9d6fc` (54,996 B, 1,268 lines) |
| Full working-tree patch (15 files) sha256 | `5ba2d10c850576783001239663e0b5753660321862a1c280c9a99d35c0e9d0d5` (95,122 B, 1,625 lines) |
| Related untracked source input | `deny.toml` sha256 `65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8` (427 B) |
| **Combined 12-file source identity (sorted `path:sha256` list) sha256** | `ceb5a5d53a98593b05f4a910809dca8ae257011fa63e48a66107098e47017707` |
| **Proposed snapshot label** | `p5-fixes-s23-20261217-ceb5a5d5` (base `@64fae9b`) |

Patch copies saved for recovery (outside the repo, under `/tmp/opencode/`):

- `/tmp/opencode/p5-source-64fae9b-s23-src-only.patch` — the 12 Phase-5-fix files only
  (sha256 `b3752f96…6fc`; `git apply --check` clean against a fresh `git archive HEAD` copy).
- `/tmp/opencode/p5-source-64fae9b-s23.patch` — full `git diff` vs HEAD incl. the 3 docs files
  (sha256 `5ba2d10c…0d5`; same apply-check clean at capture).
- `/tmp/opencode/p5-source-64fae9b-s23.raw` — sorted `git diff --raw` name-status+OID list.
- `/tmp/opencode/p5-identity-sorted.txt` — the 12 `path:sha256` lines whose digest is the label.

```bash
# recovery / verification recipe (read-only on this repo):
cd <fresh-clone-or-archive-of-64fae9b>
git apply --check /tmp/opencode/p5-source-64fae9b-s23-src-only.patch && git apply /tmp/opencode/p5-source-64fae9b-s23-src-only.patch
sha256sum <each path in §2>   # must equal the AFTER column
sort the same 12 lines to path:sha256 -> sha256sum   # must equal ceb5a5d53a98593b05f4a910809dca8ae257011fa63e48a66107098e47017707
```

---

## 1. Git diff patch (hash)

- Command: `git diff` from `/home/node/work/memdio` (worktree vs HEAD index, both sides).
- Full diff sha256: `5ba2d10c850576783001239663e0b5753660321862a1c280c9a99d35c0e9d0d5`
  (`/tmp/opencode/p5-source-64fae9b-s23.patch`, 1,625 lines).
- Source-only diff sha256: `b3752f96eac74a3fb50cc493b99b856bc4ea977970074a4a62d8dcb79cb9d6fc`
  (`/tmp/opencode/p5-source-64fae9b-s23-src-only.patch`, 1,268 lines) — excludes only
  `plans/*.md` + `status.md` (doc churn, see §4 drift note).
- `git archive HEAD --format=tar | tar -x -C <tmp>` + `git -C <tmp> apply --check` passed for both
  patches at capture — both are applicable byte-for-byte to the pristine HEAD tree.

## 2. Modified tracked files — SHA-256 before (HEAD blob) / after (worktree)

| Path (tracked, M) | Role | before sha256 @HEAD | after sha256 @worktree | after size |
|---|---|---|---|---:|
| `.github/workflows/parity.yml` | source-fix (CI workflow) | `f3858a5a07b4381e42cc3f92c18d16f111e1c620768f82db1fbb84fe6b6d580e` | `cbe2e0fbfe61e18e5468870af6c0a624e08c5fba37728b4e0ab4236b8b376707` | 8,745 |
| `memdio-rs/src/dsp.rs` | source-fix (Rust lib) | `fa3dd55739ba991f7b1a35ffe10b3e0e6df96c6a89e534589d5167d87a88eba5` | `e3ad5e7b345f857ea6fba0f7b339a4d465f0f0715e941d1cdf7bdfbf7c274ce8` | 18,175 |
| `memdio-rs/src/lib.rs` | source-fix (Rust lib) | `78ee1059f2a69fabca85dab309b0d51da275ab7faff4116a89c93f0a524604e1` | `132fdaf80c5c800c36588e05d3506b04639433a4a37b685f9820c1a69032264b` | 40,445 |
| `memdio-rs/tests/byte_parity.rs` | source-fix (Rust tests) | `c939a31b240dbd0ac65ddfb7898f6656722fd94efafb4b9c3187cdf3c6471f82` | `1b9e82a6d5496b8ac523d57a4d02297cf114c1aae654705e98063a4f3d8031a6` | 22,450 |
| `memdio-rs/tests/gen_parity_goldens.py` | source-fix (golden tooling) | `4bc877dbe5031bcd280f537c19a6b608df5b2747f855904815be8e5687652aa6` | `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a` | 24,047 |
| `scripts/phase5_verify.sh` | source-fix (verify script) | `8e669aeaaa9b60545d0a189faa39316950ecef39d1755557bd7dae91be5b2ca9` | `ba9a9b638f1a54422167ac2cd616c5d0329fd95edd4c7da6230d03e793acfcd7` | 21,068 |
| `tests/_parity_native.py` | source-fix (locator) | `02d9898bc1511e7c3ccbb844f5cc8c8b888e3ac8c3ff41f2d202b71ca3992c09` | `01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa` | 12,626 |
| `tests/test_codec_determinism.py` | source-fix (test) | `ba8d5be75d228fb32c154d50e845fb8fa4ab46a38df68b2f0bbd8de7114d5080` | `e572c8578353391ada3006e7f6fe93b86ea19baedf2b1a11b9bca9d09a80653e` | 7,668 |
| `tests/test_loader_pipeline_parity.py` | source-fix (test) | `91067899b675f88b082dca54f6705529c400b25eebef5bec568c97c330bfd3ab` | `ce94813c9e198e461e5d949332842fc1018d13546d96f9cf09e65886148d76d0` | 18,049 |
| `tests/test_native_python_byte_parity.py` | source-fix (test) | `485aae429b751ac15cad3538c2f0c53e48d2c512554e7322c569331af2eb8eda` | `1b7c3a75a83a040336c0e338c23a4f23bebd5a000b6c19145c21db44e8205379` | 17,529 |
| `tests/test_parity_native_locator.py` | source-fix (test) | `916f0c4d251f694ff26750f9a076f83e6af250a15ed8a8a9eb14d628f9d688aa` | `558a16bf8de351b49fb84c46040116c2628249e62a7c14d6941258a99d3baf22` | 5,247 |
| `plans/phase5-test-mapping.md` | docs (mapping doc) | `df16f1149b64bd8213c98c87e74a287bc7fd1d9ac8a49e6291051091735b9f73` | `4bad6d0c4165e869bdd508161208eaf195a8e3a30236f15c8c21af51cfe56cd9` | 1,084 |
| `plans/phase6-docs-merge-map.md` | docs | `012d9ebb0aaf6e981dee93d1041845bb5e09ed5e2f3308598a08141650272e0f` | `aa7af490f222ec3ffcd33e7d04cb5d84831f6e3d27261cec129a2bb8f5b56626` | 16,853 |
| `plans/phase6-execution-plan.md` | docs | `84d31d817973e8f084eacc87764a55751116604b5cb92970d391677b3830d24d` | `6ee16d972a12d09082b8b4f1c2537227e298abb8f47f1eada70ecb5077fc3860` | 22,875 |
| `status.md` | docs (session ledger) | `e8ffd53141eebd29a276e053e5cfdcfb40e3a84fe4b9b0268fcc6922080a9fb8` | `00f469debd67c7212b8d908e044e0c95a272940597c362878c4078231f31eee5` | 122,925 |

Cross-check: the AFTER values for `tests/_parity_native.py` (`01aacb2c…baaa`) and
`tests/test_native_python_byte_parity.py` (`1b7c3a75…5379`) equal the hashes recorded inside
`phase5-results/c8-red-leg-scratch-venv.txt` (2026-12-17T03:44Z evidence) — same source state,
consistent with today's c3/c8 evidence captures.

`git diff --raw` (name-status + git OIDs) for all 15 was captured as well
(`/tmp/opencode/p5-source-64fae9b-s23.raw`; sha256 `5501cc64b172de237eca8aaf861678b076f3319b4b0a8e3d9f9dfe3de2dc21ea`).

## 3. Untracked source/test/workflow/script inputs (hashes)

| Path (untracked, ??) | Role | sha256 | size |
|---|---|---|---:|
| `deny.toml` | cargo-deny config (part of the c12 verification tooling) | `65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8` | 427 |

That is the complete set of untracked files outside `plans/` (plan/review docs) and
`phase5-results/` (evidence outputs) at capture — verified with
`git status --porcelain | grep '^??'` (116 `??` total: `deny.toml` + `plans/` docs + `phase5-results/`).
`plans/archive/` contains only plan docs (`CONSOLIDATION-SUMMARY.md`).

```bash
sha256sum deny.toml            # expect 65fe7562…dff8
```

## 4. Snapshot label proposal + identity digest

```
p5-fixes-s23-20261217-ceb5a5d5 @ HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e (branch phase5-parity)
```

- Rationale: task (`p5-fixes` fixeset, session s23), date, and the first 8 hex of the stable
  12-file digest below; base commit explicit.
- Digest (the label root): sorted list of all 12 `path:after-sha256` lines (11 modified
  tracked fix files + `deny.toml`) → sha256 `ceb5a5d53a98593b05f4a910809dca8ae257011fa63e48a66107098e47017707`.
  (source file list at `/tmp/opencode/p5-identity-sorted.txt`.)
- The digest deliberately excludes the 3 docs files, which drift under concurrent editing.

```bash
sha256sum <the 12 files above> | awk '{print $2":"$1}' | sort | sha256sum
# expect ceb5a5d53a98593b05f4a910809dca8ae257011fa63e48a66107098e47017707
```

```yaml
label:            p5-fixes-s23-20261217-ceb5a5d5
base_commit:      64fae9be3e4e729893fcbe87dc66d3e42e71062e
branch:           phase5-parity
captured_at_utc:  2026-12-17T03:59:27Z
tracked_modified: 15            # 12 fix + 3 docs
untracked_inputs: deny.toml     # sha256 65fe7562248ff2475f0ab5eddacf15f12c743b3e81d374cc7589bb2f72ebdff8
identity_digest:  ceb5a5d53a98593b05f4a910809dca8ae257011fa63e48a66107098e47017707
patch_src_only:   b3752f96eac74a3fb50cc493b99b856bc4ea977970074a4a62d8dcb79cb9d6fc
patch_full:       5ba2d10c850576783001239663e0b5753660321862a1c280c9a99d35c0e9d0d5
recovery_copies:  /tmp/opencode/p5-source-64fae9b-s23-src-only.patch
                  /tmp/opencode/p5-source-64fae9b-s23.patch
                  /tmp/opencode/p5-source-64fae9b-s23.raw
                  /tmp/opencode/p5-identity-sorted.txt
```

```bash
sha256sum /tmp/opencode/p5-source-64fae9b-s23-src-only.patch   # expect b3752f96eac74a3fb50cc493b99b856bc4ea977970074a4a62d8dcb79cb9d6fc
sha256sum /tmp/opencode/p5-source-64fae9b-s23.patch            # expect 5ba2d10c850576783001239663e0b5753660321862a1c280c9a99d35c0e9d0d5
sha256sum /tmp/opencode/p5-identity-sorted.txt                  # expect ceb5a5d53a98593b05f4a910809dca8ae257011fa63e48a66107098e47017707
```

```bash
git status --porcelain | awk '$1=="M"{print $2}' | wc -l        # expect 15
git status --porcelain | grep -c '^??'                           # expect >=1 (deny.toml + plans/ + phase5-results/ docs/evidence)
sha256sum tests/_parity_native.py                               # expect 01aacb2c3cc8596551402c3bcb8bc41c4eac11df913722d5801af5fe5bc9baaa (canary)
```

```yaml
notes: >
  - The source portion (12 files) was stable across two captures taken ~90 s apart
    (only docs files churned between them, e.g. status.md +1 line); use this snapshot for
    "what the fix set is" even though the full patch hash will differ if docs kept moving.
  - 3 of the 15 tracked changes are docs (plans/*.md, status.md) and are excluded from the
    label digest on purpose; they ride inside patch_full.
  - Working tree is a shared multi-agent tree; hashes are point-in-time at captured_at_utc.
  - Evidence linkage: these AFTER hashes are the same state as the c3 (2026-12-17T03:36:38Z)
    and c8 (2026-12-17T03:44:22Z) phase5-results captures.
```

```bash
cd /home/node/work/memdio && git diff | sha256sum          # (docs-included; compare with patch_full if unchanged)
git diff --raw | sort                                       # compare with the name-status list above
```
