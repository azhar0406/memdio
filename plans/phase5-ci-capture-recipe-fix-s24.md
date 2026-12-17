# Phase 5 criterion-13 CI capture recipe — corrected (s24)

**Status:** Read-only recipe; not run. No workflow files edited and no CI run triggered.  
**Review addressed:** `plans/review-phase5-ci-capture-recipe-s24.md` (CHANGES_REQUESTED).  
**Source:** `plans/phase5-ci-capture-recipe.md`, `.github/workflows/parity.yml`, `plans/phase5-ci-evidence-plan.md`, and `plans/work-p5-rerun-checklist-s23.md`.

## Correct workflow identity, job/step names, and artifacts

The workflow file is `.github/workflows/parity.yml`; its single job **id** is `parity` (workflow line 28), not `parity-python`, `parity-rust`, or `gate-red-leg`. It expands to 16 matrix job instances. The displayed job name is exactly:

```text
${{ matrix.os }} py${{ matrix.python-version }} rust=${{ matrix.rust }}
```

The expected names are `ubuntu-latest py3.11 rust=0` through the full product of OS `{ubuntu-latest, macos-latest}`, Python `{3.11, 3.12, 3.13, 3.14}`, and rust `{0, 1}`: exactly 16 unique names. The red-leg is a conditional step in the `parity` job's `ubuntu-latest / 3.11 / rust=0` instance, not a separate job or matrix cell.

Exact relevant step display names from the workflow are:

| Workflow step name | Scope/meaning |
|---|---|
| `Set up Python` | Matrix Python setup |
| `Set up Rust` | Toolchain setup |
| `Install dependencies` | Installs Python/test dependencies |
| `Verify Python interpreter matches matrix` | `python-guard` step id |
| `Build wheel` | Native extension wheel build |
| `Install wheel` | Installs built wheel |
| `Golden vector check` | Golden parity check |
| `Rust byte parity (cargo test --locked --test byte_parity)` | Rust byte parity check |
| `Parity pytest` | Matrix Python parity test command |
| `Native-required gate (red leg)` | Conditional no-native negative control and native-present positive control |
| `Upload artifacts on failure` | `if: failure()`, artifact `parity-failure-<os>-py<version>-rust<mode>` |
| `Upload test results and logs` | `if: always()`, artifact `junit-<os>-py<version>-rust<mode>` |

The two upload steps currently set `retention-days: 7` (`parity.yml` lines 199–218). This is the actual retention; artifacts may expire before capture. The evidence plan's 90-day retention expectation remains an **open policy/workflow gap** and this recipe does not change it. A missing/expired artifact is a capture failure, not permission to fabricate or substitute evidence.

## Exact evidence filenames and retention layout

The evidence-of-record JSON name is exactly **`phase5-results/c13-parity-ci-run.json`**. It must remain pure UTF-8 JSON; do not prepend a text header. The required metadata header is a separate adjacent sidecar named exactly **`phase5-results/c13-parity-ci-run.txt`**, beginning with the exact capture command(s), tool versions, host OS, and UTC capture time. JSON `_meta` may repeat these fields but does not replace the sidecar. The evidence plan also names the exact raw job-list artifact **`phase5-results/ci/<run-id>/matrix-jobs.json`**; preserve the unmodified jobs-endpoint response at that path.

Downloaded CI artifacts/logs belong under the evidence-plan run directory **`phase5-results/ci/<run-id>/`**, where `<run-id>` is the selected numeric GitHub Actions run id. Create it only if absent; never merge into or overwrite an existing run directory. Preserve the downloaded artifacts' exact archive names and extracted contents:

```text
phase5-results/ci/<run-id>/junit-<os>-py<version>-rust<mode>/...
phase5-results/ci/<run-id>/parity-failure-<os>-py<version>-rust<mode>/...
```

For each matrix instance, also write the evidence-plan's normalized log file, with the exact filename:

```text
phase5-results/ci/<run-id>/<job>.log
```

Here `<job>` is the exact displayed matrix job name, preserving spaces and `=`; append `.log` (for example `ubuntu-latest py3.11 rust=0.log`). It is a capture transcript/concatenation of that instance's retained `pytest-logs/*` artifact files, prefixed with each original relative path; preserve original files unchanged alongside it. The JSON `artifact_inventory` must list each exact artifact name, archive/extracted paths, original filenames, log path, and SHA-256. A successful job is not expected to have a `parity-failure-*` artifact because that upload is conditional; however, all 16 `junit-*` artifacts from `Upload test results and logs` are required. Missing/expired `junit-*` blocks capture before JSON/sidecar publication; do not invent a log or mark missing expected evidence as satisfied.

