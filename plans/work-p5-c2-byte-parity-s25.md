# P5 C2 byte parity — s25

**Task:** run the byte-parity Rust integration test and record output and exit.
**Mode:** read-only apart from this file. No source edit, no git mutation, no benchmark.

## Concurrency pre-check

Before running, `pgrep -af "cargo|rustc"` was inspected: the only matches were long-lived
MCP servers (`cratesio-mcp`, `ohmyrust`, `rust-analyzer-mcp-server`, `rust-mcp-server`) and the
`kache-engine daemon`. No cargo build/test job was running, so the run was not concurrent with
another cargo job.

## Command

```
cd memdio-rs && cargo test --locked --test byte_parity
```

## Result

- **Exit code: 0**
- **Summary line:** `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.03s`
- All suites passed, including `s1_header_*`, `s2_zlib_streams_match_goldens`,
  `s4_rs_encoding_matches_goldens_for_zlib_outputs`, `s5_mc3m_slots_*`, `s6_signal_*`,
  `s8_framed_*` (C0–C6 vectors), and `zlib_roundtrip_works_for_all_vectors`.

## Notes

- `--locked` succeeded, so `Cargo.lock` needed no update.
- HEAD at run time: `e1b9066` (branch `phase5-parity`).
