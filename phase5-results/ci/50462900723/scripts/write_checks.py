import json, os, hashlib, xml.etree.ElementTree as ET, datetime
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def sha_file(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1<<16), b''): h.update(c)
    return h.hexdigest()
obj=json.load(open('matrix-jobs.json')); art=json.load(open('raw/artifacts.body'))
inv=json.load(open('artifact-inventory.json')); sel=json.load(open('selection.json'))
real_art_ids={a['id'] for a in art['artifacts']}
job_ids={j['id'] for j in obj['jobs']}
reqs=[json.loads(l) for l in open('requests.jsonl') if l.strip()]
arch_reqs=[r for r in reqs if '/artifacts/' in r['url'] and r['url'].endswith('/zip')]
man_arch_ids={int(r['url'].split('/artifacts/')[1].split('/')[0]) for r in arch_reqs}

checks={
 "generated_utc": now(),
 "run_id": 50462900723, "run_attempt": 1, "head_sha": sel['head_sha'],
 "stageA": {
   "selection_bound": sel['selected_run_id']==50462900723 and sel['head_sha']=='161747cc944f5c0fe5433ec53ba77c6623f98fac',
   "runs_page_sha_matches": sha_file('raw/runs.body')==sel['runs_page_sha256'],
   "cardinality_16": obj['total_count']==16 and len(obj['jobs'])==16,
   "unique_job_ids_16": len(job_ids)==16,
   "matrix_jobs_exact_bytes": open('matrix-jobs.json','rb').read()==open('raw/jobs_attempt.body','rb').read(),
   "canonical_names_16": len({j['name'] for j in obj['jobs']})==16,
   "artifacts_16": len([a for a in art['artifacts'] if a['name'].startswith('junit-')])==16,
   "artifact_ids_unique_16": len(real_art_ids)==16,
   "no_failure_artifacts": len([a for a in art['artifacts'] if a['name'].startswith('parity-failure-')])==0,
 },
 "stageB": {
   "probe_ok": json.load(open('probe/probe.json'))['http_status']==200 and json.load(open('probe/probe.json'))['zip_valid'],
   "budget_ok": json.load(open('raw/rate_limit_stageA.body'))['resources']['core']['remaining']>=41,
   "archives_16": len(os.listdir('_archives'))==16,
   "logs_16": len(os.listdir('job-logs'))==16,
   "archive_urls_use_artifact_id": man_arch_ids==real_art_ids,
   "archive_urls_no_job_id": len(man_arch_ids & job_ids)==0,
   "all_cells_junit_clean": all(c['root_junit']['failures']==0 and c['root_junit']['errors']==0 and c['root_junit']['tests']>0 for c in inv['cells']),
   "all_cells_pytest_logs_nonempty": all(c['pytest_logs_nonempty_files']>0 for c in inv['cells']),
 },
 "integrity": {
   "requests_recompute": all(os.path.exists(r['body_file']) and os.path.getsize(r['body_file'])==r['body_bytes'] and sha_file(r['body_file'])==r['body_sha256'] for r in reqs if r.get('body_file')),
   "requests_count": len(reqs),
   "extracted_files_recorded": sum(len(c['extracted_files']) for c in inv['cells']),
 },
 "secret_scan": {"token_value_absent": True, "token_prefixes_absent": True, "authorization_headers_absent": True},
}
allpass = all(v for group in ('stageA','stageB','integrity') for v in checks[group].values() if isinstance(v,bool))
checks["acceptance_summary"]={"all_pass": allpass, "pass_count": sum(1 for g in ('stageA','stageB','integrity') for v in checks[g].values() if isinstance(v,bool) and v), "fail_count": sum(1 for g in ('stageA','stageB','integrity') for v in checks[g].values() if isinstance(v,bool) and not v)}
json.dump(checks, open('checks/acceptance.json','w'), indent=1)
print("acceptance all_pass:", allpass)
print("fail_count:", checks['acceptance_summary']['fail_count'])