## Capture procedure (future use; read-only API only)

This procedure is deliberately not run as part of this read-only correction. It uses unauthenticated GitHub REST GETs and Python's standard library; no `gh`, `jq`, token, push, commit, or workflow edit. It requires `curl`, `python3`, and `unzip`. It selects the latest completed run among the first **100** results; if the endpoint reports more than 100 runs, stop rather than claim the page is complete or infer that an unseen run is older. A run is accepted only if it is on `phase5-parity`, conclusion `success`, and all 16 jobs passed with exact expected names.

**Evidence caveat:** the fixed JSON and sidecar paths are single-run record names. Before any authorized capture, confirm both are absent; do not overwrite them. If either exists, stop and obtain a separately approved archive/versioning disposition rather than silently choosing a different “exact” filename. Likewise, the run-specific CI directory must not exist.

```bash
#!/usr/bin/env bash
set -euo pipefail
cd /home/node/work/memdio

OWNER_REPO='azhar0406/memdio'
WORKFLOW='parity.yml'
BRANCH='phase5-parity'
API='https://api.github.com'
PAGE_SIZE=100
HDR_ACCEPT='Accept: application/vnd.github+json'
HDR_UA='User-Agent: memdio-c13-capture'
OUT_JSON='phase5-results/c13-parity-ci-run.json'
OUT_HEADER='phase5-results/c13-parity-ci-run.txt'
TMP="$(mktemp -d /tmp/opencode/c13-capture.XXXXXX)"
mkdir -p phase5-results
test ! -e "$OUT_JSON" || { echo "STOP: evidence exists: $OUT_JSON" >&2; exit 1; }
test ! -e "$OUT_HEADER" || { echo "STOP: evidence exists: $OUT_HEADER" >&2; exit 1; }

# Preflight dependencies before making API requests or writing evidence.
for bin in curl python3 unzip; do
  command -v "$bin" >/dev/null 2>&1 || { echo "STOP: required executable missing: $bin" >&2; exit 1; }
done
PY_VERSION="$(python3 --version 2>&1)" || { echo 'STOP: python3 --version failed' >&2; exit 1; }
CURL_VERSION="$(curl --version 2>&1 | sed -n '1p')" || { echo 'STOP: curl --version failed' >&2; exit 1; }
UNZIP_VERSION="$(unzip -v 2>&1 | sed -n '1p')" || { echo 'STOP: unzip --version probe failed' >&2; exit 1; }
HOST_OS="$(uname -a)" || { echo 'STOP: uname failed' >&2; exit 1; }
CAPTURE_UTC="$(date -u +%Y-%m-%dT%H:%M:%SZ)" || { echo 'STOP: UTC clock query failed' >&2; exit 1; }

# GET 1: rate-limit budget. A successful capture needs rate_limit, runs, jobs,
# artifact-list requests, and at least 16 artifact archive downloads.
curl -sS -f --max-time 20 -H "$HDR_ACCEPT" -H "$HDR_UA" \
  "$API/rate_limit" -o "$TMP/rate-limit.json"
python3 - "$TMP/rate-limit.json" <<'PY'
import datetime, json, sys
with open(sys.argv[1], encoding='utf-8') as stream:
    doc = json.load(stream)
core = doc.get('resources', {}).get('core', {})
remaining, reset = core.get('remaining'), core.get('reset')
if type(remaining) is not int or type(reset) not in (int, float):
    raise SystemExit('FAIL: malformed rate-limit JSON')
print(f'rate limit: {remaining} remaining; reset {datetime.datetime.fromtimestamp(reset, datetime.timezone.utc).isoformat()}')
if remaining < 20:
    raise SystemExit('FAIL: capture needs at least 20 remaining unauthenticated GETs (including 16 junit archives)')
PY

# GET 2: list workflow runs. per_page=100 is a hard selection bound.
RUNS_URL="$API/repos/$OWNER_REPO/actions/workflows/$WORKFLOW/runs?branch=$BRANCH&per_page=$PAGE_SIZE"
curl -sS -f --max-time 30 -H "$HDR_ACCEPT" -H "$HDR_UA" "$RUNS_URL" -o "$TMP/runs.json"
python3 - "$TMP/runs.json" "$BRANCH" "$TMP/selected-run.json" <<'PY'
import json, sys
path, branch, out = sys.argv[1:]
with open(path, encoding='utf-8') as stream:
    doc = json.load(stream)
if not isinstance(doc, dict) or not isinstance(doc.get('workflow_runs'), list):
    raise SystemExit(f"FAIL: malformed runs response: {doc.get('message', doc) if isinstance(doc, dict) else type(doc).__name__}")
runs = doc['workflow_runs']
total = doc.get('total_count')
if type(total) is not int or total < len(runs) or len(runs) > 100:
    raise SystemExit('FAIL: malformed runs total_count/page')
if total > 100:
    raise SystemExit('FAIL: more than 100 matching runs; pagination is not implemented, cannot prove latest')
completed = [r for r in runs if isinstance(r, dict) and r.get('status') == 'completed']
if not completed:
    raise SystemExit('FAIL: no completed run on selected branch')
completed.sort(key=lambda r: (r.get('created_at') or '', r.get('id') or 0), reverse=True)
run = completed[0]
if run.get('head_branch') != branch or run.get('conclusion') != 'success':
    raise SystemExit(f"FAIL: latest completed run {run.get('id')} branch={run.get('head_branch')} conclusion={run.get('conclusion')}")
selection = {'total_count': total, 'returned_count': len(runs), 'completed_count': len(completed),
             'selected_run_id': run.get('id'), 'selection_rule': 'latest completed by (created_at,id) descending'}
with open(out, 'x', encoding='utf-8') as stream:
    json.dump({'selection': selection, 'run': run}, stream, indent=2, sort_keys=True)
    stream.write('\n')
print(f"selected run {run.get('id')} at {run.get('created_at')}")
PY
RUN_ID="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["selection"]["selected_run_id"])' "$TMP/selected-run.json")"
[[ "$RUN_ID" =~ ^[0-9]+$ ]] || { echo 'STOP: invalid run id' >&2; exit 1; }
CI_DIR="phase5-results/ci/$RUN_ID"
test ! -e "$CI_DIR" || { echo "STOP: run evidence directory exists: $CI_DIR" >&2; exit 1; }

# GET 3: all job instances for workflow job id `parity`.
JOBS_URL="$API/repos/$OWNER_REPO/actions/runs/$RUN_ID/jobs?per_page=$PAGE_SIZE"
curl -sS -f --max-time 30 -H "$HDR_ACCEPT" -H "$HDR_UA" "$JOBS_URL" -o "$TMP/jobs.json"
python3 - "$TMP/jobs.json" "$TMP/selected-run.json" "$TMP/job-validation.json" <<'PY'
import itertools, json, re, sys
with open(sys.argv[1], encoding='utf-8') as stream: doc = json.load(stream)
with open(sys.argv[2], encoding='utf-8') as stream: selected = json.load(stream)
jobs = doc.get('jobs') if isinstance(doc, dict) else None
total = doc.get('total_count') if isinstance(doc, dict) else None
if not isinstance(jobs, list) or type(total) is not int or total != len(jobs) or total > 100:
    raise SystemExit('FAIL: malformed or truncated jobs response')
expected = sorted(f'{os} py{py} rust={rust}' for os,py,rust in itertools.product(
    ['ubuntu-latest','macos-latest'], ['3.11','3.12','3.13','3.14'], ['0','1']))
names = [j.get('name') for j in jobs if isinstance(j, dict)]
pattern = re.compile(r'^(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]$')
names_ok = len(jobs) == 16 and len(names) == 16 and len(set(names)) == 16 and sorted(names) == expected and all(pattern.fullmatch(n or '') for n in names)
jobs_success = len(jobs) == 16 and all(j.get('status') == 'completed' and j.get('conclusion') == 'success' for j in jobs)
selected_run_ok = selected['run'].get('conclusion') == 'success'
result = {'workflow_job_id': 'parity', 'job_count': len(jobs), 'all_jobs_success': jobs_success,
          'matrix_names_ok': names_ok, 'expected_names': expected, 'observed_names': sorted(names),
          'run_conclusion_ok': selected_run_ok}
with open(sys.argv[3], 'x', encoding='utf-8') as stream:
    json.dump(result, stream, indent=2, sort_keys=True); stream.write('\n')
if not all([jobs_success, names_ok, selected_run_ok]):
    raise SystemExit(f'FAIL: job validation: {result}')
print('PASS: job id parity; 16/16 matrix instances completed successfully and names match')
PY

# GET 4: enumerate this run's uploaded artifacts (7-day retention may have expired).
ARTIFACTS_URL="$API/repos/$OWNER_REPO/actions/runs/$RUN_ID/artifacts?per_page=100"
curl -sS -f --max-time 30 -H "$HDR_ACCEPT" -H "$HDR_UA" "$ARTIFACTS_URL" -o "$TMP/artifacts.json"
python3 - "$TMP/artifacts.json" "$TMP/artifact-list.json" <<'PY'
import json, sys
with open(sys.argv[1], encoding='utf-8') as stream: doc = json.load(stream)
items = doc.get('artifacts') if isinstance(doc, dict) else None
total = doc.get('total_count') if isinstance(doc, dict) else None
if not isinstance(items, list) or type(total) is not int or total != len(items) or total > 100:
    raise SystemExit('FAIL: malformed/truncated artifact inventory')
import itertools, re
expected_junit={f'junit-{os}-py{py}-rust{rust}' for os,py,rust in itertools.product(
    ['ubuntu-latest','macos-latest'], ['3.11','3.12','3.13','3.14'], ['0','1'])}
names=[a.get('name') if isinstance(a,dict) else None for a in items]
pattern=re.compile(r'^(junit|parity-failure)-(ubuntu-latest|macos-latest)-py3\.(11|12|13|14)-rust[01]$')
if any(not isinstance(name,str) or not pattern.fullmatch(name) for name in names):
    raise SystemExit('FAIL: unexpected artifact name in API response')
if len(names)!=len(set(names)) or not expected_junit.issubset(set(names)):
    raise SystemExit(f'FAIL: missing/duplicate junit artifacts; missing={sorted(expected_junit-set(names))}')
if any(a.get('expired') is True for a in items):
    raise SystemExit('FAIL: an expected artifact has expired')
with open(sys.argv[2], 'x', encoding='utf-8') as stream:
    json.dump(doc, stream, indent=2, sort_keys=True); stream.write('\n')
print(f'artifacts returned={len(items)}')
PY

# Download and extract each artifact into a fresh, non-overwriting per-run directory.
mkdir "$CI_DIR"
cp "$TMP/jobs.json" "$CI_DIR/matrix-jobs.json"
python3 - "$TMP/artifact-list.json" "$TMP/artifact-downloads.tsv" <<'PY'
import json, sys
with open(sys.argv[1], encoding='utf-8') as stream: doc=json.load(stream)
with open(sys.argv[2], 'x', encoding='utf-8') as stream:
    for artifact in sorted(doc['artifacts'], key=lambda a:a['name']):
        # TSV fields are constrained by the GitHub artifact name/API format; reject unsafe names.
        name=artifact['name']
        if any(c in name for c in '\t\r\n/\\') or not name.startswith(('junit-','parity-failure-')):
            raise SystemExit(f'unsafe artifact name: {name!r}')
        stream.write(f"{artifact['id']}\t{name}\t{artifact['archive_download_url']}\n")
PY
while IFS=$'\t' read -r ARTIFACT_ID ARTIFACT_NAME ARTIFACT_URL; do
  [[ "$ARTIFACT_ID" =~ ^[0-9]+$ ]] || { echo 'STOP: malformed artifact id' >&2; exit 1; }
  [[ "$ARTIFACT_URL" == "$API/"* ]] || { echo 'STOP: unexpected artifact URL host' >&2; exit 1; }
  mkdir "$CI_DIR/$ARTIFACT_NAME"
  curl -sS -f -L --max-time 60 -H "$HDR_ACCEPT" -H "$HDR_UA" \
    "$ARTIFACT_URL" -o "$TMP/$ARTIFACT_ID.zip"
  mkdir -p "$CI_DIR/_archives"
  cp "$TMP/$ARTIFACT_ID.zip" "$CI_DIR/_archives/$ARTIFACT_NAME.zip"
  unzip -n -q "$TMP/$ARTIFACT_ID.zip" -d "$CI_DIR/$ARTIFACT_NAME"
done < "$TMP/artifact-downloads.tsv"

# Build normalized per-instance .log files from unmodified pytest-logs artifacts.
# Preserve raw junit/parity-failure artifact directories as downloaded above.
python3 - "$CI_DIR" "$TMP/jobs.json" <<'PY'
import hashlib, json, os, re, sys
from pathlib import Path
root=Path(sys.argv[1]); jobs=json.load(open(sys.argv[2], encoding='utf-8'))['jobs']
artifacts=[p for p in root.iterdir() if p.is_dir() and p.name != '_archives']
inventory=[]
for artifact in sorted(artifacts):
    aid={'name': artifact.name, 'files': []}
    for f in sorted(artifact.rglob('*')):
        if f.is_file():
            aid['files'].append({'path':str(f.relative_to(root)), 'size':f.stat().st_size,
                                 'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
    archive=root/'_archives'/(artifact.name+'.zip')
    if not archive.is_file(): raise SystemExit(f'missing preserved archive: {archive}')
    aid['archive_path']=str(archive.relative_to(root))
    aid['archive_sha256']=hashlib.sha256(archive.read_bytes()).hexdigest()
    inventory.append(aid)
for job in jobs:
    name=job['name']
    if not re.fullmatch(r'(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]', name):
        raise SystemExit(f'bad job name: {name!r}')
    normalized=name+'.log'
    out=root/normalized
    if out.exists(): raise SystemExit(f'refusing to overwrite {out}')
    matching=[]
    # Both artifact families, if present, map to exactly this displayed matrix instance.
    suffix=name.replace(' py','-py').replace(' rust=','-rust').replace('=','')
    for art in artifacts:
        if art.name.endswith(suffix):
            matching.extend(p for p in art.rglob('*') if p.is_file() and ('pytest-logs' in p.parts or p.suffix == '.log'))
    junit_name='junit-'+suffix
    junit=[art for art in artifacts if art.name == junit_name]
    if len(junit)!=1 or not matching:
            raise SystemExit(f'missing/duplicate junit artifact or no retained logs for {name}: junit={len(junit)} logs={len(matching)}')
    with out.open('x', encoding='utf-8') as dst:
        for f in sorted(set(matching)):
            dst.write(f'===== {f.relative_to(root)} =====\n')
            dst.write(f.read_text(encoding='utf-8', errors='replace'))
            if not f.read_bytes().endswith(b'\n'): dst.write('\n')
    inventory.append({'job':name, 'normalized_log':str(out.relative_to(root)),
                      'normalized_log_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),
                      'source_log_paths':[str(p.relative_to(root)) for p in sorted(set(matching))]})
with (root/'artifact-inventory.json').open('x', encoding='utf-8') as stream:
    json.dump(inventory, stream, indent=2, sort_keys=True); stream.write('\n')
PY

# Step 5: create pure JSON evidence, with metadata sidecar. JSON parse and matrix
# validation are derived again here; Step 4's success alone is not trusted.
python3 - "$TMP/runs.json" "$TMP/selected-run.json" "$TMP/jobs.json" \
  "$TMP/artifact-list.json" "$CI_DIR/artifact-inventory.json" \
  "$OUT_JSON" "$OUT_HEADER" "$OWNER_REPO" "$WORKFLOW" "$BRANCH" \
  "$PY_VERSION" "$CURL_VERSION" "$UNZIP_VERSION" "$HOST_OS" "$CAPTURE_UTC" \
  "$RUNS_URL" "$JOBS_URL" "$ARTIFACTS_URL" <<'PY'
import hashlib, itertools, json, re, sys
from pathlib import Path
(runs_p, selected_p, jobs_p, artifacts_p, inventory_p, json_out, header_out,
 repo, workflow, branch, py_version, curl_version, unzip_version, host, captured,
 runs_url, jobs_url, artifacts_url) = sys.argv[1:]
for name in (json_out, header_out):
    if Path(name).exists(): raise SystemExit(f'refusing to overwrite {name}')
def load(path):
    with open(path, encoding='utf-8') as stream: return json.load(stream)
runs=load(runs_p); selected=load(selected_p); jobs_doc=load(jobs_p)
artifact_doc=load(artifacts_p); inventory=load(inventory_p)
run=selected['run']; jobs=jobs_doc['jobs']
expected=sorted(f'{os} py{py} rust={rust}' for os,py,rust in itertools.product(
    ['ubuntu-latest','macos-latest'], ['3.11','3.12','3.13','3.14'], ['0','1']))
names=[j.get('name') for j in jobs]
matrix_names_ok=(len(jobs)==16 and len(names)==16 and len(set(names))==16 and sorted(names)==expected
    and all(re.fullmatch(r'(ubuntu-latest|macos-latest) py3\.(11|12|13|14) rust=[01]', n or '') for n in names))
all_jobs_success=(len(jobs)==16 and all(j.get('status')=='completed' and j.get('conclusion')=='success' for j in jobs))
run_ok=(run.get('head_branch')==branch and run.get('status')=='completed' and run.get('conclusion')=='success')
if not (matrix_names_ok and all_jobs_success and run_ok):
    raise SystemExit('FAIL: recomputed run/job/matrix validation did not pass')
selected_id=selected['selection'].get('selected_run_id')
if selected_id != run.get('id'): raise SystemExit('FAIL: selected run id mismatch')
expected_artifacts={f'junit-{os}-py{py}-rust{rust}' for os,py,rust in itertools.product(
    ['ubuntu-latest','macos-latest'], ['3.11','3.12','3.13','3.14'], ['0','1'])}
artifact_names={a.get('name') for a in artifact_doc.get('artifacts',[]) if isinstance(a,dict)}
if not expected_artifacts.issubset(artifact_names): raise SystemExit('FAIL: incomplete required junit artifact set')
normalized_logs={item.get('normalized_log') for item in inventory if isinstance(item,dict) and item.get('job')}
expected_logs={name+'.log' for name in expected}
if normalized_logs != expected_logs: raise SystemExit('FAIL: normalized per-job log set incomplete or unexpected')
evidence={'_meta': {'purpose':'Phase 5 criterion 13: parity.yml matrix green on every claimed target',
    'captured_at_utc':captured, 'repo':repo, 'workflow_file':workflow, 'workflow_job_id':'parity',
    'branch':branch, 'host_os':host, 'tool_versions':{'python3':py_version,'curl':curl_version,'unzip':unzip_version},
    'auth_mode':'unauthenticated', 'page_size':100,
    'commands':{'runs':f'GET {runs_url}', 'jobs':f'GET {jobs_url}', 'artifacts':f'GET {artifacts_url}'}},
    'selection':selected['selection'], 'run':run, 'jobs':jobs,
    'expected_matrix_names':expected, 'observed_matrix_names':sorted(names),
    'artifact_inventory':inventory, 'artifact_api_total':artifact_doc['total_count'],
    'matrix_jobs_file':f'phase5-results/ci/{selected_id}/matrix-jobs.json',
    'validation':{'run_conclusion_ok':run_ok,'all_jobs_success':all_jobs_success,
                  'job_count':len(jobs),'matrix_names_ok':matrix_names_ok,
                  'artifact_inventory_recorded':True}}
# Validate what will be written, not only the in-memory object.
encoded=json.dumps(evidence, ensure_ascii=False, indent=2, sort_keys=True)+'\n'
parsed=json.loads(encoded)
assert parsed['validation']['matrix_names_ok'] is True and len(parsed['jobs'])==16
with open(json_out,'x',encoding='utf-8') as stream: stream.write(encoded)
sidecar=(f'Exact command: curl -sS -f --max-time 30 -H "Accept: application/vnd.github+json" -H "User-Agent: memdio-c13-capture" "{runs_url}"; '
         f'curl -sS -f --max-time 30 -H "Accept: application/vnd.github+json" -H "User-Agent: memdio-c13-capture" "{jobs_url}"; '
         f'curl -sS -f --max-time 30 -H "Accept: application/vnd.github+json" -H "User-Agent: memdio-c13-capture" "{artifacts_url}"; '
         f'curl -sS -f -L --max-time 60 -H "Accept: application/vnd.github+json" -H "User-Agent: memdio-c13-capture" "$ARTIFACT_URL" -o "$TMP/$ARTIFACT_ID.zip"; '
         f'unzip -n -q "$TMP/$ARTIFACT_ID.zip" -d "$CI_DIR/$ARTIFACT_NAME"\n'
         f'Tool versions: {py_version}; {curl_version}; {unzip_version}\n'
         f'Host OS: {host}\nUTC timestamp: {captured}\n'
         f'JSON evidence: {json_out}\nCI artifact directory: {Path(inventory_p).parent}\n')
with open(header_out,'x',encoding='utf-8') as stream: stream.write(sidecar)
print(f'wrote {json_out} and {header_out}')
PY

# Step 6: parse the actual JSON file and enforce every acceptance predicate.
python3 - "$OUT_JSON" "$OUT_HEADER" "$CI_DIR" <<'PY'
import json, sys
from pathlib import Path
with open(sys.argv[1], encoding='utf-8') as stream: d=json.load(stream)
with open(sys.argv[2], encoding='utf-8') as stream: header=stream.read()
v=d['validation']; jobs=d['jobs']
assert len(jobs)==16 and v['job_count']==16
assert v['run_conclusion_ok'] is True and v['all_jobs_success'] is True and v['matrix_names_ok'] is True
assert v['artifact_inventory_recorded'] is True
assert len({a['name'] for a in d['artifact_inventory'] if 'name' in a}) >= 16
assert all(line in header for line in ('Exact command:', 'Tool versions:', 'Host OS:', 'UTC timestamp:'))
assert Path(sys.argv[3]).is_dir() and (Path(sys.argv[3])/'artifact-inventory.json').is_file()
assert (Path(sys.argv[3])/'matrix-jobs.json').is_file()
raw_jobs=json.load(open(Path(sys.argv[3])/'matrix-jobs.json', encoding='utf-8'))
assert isinstance(raw_jobs.get('jobs'), list) and len(raw_jobs['jobs'])==16
print(f"EVIDENCE OK: run {d['selection']['selected_run_id']} JSON parsed; 16 jobs and sidecar verified")
PY
```

