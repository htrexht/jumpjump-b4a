import struct
for p in [r"C:\Users\shelleyzlz\Desktop\jumpjump\app.jumpjumpvpn.jumpjumpvpn_3.6.1_decrypted\Payload\Runner.app\Frameworks\App.framework\App", r"C:\Users\shelleyzlz\Desktop\jumpjump\app.jumpjumpvpn.jumpjumpvpn_3.6.1_decrypted\Payload\Runner.app\Runner"]:
    d=open(p,'rb').read()
    print(p.split('\\')[-1], len(d), d[:8].hex())
    magic=struct.unpack_from('<I',d,0)[0]
    print(hex(magic), d[0:32])
