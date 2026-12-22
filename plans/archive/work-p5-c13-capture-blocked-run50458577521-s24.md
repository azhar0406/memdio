# P5 C13 — capture BLOCKED (run 50458577521), Stage A complete, Stage B credential-blocked

**Task:** C13 CI evidence capture/monitor (Phase 5 gate); retriggered run `50458577521`, `Parity` workflow, approved SHA `788ce2c4`, branch `phase5-parity`.
**Executed:** 2026-12-19T07:13Z–07:22Z UTC, unauthenticated public GitHub API (no credential in environment). Per recipe `plans/work-p5-c13-capture-recipe-s24.md` §1/§4/§6/§7 and acceptance FIX3 `plans/work-p5-c13-capture-acceptance-fix3-s24.md`.

## Run state (observed)
- Run `50458577521` attempt `1` · `completed` / `success` · event `push` · head `788ce2c4bcb543b22ade3d06d7262cb0febc92bd` · `phase5-parity` · `.github/workflows/parity.yml`.
- First poll (07:19:14Z) already showed completed/success with **16/16 jobs completed/success**, all bound to run/attempt/SHA.
- Stage A machine checks: **19/19 pass** — fix3 §1.2 cardinality (total_count==len(jobs)==16, single page, no rel=next, page/per_page=1/100, 16 unique int ids, bytes-sha bound), canonical 16-cell name set, step contract (substantive steps success; red leg success only in `ubuntu-latest py3.11 rust=0`, skipped in 15; failure-upload skipped ×16; results/log upload success ×16), workflow-at-SHA contract match (job id `parity`, matrix, uploads, artifact name patterns, `retention-days: 7`), artifact listing = exactly 16 `junit-*` bound to this run, zero `parity-failure-*`.
- Latest-run selection: globally newest Parity run on branch (sorted created_at,id desc) IS this run; no older-fallback used.

## Public-only accessibility probe (task question answered)
- Raw job log `GET /repos/azhar0406/memdio/actions/jobs/155692650777/logs` → **HTTP 403** `"Must have admin rights to Repository."` → NOT accessible unauthenticated.
- Artifact archive `GET /repos/azhar0406/memdio/actions/artifacts/17297651924/zip` → **HTTP 401** `"Requires authentication"` → NOT accessible unauthenticated.
- Error bodies preserved (see hashes below). Earlier `curl -f` attempts discarded non-2xx bodies; documented in `requests.jsonl`.

## Disposition (fail closed)
- **Stage B BLOCKED. Missing credential: an approved read-only GitHub Actions `read` token** (`GITHUB_TOKEN`/`GH_TOKEN` unset, `gh` absent). No substitution of artifact contents or concatenated pytest logs for raw logs (recipe §1).
- **Nothing published**: `phase5-results/ci/50458577521/`, `phase5-results/c13-parity-ci-run.json`, `phase5-results/c13-parity-ci-run.txt` remain absent (verified no-clobber). Public-only capture was (a) not authorized by any approved decision record and (b) is technically impossible for logs/archives per the probe.
- Evidence retained in **`phase5-results/ci/.staging-50458577521/`** (34 files): raw responses + headers (redacted), selection.json, matrix-jobs.json + page-meta, polling log/manifest, probes, checks, requests.jsonl, response-sha256.json (9/9 recomputed matches), secret scan clean, capture-status.json.
- Retention: artifacts `expires_at` 2026-12-26T07:15:02Z–07:18:45Z (7-day). **Stage B must finish before 2026-12-26T07:15:02Z.** 90-day evidence-policy gap remains open; this capture does not resolve it.
- Unauth rate budget honored: rl_remaining 44→32 across capture; /rate_limit preserved.
- Next step: with an approved Actions:read token, execute Stage B (16 archive downloads + 16 `/actions/jobs/<id>/logs`) into the same staging dir before the expiry deadline, then run §6 gates and atomic publish per §7.

