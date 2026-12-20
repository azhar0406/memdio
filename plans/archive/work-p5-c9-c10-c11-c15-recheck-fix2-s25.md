# P5 criteria 9/10/11/15 recheck — FIX2 (session 25)

**Task:** apply the required change in `plans/review-work-p5-c9-c10-c11-c15-recheck-fix-s25.md` (CHANGES_REQUESTED) to `plans/work-p5-c9-c10-c11-c15-recheck-fix-s25.md`. This report supersedes the fix report for the C15 section; the other sections are unchanged and still stand.
**Mode:** READ-ONLY. Only this report file was written in the repository. No source, test, `PARITY.md`, decision, evidence or Git file was modified; no Git mutation; no test suite, build, benchmark or network call. The C15 check used a scratch directory under `/home/node/tmp/` that was deleted afterwards.
**Capture:** 2026-12-17T14:08Z UTC · worktree `/home/node/work/memdio` · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

## 0. The review's finding

The fix report ran `diff <(ls tests/test_*parity*.py | xargs -n1 basename | sort) <(grep … PARITY.md | sort -u)` and reported only `diff`'s exit code. `diff` sees only the two streams it is given: if `ls`, `xargs`, `grep` or `sort` fails, the stream can be empty (or partial) and `diff` can still exit 0 comparing two empty/equal streams. It also claimed an input readability check that the C15 block did not contain.

Live demonstration at this capture:

```bash
diff <(ls /nonexistent_xyz 2>/dev/null | sort) <(printf ''); echo "demo_diff_rc=$?"
ls /nonexistent_xyz >/dev/null 2>&1; echo "demo_ls_rc=$?"
```

Observed: `demo_diff_rc=0` while `demo_ls_rc=2` — diff exits 0 although its left producer failed.

## 1. Error-aware C15 set comparison (executable)

```bash
# 1. inputs: PARITY.md readable, glob nonempty
[ -r PARITY.md ] || { echo "UNREADABLE PARITY.md"; exit 1; }
shopt -s nullglob; files=(tests/test_*parity*.py); shopt -u nullglob
[ "${#files[@]}" -gt 0 ] || { echo "EMPTY GLOB tests/test_*parity*.py"; exit 1; }
for f in "${files[@]}"; do [ -r "$f" ] || { echo "UNREADABLE $f"; exit 1; }; done
echo "inputs ok: PARITY.md readable, glob=${#files[@]} files"

# 2. produce both sets into files, capturing every producer status
T=$(mktemp -d /home/node/tmp/c15.XXXXXX)
ls tests/test_*parity*.py | xargs -n1 basename | sort > "$T/a"; a_st=("${PIPESTATUS[@]}")
grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md | sort -u > "$T/b"; b_st=("${PIPESTATUS[@]}")
echo "A_status=${a_st[*]} B_status=${b_st[*]}"

# 3. require every producer to have succeeded AND both sets nonempty
fail=0
for s in "${a_st[@]}" "${b_st[@]}"; do [ "$s" -eq 0 ] || fail=1; done
[ -s "$T/a" ] && [ -s "$T/b" ] || fail=1
[ "$fail" -eq 0 ] || { echo "PRODUCER FAILURE OR EMPTY SET — diff not used"; rm -rf "$T"; exit 1; }

# 4. only now compare
diff "$T/a" "$T/b"; echo "C15_diff_rc=$?"
rm -rf "$T"
```

**Observed at capture:**

- Inputs: `PARITY.md` readable; glob = 4 files, all readable.
- Producers: `A_status=0 0 0` (ls, xargs, sort), `B_status=0 0` (grep, sort); both output files 4 lines.
- `C15_diff_rc=0` (no output) — the parity-filtered set equals the 4 existing `tests/test_*parity*.py` basenames.
- Approximate-wording check: `grep -niE 'approximate|approx' PARITY.md` → no output, exit **1**.

The earlier demonstration (`demo_diff_rc=0` with `demo_ls_rc=2`) shows why step 3 is required: `diff` alone cannot detect an upstream failure, so the producers are captured and checked independently before it runs.

## 2. Scope (unchanged from the fix report)

The set is filtered to names containing `parity`. `PARITY.md` also cites `test_codec_determinism.py` (L62, L150, L184, L186) and `test_rust_dsp_cross_language.py` (L20, L46), which the filter excludes by design. The claim is the parity-filtered set equality, not "all test filenames in PARITY.md".

## 3. Result

C15: **PASS** for the parity-name-filtered set equality with producer statuses checked (all 0, both sets nonempty), plus no approximate wording (grep exit 1). The C9/C10/C11 sections of the fix report are unchanged (C9 PASS local predicate; C10 PASS no non-DSP match; C11 CONDITIONAL / UNVERIFIED, grep half PASS with gaps G1–G6).

## 4. Commands used (read-only)

```bash
diff <(ls /nonexistent_xyz 2>/dev/null | sort) <(printf '')   # demonstration only
[ -r PARITY.md ]; shopt -s nullglob; files=(tests/test_*parity*.py)
ls tests/test_*parity*.py | xargs -n1 basename | sort > $T/a; PIPESTATUS
grep -oE 'test_[A-Za-z0-9_]*parity[A-Za-z0-9_]*\.py' PARITY.md | sort -u > $T/b; PIPESTATUS
diff $T/a $T/b; grep -niE 'approximate|approx' PARITY.md
```

## 5. Files

| Path | Status |
|---|---|
| `plans/work-p5-c9-c10-c11-c15-recheck-fix2-s25.md` | created (this revised report) |
