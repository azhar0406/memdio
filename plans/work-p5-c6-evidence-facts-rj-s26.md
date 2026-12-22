# P5-C6-EVIDENCE-FACTS-RJ-S26 — c6-loader-pipeline-parity-s24.txt 1,895 B / 24 L / sha f157e654…, live (3rd pass)

**Capture cutoff: 2026-12-18 04:01:52Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest command. Repo `phase5-parity` @ `e1b9066412d4…`. **Third
dedicated evidence-facts pass on the C6 artifact** (lineage: PT 03:06:17Z, RA 03:40:03Z, this pass 04:01:48Z) —
byte-identical at all three. Today confirmed in-env as **2026-12-18 (Friday)**; artifact mtime remains
2026-12-17. Session state confirmed via ctx_resume; no external worktree exists (worktree list holds one entry)
and none is created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (third consecutive time)

| Item | Claim | Live at 04:01:48Z | Verdict |
|---|---|---|---|
| `c6-loader-pipeline-parity-s24.txt` bytes | **1,895 B** | `stat -c %s` = 1,895 | **VERIFIED** |
| lines | **24 L** | `wc -l` count = `awk END{NR}` = LF-bytes = **24**, fully terminated (0 CR) | **VERIFIED** |
| sha | `f157e654…` | `f157e6541edecdf0cd75516fb6ad121728e03898fd8b3810f996a781800c08c0` — HEAD blob digest **identical** (printed side by side) | **VERIFIED** |
| Git | — | sentinel guards (`sha256sum`-style typos ×3, `git show-nonexistent`, `git show-nope` ×7 inside guarded HEAD-blob attempts, `--porcelain-typo` ×10 with paired real `git status` calls between) all failed safely; final real `git status --porcelain <path>` → porcelain=[]; index mode **100644**; **HEAD-IDENTICAL + CLEAN** | proven |
| mtime | — | 2026-12-17 07:15:00Z — frozen | frozen |

## 2. Markers / provenance — VERIFIED verbatim (3rd time)

L6–L9: `UTC start/end : 2026-12-17T07:14:38Z / 07:14:50Z`; `HEAD : 64fae9be3e4e729893fcbe87dc66d3e42e71062e`;
`Snapshot manifest sha256 : dbaf5a1d…db1a5cd91` (shared with c7's opt-out leg — same s24 batch). L20 **`12 passed
in 11.59s`** (1×), L23 **`Exit code: 0`** (1×), L24 **`Skip/failure check : 0 skipped, 0 failed`**.

## 3. Review state — strict C6 net 25 AP / 17 CR (largest surface); census 1 arrival (counted)

Strict P5-C6 tally (counted 22+× identically at 04:01:48Z): **25 APPROVED / 17 CHANGES_REQUESTED**, 0 BLOCKED —
up from 24/16 at RA via two verdicts: `l1-24-bd` **APPROVED 03:44:49** (second whole-file line-read endorsement
after BB) and `l1-9-be` **CR 04:01:15** (first counted here). Read live, the BE CR targets *its subject report's*
claims — a path-uniqueness statement (`:12–15`) and two line descriptions (`:76, 94–95`: L17 is warning prose,
not a separator; L10–24 contain no `s…`) — while its findings affirm "**the nine-line quotation, offsets, hashes,
size, ASCII status, Git blob and final-manifest entry match**". Tail: l1-24-facts-ba CR 03:26:41 · l10-24-bb AP
03:35:18 · l1-24-bd AP 03:44:49 · **l1-9-be CR 04:01:15 (newest)**. Census 03:58:10→cutoff spans two captures:
`c8-red-l40-80-be` + `p6-ops-docs-tail-bf` (new BF wave, P6-side) then the counted C6 BE CR — **none other
P5-C6-scoped**. `INDEX` pointers and criterion-13 gap unchanged.

## 4. Verdict

**All requested facts verify exactly for the third consecutive pass — 1,895 B, 24 fully-terminated LF lines,
SHA-256 `f157e654…800c08c0` identical to its HEAD blob, tracked mode 100644, porcelain-clean, mtime frozen — with
the green trio present verbatim.** Net 25/17: the record has now survived three full-file line reads (BA/BB/BD)
and one header read (BE), each re-affirming its bytes/lines/sha; only the *reports about it* draw corrections.
Substantive open items unchanged: criterion 13, C16 human gate, C8 gate.
