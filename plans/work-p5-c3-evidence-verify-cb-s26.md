# P5-C3-EVIDENCE-VERIFY-CB-S26 — c3-native-python-byte-parity-final-s24.txt (5,516 B / 73 L / `7dbc44e7`), live

**Capture cutoff: 2026-12-17 19:23:23Z** (identity at 19:23:23Z; siblings re-measured 19:23:42Z). Read-only: only
this file written; no source/plan/evidence edit, no Git mutation, no benchmark, no re-run of the recorded pytest.
Repo `phase5-parity` @ `e1b9066412d4…`.

## 1. Requested identity — all three claims VERIFIED

`phase5-results/c3-native-python-byte-parity-final-s24.txt`:

| Claim | Live | Verdict |
|---|---|---|
| **5,516 B** | `stat -c %s` = 5,516 | **VERIFIED** |
| **73 L** | `wc -l` = `awk END{NR}` = `tr -cd '\n' \| wc -c` = **73** — fully terminated (last byte LF) | **VERIFIED** |
| sha `7dbc44e7` | `7dbc44e7dc1db1c0de6669f2ef37a0f8ee8398ee2875876d6df3ad29b046ce75` | **VERIFIED**, 64-hex |
| Git | tracked, `git status --porcelain`-empty, `git show HEAD:<path> \| sha256sum` = same sha | clean, **HEAD-identical** |
| mtime | **2026-12-17 07:52:14Z** — the s24 freeze minute (c1 final :11, c2 final :13, c3 final :14) | frozen |

Siblings unchanged: original `c3-native-python-byte-parity.txt` **4,562 B / 71 L / `e4b223e6…f875711`**
(03:46:03Z), `c3-native-python-byte-parity-s24.txt` **2,919 B / 30 L / `30b24587…dfb5da8`** (06:52:39Z).

## 2. Verdict record inside the final file

`:5` host `Linux a7yr9xquq7 7.0.0-38-generic`; `:7` `UTC evidence header captured: 2026-12-17T07:52:14Z`;
`:14` snapshot self-verification `RESULT: PASS`; `:59–60` run window `07:52:13Z–07:52:14Z`; `:61` `exit code: 0`;
`:68` `11 passed in 1.29s`; `:72` `run 1: exit code 0; output_bytes=793`; `:73` **`C3-VERDICT=PASS`**. The same
11-passed suite appears as C8's paired green leg (red file `:449`, `green_rc=0; 11 passed`) — the C8/C3 pairing
the INDEX requires is evidenced in both directions.

## 3. INDEX and review state

* `INDEX:13` row 3: PRESENT, but names **the 03:46Z original + `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log`**
  — it does not point at the `-final-s24` freeze, and no CI logs exist (criterion-13 gap). Sixth member of the
  stale-pointer row family (`:11`, `:12`, `:13`, `:17`, `:22`, `:25`, plus `:26`-vs-`:50`).
* 14 strict-scope C3 reviews: **6 APPROVED / 8 CHANGES_REQUESTED**, 0 BLOCKED — currently in a **four-CR streak at
  the top**: 17:48:13 test-count · 18:23:42 native-facts · 18:24:18 approval-status-check · **18:54:18
  `c3-final-approval` (3,189 B, reviewing a 20,399 B report)**. All four CRs target report wording/citations; the
  artifact's own identity reviews (15:0x/16:0x lineage) remain the approvals. Census 19:23:12→cutoff: quiet —
  no C3 activity in the last 10 minutes.

## 4. Verdict

**All three requested facts verify exactly at 19:23:23Z — 5,516 B, 73 fully-terminated lines,
`7dbc44e7…b046ce75` — tracked, clean, HEAD-identical, with the complete green record (`exit code: 0`, `11 passed
in 1.29s`, `C3-VERDICT=PASS`) and a proper header.** C3's evidence is sound in both directions of the C8 pairing;
its live problem is reputation-by-adjacency: four consecutive CHANGES_REQUESTED on *reports about* it
(17:48–18:54Z) and an INDEX row that still points at the superseded original while the CI-log half of its own
requirement stays uncollected (criterion 13).