## Evidence file hashes (SHA-256 of exact saved bytes)
| Path | SHA-256 | Size |
|---|---|---|
| `phase5-results/ci/.staging-50458577521/environment.json` | 528114b15206d94657884339fb7be34e14eb0bb2a3ec677e6b9828cd18d4e2fb | 1197 B |
| `phase5-results/ci/.staging-50458577521/selection.json` | e0c922d574889aadb246f19ad956a5e83bc0d00fd3f003b55f8743ed2cd75958 | 867 B |
| `phase5-results/ci/.staging-50458577521/matrix-jobs.json` | e1e874377a2463d96a2694bb728ce54b0ed39ab21bee63fce66d1fb9389c3024 | 86760 B |
| `phase5-results/ci/.staging-50458577521/matrix-jobs.page-meta.json` | c3586b336635a631eec5f1a3747f48a6005225f29649b881f67fb1a5e97fe1ad | 578 B |
| `phase5-results/ci/.staging-50458577521/requests.jsonl` | 8f0774ec38d6153f5f8dfae15236f845887b3aff3c6df8be32007886e0f0dc08 | 3760 B |
| `phase5-results/ci/.staging-50458577521/response-sha256.json` | 0eceabc716f3604e300f6c6e5645b759137ce9ae7624d2c0f079afe1ba0840fd | 3119 B |
| `phase5-results/ci/.staging-50458577521/capture-status.json` | 12e474e50f55e8898a56ac8b48d6d1c68cb8bec0e737f1da6db96ec78a044040 | 3101 B |
| `phase5-results/ci/.staging-50458577521/raw/rate-limit.json` | 47a72777046150cdcc205cd94906228a4a3ea69433127682e3c13107e78f0feb | 681 B |
| `phase5-results/ci/.staging-50458577521/raw/runs-page.json` | 44ec247a4d9baafc2226ecc93e9301806c006608a1d761fb85faaa26e295b2d6 | 499091 B |
| `phase5-results/ci/.staging-50458577521/raw/artifacts-page.json` | bb76b96e86d4fc1f61ef59a4592fecc46f58cd4dc62651f0cd6e1d333f659460 | 13845 B |
| `phase5-results/ci/.staging-50458577521/raw/workflow-at-sha-parity.yml` | 1f46e54350659e919f4e705b18b1c1a29f529953b1b71f77625be0934dfdffbb | 8744 B |
| `phase5-results/ci/.staging-50458577521/checks/stageA-checks.json` | cf36b3834a6185f6fef88fc80d839aea0f9a72f3a2ef85b372bd1a1d7575d846 | 1962 B |
| `phase5-results/ci/.staging-50458577521/checks/workflow-contract.json` | 306b86be7f52c42e3b69c914e1eea00ee25b0680f0b49eee4c1018411d4d9670 | 875 B |
| `phase5-results/ci/.staging-50458577521/checks/secret-scan.json` | c468a16a608c5c3dbd07fdd83ce3ed4c4eef3ab1f646ab867ffdfc54952b111e | 107 B |
| `phase5-results/ci/.staging-50458577521/probe/job-log-probe-155692650777.err-body` | 6ca691454865d888a2d353fa7d2c98835508affb11cf428992e1bd3115f995a4 | 190 B |
| `phase5-results/ci/.staging-50458577521/probe/artifact-probe-17297651924.err-body` | b7dbd173f33b19650f61b1c528737e2037cf768d90076fdfce5d32541765e29e | 120 B |
| `phase5-results/ci/.staging-50458577521/polling/poll-log.txt` | bf2f61fd02f3b3a354ccaec6db446a5390e3b3ca064c1253005e64c86251b345 | 150 B |
| `phase5-results/ci/.staging-50458577521/supplemental/run-jobs-50458577521.json` | e1e874377a2463d96a2694bb728ce54b0ed39ab21bee63fce66d1fb9389c3024 | 86760 B |
| `phase5-results/ci/.staging-50458577521/supplemental/run-object-poll.json` | 0e6b3c1a1f5fd154ea5de39a3f078a2213ef08188e508b76f464cd7dcb2c04e1 | 13770 B |

Full detail: `phase5-results/ci/.staging-50458577521/` (`capture-status.json`, `response-sha256.json`, `checks/stageA-checks.json`).
