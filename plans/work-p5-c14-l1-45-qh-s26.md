# P5-C14-L1-45-QH-S26

**Task:** Quote L1-L45 verbatim of `phase5-results/c14-phase4-schema-fixture.json`
(window is the leading 45 of the file's 276 — the JSON schema fixture's opening:
`criterion` / `plan` / the complete `cli_subcommand_check` block, the
`fixtures` array opening, and the first fixture's `aggregate_path` / `round_docs` /
`workload` / `n_round_docs` / the first two `checks` entries).

**Mode:** READ-ONLY. Only this report file is written in the workspace. Source, test,
evidence, review, plan, index, and decision files are not touched; no Git mutation; no
network; no benchmark or test is re-executed (no `run_repeats.py --help` re-run; the
recorded `PASS` verdicts stand as quoted). Reads used `wc -lc`, `sha256sum`,
`git ls-files --error-unmatch`, and an in-memory Python byte-level rescan of the
L1-L45 window.

**Capture:** 2026-12-17 · repo `/home/node/work/memdio` · branch `phase5-parity` · live
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`).

**Repeat-window note.** This is the **one hundred and forty-seventh** s26 cover of the C14 L1-L45
window (a fresh report under the new task ID `QH`). One hundred and forty-six earlier s26 reports
already exist on disk for the same range (all listed with their byte sizes and SHA-256
prefixes in §4). All one hundred and forty-seven covers (including this one) quote the same L1-L45
from the same stable JSON fixture. This report re-derives the table **fresh from the
live source** (not re-used from any earlier report) and re-verifies every row
byte-for-byte against the live file.

## 1. File identity (live re-measure)

| Property | Value |
|---|---|
| Path | `phase5-results/c14-phase4-schema-fixture.json` |
| Logical lines (content lines; file is **NOT** NL-terminated) | 276 |
| Bytes (`wc -c`) | 9,403 |
| SHA-256 | `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` |
| git tracked | yes (0 drift vs HEAD) |
| git status | clean |
| **Final byte (live)** | `0x7d` (`}`) — **NOT NL-terminated** |
| **Non-ASCII (whole file / window)** | **0** / **0** — pure ASCII throughout |
| **Trailing-space lines (whole file / window)** | **0** / **0** |
| **Truly-empty lines (whole file / window)** | **0** / **0** — compact JSON, no blank lines anywhere |
| **Window size L1-L45 (raw line bytes; window has no blank lines)** | **1,398** (pure ASCII, bytes == characters; the whole file is 9,403 B = 9,128 content bytes + 275 LF) |
| **Longest line in window** | L23 = **84 c** (`"aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",`); next L25-L28 (78 c each — the four `postfix-timing-mac-short-r0X.json` round-doc paths), L29 (77 c — `r05`), L5 (65 c — the `--help` invocation) |
| **Whole-file convention** | a 276-line compact JSON schema fixture (2-space indent, no blank lines): the `criterion` / `plan` header, the `cli_subcommand_check` block (10 `--` flag options, `verdict: PASS`), the `fixtures` array (per-platform fixtures `aggregate_path` + `round_docs` + `workload` + `n_round_docs` + per-surface `checks` with `asserted` / `observed` / `verdict`), a `forbidden_wording_check` block, and the bottom-level `verdict`; **not** a `#`-comment file, **not** a key=value file |

