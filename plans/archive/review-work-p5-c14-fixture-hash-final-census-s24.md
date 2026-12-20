# Review — P5-C14 fixture hash final census (s24)

**Verdict: CHANGES_REQUESTED**

1. Complete the census before presenting it as a final census: the document explicitly has only one inspected file, leaves 23 rows unenumerated, and has pending totals. Current `find phase5-results -type f -name '*.json'` returns 296 JSON files, not a defined set of 24 C14 fixtures; identify the authoritative 24-file membership and provide size/hash and evidence comparison for every member.
2. Correct the claimed evidence provenance for the one mismatch. `phase5-results/c12-rust-verification-loop.txt` identifies `d424815f…` as the `memdio-rs/Cargo.lock` input hash, not the C14 fixture hash. The provided evidence does not establish a 452-byte C14 fixture JSON; do not label it an evidence-JSON hash/size without locating the actual corresponding evidence record.
3. Fix the method and file/path claims. The shown `find phase5-results -type f -name '*.json'` hashes every JSON, not the 24 C14 fixtures; it would include nested source snapshots. The listed paths are not all the same as the actual live paths (for example, the actual combined benchmark JSON is 297,555 B, not the listed 7,551 B), and `c14_fixture_cash.sha256` / `c14_fixture_sizes.txt` are relative output paths that would create files in the repository root, contrary to the read-only/no-mutation requirement. Use a scoped, non-writing command and distinguish current live fixtures from historical snapshot copies.
4. Remove or substantiate the claim that all 24 files are not ignored. `git check-ignore -v phase5-results/c14-phase4-schema-fixture.json` returns no match (exit 1), but that checks only this single file, not the asserted set.

## Verification notes

The one concrete file's size/hash reproduce: `phase5-results/c14-phase4-schema-fixture.json` is 9,403 bytes with SHA-256 `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`; its snapshot copies also match. The document's claim that the current live hash differs from `d424815f…` is arithmetically true, but its attribution of that digest to the fixture is unsupported and contradicted by the cited C12 record. The three cited snapshot JSON paths exist, but the combined benchmark JSON is 297,555 bytes and the remote-recovered result is 142,064 bytes, not the asserted 7,551 and 23,812 bytes. Review was read-only apart from this verdict file.
