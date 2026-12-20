# Review — P5 C1 golden-check exit (s26)

**Verdict: CHANGES_REQUESTED**

Reviewed `plans/work-p5-c1-check-exit-s26.md` (SHA-256
`ff2e0061945c4b50926c39118dc51f2e61781daadf410bc88d710abf1be10a82`) read-only against the live
criterion, generator, three goldens, Git state, and prior C1 checks at HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## Verified

- A fresh repository-root run of `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python
  memdio-rs/tests/gen_parity_goldens.py --check` returned **exit 0** and printed exactly
  `--check OK: no drift`. Python **3.11.2** and zlib **1.2.13** match. The criterion quotation and
  `.venv` canonical invocation are correct.
- The generator's live SHA-256 is exactly
  `7234676bb8cb10adec0875c40142ac63d9a2ad8537c7536cf47220143751f57a`. All three golden sizes and
  SHA-256 values reproduce exactly, and the generator/golden path-scoped Git status is empty.
- `check()` returns drift as its exit status and compares stable JSON content, normalized Rust tokens,
  and the sidecar bytes as described. The live exit-0 result supports the local C1 conclusion; the
  report does not misstate it as a fresh cross-host proof.

## Required changes

1. **Correct the “in memory … no write” description** (`:22`; also bound `:46,52`). `check()` calls
   `rustfmt_text()` at generator L582. With `rustfmt` available—as it is here—L362–374 create a
   temporary `.rs` file with `NamedTemporaryFile`, write generated Rust to it, invoke `rustfmt` on that
   path, read it, and unlink it. Thus the command leaves the three committed goldens unchanged but is
   **not entirely in-memory and does perform a temporary write**. The prior
   `review-work-p5-c1-golden-check-fix-s25.md:7` explicitly required this same correction. Say that no
   source/golden output is rewritten and that the temporary file is removed; do not claim “no write.”

2. **Correct the generator mtime** (`:36`). Live `stat` is **2026-12-16 18:55:22.685156281 UTC**, not
   `2026-12-16 12:49`. Its birth is 18:50:04Z and ctime equals mtime, both long before this report's
   2026-12-17 13:55:08Z creation, so this is not post-report drift. The stated generator hash remains
   correct; replace only the false timestamp.

No source, golden, evidence, plan input, or Git state was modified; no build or benchmark was run. This
review file is the only persistent file added by the review.
