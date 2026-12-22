# Review — .cao-tasks/20261212-phase4/mac-cleanup-contract.md

**Verdict: CHANGES_REQUESTED** (substantively accurate; fixes below)

## What is correct (verified against source)
- Trap signature `trap cleanup EXIT INT TERM` matches `mac_repeat_runner.sh:190`.
- Quoted cleanup routine (contract §2.2, "L172–185") is verbatim-identical to the runner's
  `cleanup()` body (L172–185), incl. the 5 `rm -rf /tmp/p4r-*` paths and the
  `pgrep -fl 'run_bench|run_repeats'` process check.
- Remote paths all correct: `/tmp/p4r-inbox|work|venv|logs` + `/tmp/p4r-bundle.tar.gz`
  (runner L72–76).
- Local paths correct: `L_TMP` (L79), `L_BUNDLE` (L80), `rm -rf "$L_TMP"` in trap (L187);
  `PULL_DIR` correctly classified as intentional output (L67).
- STAGED-gating claim accurate (`if [ "$STAGED" -eq 1 ]`, runner L172).
- SIGKILL/SIGTERM limitation correctly stated.
- mkdtemp gap is REAL and correctly flagged: `run_bench.py:550`
  `tempfile.mkdtemp(prefix="memdio-bench-semantic-")` in `measure_semantic_python`
  (L524–610); its `finally` (L576–581) only calls `store.close()`, never
  `shutil.rmtree(tmp)`.

## Required changes
1. **English-only violation (SHARED RULE "Work in English only").** Replace all
   non-English text:
   - §1.1 short.log note: "Not pulled back;留在远程var/log式调试。" → drop the Chinese.
   - §1.3 closing "**结论：** 所有路径都在其清理范围内…" → translate to English.
   - §1.4 "创建了一个临时的 vector 存储目录…" → translate to English.
2. **Path-inventory count is internally inconsistent.** §1.1 claims
   "18 top-level inventory items (5 dirs + 13 files)", but the table lists **19 rows**
   (9 dir + 10 file entries). The 5 top-level `/tmp` entries are actually **4 dirs
   (inbox/work/venv/logs) + 1 file (bundle)**. Reconcile the summary with the table.
3. **Typo** "harbeness" (§1.4) → "harness".
4. **Line-ref drift (minor):** `measure_semantic_python` spans L524–609/610, not
   "L524–606"; remote path defs are L72–76, not "L71–76". Tighten cited ranges.

## Not blocking (note only)
- §1.4 correctly escalates the mkdtemp gap beyond the prior review (which only said
  "may leave temp dirs" without the exact `memdio-bench-semantic-` prefix). Good catch.
- §6.2 runner improvements are sound and non-destructive suggestions (no edits made).
