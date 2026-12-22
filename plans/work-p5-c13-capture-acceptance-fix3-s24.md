# P5 C13 capture acceptance, FIX3 (session 24)

**Task:** resolve the two required changes in
`plans/review-work-p5-c13-capture-acceptance-fix2-s24.md` (CHANGES_REQUESTED) on
`plans/work-p5-c13-capture-acceptance-fix2-s24.md`: correct the RC1 cardinality
predicate and remove cross-origin credential forwarding.

**Mode:** READ-ONLY. No workflow, source, evidence, or plan edit; no credential
use; no GitHub/CI query or dispatch; no Git mutation; no tests; no benchmark.
Only this fix file was written.

**Capture:** 2026-12-17T10:36Z · branch `phase5-parity` ·
HEAD `2f3bebbad5f9fc2877848d064a3a177c08becbc0` · Debian GNU/Linux 12, x86_64.
This file supersedes `plans/work-p5-c13-capture-acceptance-fix2-s24.md` where
they differ: specifically its §1 fail-closed cardinality sentence and its §2.3
authenticated-redirect paragraph. All other fix2 sections/acceptance rules stand
(attempt-specific raw page as sole authoritative `matrix-jobs.json`, exact
un-reserialized bytes/headers/page metadata, run-level `/jobs` supplemental only,
checkout/workflow gates, request budget, JUnit rules, hard stops).

---

## 0. Review required changes → disposition

| Review RC | Required outcome | Where addressed | Status |
|---|---|---|---|
| **RC1** | Correct the chained cardinality predicate to explicitly require `total_count == len(jobs) == 16`, 16 unique job IDs, and a single complete raw page; stop on every other cardinality or pagination state; keep attempt-specific raw page as sole authoritative `matrix-jobs.json` | §1.2–§1.4 | **Addressed** |
| **RC2** | Remove cross-origin credential forwarding: never re-send the Actions credential/`Authorization` header on any cross-origin redirect, including allowlisted GitHub destinations; follow only trusted HTTPS redirects without credentials; preserve signed-URL redaction; fail closed if a protected request cannot complete safely | §2.2–§2.5 | **Addressed** |

**Withdrawn from fix2:**

- fix2 §1's chained cardinality comparison. It is not a valid fail-closed
  predicate: for a consistent 15-job response (`total_count == len(jobs) == 15`)
  the middle comparison is false, so the stop condition would not fire. Replaced
  by the explicit conjunction in §1.2.
- The permission in fix2 §2.3 to re-send the `Authorization` header to an
  allowlisted GitHub origin after a cross-origin redirect. Replaced by an
  unconditional cross-origin credential strip in §2.2.

**Rationale note (no acceptance rule change):** fix2's sentence that the attempt
endpoint is "the only jobs endpoint that returns `run_attempt` per job" is not
relied on here. Retained raw **run-level** `/actions/runs/<RUN_ID>/jobs`
responses in `/tmp/opencode/c13post/jobs-*.json` (9 files) also carry
`run_attempt` per job (each has 1 job with `run_attempt: 1` and `total_count`
3/12/16). The attempt endpoint remains the sole authoritative source for
`matrix-jobs.json` because it is explicitly bound to the selected
`<ATTEMPT>` and avoids rerun/attempt ambiguity — not because run-level
lacks `run_attempt`. The acceptance rule is unchanged.

---

## 1. RC1 — authoritative raw attempt-jobs response and exact cardinality gate

### 1.1 Sole authoritative source (unchanged from fix2)

- The single authoritative jobs response is
  `GET /actions/runs/<RUN_ID>/attempts/<ATTEMPT>/jobs?per_page=100` for the
  selected attempt. `matrix-jobs.json` is the **exact saved response bytes of
  that endpoint's single page containing the 16 jobs**, with no reserialization
  (no pretty-printing, key reordering, or `json.loads` → `json.dumps`), saved
  alongside `matrix-jobs.headers` (redacted) and
  `matrix-jobs.page-meta.json` (per-page/request metadata: `url`, `page`,
  `per_page`, `total_count`, `Link` header, HTTP status, SHA-256 of the exact
  saved bytes).
- The run-level `/actions/runs/<RUN_ID>/jobs` response, if fetched, is **not**
  evidence: store it only as `supplemental/run-jobs-<RUN_ID>.json`; it never
  substitutes for `matrix-jobs.json`.
- `c13-parity-ci-run.json` records `run_id`, `run_attempt` (from the attempt
  endpoint), `head_sha`, per-page hashes, and artifact/job ids; it is derived
  only from saved bytes, never from the run-level endpoint.
- **No assembly, no partial acceptance:** do not assemble a complete page from
  multiple responses, a subset of rows, cached fragments, or reserialized JSON.
  If the one raw page cannot be accepted exactly as saved, stop and capture no
  `matrix-jobs.json` acceptance.

