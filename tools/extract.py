import json, re, sys, os
from bs4 import BeautifulSoup, NavigableString, Comment
D=sys.argv[1]; OUT=sys.argv[2]
idx=[l.split('\t') for l in open(os.path.join(D,'_index.txt')).read().splitlines()]
ALLOWED={'h1','h2','h3','h4','p','ul','ol','li','strong','b','em','i','a','img','table','thead','tbody','tr','td','th','br','blockquote'}
def clean(node):
    out=[]
    for c in node.children:
        if isinstance(c,Comment): continue
        if isinstance(c,NavigableString):
            out.append(str(c)); continue
        if c.name in ('script','style','noscript','iframe','form'): continue
        inner=clean(c)
        if c.name=='img':
            src=c.get('data-src') or c.get('src') or ''
            out.append(f'<img src="{src}" alt="{c.get("alt","")}">'); continue
        if c.name=='a':
            out.append(f'<a href="{c.get("href","")}">{inner}</a>'); continue
        if c.name in ALLOWED:
            out.append(f'<{c.name}>{inner}</{c.name}>')
        else:
            out.append(inner+('\n' if c.name in ('div','section') else ''))
    return ''.join(out)
res={}
for name,url in idx:
    s=BeautifulSoup(open(os.path.join(D,name+'.html')).read(),'lxml')
    title=s.title.get_text(strip=True) if s.title else ''
    md=s.find('meta',attrs={'name':'description'})
    art=s.find('article') or s.find(id='content')
    h1=''
    if art:
        t=art.find(class_='entry-title') or art.find('h1')
        h1=t.get_text(' ',strip=True) if t else ''
    ec=(art.find(class_='entry-content') if art else None) or art
    body=clean(ec) if ec else ''
    body=re.sub(r'\n\s*\n+','\n',body)
    imgs=[ (i.get('data-src') or i.get('src')) for i in (ec.find_all('img') if ec else [])]
    thumb=s.find('meta',property='og:image')
    crumbs=[a.get_text(strip=True) for a in s.select('.breadcrumbs a, .breadcrumbs span[itemprop=name]')]
    date=s.find('time',class_='post-date') or s.find('time')
    res[url]=dict(name=name,title=title,desc=md['content'] if md else '',h1=h1,html=body,imgs=imgs,
                  crumbs=crumbs, date=date.get('datetime') if date else '')
json.dump(res,open(OUT,'w'),ensure_ascii=False,indent=1)
print(len(res))
