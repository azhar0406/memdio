import json, os, hashlib, http.client, urllib.parse, zipfile, io, datetime
TOKEN = open('/home/node/tmp/opencode/.gh_token_memdio').read().strip()
def sha(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
art = json.load(open('raw/artifacts.body'))
probe_art = sorted([a for a in art['artifacts'] if a['name'].startswith('junit-')], key=lambda a:a['name'])[0]
url = probe_art['archive_download_url']
print("probe artifact:", probe_art['name'], "id:", probe_art['id'])
def request(url, headers):
    u = urllib.parse.urlsplit(url)
    assert u.scheme == 'https'
    conn = http.client.HTTPSConnection(u.hostname, u.port or 443, timeout=60)
    path = u.path + (('?'+u.query) if u.query else '')
    hdrs = dict(headers); hops=[]
    for hop in range(6):
        conn.request('GET', path, headers=hdrs)
        resp = conn.getresponse(); status=resp.status; rheaders=resp.getheaders(); body=resp.read()
        hops.append((status, path.split('?')[0]))
        if status in (301,302,303,307,308):
            loc = dict((k.lower(),v) for k,v in rheaders).get('location')
            if not loc: return status, rheaders, body, hops, 'no-location'
            nxt = urllib.parse.urljoin(url, loc); nu=urllib.parse.urlsplit(nxt)
            if nu.scheme!='https': return status, rheaders, body, hops, 'non-https-redirect'
            hdrs.pop('Authorization',None); hdrs.pop('authorization',None)
            conn.close(); conn=http.client.HTTPSConnection(nu.hostname, nu.port or 443, timeout=60)
            path=nu.path+(('?'+nu.query) if nu.query else ''); url=nxt; continue
        return status, rheaders, body, hops, None
    return status, rheaders, body, hops, 'hop-limit'
auth_headers={'Authorization':f'Bearer {TOKEN}','Accept':'application/vnd.github+json','User-Agent':'c13-capture'}
status,rheaders,body,hops,err=request(url, auth_headers)
print("status:",status,"hops:",[h[0] for h in hops],"err:",err,"bytes:",len(body))
assert err is None, err
assert status==200, status
with open('headers/probe.headers','w') as f:
    for k,v in rheaders:
        if k.lower() in ('authorization','proxy-authorization','set-cookie'): continue
        f.write(f"{k}: {v}\n")
assert zipfile.is_zipfile(io.BytesIO(body)), "not a valid zip"
ct=dict((k.lower(),v) for k,v in rheaders).get('content-type','')
print("content-type:", ct)
open('probe/archive.zip','wb').write(body)
rec={"url":url,"artifact_id":probe_art['id'],"artifact_name":probe_art['name'],"timestamp_utc":now(),
     "http_status":status,"hops":[h[0] for h in hops],"body_bytes":len(body),"body_sha256":sha(body),
     "content_type":ct,"zip_valid":True,"headers_file":"headers/probe.headers"}
json.dump(rec, open('probe/probe.json','w'), indent=1)
print("PROBE OK sha:", sha(body))
