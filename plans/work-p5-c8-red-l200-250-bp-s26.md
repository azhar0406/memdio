# WORK — L200–250 verbatim of c8-red-leg-scratch-venv.txt (s26-BP)

**Task:** quote lines 200–250 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points). No source, test, evidence, plan, decision or review
file was edited; no Git-mutating command; no test or benchmark run.

**Capture:** 2026-12-17T18:17:39Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file).

## Source identity (live)

| Property | Value |
|---|---|
| File | `phase5-results/c8-red-leg-scratch-venv.txt` |
| Exists / tracked / clean | yes / yes (`git ls-files --error-unmatch` exit 0; `git status --porcelain` empty) |
| Size | **35,134 B** |
| Lines | **634 lines** (`wc -l` = 634 = `splitlines()`; newline-terminated) — L200–250 is a 51-line interior slice |
| SHA-256 | **`c2c29cfbe7b89724b70e5a36ddc44f41a2494ee746c1207aa61af39276697a46`** |
| MD5 | `ad1792b568e52cf576ad74636e9439a5` |
| Git blob / commit / mtime / mode | `5e45c44f2c664b5afca1fd8f844e19792a9e8a16` / `dfdef82` / 2026-12-17T03:45:28Z / `0644` |
| Byte format | LF-only (0 CR), 0 tabs, 0 non-ASCII within this slice (the file's 25 non-ASCII bytes are elsewhere) |

## L200–250 — verbatim (line number + `|` prefix added only for display)

```
200|           ^^^^^^^^^^^^^
201|_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
202|
203|so = None
204|
205|    def load_native(so: Optional[str] = None):
206|        """Load the compiled extension directly, bypassing the shadowing package.
207|    
208|        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale
209|        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and
210|        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /
211|        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to
212|        ``require_native()``.
213|        """
214|        if so is None:
215|            so = find_extension()
216|        if so is None:
217|>           raise NativeExtensionRequired(
218|                "compiled memdio_rs_native extension not found (run 'maturin build' in "
219|                "memdio-rs or pip install the wheel); parity cannot be verified"
220|            )
221|E           tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run 'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified
222|
223|tests/_parity_native.py:192: NativeExtensionRequired
224|__________________ ERROR at setup of test_rs_blocks_three_way __________________
225|
226|    @pytest.fixture(scope="module")
227|    def rust():
228|        """The compiled extension; hard-fails under MEMDIO_PARITY_REQUIRE=1."""
229|>       module = require_native()
230|                 ^^^^^^^^^^^^^^^^
231|
232|tests/test_native_python_byte_parity.py:131: 
233|_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
234|tests/_parity_native.py:237: in require_native
235|    return load_native()
236|           ^^^^^^^^^^^^^
237|_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
238|
239|so = None
240|
241|    def load_native(so: Optional[str] = None):
242|        """Load the compiled extension directly, bypassing the shadowing package.
243|    
244|        Mirrors the ``rust()`` fixture body (L105-139): basename guard against stale
245|        artifacts, ``spec_from_file_location`` with the PyInit_<name> base name, and
246|        the DSP-bindings assertion. Raises ``NativeExtensionRequired`` /
247|        ``RuntimeError`` on any problem; the skip-vs-fail decision belongs to
248|        ``require_native()``.
249|        """
250|        if so is None:
```

Content bytes (UTF-8, excluding LF) for L200–250 sum to **2,236 B**. Whitespace details that are easy
to lose and were preserved: **L207 and L243 are four trailing spaces**; **L201, L232, L233 and L237
each end in one trailing space**; L202/L204/L222/L225/L231/L238/L240 are empty; L200 and L236 use an
11-space indent before the `^^^^^^^^^^^^` marker and L230 a 17-space indent before `^^^^^^^^^^^^^^^^`;
L217/L229 carry the pytest `> ` marker and L221 the `E ` marker at column 0; L205/L207/L226/L227/L235/L241/L243
use a 4-space indent, L206/L208–L214/L216/L228/L242/L244–L250 an 8-space indent, L215/L220 a 12-space
indent, and L218/L219 a 16-space indent.

The slice is entirely within **Red leg B** (`MEMDIO_PARITY_REQUIRE=1`, native wheel absent): L200–L223
the tail of the first setup error (`ERROR at setup of test_zlib_stream_c0_c5`) — the
`load_native()` source excerpt (L205–L220) raising `NativeExtensionRequired` for the missing
`memdio_rs_native` extension, the full error line (L221) and its location `tests/_parity_native.py:192`
(L223); L224–L250 the start of the second setup error (`ERROR at setup of test_rs_blocks_three_way`):
the `rust()` fixture calling `require_native()` → `load_native()` (L226–L236), the location
`tests/test_native_python_byte_parity.py:131` (L232), `tests/_parity_native.py:237: in require_native`
(L234), and the `load_native()` source excerpt again (L241–L250).

## Byte-exact verification

A programmatic diff of the 51 quoted lines against the source `splitlines()` confirms **L200–L250 are
byte-exact**, including the one-trailing-space lines (L201/L232/L233/L237), L207's and L243's four
trailing spaces, the seven empty lines, the 11-/17-space `^^^^` marker indents (L200/L230/L236), the
pytest `>`/`E` markers, and the full `NativeExtensionRequired` error line at L221. Line count confirmed
two ways: `wc -l` = 634 and `splitlines()` = 634.

## Consistency with existing reports

- Identity (35,134 B / 634 lines / SHA `c2c29cfb…97a46` / blob `5e45c44f` / `dfdef82` / mtime
  03:45:28Z) matches `review-work-p5-c8-approval-status-s26.md:10`,
  `review-work-p5-c8-evidence-header-s26.md:16`, `review-work-p5-c8-evidence-sha-s26.md:12`,
  `review-work-p5-c8-files-s26.md:10`, `review-work-p5-c8-header-order-s26.md:9`,
  `work-p5-c8-approval-repro-au-s26.md:10`, and the adjacent red-leg line reports (L61–120, L120–160,
  L200–250).
- Quoted content matches: L205–L221 the `load_native` source and full `NativeExtensionRequired` error
  (`phase5-local-run-matrix.md:152`, `work-p5-c8-ready-check-s23.md:42`); L201/L233/L237 the
  `_ _ _ …` separator lines; L223 `tests/_parity_native.py:192: NativeExtensionRequired`. The exact-range
  companion `work-p5-c8-red-l200-250-ba-s26.md` quotes the same L200–250; the adjacent
  `work-p5-c8-red-l120-160-bn-s26.md` precedes this slice. No conflicting quote found.
- Context note: this is C8 **red leg** evidence (native wheel absent, `MEMDIO_PARITY_REQUIRE=1` →
  setup errors, exit 1 as criterion 8 requires). This report merely quotes lines; it makes no
  criterion-status claim.

No discrepancy found.

## Verdict

L200–250 of `phase5-results/c8-red-leg-scratch-venv.txt` are quoted verbatim above and verified
byte-exact. Source file: 634 lines / 35,134 B / SHA-256 `c2c29cfb…97a46` (MD5 `ad1792b5…39a5`) /
blob `5e45c44f…8a16`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:45:28Z. This was a read-only
quote and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l200-250-bp-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