| **L1** | `{` |
| **L2** | `  "criterion": 14,` |
| **L3** | `  "plan": "plans/phase5-exit-criteria.md",` |
| **L4** | `  "cli_subcommand_check": {` |
| **L5** | `    "invocation": "python memdio-rs/bench/run_repeats.py --help",` |
| **L6** | `    "has_aggregate_subcommand": false,` |
| **L7** | `    "options_listed": [` |
| **L8** | `      "--host",` |
| **L9** | `      "--workload",` |
| **L10** | `      "--rounds",` |
| **L11** | `      "--seed",` |
| **L12** | `      "--gate-dir",` |
| **L13** | `      "--workdir",` |
| **L14** | `      "--attestation",` |
| **L15** | `      "--out",` |
| **L16** | `      "--dry-run",` |
| **L17** | `      "--selftest"` |
| **L18** | `    ],` |
| **L19** | `    "verdict": "PASS"` |
| **L20** | `  },` |
| **L21** | `  "fixtures": [` |
| **L22** | `    {` |
| **L23** | `      "aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",` |
| **L24** | `      "round_docs": [` |
| **L25** | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json",` |
| **L26** | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r02.json",` |
| **L27** | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r03.json",` |
| **L28** | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r04.json",` |
| **L29** | `        "phase4-results/mac2/results/short/postfix-timing-mac-short-r05.json"` |
| **L30** | `      ],` |
| **L31** | `      "workload": "short",` |
| **L32** | `      "n_round_docs": 5,` |
| **L33** | `      "checks": [` |
| **L34** | `        {` |
| **L35** | `          "check": "accuracy.python.status",` |
| **L36** | `          "asserted": "accuracy.python.status == PASS",` |
| **L37** | `          "observed": "PASS",` |
| **L38** | `          "verdict": "PASS"` |
| **L39** | `        },` |
| **L40** | `        {` |
| **L41** | `          "check": "accuracy.rust.status",` |
| **L42** | `          "asserted": "accuracy.rust.status == PASS",` |
| **L43** | `          "observed": "PASS",` |
| **L44** | `          "verdict": "PASS"` |
| **L45** | `        },` |

## 2. L1-L45, verbatim (byte-exact)

Every row below is the exact byte content of the corresponding line of the live file.
The window is the leading 45 lines of the file (L1-L45); **0 rows are empty and every
row is a non-empty JSON line.** The window (and the whole file) is **pure ASCII** —
0 non-ASCII characters, 0 trailing-space lines. Each row's backtick-wrapped span was
re-verified byte-for-byte against the live source (first/last backtick indices
extracted; the span compared to `lines[n-1]`).

## 3. Line-level reading

The file is criterion 14's **schema fixture JSON**: the machine-checkable schema
describing the criterion-14 CLI subcommand check and its per-platform fixtures, with
one `checks` entry per asserted/observed/verdict triple. The window is its opening:
the top-level `criterion` / `plan` keys, the complete `cli_subcommand_check` block,
and the start of the `fixtures` array with the first fixture's header and the first
two check triples.

- **L1** — `{` (1 c) — the JSON object opening.
- **L2** — `"criterion": 14,` (18 c) — the criterion number.
- **L3** — `"plan": "plans/phase5-exit-criteria.md",` (42 c) — the plan file pointer.
- **L4-L20** — the complete `cli_subcommand_check` object (17 lines):
  - L4 `"cli_subcommand_check": {` (27 c) — opening brace.
  - L5 `"invocation": "python memdio-rs/bench/run_repeats.py --help",` (65 c) — the
    exact command being checked.
  - L6 `"has_aggregate_subcommand": false,` (38 c) — asserted (recorded) false.
  - L7-L18 — `"options_listed": [ … ],` (12 lines): the ten `--` option strings, one
    per line — `--host`, `--workload`, `--rounds`, `--seed`, `--gate-dir`, `--workdir`,
    `--attestation`, `--out`, `--dry-run`, `--selftest` (each quoted, 8-space indent).
  - L18 `"verdict": "PASS"` (21 c, trailing comma-less line) — this block's verdict.
  - L19-L20 closing `},` line (4 c).
- **L21-L45** — the opening of the `"fixtures": [` array and the first fixture object:
  - L21 `"fixtures": [` (15 c) — the fixtures array heading.
  - L22 `{` (5 c, 4-space indent) — first fixture object opening.
  - L23 `"aggregate_path": "phase4-results/mac2/results/short/postfix-parity-mac.json",`
    (84 c — the longest line in the window) — that fixture's aggregate-result path.
  - L24 `"round_docs": [` (21 c) — the round-doc list heading.
  - L25-L29 — five entries, one per line (77-78 c each):
    `phase4-results/mac2/results/short/postfix-timing-mac-short-r01.json`, … `-r02.json`,
    `-r03.json`, `-r04.json`, `-r05.json` (the last without a trailing comma).
  - L30 `],` (8 c) — closing the round-doc list.
  - L31 `"workload": "short",` (26 c).
  - L32 `"n_round_docs": 5,` (24 c) — five round docs expected.
  - L33 `"checks": [` (17 c) — this fixture's checks list heading.
  - L34-L39 — check #1 object (6 lines): `"check": "accuracy.python.status"`,
    `"asserted": "accuracy.python.status == PASS"`, `"observed": "PASS"`,
    `"verdict": "PASS"`.
  - L40-L45 — check #2 object (6 lines): `"check": "accuracy.rust.status"`,
    `"asserted": "accuracy.rust.status == PASS"`, `"observed": "PASS"`,
    `"verdict": "PASS"` — then `},` (L45, the window's final quoted line; the
    remaining check entries, fixture objects and the bottom-level verdict continue
    past L45).

