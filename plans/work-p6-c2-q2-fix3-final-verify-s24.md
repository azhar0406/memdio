# P6 C2 Q2 fix3 — independent final verification (s24)

**Task:** read `plans/phase6-c2-q2-memdio-issues-options-fix3-s24.md` (350 lines; its §7 says 349) and
live docs; independently verify ref counts, the 376 B `memdio-issues`, the CRC open item, and the link
parser claims; list drift.

**Mode:** READ-ONLY. No source, plan, tracker, evidence, or Git file was modified; only this report was
written. No benchmark, network, or Git-mutating command. Verification time `2026-12-17T10:17:51Z`;
live HEAD `97c5c8c` (fix3 captured `64fae9b`, an ancestor). The fix3 doc is **APPROVED**
(`plans/review-phase6-c2-q2-memdio-issues-options-fix3-s24.md:3`: all three fix2 RCs MET).

**Method:** re-ran fix3's reproduction commands and read the cited live files; parser
`/tmp/opencode/c2q2fix3/links.py` was re-run read-only (exists, 3,031 B, on-disk source matches the
appendix plus an IO-error path).

---

## 1. Independently verified — still accurate

| Claim (fix3 line) | Independent result this audit | Verdict |
|---|---|---|
| `memdio-issues.md` is **376 B, 4 lines**, tracked, clean at HEAD (`:182`, `:209`, `:269`) | 376 B, 4 lines, sha `dacc93c80d54…`, `git status --porcelain` empty | ✅ |
| Single dated entry + CRC mismatch wording (`:184–189`) | Verbatim match: `## 2026-12-11 (session 4)`, worker `8de604c6`, `memdio decode 35087515` CRC mismatch, `Not a blocker; flagged for a future store-integrity check.` | ✅ |
| CRC item is **open**, not closed (`:191–203`, `:262`) | No closure line in the 4-line tracker; disposition analyses `s23:99–133`, `fix-s24:219–260`, `fix3-s24:256–288` all reproduce the open-item text and ordering rule | ✅ |
| Fix1 "CRC handling not mentioned" claim withdrawn (`:203`) | CRC explicitly present | ✅ |
| `status.md:989` is the 08:13Z append naming this file (`:47–49`) | Line 989 is exactly the 08:13 developer-a7cccead entry for the fix2 doc | ✅ |
| Invalid BRE pipeline explanation (`:111–118`) | `\(` in BRE opens an unmatched group → grep rc 2, not 1 | ✅ (reasoning sound; command not re-run) |
| Parser **0 inbound targets in both scopes, rc 0** (`:131–147`) | Re-ran: `scope=tracked *.md files=2317 inbound_targets=0`; `scope=working-tree files=2318 inbound_targets=0`; `rc=0` | ✅ (result holds; file counts drifted — §2) |
| Positive control finds a real link, rc 1 (`:149–156`) | `LINK_TARGET=decisions.md` → 8 inbound targets (incl. `plans/release-cut-workflow.md:67`), `rc=1` | ✅ (result holds; 8 vs cited 1 — §2) |
| §2 active instruction count **20 lines / 5 files** (`:78`, `:83–85`) | Per-file `git grep -c`: execution-plan 7, docs-consolidation-plan 5, consolidation-dryrun 3, chunk-precheck 3, docs-merge-map 2 → **20 / 5** | ✅ |
| Merge-map "8 refs" is an unverified estimate (`:86–89`) | `plans/phase6-docs-merge-map.md:48` indeed says "update **8** refs … L36, L151, L250, L409" with no shown method | ✅ |
| D-006 archives **superseded** artifacts (`:214`, `:221`) | `decisions.md:44–50`: "9 superseded root artifacts moved (not deleted) to `docs/history/…`; binding/config md files kept in the root" | ✅ |
| Q2 remains user decision; A only recommended (`:10–11`, `:258`) | Fix3 §5.2/§6 and review all state Q2 OPEN, A recommended, no authorisation | ✅ |
| Self-match 0 (`:40`) | `git grep -n memdio-issues -- memdio-issues.md` → 0 | ✅ |

