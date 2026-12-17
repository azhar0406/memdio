CHANGES_REQUESTED

# Independent verification review: actions C and D (R-now1)

Reviewer: Claude Sonnet 5.5, 2026-12-11 (review run about 12:12Z). Mode: planning-only. I did not
touch remote hosts, credentials, source, benchmarks or git state. I did not use `status.md` as
evidence. Paths below are relative to `.cao-tasks/20261205-phase0-resume/` unless they start with
`plans/` or `decisions.md`.

## Verdicts

| Artifact | Verdict |
|---|---|
| C: `e4-a37-buildtree-md5.md` | **PASS** |
| D (Agent37): `postfix-preflight-a37.txt` | **PASS** (3 non-blocking wording notes) |
| D (Mac): `postfix-preflight-mac.txt` | **CHANGES_REQUESTED** (documentation fixes only; no re-run needed) |

The overall first line is CHANGES_REQUESTED only because of the Mac artifact. Every number I could
check against local ground truth was correct. This verdict does not lift the E6 hold. `decisions.md`
L6-L18 (D-001) still needs a USER ruling and I am not ruling on it.

## What I verified independently (local, read-only)

1. **C: 14/14 MD5s.** I ran `md5 -r` on the 14 paths in the repo. Every value equals the on-host value in
   `e4-a37-buildtree-md5.md` L30-L43, including `.github/workflows/rust.yml` =
   `f93482fbde4ba91d2295b79b3b943a2a` (L48-L49).
2. **C: 14/14 byte sizes.** `stat -f %z` equals the sizes in L30-L43 (8149, 3133, 22666, 726, 36304,
   46191, 13556, 45081, 8107, 12640, 824, 4378, 10226, 1582). This supports the "lossless transfer"
   claim at L45-L46. The macOS version claim (27.2.1, L46) matches `sw_vers` on this machine.
3. **C: frozen/re-frozen split.** L28-L43 list 10 "frozen" plus 4 "re-frozen" rows (`run_bench.py`,
   `rust.yml`, `_loader.py`, `__init__.py`). That is 14 rows, matching L5. The three re-frozen Python
   hashes agree with `postfix-SOURCE_HASHES.txt` L18-L20.
4. **C: provenance.** L53-L54 say HEAD `62096dd` has source unchanged from `6f7ba48`.
   `git diff --name-only 6f7ba48 62096dd` returns only `.gitignore`. `git status --porcelain` shows no
   tracked modifications, so C and D changed no source. `16c6208` exists (2026-12-10 19:18 +0530).
5. **D: 18-row md5 tables.** All 18 md5 values in the Mac summary (L11-L28) and Agent37 summary
   (L9-L26) are identical to each other. They equal `md5 -r` on the local tree for the 13 source paths
   and 5 test paths.
6. **D: wheel hashes.** `shasum -a 256` on `postfix-*-wheel-artifact/*.whl` gives:
   - native Linux cp311 = `1becd96c...67b18d2` (A37 L27)
   - native Mac cp312 = `1b9f8aba...8543fe3` (Mac L29)
   - pure = `48e58543...de83df5` (Mac L29-L30, A37 L28)

   All three match. `.so` sizes inside the wheels are 755536 (Linux) and 673432 (Mac), matching A37
   L29/L136 and Mac L30/L81. The runbook agrees (`e5-preflight-runbook.md` L64, L712).
7. **D: raw gate lines.** Transcript (non-`#`) lines contain 0 `FAIL` and 0 BLOCKED/SKIP in both
   files. Both have 18 `ok md5` lines, 2 `ok sha256` lines (native and pure wheel), and
   `32 passed` (Mac L132 with 2 warnings, A37 L209 with 1 warning). Both end in
   `ALL BOXES GREEN (3.0-3.7)` (Mac L133, A37 L210). Undefined-symbol counts are 77 (Mac L89) and
   78 (A37 L173). They match runbook L347, L605, L713 and L721.