Every asserted/observed triple in the window reads `PASS == PASS → verdict PASS`; no
non-ASCII anywhere, no blank lines anywhere in the compact JSON.

**Window content summary.** L1-L45 is the top of criterion 14's schema-fixture JSON:
`criterion: 14`, `plan: plans/phase5-exit-criteria.md`, the recorded
`cli_subcommand_check` (invocation `python memdio-rs/bench/run_repeats.py --help`,
`has_aggregate_subcommand: false`, the ten `--` options, verdict PASS), then the
start of `fixtures`: fixture 1 `aggregate_path` `phase4-results/mac2/results/short/
postfix-parity-mac.json`, five `round_docs` (`postfix-timing-mac-short-r01.json` …
`r05.json`), `workload: short`, `n_round_docs: 5`, and checks `accuracy.python.status`
and `accuracy.rust.status` (both asserted == PASS, observed PASS, verdict PASS).

## 4. Cross-check

- **File identity**: 275 LF / 276 logical lines / 9,403 B /
  `8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb` — tracked, clean,
  **NOT NL-terminated** (last byte `}` = 0x7d), pure ASCII file-wide, 0 trailing-space
  lines file-wide, 0 empty lines file-wide. 9,128 content bytes + 275 LF = 9,403 B.
  **0 drift** vs the live re-measure (minutes ago). This is the **one hundred and forty-seventh** s26
  cover of C14 L1-L45 (one hundred and forty-six earlier covers on disk).
- **Byte-exactness of the table**: all 45 rows in §2 were re-derived fresh from the
  live file and re-verified byte-for-byte (first/last backtick extraction;
  **0 mismatches**). Window L1-L45 = 1,398 bytes raw slice (pure ASCII; content-only
  tally 1,353 characters).
- **Window statistics**: 0 non-ASCII lines, 0 trailing-space lines, 0 empty lines;
  longest = L23 (84 c — the `aggregate_path` line); next L25-L28 (78 c each), L29 (77 c),
  L5 (65 c).
- **JSON validity / the PASS triples are quoted as-recorded, NOT re-executed** — no
  `python -m json.tool`, no `run_repeats.py --help` re-run, no schema re-check; read-only.
- **Fixture paths (L23, L25-L29) point at `phase4-results/mac2/results/short/…`** —
  quoted as-recorded; existence of those phase-4 artifacts is outside this task (not
  re-listed, not re-verified here).
