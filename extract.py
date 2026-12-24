import sys,re,struct
p=sys.argv[1]
data=open(p,'rb').read()
print("size",len(data))
# ascii strings
strs=re.findall(rb'[\x20-\x7e]{4,}',data)
print("ascii strings:",len(strs))
open(sys.argv[2],'wb').write(b'\n'.join(strs))
