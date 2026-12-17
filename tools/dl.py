import json,re,os,sys,urllib.request,concurrent.futures as cf
from urllib.parse import quote
d=json.load(open(sys.argv[1])); OUT=sys.argv[2]
UA={"User-Agent":"Mozilla/5.0 Chrome/120"}
def norm(i):
    m=re.search(r'src=(https?://[^&]+)',i); s=m.group(1) if m else i
    if s.startswith('/'): s='https://loveprint.com.ua'+s
    s=s.replace('http://','https://')
    return s
urls=set()
for u,v in d.items():
    for i in v['imgs']:
        if not i: continue
        s=norm(i)
        if 'loveprint.com.ua/wp-content/uploads' not in s: continue
        urls.add(s)
        full=re.sub(r'-\d+x\d+(\.\w+)$',r'\1',s)
        urls.add(full)
    for h in re.findall(r'href="([^"]+\.(?:jpe?g|png|gif|webp))',v['html'],re.I):
        s=norm(h)
        if 'loveprint.com.ua/wp-content/uploads' in s: urls.add(s)
for n in range(1,40): urls.add(f'https://loveprint.com.ua/wp-content/uploads/2013/07/logo{n}.gif')
print(len(urls))
def get(u):
    p=os.path.join(OUT,u.split('/wp-content/uploads/')[1])
    if os.path.exists(p): return 'skip'
    os.makedirs(os.path.dirname(p),exist_ok=True)
    try:
        b=urllib.request.urlopen(urllib.request.Request(quote(u,safe=':/%'),headers=UA),timeout=40).read()
        open(p,'wb').write(b); return 'ok'
    except Exception as e: return 'err '+str(e)[:40]
from collections import Counter
c=Counter()
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(get,sorted(urls)): c[r[:3]]+=1
print(c)