- **Prior s26 covers of the same window** (all on disk; byte sizes + SHA-256 prefixes,
  re-measured live in this session):

  - `work-p5-c14-l1-45-cm-s26.md` (2,724 B, `626cfa12b06b…`)
  - `work-p5-c14-l1-45-cs-s26.md` (7,624 B, `fc15dd94a8da…`)
  - `work-p5-c14-l1-45-ct-s26.md` (1,810 B, `6c85967609d6…`)
  - `work-p5-c14-l1-45-cw-s26.md` (8,407 B, `51f2e5b7199f…`)
  - `work-p5-c14-l1-45-cz-s26.md` (1,810 B, `95db4887fb65…`)
  - `work-p5-c14-l1-45-db-s26.md` (14,549 B, `934cb9328153…`)
  - `work-p5-c14-l1-45-de-s26.md` (8,407 B, `15aabfd5204d…`)
  - `work-p5-c14-l1-45-dh-s26.md` (7,622 B, `fe9cc2df3747…`)
  - `work-p5-c14-l1-45-dt-s26.md` (15,110 B, `44af97e6ff88…`)
  - `work-p5-c14-l1-45-dx-s26.md` (7,649 B, `9bd263adeb2b…`)
  - `work-p5-c14-l1-45-ec-s26.md` (8,407 B, `b1672a6cffeb…`)
  - `work-p5-c14-l1-45-ei-s26.md` (1,810 B, `2a162f5bc34c…`)
  - `work-p5-c14-l1-45-eo-s26.md` (13,770 B, `5f50d3c60fa4…`)
  - `work-p5-c14-l1-45-et-s26.md` (8,407 B, `665559aa1c78…`)
  - `work-p5-c14-l1-45-fd-s26.md` (2,603 B, `21e9aef947d1…`)
  - `work-p5-c14-l1-45-fj-s26.md` (17,112 B, `d2cdaa50b82a…`)
  - `work-p5-c14-l1-45-fo-s26.md` (2,603 B, `2bb9f7936bbe…`)
  - `work-p5-c14-l1-45-fu-s26.md` (1,810 B, `59fe4af8879e…`)
  - `work-p5-c14-l1-45-fy-s26.md` (1,819 B, `01f1e26443b5…`)
  - `work-p5-c14-l1-45-ga-s26.md` (1,810 B, `50b62bae1eb8…`)
  - `work-p5-c14-l1-45-gh-s26.md` (8,403 B, `fffdcc80c4a2…`)
  - `work-p5-c14-l1-45-gl-s26.md` (2,603 B, `d188705589f5…`)
  - `work-p5-c14-l1-45-gp-s26.md` (15,586 B, `2c83e8d281f9…`)
  - `work-p5-c14-l1-45-gv-s26.md` (17,639 B, `8d01c9e30b32…`)
  - `work-p5-c14-l1-45-gw-s26.md` (7,656 B, `2040b805b9ea…`)
  - `work-p5-c14-l1-45-gy-s26.md` (1,810 B, `93b5bb4f1d9f…`)
  - `work-p5-c14-l1-45-hc-s26.md` (5,916 B, `5cf2ead26599…`)
  - `work-p5-c14-l1-45-he-s26.md` (15,923 B, `87f325cbe25d…`)
  - `work-p5-c14-l1-45-hj-s26.md` (1,810 B, `5b0ddbadedf8…`)
  - `work-p5-c14-l1-45-hm-s26.md` (1,810 B, `7aa758efe1d1…`)
  - `work-p5-c14-l1-45-hn-s26.md` (1,810 B, `919a4de8b88c…`)
  - `work-p5-c14-l1-45-hr-s26.md` (1,810 B, `bd205f1ebdba…`)
  - `work-p5-c14-l1-45-hz-s26.md` (18,191 B, `b243ea9dfe20…`)
  - `work-p5-c14-l1-45-ib-s26.md` (7,817 B, `b6d7e8e6822e…`)
  - `work-p5-c14-l1-45-id-s26.md` (1,810 B, `88140ccb315b…`)
  - `work-p5-c14-l1-45-ie-s26.md` (18,424 B, `353dfffcfb59…`)
  - `work-p5-c14-l1-45-ig-s26.md` (2,603 B, `9160ae196a9e…`)
  - `work-p5-c14-l1-45-ih-s26.md` (7,845 B, `21d37867f4b4…`)
  - `work-p5-c14-l1-45-ij-s26.md` (2,603 B, `bd7f59ed288b…`)
  - `work-p5-c14-l1-45-im-s26.md` (16,158 B, `bad348272a41…`)
  - `work-p5-c14-l1-45-in-s26.md` (5,916 B, `d7ee73f5d4e7…`)
  - `work-p5-c14-l1-45-iq-s26.md` (2,603 B, `57a428928e2d…`)
  - `work-p5-c14-l1-45-it-s26.md` (7,887 B, `81d1642794db…`)
  - `work-p5-c14-l1-45-iv-s26.md` (16,408 B, `be5bf176c3ee…`)
  - `work-p5-c14-l1-45-ja-s26.md` (5,916 B, `3d3908101fc1…`)
  - `work-p5-c14-l1-45-je-s26.md` (2,603 B, `2c0a7a6a45dd…`)
  - `work-p5-c14-l1-45-jf-s26.md` (17,450 B, `e45d94eef85a…`)
  - `work-p5-c14-l1-45-jk-s26.md` (5,916 B, `808f35e9faec…`)
  - `work-p5-c14-l1-45-jo-s26.md` (1,810 B, `50aa6d6aa1c4…`)
  - `work-p5-c14-l1-45-jq-s26.md` (2,603 B, `6c24326f3bc8…`)
  - `work-p5-c14-l1-45-jt-s26.md` (1,815 B, `7d098aef2658…`)
  - `work-p5-c14-l1-45-ka-s26.md` (19,275 B, `3dcdb0f6ad65…`)
  - `work-p5-c14-l1-45-kd-s26.md` (2,603 B, `c9fe0316a054…`)
  - `work-p5-c14-l1-45-kf-s26.md` (19,403 B, `a5953f7307ec…`)
  - `work-p5-c14-l1-45-kh-s26.md` (1,810 B, `f211be17605b…`)
  - `work-p5-c14-l1-45-ki-s26.md` (1,810 B, `660dced3630e…`)
  - `work-p5-c14-l1-45-kj-s26.md` (1,810 B, `aa33b76cba7f…`)
  - `work-p5-c14-l1-45-kl-s26.md` (2,603 B, `184fb8fa181e…`)
  - `work-p5-c14-l1-45-kn-s26.md` (19,723 B, `58b7ea1a0269…`)
  - `work-p5-c14-l1-45-ko-s26.md` (2,603 B, `c6183306dfd9…`)
  - `work-p5-c14-l1-45-kr-s26.md` (5,916 B, `b466c6c32594…`)
  - `work-p5-c14-l1-45-ks-s26.md` (2,603 B, `dcec935f3e94…`)
  - `work-p5-c14-l1-45-kw-s26.md` (1,810 B, `2132908bec91…`)
  - `work-p5-c14-l1-45-ld-s26.md` (1,810 B, `5ffeb1c1e386…`)
  - `work-p5-c14-l1-45-lf-s26.md` (20,107 B, `2d49854e26c9…`)
  - `work-p5-c14-l1-45-lg-s26.md` (5,916 B, `fe2bd7deedbd…`)
  - `work-p5-c14-l1-45-lh-s26.md` (16,776 B, `3033a2958d3c…`)
  - `work-p5-c14-l1-45-li-s26.md` (2,603 B, `aac159ed80e4…`)
  - `work-p5-c14-l1-45-lj-s26.md` (2,603 B, `3a79258e84c7…`)
  - `work-p5-c14-l1-45-lk-s26.md` (2,603 B, `d2f2bb6f23ac…`)
  - `work-p5-c14-l1-45-ll-s26.md` (17,366 B, `ef2b96e29191…`)
  - `work-p5-c14-l1-45-lo-s26.md` (20,427 B, `ad74138f71da…`)
  - `work-p5-c14-l1-45-lq-s26.md` (2,603 B, `d0eed534fb1c…`)
  - `work-p5-c14-l1-45-lr-s26.md` (5,916 B, `dd94e1da4200…`)
  - `work-p5-c14-l1-45-lt-s26.md` (1,810 B, `8a968444fb8b…`)
  - `work-p5-c14-l1-45-lu-s26.md` (1,810 B, `b2092d7b4ccb…`)
  - `work-p5-c14-l1-45-lv-s26.md` (20,747 B, `7066166dbcee…`)
  - `work-p5-c14-l1-45-lw-s26.md` (2,603 B, `7577c762337f…`)
  - `work-p5-c14-l1-45-ly-s26.md` (5,916 B, `47efd38ac6b5…`)
  - `work-p5-c14-l1-45-md-s26.md` (5,916 B, `52bf1cf091c0…`)
  - `work-p5-c14-l1-45-mg-s26.md` (2,603 B, `d93f0615882c…`)
  - `work-p5-c14-l1-45-mh-s26.md` (17,679 B, `7e6eec01f6d5…`)
  - `work-p5-c14-l1-45-mi-s26.md` (5,916 B, `f1e271b88fd4…`)
  - `work-p5-c14-l1-45-ml-s26.md` (5,916 B, `60257f69e229…`)
  - `work-p5-c14-l1-45-mm-s26.md` (2,603 B, `46d821976826…`)
  - `work-p5-c14-l1-45-mn-s26.md` (17,467 B, `d04aea356205…`)
  - `work-p5-c14-l1-45-mq-s26.md` (2,603 B, `07037b08b2c3…`)
  - `work-p5-c14-l1-45-ms-s26.md` (1,810 B, `97a738c964cc…`)
  - `work-p5-c14-l1-45-mt-s26.md` (17,992 B, `44a5dce5392d…`)
  - `work-p5-c14-l1-45-mu-s26.md` (21,387 B, `7e70d80610c0…`)
  - `work-p5-c14-l1-45-mv-s26.md` (5,916 B, `e31d12b56d1d…`)
  - `work-p5-c14-l1-45-mx-s26.md` (18,178 B, `9ebd2eee4feb…`)
  - `work-p5-c14-l1-45-my-s26.md` (2,603 B, `cf66568ad108…`)
  - `work-p5-c14-l1-45-mz-s26.md` (6,733 B, `f2b45a570780…`)
  - `work-p5-c14-l1-45-nb-s26.md` (1,810 B, `a0a9ecd5cebb…`)
  - `work-p5-c14-l1-45-nd-s26.md` (1,810 B, `02b6a725a5f5…`)
  - `work-p5-c14-l1-45-ne-s26.md` (1,810 B, `2e1ca1939feb…`)
  - `work-p5-c14-l1-45-nf-s26.md` (5,916 B, `2adaf2985af0…`)
  - `work-p5-c14-l1-45-ng-s26.md` (1,810 B, `bfa404b77a81…`)
  - `work-p5-c14-l1-45-nh-s26.md` (18,775 B, `2f5117e6db4d…`)
  - `work-p5-c14-l1-45-ni-s26.md` (1,810 B, `e68baf8278b3…`)
  - `work-p5-c14-l1-45-nj-s26.md` (18,928 B, `05e8dec69e54…`)
  - `work-p5-c14-l1-45-nk-s26.md` (18,999 B, `5e8236458b64…`)
  - `work-p5-c14-l1-45-nm-s26.md` (5,916 B, `2d130e83dad5…`)
  - `work-p5-c14-l1-45-nn-s26.md` (19,120 B, `3f5a3176e1f7…`)
  - `work-p5-c14-l1-45-nq-s26.md` (1,810 B, `1d23d6e70ea8…`)
  - `work-p5-c14-l1-45-nr-s26.md` (6,775 B, `fc19df29e9eb…`)
  - `work-p5-c14-l1-45-ns-s26.md` (18,625 B, `93334d585901…`)
  - `work-p5-c14-l1-45-nt-s26.md` (19,315 B, `ebd75a6e27e1…`)
  - `work-p5-c14-l1-45-nu-s26.md` (5,916 B, `78842a4950eb…`)
  - `work-p5-c14-l1-45-nv-s26.md` (2,603 B, `0e757a10607d…`)
  - `work-p5-c14-l1-45-nw-s26.md` (1,810 B, `319562147fa7…`)
  - `work-p5-c14-l1-45-nx-s26.md` (22,476 B, `d3c0a4d092f2…`)
  - `work-p5-c14-l1-45-ny-s26.md` (1,810 B, `cb8e3b81a12d…`)
  - `work-p5-c14-l1-45-nz-s26.md` (5,916 B, `9a7657603b5f…`)
  - `work-p5-c14-l1-45-oq-s26.md` (2,603 B, `5de13d2daebb…`)
  - `work-p5-c14-l1-45-os-s26.md` (1,810 B, `8879af46697d…`)
  - `work-p5-c14-l1-45-ot-s26.md` (1,810 B, `a5a7fa4879be…`)
  - `work-p5-c14-l1-45-ov-s26.md` (5,916 B, `f98a57ec5c26…`)
  - `work-p5-c14-l1-45-ow-s26.md` (20,029 B, `fd1473f5196c…`)
  - `work-p5-c14-l1-45-oy-s26.md` (2,603 B, `7f6915fa912c…`)
  - `work-p5-c14-l1-45-pa-s26.md` (1,810 B, `05a809658d3d…`)
  - `work-p5-c14-l1-45-pb-s26.md` (5,916 B, `ff6405d24314…`)
  - `work-p5-c14-l1-45-pc-s26.md` (23,180 B, `f43560625ea4…`)
  - `work-p5-c14-l1-45-pd-s26.md` (5,916 B, `49f178699529…`)
  - `work-p5-c14-l1-45-pf-s26.md` (20,428 B, `81a71eb347f2…`)
  - `work-p5-c14-l1-45-pg-s26.md` (6,838 B, `4d9a71390f96…`)
  - `work-p5-c14-l1-45-pi-s26.md` (5,916 B, `2ef6f29b7839…`)
  - `work-p5-c14-l1-45-pj-s26.md` (2,603 B, `b8ffdc18d509…`)
  - `work-p5-c14-l1-45-pk-s26.md` (23,501 B, `f75a8e25eb03…`)
  - `work-p5-c14-l1-45-pl-s26.md` (20,730 B, `23cf9406677e…`)
  - `work-p5-c14-l1-45-pm-s26.md` (20,808 B, `0692d44f6346…`)
  - `work-p5-c14-l1-45-po-s26.md` (5,916 B, `2998e8c0c9b0…`)
  - `work-p5-c14-l1-45-pq-s26.md` (20,942 B, `be8b1fea8059…`)
  - `work-p5-c14-l1-45-pr-s26.md` (1,810 B, `e0011fdcf7f4…`)
  - `work-p5-c14-l1-45-pt-s26.md` (21,063 B, `3569435b6882…`)
  - `work-p5-c14-l1-45-pu-s26.md` (23,693 B, `031cbc08a66d…`)
  - `work-p5-c14-l1-45-pv-s26.md` (5,916 B, `e1216ef36239…`)
  - `work-p5-c14-l1-45-px-s26.md` (2,603 B, `d5a7350eac02…`)
  - `work-p5-c14-l1-45-py-s26.md` (5,916 B, `34771443fc25…`)
  - `work-p5-c14-l1-45-pz-s26.md` (21,359 B, `a0b406731ee1…`)
  - `work-p5-c14-l1-45-qb-s26.md` (2,603 B, `edf4e2561063…`)
  - `work-p5-c14-l1-45-qc-s26.md` (1,810 B, `c6ef201ba02e…`)
  - `work-p5-c14-l1-45-qd-s26.md` (1,810 B, `328c6bbfc23f…`)
  - `work-p5-c14-l1-45-qf-s26.md` (1,810 B, `a507f2740f98…`)
  - `work-p5-c14-l1-45-qg-s26.md` (21,690 B, `ce8d6e63a347…`)
