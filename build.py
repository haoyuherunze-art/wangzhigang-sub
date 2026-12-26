import urllib.request, base64, re, collections, os
from urllib.parse import unquote
sources={
 "dabao": "https://raw.githubusercontent.com/DaBao-Lee/V2RayN-NodeShare/main/base64",
 "radarhub": "https://radarhub.top/by-source/roosterkid-openproxylist.txt",
 "nichecer": "https://raw.githubusercontent.com/nichecer/v2ray-node-share/main/sub.txt",
 "tw": "https://raw.githubusercontent.com/haoyuherunze-art/tw-us-hk-sub/main/output/filtered.txt",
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
alln=[n for n in alln if 'TW_39' not in unquote(n) and 'df6h451rh.xin' not in n and n.split('://')[0] in ('vless','vmess','trojan','ss','anytls')]
hc=collections.Counter(); capped=[]
for n in alln:
    m=re.search(r'@([^:/?#]+)',n); h=m.group(1) if m else n[:30]
    if hc[h]>=2: continue
    hc[h]+=1; capped.append(n)
asia=re.compile(r'台湾|香港|日本|韩国|新加坡|TW|HK|JP|KR|SG|Taiwan|Hong|Japan|Korea|Singapore',re.I)
us=re.compile(r'美国|US|United States|America',re.I)
sel=[n for n in capped if asia.search(unquote(n))][:80]+[n for n in capped if us.search(unquote(n))][:80]
seen2=set(); out=[]
for n in sel:
    k=n.split('#')[0]
    if k in seen2: continue
    seen2.add(k); out.append(n)
print('selected',len(out))
os.makedirs('output',exist_ok=True)
open('output/sub.txt','w').write(base64.b64encode('\n'.join(out).encode()).decode())
