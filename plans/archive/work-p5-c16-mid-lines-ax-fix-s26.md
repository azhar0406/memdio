# P5-C16-MID-LINES-AX-S26 — Lines 100–140 (verbatim) of `c16-divergence-review.md`

**Task:** Quote lines 100–140 of `phase5-results/c16-divergence-review.md` verbatim.
**Mode:** READ-ONLY. No source, plan, decision, evidence or fixture file was edited; no Git mutation; no
benchmark. Reads used `wc`, `sha256sum`, `sed`/`cat -A` (whitespace markers), `nl`, and
`git ls-files/--error-unmatch/status/rev-parse`.
**Capture:** 2026-12-17 (UTC), branch `phase5-parity`,
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`), root `/home/node/work/memdio`.

## Verdict

The file is **243 lines / 15,496 bytes**, SHA-256 `f8c77bdc…c1da`, tracked and clean (HEAD blob
`5c941869…`). Lines 100–140 are a mid-file window that begins with the review's overall verdict line
(`**APPROVED**`), crosses a `---` section rule, and contains deviation **D3**: the Rust
`ReedSolomonECC::decode` silent-fallback "trailing partial block" path (an **UNDOCUMENTED-DEVIATION
(severe)**) with an embedded Rust code block. The window ends at the opening of a Python code fence
(` ```python `) on line 140. Em dashes (—, U+2014) appear throughout.

## File identity

| Property | Value |
|---|---|
| Path | `phase5-results/c16-divergence-review.md` |
| Size (bytes) | 15,496 |
| Lines (`wc -l`) | 243 |
| SHA-256 | `f8c77bdc7f50f5ba696da1303d373ef76ef04d26fad691d3a8b24c92a7b9c1da` |
| Git blob | `5c941869a5bed11544ccabb68090d2b9f5bef388` |
| Tracked / clean | yes / 0 changes |

## Lines 100–140 (verbatim)

```
100:	Verdict: **APPROVED** — class N1, zero tolerance on the *recovered bytes*, not on the
101:	FFT-domain. No `decisions.md` entry needed beyond the N1 carve-out in `PARITY.md`. Note
102:	that `memdio_rs/src/dsp.rs:25–30` carries the full justification of the L1 zero-pad in
103:	the shipped code; the Python side (`memdia_rs/__init__.py:313–339`) **does not**
104:	zero-pad, which is intentional because `np.fft.rfft` on 960 is not radix-2 anyway, and
105:	on the Python side the recovery is asserted to still be byte-exact. The *magnitude grids
106:	differ*; the *payloads agree*; the *N1 classification* already covers this.
107:	(blank)
108:	---
109:	(blank)
110:	### D3 — `ReedSolomonECC::decode` (Rust) has a silent-fallback "trailing partial block" path that Python's `memdia_rs` `ecc_decode` does not have — **UNDOCUMENTED-DEVIATION (severe)**
111:	(blank)
112:	`memdio-rs/src/lib.rs:160-198` (`ReedSolomonECC::decode`):
113:	```rust
114:	let rest = data;
115:	let mut out = Vec::with_capacity(rest.len());
116:	let mut i = 0;
117:	while rest.len() >= RS_NSYM {
118:	    let block_end = if rest.len() >= RS_DATA_CHUNK + RS_NSYM {
119:	        i + RS_DATA_CHUNK + RS_NSYM          // full 255-byte
120:	    } else {
121:	        let data_len = rest.len() - RS_NSYM; // partial (33..254)
122:	        i + data_len + RS_NSYM
123:	    };
124:	    let block = &rest[i..block_end];
125:	    match self.gf.decode_block(block) {
126:	        Ok(corrected) => out.extend_from_slice(&corrected[..block.len() - RS_NSYM]),
127:	        Err(_) => {
128:	            // **SILENT**: unrepairable trailing block -> keep verbatim data prefix
129:	            out.extend_from_slice(&block[..block.len() - RS_NSYM]);
130:	        }
131:	    }
132:	    i = block_end;
133:	}
134:	```
135:	The `Err(_)` branch is the docstring's own "fail soft" path. The function **does not
136:	return `Err`** on a corrupted final partial block; it **returns the unrepaired data
137:	prefix** and lets the caller's `zlib_decompress` surface the corruption later.
138:	(blank)
139:	`memdia_rs/__init__.py:163-178` (`ecc_decode`):
140:	```python
```

Lines 100–140 with no prefix (raw, for copy/paste):

```
Verdict: **APPROVED** — class N1, zero tolerance on the *recovered bytes*, not on the
FFT-domain. No `decisions.md` entry needed beyond the N1 carve-out in `PARITY.md`. Note
that `memdio_rs/src/dsp.rs:25–30` carries the full justification of the L1 zero-pad in
the shipped code; the Python side (`memdia_rs/__init__.py:313–339`) **does not**
zero-pad, which is intentional because `np.fft.rfft` on 960 is not radix-2 anyway, and
on the Python side the recovery is asserted to still be byte-exact. The *magnitude grids
differ*; the *payloads agree*; the *N1 classification* already covers this.