## 5. Conclusion

`phase5-results/c14-phase4-schema-fixture.json` is **275 LF / 276 logical lines /
9,403 B**, SHA-256 **`8828a0f0326ae7fa656f85246e175e9f58173877761e8126f1dd4a1f50bdefcb`**,
tracked, clean, **NOT NL-terminated** (last byte `}` = 0x7d), pure ASCII, no blank or
trailing-space lines anywhere. **L1-L45** (1,398 B raw slice, pure ASCII) is the
fixture's opening: `criterion: 14`, the plan pointer, the complete
`cli_subcommand_check` (invocation `python memdio-rs/bench/run_repeats.py --help`,
`has_aggregate_subcommand: false`, ten `--` options, verdict PASS), and the start of
the fixtures array — fixture 1 `aggregate_path`
(`phase4-results/mac2/results/short/postfix-parity-mac.json`), five `round_docs`
(`postfix-timing-mac-short-r01.json` … `-r05.json`), `workload: short`,
`n_round_docs: 5`, checks `accuracy.python.status` / `accuracy.rust.status` (both
observed/verdict PASS). All 45 lines are quoted byte-exact above (fresh from the live
file, re-verified row-by-row, 0 mismatches). **0 drift** vs the live source and the
one hundred and forty-six earlier s26 L1-L45 covers; nothing re-executed (no JSON re-validation, no
CLI re-run, no network).

*Read-only. No source, test, evidence, plan, decision, or review file was edited; no
Git mutation; no network; no benchmark, JSON validation, or recorded command
re-executed. Only static reads (`wc -lc`, `sha256sum`, `git ls-files --error-unmatch`,
and an in-memory Python byte-level rescan for non-ASCII / trailing-space / empty /
length over the L1-L45 window) were used.*