8. **Cross-artifact identity.** Image digest and platform in C (L14-L18: Debian 12, glibc 2.36,
   Python 3.11.2, gVisor 4.19) match A37 L2-L3. Instance ids differ as designed: C `qolohnofwe`
   (C L12), D `azzcys4nbh` (A37 L2, L37). `plans/phase0-risk-register.md` L286-L293 gives the same
   ids and digest.
9. **Timeline.** Times below are UTC. File mtimes (IST) are converted to UTC for comparison.

   | Event | Time (UTC) | Source |
   |---|---|---|
   | D4 commit | 11:00:14 | `git log` |
   | C capture | 11:08:14 | C L24 |
   | Mac run 1 launch | 11:13:52 | Mac L4 |
   | A37 launch | 11:14:56 | A37 L4 |
   | A37 finish | 11:16:33 | A37 L4 |
   | Mac run 2 launch | 11:18:52 | Mac L5 |
   | Mac run 2 finish | 11:20:42 | Mac L6 |

   File mtimes: C 11:09:07, A37 11:17:33, Mac 11:21:06. All are consistent and ordered C then D.
10. **Locale deviation is real and the fix is sound.** On this machine (`LANG=en_IN.UTF-8`) `sort`
    puts `memdio_rs_native` before `memdio_rs-0.1.0.dist-info`. `LC_ALL=C sort` puts the dist-info
    entry first. The runbook compares against the literal `"memdio_rs-0.1.0.dist-info memdio_rs_native "`
    (`e5-preflight-runbook.md` L319 and L574), which is C order. This reproduces Mac L36-L42 exactly.
    The fix keeps the comparison byte-exact against the same expected string, so check strength is
    unchanged.
11. **Secrets.** `grep` for password, bearer, api_key and token finds only `<REDACTED>` placeholders
    (C L58, Mac L47) and a prose mention of "password auth" (Mac L46). No secrets in C, A37 or Mac.

## Findings

### C: `e4-a37-buildtree-md5.md`. PASS. No required changes.
- **Not verifiable by me (no remote access allowed):**
  - the on-host `md5sum` and `stat` output itself;
  - the instance name and status (`qolohnofwe` / `memdio-c-md5-20261211`, L13);
  - the claim that no instance was created or deleted (L13, L88-L92).

  The values are consistent with local ground truth, which is the strongest check available offline.
- **Weakness (minor):** the artifact is a summary table, not the raw on-host `md5sum` transcript. The
  capture script `c-capture-transfer.py` is preserved (L78-L80). A future audit can re-run it but
  cannot diff against raw output. Consider archiving the raw output next time.
- **Not checked:** the supervisor's claim of "3 sampled MD5s reproduced"
  (`HANDOFF-2026-12-11-supervisor-restart.md` row 3). I reproduced all 14, which is a superset.

### D (Agent37): `postfix-preflight-a37.txt`. PASS.
Non-blocking notes:
1. **Gate-count wording.** L6 says "18/18 ok md5 + 3/3 wheel sha256 (raw transcript below)". The
   transcript has only 2 `ok sha256` lines (L134-L135). Possible readings are "3 wheels at staging"
   or "tarball plus 2 wheels"; the tarball check is not in the transcript (L32-L33, L37-L40 describe it
   outside the script). Reword to "2/2 on-host wheel sha256 + tarball sha256 at transfer".
2. **Locale not recorded.** The A37 script uses the same plain `sort` (`e5-preflight-runbook.md` L573).
   It passed, so the host default collation must be C/POSIX. The transcript never prints it. A one-line
   `locale` capture in E6 would remove the doubt.
3. **Noise.** L45-L113 are 69 benign `tar: Ignoring unknown extended header keyword
   'LIBARCHIVE.xattr.com.apple.provenance'` lines from macOS-created tarballs. They are not failures
   and pytest and the other boxes are clean.
