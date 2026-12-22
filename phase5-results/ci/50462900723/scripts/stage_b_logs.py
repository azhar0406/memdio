import json, os, hashlib, http.client, urllib.parse, datetime
TOKEN = open('/home/node/tmp/opencode/.gh_token_memdio').read().strip()
def sha(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def http_get(url):
    u=urllib.parse.urlsplit(url); assert u.scheme=='https'
    conn=http.client.HTTPSConnection(u.hostname, u.port or 443, timeout=60)
    path=u.path+(('?'+u.query) if u.query else '')
    hdrs={'Authorization':f'Bearer {TOKEN}','Accept':'application/vnd.github+json','User-Agent':'c13-capture'}
    hops=[]
    for hop in range(6):
        conn.request('GET', path, headers=hdrs); resp=conn.getresponse(); status=resp.status
        rheaders=resp.getheaders(); body=resp.read(); hops.append(status)
        if status in (301,302,303,307,308):
            loc=dict((k.lower(),v) for k,v in rheaders).get('location')
            if not loc: return status,rheaders,body,hops,'no-location'
            nxt=urllib.parse.urljoin(url,loc); nu=urllib.parse.urlsplit(nxt)
            if nu.scheme!='https': return status,rheaders,body,hops,'non-https'
            hdrs.pop('Authorization',None)
            conn.close(); conn=http.client.HTTPSConnection(nu.hostname,nu.port or 443,timeout=60)
            path=nu.path+(('?'+nu.query) if nu.query else ''); url=nxt; continue
        return status,rheaders,body,hops,None
    return status,rheaders,body,hops,'hop-limit'
def save_headers(rh,p):
    with open(p,'w') as f:
        for k,v in rh:
            if k.lower() in ('authorization','proxy-authorization','set-cookie'): continue
            f.write(f"{k}: {v}\n")
obj=json.load(open('matrix-jobs.json'))
jobs={j['name']:j for j in obj['jobs']}
def cell_to_name(d):
    os_,pyr=d.split(' py',1); py,rm=pyr.split(' rust',1)
    return f"{os_}-py{py}-rust{rm.replace('=','')}"
manifest=[]; sha_rec={}; log_records=[]; fails=[]
for disp in sorted(jobs):
    j=jobs[disp]; cell=cell_to_name(disp)
    url=f"https://api.github.com/repos/azhar0406/memdio/actions/jobs/{j['id']}/logs"
    status,rh,body,hops,err=http_get(url); ts=now()
    if err: fails.append(f"log {cell}: {err}"); continue
    if status!=200: fails.append(f"log {cell}: status {status}"); continue
    if len(body)==0: fails.append(f"log {cell}: empty body"); continue
    p=f"job-logs/{cell}.log"; open(p,'wb').write(body)
    save_headers(rh, f"headers/{cell}.log.headers")
    h=sha(body)
    manifest.append({"method":"GET","url":url,"timestamp_utc":ts,"http_status":status,
        "headers_file":f"headers/{cell}.log.headers","body_file":p,"body_bytes":len(body),
        "body_sha256":h,"job_id":j['id'],"job_name":disp})
    sha_rec[f"{cell}.log"]={"method":"GET","url":url,"http_status":status,"headers_file":f"headers/{cell}.log.headers",
        "body_file":p,"body_bytes":len(body),"body_sha256":h,"job_id":j['id']}
    log_records.append({"display_name":disp,"job_id":j['id'],"file":p,"body_bytes":len(body),"sha256":h,"status":status})
    print(f"log {cell}: {len(body)} B {h[:12]}")
if fails:
    print("LOG FAILS:", len(fails))
    for x in fails[:40]: print("  ",x)
    json.dump({"status":"FAILED","fails":fails}, open('checks/stageB-log-fails.json','w'), indent=1)
    raise SystemExit(1)
json.dump(manifest, open('checks/_requests_logs.json','w'), indent=1)
json.dump(sha_rec, open('checks/_sha_logs.json','w'), indent=1)
json.dump(log_records, open('checks/_log_records.json','w'), indent=1)
print("ALL 16 LOGS OK")
