# C16 companion plan verification dry-run (read-only) — s27

Source: `plans/work-p5-c16-completion-plan-s24.md` §7 "Verification commands for the
completing write session" (L211–250). Every command was classified and, where light,
run at 2026-12-18 (repo `/home/node/work/memdio`, HEAD `e1b9066`, branch
`phase5-parity`). No heavy suite (pytest / cargo) exists in §7, and none was run.
Only this file was written.

## 0. Classification

| Block | Commands | Class |
|---|---|---|
| 0 | `sha256sum`, `wc -c`, `tail -c` on the truncated original | light — runnable |
| 1 | `git rev-parse`, `git merge-base --is-ancestor`, `git diff --name-status` | light — runnable |
| 2 | none (informational grid arithmetic) | n/a |
| 3 | `sed -n` ranges of `lib.rs` and `__init__.py` | light — runnable |
| 4 | `grep "except ImportError"` | light — runnable |
| 5 | `grep "wrap_pyfunction!(mc3m"` | light — runnable |
| 6 | `grep "pub fn encode"` / `grep "def encode"` | light — runnable |
| 7 | `grep "sincos_poly"` | light — runnable |
| 8 | `grep "v1797096405\|v1797096661"` | light — runnable |

Heavy commands: **none in §7**. (pytest/cargo work is in §6/§9 prose, not in the
verification block.)

## 1. Results, block by block

### Block 0 — truncated original pinned

| Command | Expected | Actual (08:5xZ) | Verdict |
|---|---|---|---|
| `sha256sum phase5-results/c16-divergence-review.md` | `f8c77bdc...c1da` | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` | ✅ exact |
| `wc -c` | 15496 | 15496 | ✅ exact |
| `tail -c 40` | ends "(`#[" no newline | final bytes `` 35`(`#[ `` (od: `3 5 ` ( ` # [`) | ✅ ends `(`#[`, no newline |

Note: the file's tail is `35`(`#[`, i.e. it contains "35`" before the plan's quoted
suffix; the plan's "ends "(`#["" holds as a suffix.

### Block 1 — HEAD provenance

| Command | Expected | Actual | Verdict |
|---|---|---|---|
| `git rev-parse --short HEAD` | `387ac31` | **`e1b9066`** | ⚠ drifted (plan captured at `387ac31`; HEAD has moved) |
| `git merge-base --is-ancestor c1ec536 HEAD && echo c1ec536-ancestor` | yes | prints `c1ec536-ancestor` | ✅ |
| `git diff --name-status c1ec536..HEAD -- memdio-rs/src memdio_rs \| head` | (unstated) | `M memdio-rs/src/dsp.rs`, `M memdio-rs/src/lib.rs`, `M memdio-rs/src/multichannel.rs` (3 entries; no changes in `memdio_rs/`) | recorded |

The plan's own §9 item 5 already predicted HEAD drift; `387ac31` is superseded by
`e1b9066`.

### Block 3 — D3 control-flow ranges

| Command | Target | Actual |
|---|---|---|
| `sed -n '160,198p' memdio-rs/src/lib.rs` | `ReedSolomonECC::decode` | ✅ L160 is `pub fn decode(&self, data: &[u8]) -> std::io::Result<Vec<u8>>` |
| `sed -n '541,560p' memdio-rs/src/lib.rs` | `decode_bytes_with_header` | ✅ L541 is `pub fn decode_bytes_with_header(data: &[u8]) -> Option<String>` |
| `sed -n '163,178p' memdio_rs/__init__.py` | `ecc_decode` | ❌ **stale**: `ecc_decode` is now at **L311**; L163–178 is inside `_rs_encode` |
| `sed -n '353,374p' memdio_rs/__init__.py` | `decode` (caller) | ❌ **stale**: `decode` is now at **L530**; L353–374 is the tail of `ecc_decode` |

Both Python ranges must be re-anchored (`ecc_decode` L311–357, `decode` L530–560)
before the completing session uses them.

### Block 4 — D4 rescission

`grep -n "except ImportError" memdio_rs/__init__.py` → **no output, rc 1**.
Expected "none in codec path" → ✅ (none at all in the file). Consistent with
`plans/work-p5-c16-d4-history-ground-s27.md`.

### Block 5 — D5 export scope

`grep -n "wrap_pyfunction!(mc3m" memdio-rs/src/lib.rs` →
`712: mc3m_encode_py`, `713: mc3m_decode_py`. Expected both → ✅. Neither
`mc3m_bytes_to_slots` nor `mc3m_slots_to_bytes` is exported (answers §9 item 3:
Rust-internal).

### Block 6 — D1 both encode paths

| Command | Expected | Actual | Verdict |
|---|---|---|---|
| `grep -n "pub fn encode" memdio-rs/src/lib.rs` | `lib.rs:519` | `519:pub fn encode(text: &str) -> Vec<f64>` (also `:81 encode_to_signal`, `:140 ReedSolomonECC::encode`, `:349 encode_bytes`) | ✅ L519 exists |
| `grep -n "def encode" memdio_rs/__init__.py` | `:344` | **`521:def encode(text: str) -> List[float]`** | ❌ stale (now L521) |

### Block 7 — H8 present both sides

`sincos_poly` → `memdio-rs/src/dsp.rs` L109 (definition; also 128, 130, 133, 135,
395, 400) and `memdio_rs/__init__.py` L364 (comment), L397 (`_sincos_poly` def),
L454, L462, L470. Present on both sides → ✅ ledger E2 "H8 absent" is stale,
confirmed.

### Block 8 — decisions.md rulings

`grep -n "v1797096405\|v1797096661" decisions.md` → `127:` and `144:`.
Expected L127, L144 → ✅ exact.

## 2. Summary

| Blocks | Status |
|---|---|
| 0, 4, 5, 7, 8 | ✅ reproduce exactly |
| 1 | partial: ancestor check ✅, but HEAD is `e1b9066`, not `387ac31` |
| 3 | Rust ranges ✅; Python ranges stale (`ecc_decode` 163→311, `decode` 353→530) |
| 6 | Rust ✅ L519; Python `def encode` 344→521 stale |

The companion plan's verification block is runnable as written (all light), but
four line anchors are stale after HEAD drift: `__init__.py` `ecc_decode`, `decode`,
`encode`, and `HEAD=387ac31`. The completing session must re-anchor them.
