import json, os, hashlib, datetime
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
stageA=json.load(open('raw/_requests_stageA.json'))
arch=json.load(open('checks/_requests_archive.json'))
logs=json.load(open('checks/_requests_logs.json'))
allreq=stageA+arch+logs
with open('requests.jsonl','w') as f:
    for r in allreq: f.write(json.dumps(r)+'\n')
print("requests.jsonl entries:", len(allreq))

resp={}
for r in stageA:
    bf=r.get('body_file')
    if bf: resp[os.path.basename(bf)]={"method":r.get('method'),"url":r.get('url'),"http_status":r.get('http_status'),
        "headers_file":r.get('headers_file'),"body_file":bf,"body_bytes":r.get('body_bytes'),"body_sha256":r.get('body_sha256')}
for r in arch:
    resp[os.path.basename(r['body_file'])]={"method":"GET","url":r['url'],"http_status":r['http_status'],
        "headers_file":r['headers_file'],"body_file":r['body_file'],"body_bytes":r['body_bytes'],"body_sha256":r['body_sha256'],"artifact_id":r.get('artifact_id')}
for r in logs:
    resp[os.path.basename(r['body_file'])]={"method":"GET","url":r['url'],"http_status":r['http_status'],
        "headers_file":r['headers_file'],"body_file":r['body_file'],"body_bytes":r['body_bytes'],"body_sha256":r['body_sha256'],"job_id":r.get('job_id')}
inv_cells=json.load(open('checks/_inventory_cells.json'))
extracted={}
for c in inv_cells:
    for ef in c['extracted_files']: extracted[ef['path']]={"size":ef['size'],"sha256":ef['sha256']}
json.dump({"generated_utc":now(),"requests":resp,"extracted_files":extracted}, open('response-sha256.json','w'), indent=1, sort_keys=True)
print("response-sha256.json: requests",len(resp),"extracted",len(extracted))

sel=json.load(open('selection.json'))
inv={"run_id":50462900723,"run_attempt":1,"head_sha":sel['head_sha'],"generated_utc":now(),
     "artifact_retention_days":7,"junit_artifacts":16,"failure_artifacts":0,
     "cells":inv_cells,"job_logs":json.load(open('checks/_log_records.json'))}
json.dump(inv, open('artifact-inventory.json','w'), indent=1)
print("artifact-inventory.json: cells",len(inv_cells),"logs",len(inv['job_logs']))
