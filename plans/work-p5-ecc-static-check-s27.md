# P5-ECC-STATIC-CHECK-S27 — read-only static verification of the ECC fix in `memdio_rs/__init__.py`

**Capture: 2026-12-18T08:57:28Z.** Read-only: only this report written; no source/evidence/Git edit, no
test/build/benchmark/remote call. `PYTHONPYCACHEPREFIX=/home/node/tmp/opencode/ecc-static-check-pycache`
was set for `py_compile` and the import so no `__pycache__` was created in the repo. HEAD unchanged:
`e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. File identity

```
$ sha256sum memdio_rs/__init__.py
79db5302d717408522ef5eb175b138a88ba2541740e6dc330f806a0a784e6ee4  memdio_rs/__init__.py
$ wc -l memdio_rs/__init__.py
567 memdio_rs/__init__.py
```
The hash matches the requested `79db5302…`. HEAD's version has 382 lines, so the working copy is
+198/−13 lines as recorded in the diff audit.

## 2. Checks and exact outputs

| Check | Command | Output | Exit |
|---|---|---|---|
| Compile | `.venv/bin/python -m py_compile memdio_rs/__init__.py` | *(no output)* | **0** |
| Whitespace | `git diff --check` | *(no output)* | **0** |
| Debug prints / breakpoints | `grep -nE '^\s*(print\|pprint\|breakpoint)\s*(\|...'` plus AST walk for `print`/`pprint`/`breakpoint` calls | `(no debug prints/breakpoints)`, `AST debug call sites: (none)`, `pdb imports: (none)` | 0 / n/a |
| Non-ASCII | `LC_ALL=C grep -nP '[^\x00-\x7F]' memdio_rs/__init__.py` | **8 lines matched** — see §4 (4 pre-existing, 4 newly added in comments/docstrings) | 0 (matches) |
| Quick import | `.venv/bin/python -c "import memdio_rs as m; print(...)"` | `module: memdio_rs` / `ecc_encode: True` / `ecc_decode: True` / `loader module: /home/node/work/memdio/memdio_rs/__init__.py` | **0** |
| Repo cleanliness after checks | `git status --porcelain -- memdio_rs` | `M memdio_rs/__init__.py` only — no new files | n/a |

`py_compile` succeeding means the file is syntactically valid under the repo's Python 3.11
interpreter; no separate syntax error was observed. The import resolved to the **pure-Python**
package (not a native module), as expected with `MEMDIO_USE_RUST` unset, and was lightweight — no
parity test or build was run.

## 3. Export and `_rs_encode` identity

* `ecc_encode` and `ecc_decode` are still defined and callable after import: `callable(...)` → `True`
  for both (`ecc_decode` 45 lines, `ecc_encode` 15 lines in the current file).
* AST-extracted `_rs_encode` source compared byte-for-byte with HEAD:

```
current sha256: 05976ea548ac86d6b8b57ed6a0ff71eb6a5d616df1702f7f6dd1d88b41641b97
HEAD    sha256: 05976ea548ac86d6b8b57ed6a0ff71eb6a5d616df1702f7f6dd1d88b41641b97
IDENTICAL: True
```

So the fix did not touch the encoder.

## 4. D4 (silent-substitution) check

Token counts, current vs HEAD:

```
_rs_decode          current=4  HEAD=0
reedsolo            current=6  HEAD=2
ImportError         current=0  HEAD=0
except ImportError  current=0  HEAD=0
```

The four `_rs_decode` occurrences are all the **new internal helper `_rs_decode_block`** (definition at
L256, calls at L342/L350, mention at L319) — not the old D4 fallback function. All six `reedsolo`
mentions are comments/docstrings describing the algorithm (`reedsolo-identical` L158,
`reedsolo.rs_find_error_locator` L182, `gf_poly_div` L227, positions L232/L268, `RSCodec.chunk`
L302). AST scan confirms **no `import reedsolo`, no `ImportError`, no try/except import-substitution
path**. D4's silent substitution is absent from the current fallback.

## 5. Non-ASCII detail (minor hygiene note, not a syntax defect)

All eight non-ASCII lines use only `—` (U+2014 em dash) or `§` (U+00A7 section sign), in
comments/docstrings:

```
pre-existing (in HEAD): L1, L7, L8, L55                  (em dashes)
introduced by this fix: L162, L267, L321                 (em dashes)
                        L315  (§ in "PARITY.md §1.2 S4/S7 and §1.3 N2")
```

The four new occurrences follow the file's existing style (HEAD already used em dashes), and
`py_compile` accepts them, but the task's "no non-ASCII" criterion is **not strictly met** for the
modified file. If a pure-ASCII source is required, these four comment/docstring characters are the
only ones added by this fix.

## 6. Conclusion

The ECC fix file compiles cleanly, passes `git diff --check`, has no debug/breakpoint code, retains
`ecc_encode`/`ecc_decode` exports, leaves `_rs_encode` byte-identical to HEAD, and contains no D4
`ImportError` silent-substitution path. The only caveat is four newly added non-ASCII characters in
comments/docstrings (§4–5). No source was edited and no CI/git mutation was performed.