---

## 2. Drift found (all point-in-time, expected and disclosed by fix3 §1)

The counts are **capture-time measurements**, not standing facts (fix3 `:45–57` explicitly predicts
continued drift as `status.md` is append-only). Live values at `2026-12-17T10:17:51Z`:

| Fix3 captured value (`:36–43`, `:143–144`) | Live value now | Cause |
|---|---|---|
| 38 tracked working-tree lines / 15 files | **1,077 lines / 242 files** | Many new s24 review/verify/audit files written since 08:20Z that mention `memdio-issues` (205 filenames contain `s24`), plus the fix3 doc itself (36) and `work-p6-c2-q2-memdio-issues-recheck-s24.md` (37) |
| 33 lines / 14 files (index & HEAD) | **1,077 / 242** | The bulk of the new mentions are committed (index/HEAD now equal working tree) |
| non-Markdown 0 | **11 lines** | New snapshot manifest/JSON files mention it: `source-snapshot-final-s24/manifest.json`, `git-status-porcelain.txt`, nested snapshot manifests |
| whole working tree 866 lines / 213 files | **1,071 / 243** | Same growth |
| parser tracked scope 281 files | **2,317** | concurrent writes; tracked `*.md` grew |
| parser working-tree scope 2,015 files | **2,318** | same |
| positive control `decisions.md` = 1 inbound target | **8** inbound targets | more root docs now link to `decisions.md` (e.g. `release-cut-workflow.md:3/:18/:21/:67`, `phase3-*.md`, `phase4-orchestration-spec.md`); parser still detects the positive signal correctly |
| `status.md` and `plans/phase6-execution-plan.md` modified (`:46`, `:271`) | Only `status.md` is modified now; `phase6-execution-plan.md` is clean (committed) | concurrent work committed the plan file; fix3's "pre-existing modifications" note is now partially stale |

**Grep-check drift (important nuance):** fix3 §3.2 checks 3, 4 and 6 were recorded rc **1** (no match).
Re-run now they return rc **0** — but every match is a *prose/code quotation in docs written after the
08:20Z capture* (e.g. fix3 `:127`, `review-p6-c2-q2-link-check-audit-s24.md:10`,
`work-p6-c2-q2-vote-prep-counts-refresh-s24.md:112` reproducing the BRE example;
`work-p6-c2-q2-link-check-audit-s24.md:105,207` showing `<a href="memdio-issues.md">`). These are not
real links to the tracker; the code-stripping parser correctly still reports **0 inbound targets**.
Check 5 (reference definitions) remains rc 1. This confirms fix3's scope caveat (`:173–176`) — the
literal greps are not link parsers — but its recorded "rc=1 for checks 3/4/6" is now historically stale.

**Tracker copies:** 4 byte-identical copies of the 376 B file exist (`memdio-issues.md` plus three
`source-snapshot-*` copies, all sha `dacc93c80d54…`) — consistent with the pattern noted elsewhere for
snapshot artifacts; fix3 does not claim otherwise.

---

## 3. Conclusion

All substantive, non-count claims in the APPROVED fix3 document verify independently: the 376 B / 4-line
tracker with its open CRC item, the D-006 superseded-only rationale, the 20-active-line / 5-file edit
cost, the "8 refs" estimate caveat, the invalid-BRE explanation, the parser's **0 inbound Markdown
targets in both scopes with working positive control**, and the Q2-OPEN / A-recommended-only gate.
The only drift is in time-sensitive counts and grep exit codes (§2), which fix3 itself labels as
capture-time measurements and predicts will change; none of it invalidates its substantive claims or
its link conclusion. Read-only; no benchmark, mutation, or decision. Q2 remains an open user decision.

---

*Prepared for P6-C2-Q2-FIX3-FINAL-VERIFY (s24). Read-only; no benchmark.*