### 1.2 Exact cardinality and completeness predicate (replaces fix2's chained comparison)

The raw attempt-jobs page is accepted **only if all of the following hold
together**:

1. HTTP response status is `200` and the exact saved body bytes decode as one
   complete UTF-8 JSON object (no truncation, trailing garbage, or decode error).
2. `total_count` is present, is an integer (not bool/string/float), and
   **`total_count == 16`**.
3. `jobs` is present and is a list with **`len(jobs) == 16`**.
4. The response is from **page 1** (`page == 1` / no `page` parameter, default 1)
   with **`per_page=100`** requested and returned (and the saved page metadata
   records those exact request values and URL).
5. All 16 jobs have an integer `id`; **the set of job IDs has 16 distinct
   values** (`len({job["id"] for job in jobs}) == 16`).
6. The response is a **single complete raw page**: there is no pagination
   continuation. A missing `Link` header is accepted only in this exact
   complete-one-page state. If `Link` is present, it must be well-formed and
   contain **no `rel="next"`** and no link indicating another page; any
   `rel="next"` (or any other additional page / incomplete set) is a hard stop.
   Any Link URL must parse, use HTTPS, and target the same repository/endpoint;
   malformed, looped, cross-endpoint, or untrusted next/other-page links stop.
7. `matrix-jobs.page-meta.json` matches the exact saved request/response:
   `page == 1`, `per_page == 100`, `total_count == 16`, the recorded SHA-256
   equals `sha256(matrix-jobs.json)`, and the saved headers are the redacted
   headers from that same response.

Equivalently, the fail-closed check is an explicit conjunction, not a chained
comparison:

```python
def accept_attempt_jobs_page(obj, page_meta, raw_bytes):
    # Hard stop on any failure; never repair/assemble/serialize.
    if not isinstance(obj, dict):
        raise StopCapture("response is not a JSON object")
    total = obj.get("total_count")
    jobs = obj.get("jobs")
    if type(total) is not int or total != 16:
        raise StopCapture(f"total_count must be 16, got {total!r}")
    if not isinstance(jobs, list) or len(jobs) != 16:
        raise StopCapture(f"jobs length must be 16, got {len(jobs) if isinstance(jobs, list) else type(jobs).__name__}")
    if total != len(jobs) or total != 16:
        raise StopCapture("total_count/len(jobs) cardinality mismatch")
    ids = [j.get("id") for j in jobs if isinstance(j, dict)]
    if len(ids) != 16 or any(type(i) is not int for i in ids):
        raise StopCapture("every job must have an integer id")
    if len(set(ids)) != 16:
        raise StopCapture("duplicate job ids in page")
    if page_meta.get("page") != 1 or page_meta.get("per_page") != 100:
        raise StopCapture("must be page 1 with per_page=100")
    if page_meta.get("total_count") != 16:
        raise StopCapture("page metadata total_count mismatch")
    if has_next_link(page_meta.get("link")):
        raise StopCapture("pagination next link present; page is not a complete single page")
    if page_meta.get("sha256") != hashlib.sha256(raw_bytes).hexdigest():
        raise StopCapture("saved-bytes SHA-256 mismatch")
    # Also require HTTP 200, complete JSON decode, and no extra/missing page markers.
    return True
```

### 1.3 Every other state is a hard stop

Stop capture and do not accept `matrix-jobs.json` (and do not substitute the
run-level endpoint or construct a synthetic complete page) for **any** of:

- `total_count` missing, non-integer, `< 16`, `> 16`, or otherwise `!= 16`;
- `len(jobs) != 16` (`0`, `3`, `15`, `17`, etc.), including the consistent
  15-job case that the withdrawn chained comparison would have accepted;
- `total_count != len(jobs)`;
- duplicate job IDs, missing/non-integer job IDs, malformed job entries, or a
  critical field missing from a job;
- a non-200 status, incomplete/truncated JSON, decode error, trailing bytes,
  response larger than the requested page (`per_page=100`), or any content
  truncation;
- any pagination state other than the single complete page: present
  `rel="next"`, a Link header indicating additional pages, a request/page not 1,
  a different `per_page`, an incomplete set, or page metadata inconsistent with
  the exact saved bytes;
- an attempt mismatch (`run_attempt` of jobs/response not equal to the selected
  `<ATTEMPT>`), wrong `run_id`, or wrong repository/endpoint in the response or
  Link URLs;
- hash/header/page-meta mismatch or any attempt to reserialize/reassemble.

On any stop: record the reason and the applicable raw/redacted response metadata
without accepting it as evidence, do not write a partial `matrix-jobs.json` as
accepted, and fail closed.

---

## 2. RC2 — authenticated redirects: no cross-origin credential forwarding

### 2.1 Credential scope (unchanged principle)