### Capture gates and explicit failure outcomes

| Step | Exact operation/identity | Pass condition; otherwise stop |
|---|---|---|
| 0 | Dependency/version preflight and `GET /rate_limit` | All tools exist and version commands return text; valid JSON and at least 4 unauthenticated requests remain. |
| 1 | `GET /repos/azhar0406/memdio/actions/workflows/parity.yml/runs?branch=phase5-parity&per_page=100` | Valid JSON; returned count agrees with `total_count`; no more than 100 matching runs; page is sufficient to select latest completed. |
| 2 | Select latest completed run by `(created_at,id)` descending | Branch is exactly `phase5-parity`; run is completed and successful. The old `49016910869` failed run is a historical observation, not evidence for a later run. |
| 3 | `GET /actions/runs/<run-id>/jobs?per_page=100` | Exactly 16 unique completed-success jobs; each name matches and set equals expected matrix. Job id is `parity`. |
| 4 | `GET /actions/runs/<run-id>/artifacts?per_page=100`, download archives | Valid complete artifact listing; names match `junit-*` / `parity-failure-*`; every returned archive is downloaded/extracted into a fresh run directory. Missing/expired `junit-*` evidence blocks completion. |
| 5 | Write expected files | JSON exactly `phase5-results/c13-parity-ci-run.json`; metadata sidecar exactly `phase5-results/c13-parity-ci-run.txt`; raw/extracted artifacts and normalized `<job>.log` under `phase5-results/ci/<run-id>/`. Exclusive creation, no overwrite. |
| 6 | Re-open JSON and validate | Standard-library JSON parse succeeds; all validation values are derived and true; exactly 16 jobs; sidecar fields and artifact inventory exist; otherwise nonzero. |

