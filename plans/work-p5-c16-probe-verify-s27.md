# C16 probe-evidence verification — s27 (read-only)

**Task:** verify the probe evidence files referenced by `plans/work-p5-c16-ecc-fix-s27.md` exist
and match their reported `sha256`/content; check the report's probe tables against those `.txt`
files; list any missing or mismatched probe file.
**Mode:** READ-ONLY. The only write is this file. No source, plan, evidence or test file was
edited; no Git mutation; no benchmark. One supplementary read-only re-run of the probe logic was
made to test reproducibility (it writes only `__pycache__`, which the report already declares as
ignored noise).
**Capture:** 2026-12-18 · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`.

## 1. File inventory and hashes

Report citation: `plans/work-p5-c16-ecc-fix-s27.md:41-43` (five evidence files, prefix hashes).

| File | Reported (prefix) | Live `sha256sum` | Size | Match |
|---|---|---|---:|---|
| `plans/work-p5-c16-probe.py` | `52e91923…` | `52e919230d6481fd729a85c6aaf54293b5862ff9487da3c81d5fc33d9f37524c` | 3,897 B | ✅ |
| `plans/work-p5-c16-probe2.py` | `97ae6d50…` | `97ae6d50298854e6acb37a228277f09bae93bf85c5ec768bedfb9f9e933afbd6` | 3,197 B | ✅ |
| `plans/work-p5-c16-probe-prefix.txt` | `3dfde52c…` | `3dfde52c74dd2262c9d7801a002b710da2505223f3b1e28af3570df657dc196e` | 3,990 B | ✅ |
| `plans/work-p5-c16-probe-postfix.txt` | `e781e814…` | `e781e814f167fffc6100dfa82822a963e5135b30ee9b52522e0caeb4f26cd9c7` | 3,999 B | ✅ |
| `plans/work-p5-c16-probe2-postfix.txt` | `95026bc4…` | `95026bc4bcd71b46b4ee2ac2b2f2f0c6bc823b8f3a8a8b38720741ef517d589a` | 785 B | ✅ |

**No probe file is missing.** All five cited probe artifacts exist and all five hashes match the
report exactly. The two other evidence files cited in §5 also exist:
`plans/work-p5-c16-ecc-fix-s27-pytest.txt` (16,501 B) and
`plans/work-p5-c16-ecc-fix-s27-cargo-byte-parity.txt` (2,906 B) — not probe-scope, listed for
completeness.

## 2. Report table vs `probe-prefix.txt` / `probe-postfix.txt`

### 2.1 §3.1 intact `ecc_encode` → `ecc_decode`, 15 lengths (`:45-63`)

Every native value (`len`, hash) and every fallback length matches the two `.txt` files in all 15
rows. Spot-checked full correspondence:

| L | native (report vs txt) | PRE len (report vs txt) | POST len/hash (report vs txt) |
|---|---|---|---|
| 0 | `e3b0c44298fc1c14`/0 ✅ | 0 ✅ | 0 `e3b0c44298fc1c14` ✅ |
| 1 | `084fed08b978af4d`/1 ✅ | **33** `d1dd5c47202a0e90` ✅ (`probe-prefix.txt:3`) | 1 `084fed08…` ✅ |
| 31 / 32 / 33 | `721f1b54…`/31, `ab5f8b5c…`/32, `90f90857…`/33 ✅ | 63 / 64 / 65 ✅ | 31 / 32 / 33 identical ✅ |
| 222 | `fab74b93…`/222 ✅ | **223** ✅ | 222 ✅ |
| 223 | `fe9ce139…`/223 ✅ | 223 `fe9ce139…` (MATCH) ✅ | 223 ✅ |
| 224 / 254 / 255 / 256 / 287 | `6f632e4e…`/224 … `bec5cd3a…`/287 ✅ | 256 / 286 / 287 / 288 / 319 ✅ | identical to native ✅ |
| 446 | `06a7451b…`/446 ✅ | 446 (MATCH) ✅ | 446 ✅ |
| 447 / 500 | `a9882733…`/447, `ba626314…`/500 ✅ | 479 / 532 ✅ | identical ✅ |

The report's summary counts are also correct: `probe-prefix.txt` has **12 DIVERGE + 3 MATCH**
(the MATCH rows are L=0, 223, 446), and `probe-postfix.txt` has **15/15 MATCH**, matching report
`:65-66` ("12/15 DIVERGE" pre-fix, "15/15 byte-identical" post-fix).

Presentation note (not a value mismatch): the report prints the PRE hash in only 2 of 15 rows and
lengths alone in the other 13; `probe-prefix.txt:4-16` carries a PRE hash for every row. The table
is therefore less complete than its source, but nothing it prints is wrong.

### 2.2 §3.2 full-block corruption, 223-B msg (`:71-78`) vs `probe-prefix.txt:25-31` / `probe-postfix.txt:25-31`

| Corruption | native | PRE | POST | Verdict |
|---|---|---|---|---|
| 1 data byte | `ok 223 fe9ce139` ✅ | `ok 223 6e9c7afd` ✅ (`6e9c7afdc5caf7f1`) | `ok 223 fe9ce139` ✅ | match |
| 1 parity byte | `ok 223 fe9ce139` ✅ | `ok 223 fe9ce139` ✅ | same ✅ | match |
| 10 parity bytes | `ok 223 fe9ce139` ✅ | `ok 223 fe9ce139` ✅ | same ✅ | match |
| 16 mixed | `ok 223 fe9ce139` ✅ | `ok 223 a189733b` ✅ (`a189733ba53910d6`) | `ok 223 fe9ce139` ✅ | match |
| 17 errors | `err ValueError "too many errors to correct"` ✅ | `ok 223 afb2e77b` ✅ | `err ValueError "reed-solomon: too many errors to correct"` ✅ | match |
| 40 errors | `ok 223 3df09b3c` ✅ | `ok 223 3a4a63ef` ✅ | `ok 223 3df09b3c` ✅ | match |

The two structural claims also hold in source: the flip is `XOR 0xA5` (`work-p5-c16-probe.py:44`)
and the "16 mixed" case is 8 data + 8 parity positions (`:52-53`).

### 2.3 §3.3 trailing partial block, 100-B msg (`:82-87`) vs `probe-*.txt:33-37`

| Corruption | native | PRE | POST | Verdict |
|---|---|---|---|---|
| 1 data byte | `ok 100 d417263d` ✅ (`native_restores_intact=True`) | `ok 132` ✅ | `ok 100 d417263d` ✅ | match |
| 1 parity byte | same ✅ | `ok 132` ✅ | same ✅ | match |
| 16 errors | same ✅ (`True`) | `ok 132` ✅ | same ✅ | match |
| 20 errors | `ok 100 b0b5409d` ✅ (`False`) | `ok 132` ✅ | `ok 100 b0b5409d` ✅ | match |

The 132-B block size is arithmetically consistent with the probe (100-byte message + 32 parity).

### 2.4 §3.4 frame-level and fuzz (`:89-97`) vs `probe2-postfix.txt`

| Report claim | `probe2-postfix.txt` | Verdict |
|---|---|---|
| 7/7 `PARITY=OK` on frame-level `decode()` | 7 rows, all `PARITY=OK` (`:2-8`) | ✅ |
| intact / 1 data byte / 16 mixed → both return the text | ✅ (`:2-4`) | ✅ |
| 17 errors / 40 errors / trailing-partial-20 → both `None` | ✅ (`:5-7`) | ✅ |
| trailing-partial-1 → both return the text | ✅ (`:8`) | ✅ |
| randomized fuzz **400/400 identical** (value + exception type) | `FUZZ: 400/400 identical` (`:11`) | ✅ |
| correctable fuzz **200/200 restored** | `CORRECTABLE: 200/200 restored identically` (`:13`) | ✅ |
| "22 distinct lengths 0..1013" | `work-p5-c16-probe2.py:50` list has 22 entries, min 0, max 1013 | ✅ |
| "CRC-valid corrupted frames" | `frame()` recomputes the CRC header over the corrupted payload (`:11-12`) | ✅ |
| **"405-byte text → multi-block"** | **text is 387 bytes**, not 405: `len("the quick brown fox jumps over the lazy dog")*9 = 43*9 = 387` (`:23`) | ❌ **mismatch** |

## 3. Findings

**Missing files: none.** **Hash mismatches: none.** One content mismatch and three evidence-quality
notes:

1. **Mismatch (report vs probe source): the frame-level text is 387 bytes, not 405.**
   `plans/work-p5-c16-ecc-fix-s27.md:91` says "CRC-valid corrupted frames (405-byte text →
   multi-block)". `plans/work-p5-c16-probe2.py:23` builds
   `"the quick brown fox jumps over the lazy dog" * 9`, which is 43 × 9 = **387** bytes. The
   inline comment at the same line also says "405 bytes", so the error originates in the probe
   comment and was copied into the report. The behaviour claim is unaffected (387 bytes still
   spans more than one 255-byte block: one full block + a 132-byte partial), but both texts should
   read 387.
2. **Note (dead code, no effect):** `work-p5-c16-probe.py:32` and `:37` contain tautological
   `X if False else X` expressions. Output is identical either way; flagged only because the file
   is cited as evidence.
3. **Note (empty section in the raw evidence):** `work-p5-c16-probe.py`'s final section,
   "decode() with corrupted full-frame signal parity" (`:94-106`), performs no measurement and
   prints only `done` (`probe-postfix.txt:50-51`). The report does **not** cite results from that
   section — the decode-level parity claims come from `probe2` — so no claim rests on it, but the
   header may mislead a reader of the raw file.
4. **Note (asymmetry):** `probe2` exists only as a post-fix capture
   (`work-p5-c16-probe2-postfix.txt`); there is no pre-fix `probe2-prefix.txt`. The report's §3.4
   labels the file "post-fix" and makes only post-fix parity claims, so this is consistent, not a
   gap — but the pre-fix frame-level state is unproven by retained evidence.

## 4. Supplementary reproducibility check (read-only)

To test that the `.txt` files correspond to the live code rather than to a stale or hand-edited
record, the §3.1/§3.2 probe logic was re-executed from the live worktree
(`.venv/bin/python`, `import memdio_rs_native as native`, `import memdio_rs as py`):

- all 15 `L` rows reproduced `py` values equal to `native` — i.e. the current (fixed) fallback
  matches `probe-postfix.txt` row for row, including every 16-hex-digit digest;
- the four corruption spot checks reproduced `probe-postfix.txt:26-31` exactly: `fe9ce139…` for
  1-data-byte and 16-mixed, `ValueError "reed-solomon: too many errors to correct"` for 17 errors
  (`native`: `"too many errors to correct"`), `3df09b3c…` for 40 errors.

So the post-fix and pre-fix captures are consistent with the live tree and with each other; the
only defect found is the byte-count wording in §2.4/item 1.

## 5. Disposition

**Probe evidence is present, hash-identical and tabularly faithful; verdict CHANGES (one text
correction).** Required: change "405-byte" to "387-byte" at
`plans/work-p5-c16-ecc-fix-s27.md:91` and in the comment at `work-p5-c16-probe2.py:23` (the probe
file must not be edited as evidence, so either leave the `.txt` untouched and fix only the report,
or regenerate the probe comment with a fresh `.txt` and new hash — the former is enough because
the byte count is a comment, not an output value). Items 2–4 are optional tidying.

Nothing was edited here; no C16 fix or test claim was re-adjudicated.