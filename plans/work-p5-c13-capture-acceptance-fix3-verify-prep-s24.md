# P5 C13 capture-acceptance fix3 — reviewer check prep (s24)

**Task:** read `plans/review-work-p5-c13-capture-acceptance-fix2-s24.md` (15 lines,
**CHANGES_REQUESTED**, 2 RCs) and prepare exact **read-only checks** for the reviewer:
(1) the `==` cardinality predicate, (2) no cross-origin credential forwarding.

**Mode:** READ-ONLY preparation. Only this prep file was written. No source, plan, evidence,
workflow, credential, CI dispatch, Git mutation, test, build or benchmark. The two checks are
**textual** (they inspect the fix3 document's contract language); no GitHub/API call is needed or
authorized. Prep time `2026-12-17T10:36:05Z`, prep HEAD `2f3bebb` (branch `phase5-parity` drifts —
re-anchor at review time).

**Object to verify:** `plans/work-p5-c13-capture-acceptance-fix2-s24.md` (137 lines) is the document
under review. **Update during prep:** `plans/work-p5-c13-capture-acceptance-fix3-s24.md` appeared
**concurrently at 10:36Z** (265 lines, desired path) after this prep began — initially it was absent.
A read-only spot-check against that on-disk fix3 is recorded in §5 below; the reviewer must still
re-run the checks against the final fix3 bytes at review time.

---

## 0. The two defects to be fixed (exact source lines)

| RC | Defect in fix2 | Exact location |
|---|---|---|
| **RC1 — cardinality predicate** | Stop condition is the chained comparison `total_count != len(jobs) != 16`. In Python `a != b != c` means `a!=b and b!=c`; it does **not** reject a consistent wrong-size response. The governing review requires the positive predicate. | `work-p5-c13-capture-acceptance-fix2-s24.md:32–34` |
| **RC2 — cross-origin credential forwarding** | `:70–72` says the credential is attached "**only**" to `api.github.com` and "never forwarded to a different origin", but then permits `Authorization` to be "**re-sent only if the destination is an allowlisted GitHub origin**" — a cross-origin re-send that weakens the governing review's explicit security requirement. | `work-p5-c13-capture-acceptance-fix2-s24.md:66–74` (esp. `:70–72`) |

**Governing requirement (must be satisfied):** `review-c13-capture-acceptance-fix-s24.md:8` —
"For authenticated redirects, allow only trusted HTTPS destinations and ensure the Actions
credential is **never forwarded to a different origin**; signed redirect URLs must remain redacted."

**Correct predecessor value to restore:** the inherited fix's step 6 already states the positive
form `total_count == len(jobs) == 16` (`plans/work-p5-c13-capture-acceptance-fix-s24.md:101–104`).
The reviewer's RC1 is essentially "restore that exact equality and make it fail-closed."

---

## 1. CHECK 1 — cardinality predicate (`==`), fail-closed cardinality

**Demonstrate why the defect matters** (read-only, run from repo root; truth table):

```bash
python3 - <<'PY'
for total_count, n_jobs in [(16,16),(15,15),(16,15),(15,16),(14,14),(17,17)]:
    chained  = (total_count != n_jobs != 16)        # fix2 defective form
    required = not (total_count == n_jobs == 16)    # required stop predicate
    print(f"total_count={total_count}, len(jobs)={n_jobs}: "
          f"chained_stop={chained}, required_stop={required}")
PY
```

**Expected output** (reproduced this prep):

```text
total_count=16, len(jobs)=16: chained_stop=False, required_stop=False
total_count=15, len(jobs)=15: chained_stop=False, required_stop=True   <-- defect: not stopped
total_count=16, len(jobs)=15: chained_stop=True,  required_stop=True
total_count=15, len(jobs)=16: chained_stop=False, required_stop=True   <-- defect: not stopped
total_count=14, len(jobs)=14: chained_stop=False, required_stop=True   <-- defect: not stopped
total_count=17, len(jobs)=17: chained_stop=False, required_stop=True   <-- defect: not stopped
```

So the chained form silently accepts consistent 15/14/17-job responses; it must be replaced.

**Textual checks to run on fix3** (replace `<FIX3>` with the actual fix3 path):

```bash
FIX3=plans/work-p5-c13-capture-acceptance-fix3-s24.md

# (a) the defective chained predicate must be ABSENT:
grep -nE 'total_count[[:space:]]*!=[^!]*!=[^[:digit:]]*16' "$FIX3"    # expect NO lines

# (b) the positive predicate must be PRESENT (allow line breaks between operands):
grep -nE 'total_count[[:space:]]*==[[:space:]]*len\(jobs\)[[:space:]]*==[[:space:]]*16' "$FIX3"  # expect >=1
# if written across lines, also inspect the fail-closed paragraph:
grep -nE 'total_count|len\(jobs\)|== 16|16 unique|unique job id|complete raw page' "$FIX3"
```

**Pass criteria for CHECK 1 (all required):**
1. The exact positive condition `total_count == len(jobs) == 16` is stated explicitly (not as a
   chained `!=`, not merely implied).
2. It is paired with **16 unique job IDs** and a **single complete raw page** requirement; any
   other cardinality or pagination state explicitly **stops** (fail closed).
3. `Link: rel="next"` on the authoritative jobs response → stop (no assembling a page from parts,
   no reserializing a subset) — consistent with review `:7` and fix `:32–34`.
4. The attempt-specific raw page remains the **sole** authoritative `matrix-jobs.json`; the
   run-level `/jobs` response stays supplemental (preserve fix2 §1).
5. No chained `!=` survives anywhere in the cardinality rule (grep (a) empty).

---

## 2. CHECK 2 — no cross-origin credential forwarding

**Textual checks to run on fix3:**

```bash
FIX3=plans/work-p5-c13-capture-acceptance-fix3-s24.md

# (a) any "re-send / forwarded / forwarded again to ... GitHub origin" permission must be ABSENT:
grep -niE 're-?sent|forward(ed|ing)?|attach(ed)? only' "$FIX3"

# (b) an explicit never-re-send / drop-on-cross-origin rule must be PRESENT:
grep -niE 'never (re-?send|forward)|drop .*Authorization|without credentials|no credential' "$FIX3"

# (c) trusted-HTTPS-only redirect rule and signed-URL redaction must remain:
grep -niE 'trusted HTTPS|allowlist|redact|signed' "$FIX3"

# (d) fail-closed if a protected request cannot complete safely:
grep -niE 'fail closed|stop' "$FIX3"
```

**Pass criteria for CHECK 2 (all required):**
1. **No allowance** for re-sending the `Authorization`/Actions credential on **any** cross-origin
   redirect — including destinations that are "allowlisted GitHub origins". The specific phrase
   from fix2 `:72` ("re-sent only if the destination is an allowlisted GitHub origin") must be
   removed or explicitly negated.
2. Explicit statement that on a cross-origin redirect the `Authorization` header is **dropped and
   never re-sent**; redirects are followed only to trusted HTTPS destinations **without
   credentials**.
3. A clear distinction between the **API credential** (never leaves `api.github.com`) and **signed
   URL query authorization** (may be used only at its exact trusted redirect target and must remain
   redacted).
4. Signed redirect URLs (query tokens) remain redacted in every saved header, manifest and log;
   only the archive/log bytes are saved, never the signed URL (preserve fix2 `:73–74`).
5. **Fail closed** if a protected request cannot complete safely without credentials — do not
   downgrade to an unauthenticated fetch that changes provenance, and do not publish partial
   evidence.

---

## 3. CHECK 3 — preservation of what fix2 already got right (regression guard)

Both RCs say the verified parts of fix2 stand (`review-work-p5-c13-capture-acceptance-fix2-s24.md:13`).
Confirm fix3 does not regress them (textual spot-check):

```bash
FIX3=plans/work-p5-c13-capture-acceptance-fix3-s24.md
grep -nE 'attempts/<ATTEMPT>/jobs|matrix-jobs.json|supplemental|run-level|reserializ|no-clobber' "$FIX3"
```

**Pass:** attempt-specific endpoint still sole `matrix-jobs.json` source; run-level `/jobs` still
supplemental; no reserialization; request-budget (`N = 34 + S + R`) and JUnit algorithm (fix2 §3)
unchanged; authorization gate and safe probe still present.

---

## 4. Reviewer workflow and pass/fail summary

1. Confirm fix3 path exists; record its HEAD/status and capture time (fix3 is not present at prep).
2. Run CHECK 1 (truth table + greps). Fail if any consistent wrong-size row is still accepted, if
   `==` predicate absent, if unique-id/single-page requirement dropped, or if authoritative source
   changed.
3. Run CHECK 2 (greps). Fail if any cross-origin re-send allowance survives, if no explicit
   never-forward/drop rule, if signed-URL redaction removed, or if no fail-closed clause.
4. Run CHECK 3 (regression guard). Fail if verified fix2 content regressed.
5. Only if all three pass can fix3 be accepted for these two RCs; then it must still undergo the
   independent acceptance A1–A14 before any capture.

| RC | Pass requires | Fail if |
|---|---|---|
| 1 | Explicit `total_count == len(jobs) == 16` + 16 unique ids + single complete raw page + stop on all other states; no chained `!=`; authoritative source unchanged | Chained `!=` remains; positive predicate missing; wrong-size response accepted; pagination assembled; source changed |
| 2 | No credential on cross-origin redirects; explicit drop/never-forward; signed-URL redaction; fail closed | "re-sent to allowlisted GitHub origin" retained; no drop rule; signed URL saved; unauthenticated fallback allowed |

**Prep result:** both defects confirmed in fix2 at the cited lines, the chained-comparison truth
table reproduced, and the governing security requirement located. The checks above are ready to
apply. Read-only; no GitHub call, credential, dispatch, reaggregation, test, build, or mutation.

---

## 5. Live spot-check against concurrently-created fix3 (read-only, this prep)

At `~10:36Z` the expected fix3 file appeared at
`plans/work-p5-c13-capture-acceptance-fix3-s24.md` (265 lines). Spot-check results (textual only):

- **CHECK 1 — PASS on fix3:** the defective chained predicate is **absent** (grep (a) returned no
  lines). Fix3 §1.2 (`:78–101`) states the positive predicate explicitly — `total_count == 16`
  (`:84`), `len(jobs) == 16` (`:85`), 16 distinct integer job ids (`:89–90`), single complete raw
  page with no `rel="next"` (`:91–97`) — and supplies a fail-closed `accept_attempt_jobs_page()`
  function whose conjunction `total != len(jobs) or total != 16` stops (`:106–134`). §1.1 keeps the
  attempt-specific raw page as sole `matrix-jobs.json` and `/jobs` supplemental (`:54–67`). All
  CHECK 1 pass criteria are met.
- **CHECK 2 — PASS on fix3:** the "re-sent only if the destination is an allowlisted GitHub origin"
  permission is **removed** (no affirmative cross-origin re-send allowance found). Fix3 §2.2
  (`:175–194`) states "**Never re-send the Actions credential or `Authorization` header on any
  cross-origin redirect — including allowlisted GitHub destinations**" (`:177–182`), requires
  manual redirect following and stripping `Authorization` on **every** hop (`:183–191`), and fail
  closed if a protected request cannot complete safely (`:192–194`). §2.3 trusted-HTTPS allowlist
  and §2.4 signed-URL redaction are preserved. All CHECK 2 pass criteria are met.
- **CHECK 3 — PASS:** §0 keeps fix2's verified content (attempt-specific source, budget, JUnit),
  and the disposition table (`:23–28`) marks both RCs "Addressed".

**Caveat:** this is a prep-time spot-check of on-disk bytes at 10:36Z; fix3 may still change. The
reviewer must re-run §1–§4 against the final fix3 and confirm it is in the state to be reviewed
(and independently check §1.3/§1.4 hard stops and §2.5 stop states, which this spot-check did not
exhaustively read). No pass is claimed for any future version.

---

*Prepared for P5-C13-CAPTURE-ACCEPTANCE-FIX3-VERIFY-PREP (s24). Read-only; no benchmark.*
