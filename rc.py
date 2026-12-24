import re,json,time,base64,urllib.request,urllib.parse,urllib.error,os,gzip
from cryptography.hazmat.primitives import serialization,hashes
from cryptography.hazmat.primitives.asymmetric import padding
d=open("bin/App","rb").read()
m=re.search(rb'-----BEGIN PRIVATE KEY-----.*?-----END PRIVATE KEY-----',d,re.S)
key=serialization.load_pem_private_key(m.group(0),password=None)
email="jj-firebase-remote-config-view@jumpjumpvpn-59b99.iam.gserviceaccount.com"
scope="https://www.googleapis.com/auth/firebase.remoteconfig https://www.googleapis.com/auth/cloud-platform"
def b64(b): return base64.urlsafe_b64encode(b).rstrip(b'=')
now=int(time.time())
hdr=b64(json.dumps({"alg":"RS256","typ":"JWT"}).encode())
clm=b64(json.dumps({"iss":email,"scope":scope,"aud":"https://oauth2.googleapis.com/token","iat":now,"exp":now+3600}).encode())
sig=key.sign(hdr+b'.'+clm,padding.PKCS1v15(),hashes.SHA256())
jwt=(hdr+b'.'+clm+b'.'+b64(sig)).decode()
data=urllib.parse.urlencode({"grant_type":"urn:ietf:params:oauth:grant-type:jwt-bearer","assertion":jwt}).encode()
tok=json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token",data=data,method="POST"),timeout=60))
print("token ok",tok.get("expires_in"))
# also get firebase client api key from GoogleService-Info.plist
project="jumpjumpvpn-59b99"
os.makedirs("out",exist_ok=True)
def fetch(url,headers=None):
    r=urllib.request.Request(url,headers=headers or {})
    resp=urllib.request.urlopen(r,timeout=120)
    raw=resp.read()
    if resp.headers.get("Content-Encoding")=="gzip": raw=gzip.decompress(raw)
    return raw
try:
    raw=fetch("https://firebaseremoteconfig.googleapis.com/v1/projects/%s/remoteConfig"%project,{"Authorization":"Bearer "+tok["access_token"]})
    open("out/remoteConfig.json","wb").write(raw)
    rc=json.loads(raw)
    print("RC params",len(rc.get("parameters",{})),"version",rc.get("version",{}).get("versionNumber"),"bytes",len(raw))
    for k,v in rc.get("parameters",{}).items():
        dv=v.get("defaultValue",{})
        val=dv.get("value", dv.get("useInAppDefault",""))
        print("PARAM",k,"=",str(val)[:800].replace("\n","\\n"))
except Exception as e:
    print("RC err",repr(e))
    if isinstance(e,urllib.error.HTTPError): print(e.read().decode()[:1000])
