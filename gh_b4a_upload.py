import os,json,base64,urllib.request,urllib.error,time
tok=os.environ["GH_TOKEN"]; repo="jumpjump-b4a"; base="https://api.github.com"
def req(method,path,body=None,raw=False):
    data=json.dumps(body).encode() if body is not None else None
    r=urllib.request.Request(base+path,data=data,method=method,headers={"Authorization":"Bearer "+tok,"Accept":"application/vnd.github+json","Content-Type":"application/json","User-Agent":"jj"})
    try:
        resp=urllib.request.urlopen(r,timeout=300)
        return resp.read() if raw else json.load(resp)
    except urllib.error.HTTPError as e:
        print("HTTP",e.code,e.read().decode()[:300]); raise
# initial commit via contents API
try:
    req("PUT","/repos/htrexht/%s/contents/README.md"%repo,{"message":"init","content":base64.b64encode(b"jumpjump b4a\n").decode()})
    print("init ok")
except Exception as e:
    print("init issue",e)
for i in range(5):
    try:
        d=req("GET","/repos/htrexht/%s/contents/README.md"%repo); print("readme",d["sha"][:8]); break
    except Exception: time.sleep(2)
root=os.path.dirname(os.path.abspath(__file__))
tree=[]
for dp,_,ns in os.walk(root):
    if ".git" in dp.split(os.sep): continue
    for n in ns:
        full=os.path.join(dp,n); rel=os.path.relpath(full,root).replace("\\","/")
        if rel=="README.md": continue
        raw=open(full,"rb").read()
        b=req("POST","/repos/htrexht/%s/git/blobs"%repo,{"content":base64.b64encode(raw).decode(),"encoding":"base64"})
        print("blob",rel,len(raw),b["sha"][:8])
        tree.append({"path":rel,"mode":"100644","type":"blob","sha":b["sha"]})
ref=req("GET","/repos/htrexht/%s/git/ref/heads/main"%repo)
parent=ref["object"]["sha"]
t=req("POST","/repos/htrexht/%s/git/trees"%repo,{"tree":tree,"base_tree":parent})
c=req("POST","/repos/htrexht/%s/git/commits"%repo,{"message":"jumpjump flutter aot + b4a workflow","tree":t["sha"],"parents":[parent]})
req("PATCH","/repos/htrexht/%s/git/refs/heads/main"%repo,{"sha":c["sha"],"force":True})
print("commit",c["sha"])