4. **Not verifiable:** deletion of `azzcys4nbh` ("404 confirmed", handoff section 5 point 2). It is not
   in this artifact and needs remote access. Likewise whether `qolohnofwe` is still running
   (`plans/phase0-risk-register.md` L309-L310 also says "No" for verified).

### D (Mac): `postfix-preflight-mac.txt`. CHANGES_REQUESTED (documentation only).
Required fixes, none requiring a re-run:
1. **Corrupted host line.** L2 reads `qoneqttesting@[PHONE_1].3`. A redaction filter replaced part of
   the host address with a placeholder, so the artifact is not verbatim and the host is not
   identifiable from it. Restore the real host (or a stable alias such as the Mac Mini name) in the
   header.
2. **Executed script is not reproducible from the repo.** L50-L51 says the on-host script
   `/tmp/e5inbox/preflight-mac.sh` was "verbatim runbook section 4.2 + the documented LC_ALL=C fix".
   The frozen runbook still has plain `sort` at `e5-preflight-runbook.md` L318, and I found no local
   copy of `preflight-mac.sh` or `launcher-mac.sh` in the repo. The as-run command therefore exists
   only as prose. Archive the exact script, or record a diff of the one-line change.
3. **Run 1 evidence is narrative only.** The failure is recorded in the NOTE (L36-L42) and in L4.
   There is no raw run-1 transcript or rc file in the task directory. A sibling reviewer cannot check
   that run 1 failed at 3.1(c) and not elsewhere. Archive it, or state it was not retained.
4. **Imprecise statement.** L2 says "~/memdio untouched". The script runs
   `pip install --quiet numpy scipy soundfile reedsolo fastembed sqliteai-vector pytest` into
   `/Users/qoneqttesting/memdio/.venv` (`e5-preflight-runbook.md` L266; pip notice at Mac L57-L58).
   That venv is under `~/memdio`, and it can add packages. Narrow the claim to "git checkout
   untouched" and note that the venv is shared.
5. **Gate-count wording.** L8 repeats the "3/3 wheel sha256" claim. The transcript has 2 `ok sha256`
   lines (L79-L80). Same fix as A37 note 1. The tarball hash is stated at L43-L45 as "verified
   identical on-host" but is not in the transcript.

What is correct and does not need to change: all 18 md5 rows, both wheel hashes, `.so` size, 77
symbols, 32 passed, rc 0, the run-2 times, and the explanation of the locale failure.

## Interaction with the E6 hold
- D-001 (`decisions.md` L6-L18) is still open: (a) accept run 2 with `LC_ALL=C`, or (b) re-verify
  without the locale change. My finding 10 supports (a) technically: the content set is correct and
  the comparison is as strict as before. I make no ruling.
- Whichever option the USER picks, fixes 1-5 above should be done first, because the E6 plans and
  `plans/phase1-gate-execution.md` L41 cite these artifacts as the baseline.
- `plans/phase0-risk-register.md` L64 already proposes putting `LC_ALL=C` into the runbook. That would
  close fix 2 for future runs.

## Could not verify
- Anything on a remote host: raw on-host md5/stat, instance states, deletion of `azzcys4nbh`, the
  Mac SSH transfer, the staged tarball sha256 `b5e5dfcf...4cd364` (it appears only in the two
  artifact headers, Mac L44 and A37 L33).
- Run-1 raw output and the as-run scripts (not in the repo).
- `mac_ssh.py`, `mac_scp.py`, `pull_mac_file.py`, `a37.py` helper contents. I did not audit them; I
  only grepped C and D artifacts and the two transfer helpers for secrets.
- Rest of `HANDOFF-2026-12-11-supervisor-restart.md`: I read section 4 and sections 5-6. Its section 6
  point 5 says `backlog.md` and `decisions.md` do not exist; both now exist at the repo root, so
  that line is stale. This does not affect these artifacts.
