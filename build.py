import urllib.request, base64, collections, os
sources={
 "tested735": "https://735754647.github.io/Free-Nodes/v2ray.txt",
 "alirewa": "https://raw.githubusercontent.com/Alirewa/V2ray-Configs/main/sub1.txt",
}
def fetch(u):
    req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
    return urllib.request.urlopen(req,timeout=30).read().decode('utf-8','ignore').strip()
def nodes(text):
    if '://' not in text:
        try: text=base64.b64decode(text+'='*(-len(text)%4)).decode('utf-8','ignore')
        except Exception: pass
    return [l.strip() for l in text.splitlines() if '://' in l]
out=[]; seen=set()
for name,url in sources.items():
    try:
        for n in nodes(fetch(url)):
            if n.split('://')[0] not in ('vless','vmess','trojan','ss'): continue
            k=n.split('#')[0]
            if k in seen: continue
            seen.add(k); out.append(n)
    except Exception as e: print(name,e)
out=out[:150]
print('selected',len(out))
os.makedirs('output',exist_ok=True)
open('output/sub.txt','w').write(base64.b64encode('\n'.join(out).encode()).decode())
