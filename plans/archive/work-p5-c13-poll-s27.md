# P5 C13 — CI parity status poll (session 27)

**Task:** read-only check of GitHub Actions parity workflow status and classify unblock options.
**Mode:** READ-ONLY — no remote mutation, no git mutation, no credential use.
**Capture:** 2026-12-17 **14:05Z** · branch `phase5-parity` · HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb`

## 1. GitHub CLI availability

**Result:** FAILED — gh CLI not available on this host.

**Command attempted:** `gh run list --workflow parity.yml -L 20`

**Exact error:**
```
/bin/bash: line 1: gh: command not found
Exit code: 127
```

**Interpretation:** The GitHub CLI is not installed, not authenticated, or not available in the PATH. No retry attempted as per instructions.

## 2. Unblock options classification (from work-p5-c13-unblock-options-s26.md)

Based on the concrete options table in section 3 of the source document, the authority class for each option is:

| # | Option | Authority Class |
|---|--------|-----------------|
| **O1** | Wait for macOS backlog to drain, execute approved acceptance chain | **worker-executable** (polling: read-only GET; final execution also needs O3) |
| **O2** | Cancel stale queued runs so newest Parity run reaches head of queue | **USER-ONLY** (mutating remote call; write access + authorization decision) |
| **O3** | Grant the read-only Actions credential (A8) | **USER-ONLY** (credential creation/delivery is secret-handling act; requires separately approved credential) |
| **O4** | workflow_dispatch a fresh Parity run at approved SHA | **USER-ONLY** (write scope + A1 SHA-approval decision) |
| **O5** | Self-hosted macOS runner to escape hosted backlog | **USER-ONLY** approval (runner registration is repo/infra write; editing matrix changes claimed target) |
| **O6** | Recorded exception instead of green CI | **USER-ONLY** (exception reserved for criterion 13 and C4 gate language) |

**Summary:**
- **Worker-executable:** O1 only
- **User-only:** O2, O3, O4, O5, O6 (5 options)

## 3. Live state (from source, verified read-only)

| Probe | Result @ 13:57:22Z |
|---|---|
| Run `50034004995` | `status=queued`, `conclusion=null`, `updated == created == 10:41:32Z` — no scheduling movement in 3 h 16 m; attempt 1; event `push`; sha `e1b9066` |
| Its jobs | 16 total: 8 completed/success (runners "GitHub Actions 10000015xx") + 8 queued with no runner assigned — unchanged from the 10:41 and 13:15 snapshots |
| Repo-wide queue | `status=queued` total_count = 50 runs, including three consecutive pushes (e1b9066 10:41:32, e97064c 10:39:50, f206b1b 10:36:51 — two runs per push: parity.yml + rust.yml) |
| Anonymous rate | 49/60 after reset 13:55:53Z |

## 4. Compliance

Commands used: `git remote -v`, `git config`, `curl` GETs on api.github.com (runs, jobs, queue, rate_limit; ≤ 6 requests, no writes), `sed`/`grep`/`awk` reads of cited files, `python3` JSON field extraction. No git mutation/fetch, no credential used, no benchmark.
