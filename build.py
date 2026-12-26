import urllib.request, base64, collections, os
sources=[
 ("HK",36,"https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-HK.txt"),
 ("JP",50,"https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-JP.txt"),
 ("KR",34,"https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-KR.txt"),
 ("SG",30,"https://raw.githubusercontent.com/Au1rxx/free-vpn-subscriptions/main/output/by-country/v2ray-base64-SG.txt"),
]
def fetch(u):
    req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
    return urllib.request.urlopen(req,timeout=30).read().decode('utf-8','ignore').strip()
def nodes(text):
    if '://' not in text:
        try: text=base64.b64decode(text+'='*(-len(text)%4)).decode('utf-8','ignore')
        except Exception: pass
    return [l.strip() for l in text.splitlines() if '://' in l]
out=[]; seen=set()
for name,cap,url in sources:
    try:
        c=0
        for n in nodes(fetch(url)):
            if c>=cap: break
            if n.split('://')[0] not in ('vless','vmess','trojan','ss'): continue
            k=n.split('#')[0]
            if k in seen: continue
            seen.add(k); out.append(n); c+=1
        print(name,c)
    except Exception as e: print(name,e)
print('selected',len(out))
os.makedirs('output',exist_ok=True)
open('output/sub.txt','w').write(base64.b64encode('\n'.join(out).encode()).decode())
