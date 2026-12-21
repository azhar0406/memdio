# Review — P7-3 user-decision file synchronization (s40)

**Verdict: CHANGES_REQUESTED**  
**Review date (UTC):** 2026-12-20 · **Developer reviewed:** 49142bfb  
**Work reviewed:** `NEEDS_USER.md`  
**Authority:** APPROVED Phase 7 plan, chunk P7-3

Read-only review except for this file. The rewrite passes the Phase 6 factual checks, stale-blocker grep, complete
U1–U10 census and secret-handling review. It also passes strict links, diff-check, and owner-scope checks. One narrow
Phase 7 sentence requires correction: P7-4 is a blocked local commit, not census/list-only work; P7-5's full
untracked census may run now, and only its deletions are U9-blocked.

## 1. Artifact identity and Phase 6 facts PASS

At **20:20:17Z**, independent evidence was:

```text
SHA-256 fbbc7d15e109407124612c56f6eb33b5f0575b2f08f5639f722fad483e0deb5c
NEEDS_USER.md: 30 lines, 2028 bytes, mtime 2026-12-20 20:08:44.993662888 +0000
Git status: ?? NEEDS_USER.md (expected pre-existing untracked P7-3 owner file)
```

The following statements are independently true:

- HEAD = `8b052b28375a1addfd6e1c9c9285cd720d6ca7d4`, and `origin/phase6-archive` equals the same commit.
- Phase 6 is complete; C5 acceptance is MET under vote **v1797793091 A** with review r3 APPROVED; all C6 streams
  were approved as summarized in the approved Phase 7 transition evidence.
- The absolute strict gate is green: at 20:20:17Z it scanned 7,631 Markdown files and returned
  `OK=556 WARN=0 FAIL=0`, rc **0**.
- The old C5-execution-blocked, C6-decision-blocked, four-dirty-file, and “go C5” recommendations are removed.

The exact required stale-claim command produced no matches and returned expected no-match rc **1**:

```text
rg -n "C5.*BLOCKED|C6: blocked" NEEDS_USER.md
exit=1
```

The new line saying those earlier claims were removed does not match that blocker pattern and is not a stale claim.

## 2. Complete U1–U10 menu and U6/U7 compliance PASS

`rg -c '^- U' NEEDS_USER.md` returned **10**. Comparison against `plans/phase6-user-gated-items.md:9-18` confirms that
each row preserves the correct identifier and a one-line user-only reason:

| Row | Meaning retained |
|---|---|
| U1 | push to origin requires publishing authorization |
| U2 | each main merge/fast-forward promotion needs explicit instruction |
| U3 | annotated release-tag push is user-only |
| U4 | GitHub Release publication needs a new go |
| U5 | PyPI publication needs explicit approval |
| U6 / N1 | secret-like evidence redaction scope is a user decision |
| U7 / N2 | the intended rewritten mac-rerun-record requires human intent reconciliation |
| U8 / N3 | local README/status/evidence commit needs approved scope |
| U9 | legacy docs/gate/archive deletion is gated; archive is the default |
| U10 | Agent37 deletion and stalled-worker lifecycle actions are user-only |

The file contains no secret values, tokens, credentials, redaction patterns, or protected Agent37 instance ID.
Its U6/U7 wording describes the decisions without reproducing sensitive material. The recommendation asks for named
authorizations only and does not itself authorize any action.

## 3. Required correction — P7-4/P7-5 executable status

`NEEDS_USER.md:13` says:

> “P7-4 (local unpushed commit) needs U8 scope approval; P7-5 (delete legacy docs) needs U9. Both stay
> census/list-only until then.”

That does not accurately describe the approved chunks:

- **P7-4** is a local unpushed **commit** of `decisions.md`, `status.md`, and the master evidence index. It remains
  **BLOCKED** on U8-shaped scope approval; it has no census/list-only execution mode. Push remains separately U1.
- **P7-5** is a timestamped census of every untracked `git status --porcelain` `??` entry, with deletion,
  retain/review, concurrent-owner, and out-of-scope classifications. Its **census/list work is executable now**.
  Only deletion is U9-blocked. The chunk is untracked/scratch cleanup, not solely legacy-document deletion.

**Required text fix:** preserve P7-4 as blocked pending U8 scope approval, and distinguish P7-5's now-executable
census from its U9-blocked deletion. Suitable wording is:

> “P7-4 stays blocked pending U8 scope approval and remains unpushed (U1). P7-5's full untracked census/list may run
> now; every deletion remains blocked on U9.”

The Phase 6 section and U1–U10 rows need no correction.

## 4. Scope, links, and hygiene PASS

The only file edited by this P7-3 stream is its declared owner, `NEEDS_USER.md`. It remains untracked as planned;
no tracked source/docs file was modified. Concurrent P7-1/P7-2 plans, tools, reports, and independent review files
belong to separate streams and are not P7-3 edits. No commit, push, tag, release, deletion, secret, or remote action
was performed or authorized.

Independent commands at **20:20:17Z**:

```text
python3 scripts/check_relative_links.py --root . --strict
Scanned 7631 Markdown files, 556 relative link(s).
OK=556  WARN=0  FAIL=0
strict_gate_exit=0

git diff --check
diff_check_exit=0
```

`git diff --check` also returned rc **0** at 20:18:48Z and 20:19:46Z. A `memdio search` attempt for this review
returned `database is locked`; the review continued using direct repository evidence, and no memory result was
relied upon.

## 5. Independent evidence ledger

| Probe | UTC | rc | Result |
|---|---|---:|---|
| NEEDS_USER SHA/stat | 20:20:17Z | 0 | `fbbc7d15…`, 2,028 B, 20:08:44Z |
| stale blocker grep | 20:20:17Z | 1 (no match) | required empty output |
| U-row census | 20:20:17Z | 0 | exactly 10 |
| U1–U10 semantic comparison | 20:18–20:20Z | 0 | IDs/reasons complete; no sensitive content |
| HEAD/origin | 20:19:46Z | 0 | both `8b052b2` |
| P7-4/P7-5 scope comparison | 20:18–20:20Z | 0 | one inaccurate sentence identified |
| strict link gate | 20:20:17Z | 0 | 7,631 files; OK=556 WARN=0 FAIL=0 |
| `git diff --check` | 20:18:48Z–20:20:17Z | 0 | clean |

## Final decision

**CHANGES_REQUESTED**, narrowly. Correct only the P7-4/P7-5 sentence: P7-4 is a U8-blocked local commit, P7-5's
full untracked census may execute now, and deletion remains U9-blocked. All other requested content, security,
scope, and gate checks pass. No new vote or user-only action is needed to make this correction.
