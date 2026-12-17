# P5 C14 hash audit (s24)

**Task:** compute SHA-256 of `plans/work-p5-rerun-checklist-s23.md` and the relevant C14
fixture/JSON files; verify the review claim that `1b37e275…` is the **checklist** SHA while the
**live C14 JSON** is `8828a0f0…`; record exact commands and hashes.

**Mode:** READ-ONLY. No file was modified; only this report was written. No benchmark, no build, no
Git mutation.

**Verdict:** **REVIEW CLAIM CONFIRMED.** `1b37e275…` is the SHA-256 of the rerun checklist file
itself (268 lines); `8828a0f0…` is the SHA-256 of the C14 fixture JSON (9,403 bytes). They are
hashes of **different files**, so comparing one to the other is not evidence of a mismatch.

---

## 1. Exact commands, outputs, and exit codes

Run from `/home/node/work/memdio`.

**Command 1 — checklist SHA-256 and line count:**
```
$ sha256sum plans/work-p5-rerun-checklist-s23.md
1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7  plans/work-p5-rerun-checklist-s23.md
exit=0
$ wc -l plans/work-p5-rerun-checklist-s23.md
268 plans/work-p5-rerun-checklist-s23.md
```

**Command 2 — live C14 fixture JSON SHA-256 and size:**
```
$ sha256sum phase5-results/c14-phase4-schema-fixture.json
8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb  phase5-results/c14-phase4-schema-fixture.json
exit=0
$ wc -c phase5-results/c14-phase4-schema-fixture.json
9403 phase5-results/c14-phase4-schema-fixture.json
```

**Command 3 — all C14-named JSON/fixture files in `phase5-results/` (max depth 1):**
```
$ find phase5-results -maxdepth 1 -type f \( -iname '*c14*' -o -iname '*fixture*' \) -print0 | xargs -0 sha256sum
8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb  phase5-results/c14-phase4-schema-fixture.json
```
Only one such file exists; it is the `8828a0f0…` JSON.

**Command 4 — other rerun-checklist variants (context, distinct hashes):**
```
$ sha256sum plans/work-p5-rerun-checklist-s23.md plans/work-p5-rerun-checklist-fix-s23.md plans/work-p5-rerun-checklist-fix2-s24.md
1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7  plans/work-p5-rerun-checklist-s23.md
22d97e7a18cb42cdf675188cfde71c4710f25e1024ad7f263afb70cd3c832d70  plans/work-p5-rerun-checklist-fix-s23.md
55f06f0516559c36b7b4947c89aed9bbd53a008853ac436c2c9a15a03be2c684  plans/work-p5-rerun-checklist-fix2-s24.md
```

**Command 5 — snapshot copies agree with live files:**
```
$ sha256sum phase5-results/source-snapshot-final-s24/tree/plans/work-p5-rerun-checklist-s23.md phase5-results/source-snapshot-final-s24/tree/phase5-results/c14-phase4-schema-fixture.json
1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7  .../tree/plans/work-p5-rerun-checklist-s23.md
8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb  .../tree/phase5-results/c14-phase4-schema-fixture.json
```

---

## 2. What the cited hashes actually denote

- **`1b37e275efef3e66809a9cdc4e6a3510d51303f4caff62c8da0ae816b3a0acd7`** — SHA-256 of
  `plans/work-p5-rerun-checklist-s23.md` (268 lines, mtime 2026-12-17 03:55:58Z). This is explicitly
  documented in `plans/work-p5-c14-command-check-s23.md:211–214` ("Checklist verified:
  `plans/work-p5-rerun-checklist-s23.md`, sha256 `1b37e275…` (268 lines …); §7 is lines 164–228") and
  recorded in `plans/work-p5-commit-staging-plan-fix-s24.md:497`. It is the **checklist's own** hash,
  **not** a fixture digest recorded inside the checklist.
- **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`** — SHA-256 of
  `phase5-results/c14-phase4-schema-fixture.json` (9,403 bytes). This is recorded as the fixture's
  hash in `plans/work-p5-c14-command-check-s23.md:83`,
  `plans/work-p5-commit-staging-plan-fix-s24.md:137/366`, and
  `plans/work-p5-evidence-commit-manifest-s23.md:68`.

**Review claim:** `plans/review-p5-final-evidence-citation-check-s24.md:8` states the `1b37e275…`
digest is the checklist's SHA, not a fixture digest, while the evidence JSON hashes to `8828a0f0…`;
comparing them is therefore not evidence of a mismatch. **This audit confirms that claim exactly** —
both digests reproduce byte-for-byte, and they belong to two different files.

---

## 3. Reconciliation against reports that mention both hashes

| report | statement | audit finding |
|---|---|---|
| `plans/review-p5-final-evidence-citation-check-s24.md:8,13` | `1b37e275…` = checklist SHA; JSON = `8828a0f0…`; different files | ✅ Correct |
| `plans/review-p5-c14-repro-recheck-s24.md:16` | checklist SHA `1b37e275…`; CLI coverage separate gap | ✅ Correct |
| `plans/work-p5-c14-repro-fix2-s24.md:145` | checklist SHA `1b37e275…`, 268 lines | ✅ Correct |
| `plans/work-p5-c14-parta-exit-audit-s24.md:152` | "checklist's recorded SHA (`1b37e275…`) differs from the current file (`8828a0f0…`)" | ⚠️ Misleading framing — it compares the checklist hash to the fixture JSON hash as if both were the same file's hash. The two digests are correct values but of different files; there is no "checksum mismatch" between them. The genuine, separate caveat is that the rerun checklist's §7 CLI coverage is a known gap (review :16), not a hash disagreement. |
| `plans/work-p5-final-evidence-citation-check-s24.md:121` | "c14 fixture SHA mismatch between JSON (actual `8828a0f0…`) and checklist (recorded `1b37e275…`)" | ⚠️ Same misleading framing as above (this audit's own earlier report). Both hashes are factually correct; the "mismatch" conclusion is invalid because the files differ. |

**Net:** no file's content actually disagrees with its recorded hash. The `1b37e275…` vs `8828a0f0…`
difference is fully explained by them being the checklist and the fixture JSON respectively. Any
report describing it as a "hash mismatch" should be read as comparing two different artifacts.

---

## 4. Caveats / limitations

- SHA-256 comparison establishes present file identity only; it does not prove the recorded
  reaggregation verdicts inside the JSON still correspond to the current round documents. That is a
  separate, previously noted coverage gap.
- The C14 JSON lacks a full command/tool/host/UTC evidence header (per
  `plans/review-p5-final-evidence-citation-check-s24.md:8`); no sidecar was located in this audit's
  filename scan, but absence was not exhaustively proven for all possible sidecar names.
- Only the checklist and C14 fixture/JSON files in scope were hashed; other evidence files were not
  re-hashed here.
- Read-only: nothing was changed; no benchmark was run.

---

## 5. Conclusion

Recomputation confirms the review claim: the checklist SHA is `1b37e275…` (268 lines) and the live
C14 fixture JSON SHA is `8828a0f0…` (9,403 bytes); both reproduce exactly, including in the final
snapshot copies. They are hashes of different files, so the "mismatch" phrasing in some earlier
reports is misleading — there is no file whose hash disagrees with its recorded value. Read-only;
no mutations.

---

*Prepared for P5-C14-HASH-AUDIT (s24). Read-only; no benchmark.*
