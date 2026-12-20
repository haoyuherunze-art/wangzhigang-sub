import urllib.request, base64, re, collections, os
from urllib.parse import unquote
sources={
 "tw": "https://raw.githubusercontent.com/haoyuherunze-art/tw-us-hk-sub/main/output/filtered.txt",
 "free18": "https://raw.githubusercontent.com/free18/v2ray/main/v.txt",
 "leilaomi": "https://raw.githubusercontent.com/LeilaoMi/AutoMergePublicNodes-Optimized/main/output/verified.txt",
 "vincent": "https://raw.githubusercontent.com/vincent20240707/free-v2ray-nodes/main/nodes.txt",
 "nichecer": "https://raw.githubusercontent.com/nichecer/v2ray-node-share/main/sub.txt",
}
def fetch(u):
    req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
    return urllib.request.urlopen(req,timeout=30).read().decode('utf-8','ignore').strip()
def nodes(text):
    if '://' not in text:
        try: text=base64.b64decode(text+'='*(-len(text)%4)).decode('utf-8','ignore')
        except Exception: pass
    return [l.strip() for l in text.splitlines() if '://' in l]
alln=[]; seen=set()
for name,url in sources.items():
    try:
        for n in nodes(fetch(url)):
            k=n.split('#')[0]
            if k in seen: continue
            seen.add(k); alln.append(n)
    except Exception as e: print(name,e)
asia=re.compile(r'台湾|香港|日本|韩国|新加坡|TW|HK|JP|KR|SG|Taiwan|Hong|Japan|Korea|Singapore',re.I)
us=re.compile(r'美国|US|United States|America',re.I)
tw=[n for n in alln if 'TW_39' in unquote(n)]
sel=tw[:1]+[n for n in alln if asia.search(unquote(n)) and n not in tw][:79]+[n for n in alln if us.search(unquote(n))][:80]
seen2=set(); out=[]
for n in sel:
    k=n.split('#')[0]
    if k in seen2: continue
    seen2.add(k); out.append(n)
print('selected',len(out))
os.makedirs('output',exist_ok=True)
open('output/sub.txt','w').write(base64.b64encode('\n'.join(out).encode()).decode())
