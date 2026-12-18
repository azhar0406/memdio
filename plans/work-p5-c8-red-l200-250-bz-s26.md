# WORK — L200–250 verbatim of c8-red-leg-scratch-venv.txt (s26-BZ)

**Task:** quote lines 200–250 verbatim of `phase5-results/c8-red-leg-scratch-venv.txt`.

**Mode:** READ-ONLY. Only this report file was written in the workspace. Checks used `stat`, `wc`,
`sha256sum`, `md5sum`, `git status/ls-files/hash-object/log`, `grep`, and in-memory Python
(`splitlines`, UTF-8 byte counts/code points, whitespace inspection). No source, test, evidence,
plan, decision or review file was edited; no Git-mutating command; no test or benchmark run (the
pytest command quoted as evidence text below is not a check executed here).

**Capture:** 2026-12-17T18:59:11Z UTC · repo `/home/node/work/memdio` · branch `phase5-parity` · HEAD
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`). At verify time the tracked changes were
` M memdio-issues.md` and ` M status.md`, neither made by this task (concurrent agent / pre-existing;
this read-only task touched only the report file). This is a re-capture of the earlier `-bp` task; the
source file is unchanged.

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
| Byte format | LF-only (0 CR), 0 tabs; the whole file has 25 non-ASCII bytes, but this slice (L200–250) is **pure ASCII** |
| Copies | 4 byte-identical copies: the live file plus three snapshot copies (root `source-snapshot-s24`, root `source-snapshot-final-s24`, and nested `source-snapshot-s24` inside the final snapshot) |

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

L200–250 content bytes (UTF-8, excluding LF) sum to **2,236 B**. Whitespace details of the slice:
L207 and L243 are whitespace-only lines of 4 spaces each; L201, L232, L233 and L237 each end with
one trailing space (L207/L243 are entirely trailing whitespace). Indents include 4-space (fixture
decorators/`return`), 8-space (docstrings and `if`/`so =` bodies), 11-space and 17-space carets
(L200/L230), 12-space (`so = find_extension()` at L215 and the closing `)` at L220), and 16-space
(the two error-message string fragments at L218/L219). The `|` prefixes are display-only additions.

The slice is a portion of the criterion-8 **red leg** evidence (native wheel absent under
`MEMDIO_PARITY_REQUIRE=1`), covering the tail of one setup error and the start of the next: L200–L223
finish the `test_crc32_c0_c6` setup error (header at L188) — the `load_native()` source excerpt (L205–L213)
and the `raise NativeExtensionRequired(...)` path (L214–L220), the 190-byte error line (L221)
`tests._parity_native.NativeExtensionRequired: compiled memdio_rs_native extension not found (run
'maturin build' in memdio-rs or pip install the wheel); parity cannot be verified`, and its anchor
`tests/_parity_native.py:192` (L223). L224 opens a new error header,
`ERROR at setup of test_rs_blocks_three_way`; L226–L250 begin its traceback — the `rust()` fixture,
`require_native()` (L229), the `load_native()` source excerpt (L234–L250), cut off at `if so is None:`
(L250). Note: this second error continues past L250 and is not completed within this slice.

## Byte-exact verification

A programmatic diff of the 51 quoted lines against the source `splitlines()` confirms **L200–L250 are
byte-exact**, including the 11-space caret at L200, the `_ _ _` separators with trailing spaces
(L201/L233/L237), the whitespace-only lines (L207/L243), the pytest source-excerpt indents, the
full 190-byte error line (L221), the `ERROR at setup of test_rs_blocks_three_way` header (L224) and
the 17-space caret (L230). Line count confirmed two ways: `wc -l` = 634 and `splitlines()` = 634
(newline-terminated). Slice content = 2,236 B.

## Consistency with existing reports

- Identity (35,134 B / 634 lines / SHA `c2c29cfb…97a46` / MD5 `ad1792b5…39a5` / blob `5e45c44f` /
  `dfdef82` / mtime 03:45:28Z) matches `review-work-p5-c8-approval-status-s26.md:10`,
  `review-work-p5-c8-evidence-sha-s26.md:12`, `review-work-p5-c8-files-s26.md:10`,
  `review-work-p5-c8-header-order-s26.md:9` and `review-work-p5-ev-c8-identity-s26.md:11`. All four
  copies are byte-identical.
- Quoted content matches prior line-level quotes of this same range in the companion reports
  `work-p5-c8-red-l200-250-ba-s26.md` and `-bp-s26.md` (the `-bp` report is the directly earlier
  capture of this task). Adjacent ranges are quoted in the `l1-19`, `l20-60`, `l61-120` and later
  `l251-` reports. No conflicting quote found.
- Context note: this is the criterion-8 **red leg** (`c8-red-leg-scratch-venv.txt`,
  fail-with-wheel-absent), paired with the green control `c8-native-green-run.txt` (pass with the
  native wheel installed). This report merely quotes lines; it makes no criterion-status claim.

No discrepancy found.

## Verdict

L200–250 of `phase5-results/c8-red-leg-scratch-venv.txt` are quoted verbatim above and verified
byte-exact. Source file: 634 lines / 35,134 B / SHA-256 `c2c29cfb…97a46` (MD5 `ad1792b5…39a5`) / blob
`5e45c44f…8a16`, tracked-clean at `dfdef82`, mtime 2026-12-17T03:45:28Z. This was a read-only quote
and identity check — no test, build, benchmark or file modification.

## Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-red-l200-250-bz-s26.md` | created (this report) |

No other workspace file was created or changed by this task. At verify time the tracked changes were
` M memdio-issues.md` (concurrent agent) and ` M status.md` (pre-existing), neither made here.
