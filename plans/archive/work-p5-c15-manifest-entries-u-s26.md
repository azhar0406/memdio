# P5-C15-MANIFEST-ENTRIES-U-S26 — c15-parity-doc-set-equality.txt in the final-s24 manifest

**Task:** Verify that the `c15-parity-doc-set-equality.txt` entries in the `source-snapshot-final-s24`
manifest match the live SHA-256 and size.
**Mode:** READ-ONLY. Only this report is written. No source, test, evidence, review, plan, index,
decision or fixture file was edited; no Git mutation; no network; no benchmark. The manifest was
parsed in-memory and the live file re-hashed (`hashlib.sha256`, `os.path.getsize`).
**Capture:** 2026-12-17 (s26), branch `phase5-parity`, HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 1. Live identity (re-measured)

| Field | Value |
|---|---|
| Path | `phase5-results/c15-parity-doc-set-equality.txt` |
| Size | **2,342 B** (41 L) |
| SHA-256 | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` |
| Git (now) | tracked, clean |

## 2. Manifest entries (final-s24) — both match live

`source-snapshot-final-s24/manifest.json` lists **2 entries** for this exact name; **both match** the
live size and SHA-256:

| # | Manifest path | size (match) | SHA-256 (match) | origin |
|---:|---|---|---|---|
| 1 | `phase5-results/c15-parity-doc-set-equality.txt` | 2,342 ✅ | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` ✅ | `untracked` |
| 2 | `phase5-results/source-snapshot-s24/tree/phase5-results/c15-parity-doc-set-equality.txt` | 2,342 ✅ | `5d62a9689d4789f4419a10622385524e49485c989a50e90fd620141d59d0f3df` ✅ | `untracked` |

- **Size:** both manifest entries record 2,342 B = live 2,342 B → **match**.
- **SHA-256:** both manifest entries record `5d62a968…f3f` = live re-hash → **match**.
- **Origin:** both marked `untracked` at capture time.

## 3. The manifest-vs-live origin nuance

- At the FINAL freeze (07:51:12Z) the manifest recorded this file as **`origin: untracked`** — it was
  present on disk but not yet `git add`-ed.
- **Live, it is now git-tracked and clean** — the file was later added to git (alongside the Phase-5
  evidence freeze that committed the rest of `phase5-results/`).
- This is an expected **post-freeze provenance promotion**: the manifest is a point-in-time snapshot
  of the *file bytes* (immutable SHA-256 / size), which — by design — match; the `origin` field is a
  point-in-time git-status label that legitimately changes after the commit. It is **not** a content
  drift.

## 4. Conclusion

Both final-s24 manifest entries for `c15-parity-doc-set-equality.txt` **match the live file on both
size (2,342 B) and SHA-256 (`5d62a968…f3f`)**. The origin is `untracked` in the manifest (at freeze)
but the file is now git-tracked — an expected post-freeze promotion, not a content mismatch.
**0 size/SHA mismatches.**

*Read-only. No source, plan, decision, or evidence file was edited; no Git mutation; no network; no
benchmark.*