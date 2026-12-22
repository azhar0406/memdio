import json, os, hashlib, http.client, urllib.parse, zipfile, io, xml.etree.ElementTree as ET, datetime
TOKEN = open('/home/node/tmp/opencode/.gh_token_memdio').read().strip()
assert TOKEN
def sha(b): return hashlib.sha256(b).hexdigest()
def sha_file(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1<<16), b''): h.update(c)
    return h.hexdigest()
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def http_get(url, send_auth):
    u=urllib.parse.urlsplit(url)
    assert u.scheme=='https', u.scheme
    conn=http.client.HTTPSConnection(u.hostname, u.port or 443, timeout=60)
    path=u.path+(('?'+u.query) if u.query else '')
    hdrs={'Accept':'application/vnd.github+json','User-Agent':'c13-capture'}
    if send_auth: hdrs['Authorization']=f'Bearer {TOKEN}'
    hops=[]
    for hop in range(6):
        conn.request('GET', path, headers=hdrs); resp=conn.getresponse(); status=resp.status
        rheaders=resp.getheaders(); body=resp.read(); hops.append(status)
        if status in (301,302,303,307,308):
            loc=dict((k.lower(),v) for k,v in rheaders).get('location')
            if not loc: return status,rheaders,body,hops,'no-location'
            nxt=urllib.parse.urljoin(url,loc); nu=urllib.parse.urlsplit(nxt)
            if nu.scheme!='https': return status,rheaders,body,hops,'non-https-redirect'
            hdrs.pop('Authorization',None)  # always strip auth on redirect
            conn.close(); conn=http.client.HTTPSConnection(nu.hostname, nu.port or 443, timeout=60)
            path=nu.path+(('?'+nu.query) if nu.query else ''); url=nxt; continue
        return status,rheaders,body,hops,None
    return status,rheaders,body,hops,'hop-limit'

def save_headers(rheaders, path):
    with open(path,'w') as f:
        for k,v in rheaders:
            if k.lower() in ('authorization','proxy-authorization','set-cookie'): continue
            f.write(f"{k}: {v}\n")

def safe_extract(zipdata, dest):
    os.makedirs(dest, exist_ok=True)
    zf=zipfile.ZipFile(io.BytesIO(zipdata))
    for zi in zf.infolist():
        name=zi.filename
        if name.startswith('/') or '..' in name.split('/'): raise ValueError(f"unsafe path {name}")
        if zi.external_attr >> 16 == 0xA1ED: raise ValueError(f"symlink {name}")
        zf.extract(zi, dest)
    return zf.namelist()

# load artifacts + jobs
art=json.load(open('raw/artifacts.body'))
arts={a['name']:a for a in art['artifacts'] if a['name'].startswith('junit-')}
obj=json.load(open('matrix-jobs.json'))
jobs={j['name']:j for j in obj['jobs']}

requests_manifest=[]  # list of dicts
response_sha={}
inventory_cells=[]

def cell_to_name(display):
    os_,pyr=display.split(' py',1); py,rustmode=pyr.split(' rust',1)
    return f"junit-{os_}-py{py}-rust{rustmode.replace('=','')}"

canonical=sorted(jobs.keys())
fails=[]
for disp in canonical:
    j=jobs[disp]
    cell=cell_to_name(disp)
    a=arts[cell]
    # download archive using EXACT archive_download_url (artifact id)
    url=a['archive_download_url']
    status,rheaders,body,hops,err=http_get(url, send_auth=True)
    ts=now()
    if err: fails.append(f"archive {cell}: {err}"); continue
    if status!=200: fails.append(f"archive {cell}: status {status}"); continue
    if not zipfile.is_zipfile(io.BytesIO(body)): fails.append(f"archive {cell}: not zip"); continue
    arc_path=f"_archives/{cell}.zip"
    open(arc_path,'wb').write(body)
    save_headers(rheaders, f"headers/{cell}.archive.headers")
    arc_sha=sha(body)
    requests_manifest.append({"method":"GET","url":url,"timestamp_utc":ts,"http_status":status,
        "headers_file":f"headers/{cell}.archive.headers","body_file":arc_path,
        "body_bytes":len(body),"body_sha256":arc_sha,"artifact_id":a['id'],"artifact_name":cell})
    response_sha[f"{cell}.archive"]={"method":"GET","url":url,"http_status":status,"headers_file":f"headers/{cell}.archive.headers",
        "body_file":arc_path,"body_bytes":len(body),"body_sha256":arc_sha,"artifact_id":a['id']}
    # extract
    dest=f"artifacts/{cell}"
    try: namelist=safe_extract(body, dest)
    except Exception as e: fails.append(f"extract {cell}: {e}"); continue
    # validate junit.xml
    jp=f"{dest}/junit.xml"
    if not os.path.exists(jp): fails.append(f"missing junit.xml {cell}"); continue
    root=ET.parse(jp).getroot()
    if root.tag not in ('testsuite','testsuites'): fails.append(f"junit root {cell}: {root.tag}"); continue
    def counts(n):
        t=f=e=0
        if n.tag=='testsuite': t+=int(n.get('tests',0)); f+=int(n.get('failures',0)); e+=int(n.get('errors',0))
        for ch in n.findall('testsuite'): tt,ff,ee=counts(ch); t+=tt; f+=ff; e+=ee
        return t,f,e
    t,f,e=counts(root)
    if not (t>0 and f==0 and e==0): fails.append(f"junit counts {cell}: {t}/{f}/{e}")
    # pytest-logs nonempty
    pld=f"{dest}/pytest-logs"; ne=0
    if os.path.isdir(pld):
        ne=sum(1 for fn in os.listdir(pld) if os.path.getsize(os.path.join(pld,fn))>0)
    if ne==0: fails.append(f"empty pytest-logs {cell}")
    # extracted file inventory
    exfiles=[]
    for r,ds,fs in os.walk(dest):
        for fn in fs:
            fp=os.path.join(r,fn)
            exfiles.append({"path":os.path.normpath(fp),"size":os.path.getsize(fp),"sha256":sha_file(fp)})
    inventory_cells.append({"display_name":disp,"job_id":j['id'],"run_attempt":1,
        "artifact_id":a['id'],"archive_download_url":url,"junit_archive_sha256":arc_sha,
        "archive_body_bytes":len(body),"root_junit":{"path":os.path.normpath(jp),"tests":t,"failures":f,"errors":e},
        "pytest_logs_nonempty_files":ne,"extracted_files":exfiles})
    print(f"archive {cell}: OK tests={t}/{f}/{e} pytest_logs={ne} extracted={len(exfiles)}")

if fails:
    print("ARCHIVE FAILS:", len(fails))
    for x in fails[:40]: print("  ",x)
    # save partial manifest but mark failed
    json.dump({"status":"FAILED","fails":fails}, open('checks/stageB-archive-fails.json','w'), indent=1)
    raise SystemExit(1)

# save archive-stage manifest so far
json.dump(inventory_cells, open('checks/_inventory_cells.json','w'), indent=1)
json.dump(requests_manifest, open('checks/_requests_archive.json','w'), indent=1)
print("ALL 16 ARCHIVES OK")
