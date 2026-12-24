import os,json,urllib.request,sys
tok=os.environ["GH_TOKEN"]
def api(path):
    r=urllib.request.Request("https://api.github.com"+path,headers={"Authorization":"Bearer "+tok,"Accept":"application/vnd.github+json","User-Agent":"jj"})
    return json.load(urllib.request.urlopen(r,timeout=60))
repos=api("/user/repos?per_page=100&sort=updated")
for x in repos[:60]:
    print(x["name"],x["size"],x["updated_at"],x["default_branch"])