The GitHub Actions credential (`Authorization` header) is used only for the
original API requests to **`https://api.github.com`** (the exact origin:
`https` + host `api.github.com` + default port 443). It is never attached to
artifact/log downloads, browser URLs, signed URLs, or any other origin. The
credential is not logged or saved in any header/manifest/log.

### 2.2 Cross-origin rule (replaces fix2 §2.3)

- **Never re-send the Actions credential or `Authorization` header on any
  cross-origin redirect — including allowlisted GitHub destinations**
  (`github.com`, `*.githubusercontent.com`, or any other host), signed
  object-storage hosts, or any host whose origin differs in scheme, host, or
  port from the request that carried the credential. There is no allowlisted
  destination that is permitted to receive the credential on a redirect.
- Redirects must be followed **manually** (disable automatic library redirect
  forwarding that could replay headers): inspect each `Location`, resolve it
  against the current URL, and apply the checks in §2.3 before issuing the next
  request.
- **Follow redirects without credentials:** strip `Authorization` (and any other
  credential-bearing header) on **every** redirect hop, whether same-origin or
  cross-origin, and never reattach it later in that request chain even if the
  chain returns to `api.github.com`. The credential is sent only on the original
  direct API request to `https://api.github.com`, never on a redirect target.
- A protected request that cannot complete safely without forwarding credentials
  must **fail closed** (stop capture; do not retry with the credential on the
  redirect target; do not downgrade to HTTP; do not follow an untrusted host).

### 2.3 Trusted redirect allowlist and safety checks

Follow a redirect only when **all** of these hold:

1. The current response is a redirect with a single well-formed `Location`
   (no missing/multiple ambiguous locations, no loop, hop count within a bounded
   limit such as 5; loop/limit exhaustion stops).
2. The resolved URL uses **HTTPS** (reject `http:`, `file:`, `data:`, `ftp:`,
   `javascript:`, and other schemes), has no embedded userinfo/credentials in
   the URL, and has a valid host.
3. The destination is on the trusted HTTPS allowlist:
   - exact `https://api.github.com`;
   - exact `https://github.com`;
   - proper subdomains of `.githubusercontent.com` (not a lookalike suffix);
   - the configured signed object-storage hosts used by GitHub artifact/log
     downloads.
   Any host not on this explicit allowlist, any non-HTTPS scheme, any origin
   mismatch not explicitly trusted, or any unparseable/relative-unsafe target is
   a **hard stop**.
4. Cross-origin redirects are followed **without** the `Authorization` header
   (per §2.2). The response is accepted only if the redirected URL itself
   succeeds as intended; if the redirect target is an API endpoint that requires
   authentication, it will not receive the credential, and the capture fails
   closed rather than retrying with credentials.

### 2.4 Signed-URL redaction (preserved)

- Redirect targets for artifact/log downloads can carry signed query tokens
  (e.g., `?token=...`, signature/expiry parameters). Every saved header, page
  metadata file, manifest, and log **redacts those query parameters/tokens**
  (record only the scheme/host/path with a redaction marker, never the signed
  query string or token value).
- The saved archive/log **bytes** are preserved; the signed URL itself is not
  stored. Redaction must not alter the hashed response/artifact bytes or the
  recorded SHA-256 of the saved bytes.
- Error/stop records use the same redaction; never print or persist the
  credential or signed token.

### 2.5 Fail-closed stop states for redirects/downloads

Stop capture (without writing accepted evidence) on any of:

- a redirect with a non-HTTPS or untrusted destination, malformed/missing
  `Location`, embedded userinfo, loop, or hop-limit overflow;
- any attempt by a protected request to require the credential across an origin
  boundary, or any response after a credential-stripped redirect that indicates
  authentication is required;
- a download redirect that cannot be completed over trusted HTTPS without
  credentials;
- any saved metadata/log/header missing required redaction or containing a raw
  credential/signed token;
- any mismatch between saved response bytes and their recorded hash/metadata.

The independent recheck (§2.4 of fix2), request budget (§3.1 of fix2), JUnit
rules (§3.2 of fix2), and all other hard stops remain in force. Stage B remains
blocked on the separately authorized `Actions: read` credential and the open
90-day retention policy gap; no credential use or CI action was performed in
this fix.

---

## 3. Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-capture-acceptance-fix3-s24.md` | This fix (new; only write) |
| `plans/work-p5-c13-capture-acceptance-fix2-s24.md`, `plans/review-work-p5-c13-capture-acceptance-fix2-s24.md`, `plans/work-p5-c13-capture-acceptance-fix-s24.md`, `/tmp/opencode/c13post/jobs-*.json` | Read only |

Read-only; no workflow/source/evidence/plan edit, no credential use, no CI
dispatch/query, no Git mutation, no tests, no benchmark.
