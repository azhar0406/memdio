# P5-C4-EVIDENCE-FACTS-QK-S26 — C4 RUST0 (2,818 B) / RUST1 (2,817 B), 34 L each, live (36th pass)

**Capture cutoff: 2026-12-18 03:23:08Z.** Read-only: only this file written; no source/plan/evidence edit, no Git
mutation, no benchmark, no re-run of the recorded pytest legs. Repo `phase5-parity` @ `e1b9066412d4…`.
**Thirty-sixth full pass** (lineage: BX-era read, CF 19:50:35Z … NB 01:57:43Z, NK 02:07:42Z, NQ 02:19:38Z, NT
02:24:25Z, OQ 02:37:33Z, OW 02:42:24Z, PC 02:47:39Z, PF 02:55:33Z, PZ 03:14:55Z) — byte-identical at all
thirty-six. Today confirmed in-env as **2026-12-18 (Friday)**; evidence mtimes remain 2026-12-17. Session state
confirmed via ctx_resume; no external worktree exists (worktree list holds only the primary dir) and none is
created by this task, so the `session.move` suggestion reprinted in the environment block is a no-op.

## 1. Requested identity — all claims VERIFIED (36th time)

| File | Claim | Live at 03:23:00Z | Verdict |
|---|---|---|---|
| `c4-codec-matrix-local-debian-py3.11-USE_RUST0.txt` | **2,818 B / 34 L** | `stat -c %s` = 2,818; `wc -l` = `awk END{NR}` = LF-bytes = **34**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `8787971e98844e41eea8cac925f75551b9249d806b51dbabc91756efd42b748b` — HEAD blob digest **identical** | **VERIFIED** |
| `c4-codec-matrix-local-debian-py3.11-USE_RUST1.txt` | **2,817 B / 34 L** | `stat -c %s` = 2,817; triple count = **34**, fully terminated (0 CR) | **VERIFIED** |
| | sha | `8d94c63ba0a6a146a58b57821933893d65ec2e8db5cb966b86df410a3485f246` — HEAD blob digest **identical** | **VERIFIED** |
| Git | — | file sha == `git show HEAD:<path>` sha for both (printed side by side); sentinel guards (`sha256sum`-style ×2, `git show-nonexistent`, `--porcelain-typo`) failed safely; real `git status --porcelain <path>` → porcelain=[] → clean, **HEAD-identical ×2** | proven |
| mtime | — | 2026-12-17 04:35:42Z / 04:35:51Z — unchanged since CF | frozen |

Markers: RUST0 PASS line **1×**, `Exit code: 0` **1×**; RUST1 `12 passed in 9.34s` **1×** — both legs green. The
1-byte delta remains the env-flag text in the recorded command line — not drift.

## 2. Verdict records and review state — strict net slips 21 AP / 14 CR → **21 AP / 15 CR**; AZ line-cite counted

**Strict P5-C4 tally (counted 8× identically at 03:23:00Z): 21 APPROVED / 15 CHANGES_REQUESTED**, 0 BLOCKED. The
15th CR is `review-work-p5-c4-l25-34-facts-az-s26.md` (**03:22:17Z** — 43 s before this capture, after the PZ
cutoff of 03:14:56Z, so first counted here). Read live, its two points target **a report's wording**, not the
artifact: (1) the full-worktree-status phrasing ("tracked changes were two paths … accurate, but the read-only
confirmation wording …"), and (2) a file-creation self-contradiction inside the reviewed report ("No other
workspace file was created or changed …" vs. its own list) — while its own findings **confirm** L25–L34 blocks
"match their corresponding live source exactly … byte-identical across the two files" and that the cross-check
files exist with matching excerpts. Independent spot-check this pass: `sed -n '25,34p'` of RUST0 shows the PASS
line, skip-policy note and the 12-test required-set listing, intact. Tail: evidence-command-lines-av CR 02:33:13 ·
verify-fix-ah CR 02:37:27 · evidence-mid-lines-ax CR 02:56:07 · **l25-34-facts-az CR 03:22:17 (newest)**. Broad
`.*c4` net **35/45**, still P6-inflated (a new `review-work-p6-c2-q2-path-count-s26` arrived in-window; unused
for decisions). Census 03:20:55→cutoff: two arrivals — the just-counted C4 AZ CR and that P6-C2 review — **none
other P5-C4-scoped**. `INDEX:14` / honest `:50` unchanged; CI gap (criterion 13) open.

## 3. Verdict

**All requested facts verify exactly for the thirty-sixth pass — RUST0 2,818 B, RUST1 2,817 B, both 34
fully-terminated lines, shas identical to every capture and to their HEAD blobs, porcelain-clean, mtimes frozen:
36-for-36, zero drift across ~8 hours spanning midnight into Friday.** Strict tally now **21/15** — the second
consecutive single-CR slip, both AZ/AX line-citation reviews engaging prior *reports* (and explicitly confirming
the artifact's L25–L34 byte-identity), never the evidence. Substantive gap unchanged: no CI run, one distro, one
Python (criterion 13).