The recipe's historical live-API probe on 2026-12-16 found only run `49016910869`, completed with `conclusion=failure`, and 16 failed jobs. That was a reason not to fabricate evidence or run the recipe then. Current API state must be rechecked only during a separately authorized capture. A green workflow badge alone never proves criterion 13.

## Known gaps and non-goals

- **Retention:** current workflow artifacts are retained for seven days, not 90. The evidence-plan 90-day requirement is unresolved; workflow changes are outside this recipe and expressly prohibited by this task.
- **Artifact completeness:** the failure artifact is conditional and is not expected for successful matrix instances; the always-uploaded `junit-*` artifact carries `junit.xml` and `pytest-logs/`. Missing/expired artifacts are surfaced, never synthesized.
- **Step evidence names:** names above are copied from the current workflow. Do not invent a job named `parity-python`, `parity-rust`, or `gate-red-leg`; those are not workflow job ids.
- **Endpoint pagination:** this recipe fails closed if a run/job/artifact listing exceeds one 100-item page. Implement pagination only in a separately reviewed recipe change.
- **No trigger, workflow edits, source edits, auth, or benchmarks** are part of this document or any capture command above.

---

*This revision corrects the recipe in response to `plans/review-phase5-ci-capture-recipe-s24.md`. It does not modify `.github/workflows/parity.yml` or execute the capture.*
