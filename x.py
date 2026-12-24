import re,sys
for p,name in [(r"C:\Users\shelleyzlz\Desktop\jumpjump\app.jumpjumpvpn.jumpjumpvpn_3.6.1_decrypted\Payload\Runner.app\Frameworks\XvpnsdkDynamic.framework\XvpnsdkDynamic","xvpn")]:
    d=open(p,'rb').read()
    ss=re.findall(rb'[\x20-\x7e]{5,}',d)
    open(rf"C:\Users\shelleyzlz\Desktop\jumpjump\work\{name}_ascii.txt",'wb').write(b'\n'.join(ss))
    print(name,len(d),len(ss))