---

### D3 — `ReedSolomonECC::decode` (Rust) has a silent-fallback "trailing partial block" path that Python's `memdia_rs` `ecc_decode` does not have — **UNDOCUMENTED-DEVIATION (severe)**

`memdio-rs/src/lib.rs:160-198` (`ReedSolomonECC::decode`):
```rust
let rest = data;
let mut out = Vec::with_capacity(rest.len());
let mut i = 0;
while rest.len() >= RS_NSYM {
    let block_end = if rest.len() >= RS_DATA_CHUNK + RS_NSYM {
        i + RS_DATA_CHUNK + RS_NSYM          // full 255-byte
    } else {
        let data_len = rest.len() - RS_NSYM; // partial (33..254)
        i + data_len + RS_NSYM
    };
    let block = &rest[i..block_end];
    match self.gf.decode_block(block) {
        Ok(corrected) => out.extend_from_slice(&corrected[..block.len() - RS_NSYM]),
        Err(_) => {
            // **SILENT**: unrepairable trailing block -> keep verbatim data prefix
            out.extend_from_slice(&block[..block.len() - RS_NSYM]);
        }
    }
    i = block_end;
}
```
The `Err(_)` branch is the docstring's own "fail soft" path. The function **does not
return `Err`** on a corrupted final partial block; it **returns the unrepaired data
prefix** and lets the caller's `zlib_decompress` surface the corruption later.

`memdia_rs/__init__.py:163-178` (`ecc_decode`):
```python
```

## Notes on the window

- **Lines 100–106** — the review's overall verdict: `**APPROVED**`, class N1, zero tolerance on the recovered
  bytes (not the FFT domain). It notes `memdio_rs/src/dsp.rs:25–30` carries the L1 zero-pad justification
  while the Python side (`memdia_rs/__init__.py:313–339`) does not zero-pad (intentional, `np.fft.rfft` on
  960 is not radix-2); magnitude grids differ but payloads agree.
- **Lines 107–109** — blank line, `---` section rule, blank line.
- **Line 110** — deviation **D3** heading (an **UNDOCUMENTED-DEVIATION (severe)**): Rust
  `ReedSolomonECC::decode` has a silent-fallback "trailing partial block" path that Python's `ecc_decode`
  lacks.
- **Lines 112–134** — an embedded Rust code block for `memdio-rs/src/lib.rs:160-198`, opening fence at
  line 113 (` ```rust `), closing fence at line 134 (``` ``` ```).
- **Lines 135–137** — prose: the `Err(_)` branch is the docstring's "fail soft" path; the function returns
  the unrepaired data prefix instead of `Err`.
- **Line 138** — blank line.
- **Line 139** — the Python side label: `memdia_rs/__init__.py:163-178` (`ecc_decode`).
- **Line 140** — opening of the Python code fence (``` ```` ```python ```` ```), where the window ends
  mid-file.

## Read-only confirmation

At verify time the tracked changes were ` M memdio-issues.md` and ` M status.md` (both present
before this task and untouched by it). The full `git status --porcelain` output also contains
thousands of untracked (`??`) entries from the shared worktree, none of which this task created or
touched; the tracked changes are exactly the two listed above. No other workspace file was created
or modified by this task (no Git-mutating command was run; no benchmark was executed). The only new
artifact is this report.

## Conclusion

Lines 100–140 of `c16-divergence-review.md` (15,496 B / 243 L, tracked and clean, blob `5c941869…`) are
quoted verbatim above. This mid-file window opens on the review's `**APPROVED**` verdict (class N1), crosses
a section rule, and contains deviation **D3** — the Rust `ReedSolomonECC::decode` silent-fallback path
documented as an **UNDOCUMENTED-DEVIATION (severe)** — including its full embedded Rust code block, the
follow-on prose on the `Err(_)` branch, and the opening of the Python `ecc_decode` code fence at line 140.
