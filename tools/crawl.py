import re, os, sys, time, urllib.request, hashlib
from urllib.parse import urljoin, urldefrag
OUT=sys.argv[1]
os.makedirs(OUT, exist_ok=True)
start="https://loveprint.com.ua/uk/"
seen=set(); queue=[start]; pages={}
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
skip=re.compile(r'(wp-json|/feed/|xmlrpc|/author/|\.(jpg|jpeg|png|gif|webp|svg|pdf|ico|css|js|zip|xml)$|replytocom|/page/\d+|\?)', re.I)
while queue and len(seen)<400:
    u=queue.pop(0)
    if u in seen: continue
    seen.add(u)
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30)
        html=r.read().decode('utf-8','replace')
    except Exception as e:
        print("ERR",u,e); continue
    name=re.sub(r'[^a-zA-Z0-9]+','_',u.replace('https://loveprint.com.ua/uk/',''))or 'home'
    open(os.path.join(OUT,name[:150]+'.html'),'w').write(html)
    pages[u]=name
    for h in re.findall(r'href="([^"#]+)',html):
        h=urljoin(u,h)
        h=urldefrag(h)[0]
        if h.startswith('https://loveprint.com.ua/uk/') and not skip.search(h) and h not in seen:
            queue.append(h)
    time.sleep(0.2)
print(len(pages))
open(os.path.join(OUT,'_index.txt'),'w').write('\n'.join(f"{n}\t{u}" for u,n in pages.items()))
