# -*- coding: utf-8 -*-
"""Static site generator for the LovePrint redesign.

python3 src/build.py            -> writes the site into docs/
Inputs: src/data/content.json (crawled original pages), src/data/images.json (optimized image manifest),
        src/site_data.py (curated structure), src/templates/*.html, src/assets/*
"""
import json, os, re, shutil, html, math, datetime
from urllib.parse import unquote
from bs4 import BeautifulSoup, NavigableString, Tag
from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup
import site_data as SD

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')
OUT = os.path.join(ROOT, 'docs')
BASE = 'https://loveprint.com.ua/uk/'
ORIG = 'https://loveprint.com.ua/uk/'

CONTENT = json.load(open(os.path.join(SRC, 'data', 'content.json')))
PAGES = {u[len(ORIG):] if u.startswith(ORIG) else u: v for u, v in CONTENT.items()}
IMAGES = json.load(open(os.path.join(SRC, 'data', 'images.json')))
IMG_KEYS = {k.lower(): k for k in IMAGES}
WARN = []

# --------------------------------------------------------------------------- helpers
def img_key(src):
    """Map any original image URL to a key of the optimized manifest (prefer full size)."""
    if not src:
        return None
    s = unquote(src)
    m = re.search(r'src=(https?://[^&]+)', s)
    if m:
        s = m.group(1)
    if '/price/' in s:
        k = 'price-' + s.rsplit('/', 1)[1]
        return k if k in IMAGES else None
    if '/wp-content/uploads/' not in s:
        return s if s in IMAGES else None
    rel = s.split('/wp-content/uploads/')[1]
    full = re.sub(r'-\d+x\d+(\.\w+)$', r'\1', rel)
    for cand in (full, rel):
        if cand.lower() in IMG_KEYS:
            return IMG_KEYS[cand.lower()]
    return None

def img_paths(key):
    base = os.path.splitext(key)[0]
    return f'assets/up/{base}.webp', f'assets/up/{base}-sm.webp'

def make_img(key, alt='', root='', cls='', sizes='(max-width: 700px) 100vw, 640px', eager=False, small_only=False):
    if key not in IMAGES:
        WARN.append('missing image ' + str(key))
        return ''
    w, h, ws, hs = IMAGES[key]
    lg, sm = img_paths(key)
    alt = html.escape(alt or '', quote=True)
    load = 'eager" fetchpriority="high' if eager else 'lazy'
    c = f' class="{cls}"' if cls else ''
    if small_only or (w == ws):
        return f'<img{c} src="{root}{sm}" width="{ws}" height="{hs}" alt="{alt}" loading="{load}" decoding="async">'
    return (f'<img{c} src="{root}{sm}" srcset="{root}{sm} {ws}w, {root}{lg} {w}w" sizes="{sizes}" '
            f'width="{ws}" height="{hs}" alt="{alt}" loading="{load}" decoding="async">')

def clean_title(t):
    t = re.sub(r'^\((Русский|Українська|Украинский)\)\s*', '', t or '').strip()
    return t

def text_of(htmlfrag):
    return re.sub(r'\s+', ' ', BeautifulSoup(htmlfrag, 'lxml').get_text(' ')).strip()

def trunc(s, n):
    s = re.sub(r'\s+', ' ', s).strip()
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(' ', 1)[0].rstrip(',;:—–-')
    return cut + '…'

PHONE_FIX = [
    (re.compile(r'\+?\s*38\s*\(?0?99\)?\s*658[\s-]*99[\s-]*22'), '+38 (093) 771-19-46'),
    (re.compile(r'\(099\)\s*658-99-22'), '(093) 771-19-46'),
    (re.compile(r'\+?38\s*\(?097\)?\s*179[\s-]*29[\s-]*32'), '+38 (050) 019-01-28'),
]
def fix_phones(s):
    for rx, rep in PHONE_FIX:
        s = rx.sub(rep, s)
    return s

HOME_INTRO = set()
for p in BeautifulSoup(PAGES['']['html'], 'lxml').find_all('p'):
    t = re.sub(r'\s+', ' ', p.get_text(' ')).strip()
    if len(t) > 30:
        HOME_INTRO.add(t[:60])
HOME_INTRO |= {'Друкарня LovePrint у Києві'}

# --------------------------------------------------------------------------- registry of output pages
REG = {}   # path -> dict(title, kind)
def register(path, **kw):
    REG[path] = kw

def local_path(href):
    """Map an original-site href to a local page path ('' for home) or None."""
    if not href:
        return None
    h = href.strip()
    h = re.sub(r'^https?://(www\.)?loveprint\.com\.ua', '', h)
    if h.startswith('http') or h.startswith('mailto:') or h.startswith('tel:') or h.startswith('viber:'):
        return None
    h = h.split('#')[0].split('?')[0]
    h = re.sub(r'^/?(uk/|ru/)?', '', h)
    if h.startswith('uk/'):
        h = h[3:]
    if h and not h.endswith('/') and '.' not in h.rsplit('/', 1)[-1]:
        h += '/'
    if h in REG:
        return h
    if h in SD.REDIRECTS and SD.REDIRECTS[h]:
        return SD.REDIRECTS[h].split('#')[0]
    if h == 'order/':
        return 'order/'
    return None

# --------------------------------------------------------------------------- body processing
BULLET = re.compile(r'^\s*[•·▪●]\s*')
DASH = re.compile(r'^\s*[–—-]\s+')

def process_body(raw, root, page_path, title=''):
    raw = fix_phones(raw)
    soup = BeautifulSoup('<div id="b">' + raw + '</div>', 'lxml')
    b = soup.find(id='b')
    # drop duplicated home intro + junk
    for p in list(b.find_all(['p', 'h2', 'h3'])):
        t = re.sub(r'\s+', ' ', p.get_text(' ')).strip()
        if page_path and (t[:60] in HOME_INTRO or t in HOME_INTRO):
            p.decompose(); continue
        if t in ('Comments are closed.', 'Відповідальність за текст і зміст упаковки несе замовник') and p.name != 'p':
            p.decompose()
    # images
    for im in list(b.find_all('img')):
        key = img_key(im.get('src'))
        par = im.parent
        if not key:
            im.decompose(); continue
        alt = im.get('alt') or title
        lg, _ = img_paths(key)
        new = BeautifulSoup(f'<a class="lb" href="{root}{lg}" data-lb>{make_img(key, alt, root)}</a>', 'lxml').a
        if par.name == 'a':
            par.replace_with(new)
        else:
            im.replace_with(new)
    # links
    for a in list(b.find_all('a')):
        if 'lb' in (a.get('class') or []):
            continue
        href = a.get('href', '')
        txt = a.get_text(' ', strip=True)
        if not txt:
            a.decompose(); continue
        low = txt.lower()
        if 'замовити' in low or href.rstrip('/').endswith('order'):
            a.attrs = {'href': f'{root}order/', 'class': 'btn btn-primary', 'data-quote': title}
            a.string = 'Замовити з безкоштовною доставкою' if 'доставк' in low else ('Замовити зі знижкою' if 'знижк' in low else 'Отримати прорахунок')
            continue
        if 'детальний опис' in low or 'завантажити прайс' in low:
            lp = local_path(href)
            if lp is not None:
                a.attrs = {'href': f'{root}{lp}', 'class': 'btn btn-secondary'}
                a.string = 'Матеріали і ціни' if 'детальн' in low else txt
            else:
                a.unwrap()
            continue
        lp = local_path(href)
        if lp is not None:
            a.attrs = {'href': f'{root}{lp}'}
        elif re.match(r'^https?://', href) and 'loveprint.com.ua' not in href:
            a.attrs = {'href': href, 'target': '_blank', 'rel': 'noopener nofollow'}
        elif href.startswith('mailto:') or href.startswith('tel:'):
            a.attrs = {'href': href}
        else:
            a.unwrap()
    # paragraphs that only hold images -> gallery
    for p in list(b.find_all(['p', 'td'])):
        kids = [c for c in p.children if not (isinstance(c, NavigableString) and not c.strip())]
        if kids and all(isinstance(c, Tag) and (c.name == 'a' and 'lb' in (c.get('class') or [])) for c in kids):
            if p.name == 'td':
                continue
            n = len(kids)
            g = soup.new_tag('div', attrs={'class': f'gallery g{min(n, 4)}'})
            for c in kids:
                g.append(c.extract())
            p.replace_with(g)
    # merge consecutive galleries (e.g. 3+3 photos)
    for g in list(b.find_all('div', class_='gallery')):
        if g.decomposed:
            continue
        nxt = g.find_next_sibling()
        while nxt is not None and nxt.name == 'div' and 'gallery' in (nxt.get('class') or []) and g.parent is not None:
            for c in list(nxt.children):
                g.append(c.extract())
            dead = nxt; nxt = nxt.find_next_sibling(); dead.decompose()
        n = len(g.find_all('a', class_='lb'))
        g['class'] = ['gallery', f'g{min(n, 4) if n != 5 else 3}']
    # bullet paragraphs -> lists
    ps = b.find_all('p')
    i = 0
    while i < len(ps):
        p = ps[i]
        t = p.get_text()
        if BULLET.match(t) or (DASH.match(t) and len(t) < 220):
            run = [p]
            j = i + 1
            while j < len(ps) and ps[j] is run[-1].find_next_sibling() and (BULLET.match(ps[j].get_text()) or (DASH.match(ps[j].get_text()) and len(ps[j].get_text()) < 220)):
                run.append(ps[j]); j += 1
            if len(run) >= 2:
                ul = soup.new_tag('ul', attrs={'class': 'list'})
                run[0].insert_before(ul)
                for q in run:
                    li = soup.new_tag('li')
                    for c in list(q.contents):
                        li.append(c.extract())
                    first = li.contents[0] if li.contents else None
                    if isinstance(first, NavigableString):
                        first.replace_with(DASH.sub('', BULLET.sub('', str(first))))
                    elif first is not None and isinstance(first, Tag) and first.string:
                        first.string = DASH.sub('', BULLET.sub('', first.string))
                    ul.append(li); q.decompose()
            i = j
        else:
            i += 1
    # single p containing several <br>-separated dash lines -> list
    for p in list(b.find_all('p')):
        parts = [s.strip() for s in p.decode_contents().split('<br/>')]
        if len(parts) >= 3 and sum(1 for s in parts if DASH.match(BeautifulSoup(s, 'lxml').get_text() or '')) >= len(parts) - 1:
            ul = BeautifulSoup('<ul class="list">' + ''.join(f'<li>{DASH.sub("", s)}</li>' for s in parts if s) + '</ul>', 'lxml').ul
            p.replace_with(ul)
    # tables
    for t in list(b.find_all('table')):
        if t.find('img') and len(t.find_all('tr')) <= 1:
            t.unwrap(); continue
        for x in t.find_all(['tbody', 'thead']):
            x.unwrap()
        rows = t.find_all('tr')
        empty = all(not r.get_text(strip=True) for r in rows)
        if empty:
            t.decompose(); continue
        for r in rows:
            if not r.get_text(strip=True) and not r.find('img'):
                r.decompose()
        wrap = soup.new_tag('div', attrs={'class': 'table-wrap'})
        t.wrap(wrap)
        t['class'] = 'ptable'
    # headings: h1->h2, ids
    for h in b.find_all('h1'):
        h.name = 'h2'
    toc = []
    for n, h in enumerate(b.find_all(['h2', 'h3'])):
        t = h.get_text(' ', strip=True)
        if not t:
            h.decompose(); continue
        hid = f's{n+1}'
        h['id'] = hid
        if h.name == 'h2' or len(b.find_all('h2')) < 2:
            toc.append((hid, trunc(t, 60)))
    # p with only a button -> cta row; empty p cleanup
    for p in list(b.find_all('p')):
        if not p.get_text(strip=True) and not p.find(['img', 'a']):
            p.decompose(); continue
        kids = [c for c in p.children if not (isinstance(c, NavigableString) and not c.strip())]
        if kids and all(isinstance(c, Tag) and 'btn' in (c.get('class') or []) for c in kids):
            p['class'] = 'cta-row'
    for a in b.find_all('a', class_='btn'):
        if a.parent is b:
            w = soup.new_tag('p', attrs={'class': 'cta-row'}); a.wrap(w)
    # collapse duplicate consecutive CTA rows
    prev = None
    for p in b.find_all('p', class_='cta-row'):
        if prev is not None and prev.find_next_sibling() is p:
            p.decompose(); continue
        prev = p
    # stray <br> at block starts
    body = b.decode_contents()
    body = re.sub(r'(<br/>\s*){2,}', '<br/>', body)
    body = re.sub(r'<p>\s*(<br/>\s*)+', '<p>', body)
    body = body.replace('&nbsp;', ' ')
    return body, toc

def lead_of(raw, n=230):
    soup = BeautifulSoup(fix_phones(raw), 'lxml')
    for p in soup.find_all('p'):
        t = re.sub(r'\s+', ' ', p.get_text(' ')).strip()
        if len(t) > 70 and t[:60] not in HOME_INTRO and not BULLET.match(t) and 'грн' not in t[:40]:
            return trunc(t, n)
    t = text_of(raw)
    return trunc(t, n)

def images_of(raw, limit=8):
    out = []
    for src in re.findall(r'<img src="([^"]+)"', raw):
        k = img_key(src)
        if k and k not in out:
            out.append(k)
        if len(out) >= limit:
            break
    return out

# --------------------------------------------------------------------------- build structure
CAT_BY_PATH = {c['path']: c for c in SD.CATEGORIES}
ITEM_CAT = {}
for c in SD.CATEGORIES:
    for it in c['items']:
        ITEM_CAT[it] = c['path']
LANDING_CAT = {}
for cp, ls in SD.LANDINGS.items():
    for l in ls:
        LANDING_CAT[l] = cp

def pname(path):
    if path in SD.NAMES:
        return SD.NAMES[path]
    return clean_title(PAGES.get(path, {}).get('h1') or path)

STATIC_PAGES = ['catalog/', 'design-studio/', 'delivery/', 'contacts/', 'partnership/', 'mission/', 'testimonials/',
                'photogallery/', 'news/', 'art-requirements/', 'promo/', 'privacy-policy/', 'sitemap/', 'order/']
register('', kind='home')
for p in STATIC_PAGES:
    register(p, kind='static')
for c in SD.CATEGORIES:
    register(c['path'], kind='category')
    for it in c['items']:
        register(it, kind='product')
for l in LANDING_CAT:
    register(l, kind='product')
NEWS = sorted([p for p in PAGES if p.startswith('news/') and p != 'news/'], key=lambda p: PAGES[p].get('date') or '', reverse=True)
for p in NEWS:
    register(p, kind='article')
NEWS_PER = 12
NEWS_PAGES = math.ceil(len(NEWS) / NEWS_PER)
for i in range(2, NEWS_PAGES + 1):
    register(f'news/page/{i}/', kind='static')
# catalog pages not covered anywhere -> warn
for p in PAGES:
    if p.startswith('catalog/') and p not in REG and p not in SD.REDIRECTS:
        WARN.append('unmapped catalog page ' + p)

# --------------------------------------------------------------------------- jinja
env = Environment(loader=FileSystemLoader(os.path.join(SRC, 'templates')), autoescape=True, trim_blocks=True, lstrip_blocks=True)
env.globals.update(SD=SD, SITE=SD.SITE, CATS=SD.CATEGORIES, pname=pname, YEAR=datetime.date.today().year)

def nav_cats():
    out = []
    for c in SD.CATEGORIES:
        out.append({'path': c['path'], 'name': c['name'], 'short': c['short'], 'tagline': c['tagline'], 'icon': c['icon'],
                    'items': [{'path': it, 'name': pname(it)} for it in c['items']]})
    return out
NAV = nav_cats()
env.globals['NAV'] = NAV

def card(path, root, sizes='(max-width: 700px) 50vw, 320px'):
    key = SD.COVERS.get(path)
    if not key or key not in IMAGES:
        ims = images_of(PAGES.get(path, {}).get('html', ''), 1)
        key = ims[0] if ims else None
    raw = PAGES.get(path, {}).get('html', '')
    return {'path': path, 'name': pname(path), 'img': Markup(make_img(key, pname(path), root, sizes=sizes)) if key else '',
            'lead': trunc(lead_of(raw, 140), 120) if raw else ''}

def write(path, tpl, **ctx):
    depth = path.count('/')
    root = '../' * depth
    ctx.setdefault('root', root)
    ctx.setdefault('path', path)
    ctx.setdefault('canonical', BASE + path)
    ctx['img'] = lambda key, alt='', **kw: Markup(make_img(key, alt, root, **kw))
    out = env.get_template(tpl).render(**ctx)
    fn = os.path.join(OUT, path, 'index.html') if not path.endswith('.html') else os.path.join(OUT, path)
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, 'w').write(out)

def crumbs(path):
    cs = [('Головна', '')]
    if path.startswith('catalog/') or path in LANDING_CAT:
        cs.append(('Каталог', 'catalog/'))
        cp = ITEM_CAT.get(path) or LANDING_CAT.get(path)
        if cp and cp != path:
            cs.append((CAT_BY_PATH[cp]['name'], cp))
    elif path.startswith('news/') and path != 'news/':
        cs.append(('Блог', 'news/'))
    return cs

def seo_title(name, suffix='замовити у Києві та Харкові'):
    return f'{name} — {suffix} | LovePrint'

# --------------------------------------------------------------------------- render pages
def build():
    if os.path.exists(OUT):
        for f in os.listdir(OUT):
            if f in ('assets',):
                continue
            fp = os.path.join(OUT, f)
            shutil.rmtree(fp) if os.path.isdir(fp) else os.remove(fp)
    # assets (css/js/img sources live in src/assets)
    for sub in ('css', 'js', 'img'):
        s = os.path.join(SRC, 'assets', sub)
        if os.path.isdir(s):
            d = os.path.join(OUT, 'assets', sub)
            os.makedirs(d, exist_ok=True)
            for f in os.listdir(s):
                shutil.copy(os.path.join(s, f), os.path.join(d, f))
    for f in ('send.php', 'robots.txt', '.nojekyll', 'CNAME'):
        s = os.path.join(SRC, 'static', f)
        if os.path.exists(s):
            shutil.copy(s, os.path.join(OUT, f))

    # ---- home
    root = ''
    home_cats = []
    for c in SD.CATEGORIES:
        home_cats.append({**c, 'img': Markup(make_img(c['cover'], c['name'], root, sizes='(max-width: 700px) 100vw, 50vw')),
                          'items_n': len(c['items']), 'top': [(pname(i), i) for i in c['items'][:4]]})
    clients = [f'2013/07/logo{n}.gif' for n in range(1, 40) if f'2013/07/logo{n}.gif' in IMAGES]
    write('', 'home.html', title='Друкарня LovePrint — бірки, упаковка та поліграфія для брендів | Київ, Харків',
          description='Друкарня LovePrint: бірки для одягу, упаковка з картону, пакети, етикетки, календарі та рекламна поліграфія з логотипом. Власне виробництво з 2010 року, дизайн-студія, доставка по Україні та світу.',
          cats=home_cats, clients=clients, page='home', news=[article_card(p, root) for p in NEWS[:3]])

    # ---- catalog
    groups = []
    for c in SD.CATEGORIES:
        groups.append({**c, 'cards': [card(i, 'catalog/'.count('/') * '../') for i in c['items']]})
    write('catalog/', 'catalog.html', title='Каталог продукції друкарні LovePrint — бірки, упаковка, поліграфія',
          description='Повний каталог LovePrint: бірки для одягу, упаковка, пакети з логотипом, етикетки й наліпки, текстиль, рекламна та офісна поліграфія, POS-матеріали, зовнішня реклама.',
          groups=groups, h1='Каталог продукції', crumbs=crumbs('catalog/'))

    # ---- categories
    for c in SD.CATEGORIES:
        p = c['path']; r = '../' * p.count('/')
        raw = PAGES.get(p, {}).get('html', '')
        body, toc = process_body(raw, r, p, c['name']) if raw else ('', [])
        landings = [{'path': l, 'name': clean_title(PAGES[l]['h1'])} for l in SD.LANDINGS.get(p, []) if l in PAGES]
        write(p, 'category.html', title=seo_title(c['name']),
              description=trunc(f"{c['name']} з логотипом від друкарні LovePrint: {c['tagline'].lower()}. Власне виробництво, дизайн-студія, доставка по Україні.", 158),
              cat=c, cards=[card(i, r) for i in c['items']], body=Markup(body), toc=toc, landings=landings,
              crumbs=crumbs(p), h1=c['name'], lead=lead_of(raw) if raw else c['tagline'],
              others=[x for x in SD.CATEGORIES if x['path'] != p])

    # ---- products (+ landings)
    for p, meta in REG.items():
        if meta['kind'] != 'product':
            continue
        r = '../' * p.count('/')
        pg = PAGES[p]
        name = pname(p)
        cp = ITEM_CAT.get(p) or LANDING_CAT.get(p)
        cat = CAT_BY_PATH[cp]
        raw = pg['html']
        body, toc = process_body(raw, r, p, name)
        ims = images_of(raw, 7)
        cover = SD.COVERS.get(p)
        if cover and cover in IMAGES:
            ims = [cover] + [i for i in ims if i != cover]
        ims = ims[:5]
        siblings = [card(i, r) for i in cat['items'] if i != p][:4] if p in cat['items'] else [card(i, r) for i in cat['items'][:4]]
        is_ru = bool(re.search(r'[ыэъё]', text_of(raw)[:600]))
        lead = lead_of(raw)
        write(p, 'product.html', title=seo_title(name), description=trunc(lead, 155), name=name, cat=cat,
              body=Markup(body), toc=toc if len(toc) >= 3 else [], gallery=ims, crumbs=crumbs(p), lead=lead,
              siblings=siblings, is_ru=is_ru, og_image=ims[0] if ims else None)

    # ---- static/info pages
    simple_pages(root)
    # ---- blog
    for i in range(1, NEWS_PAGES + 1):
        items = NEWS[(i - 1) * NEWS_PER: i * NEWS_PER]
        p = 'news/' if i == 1 else f'news/page/{i}/'
        r = '../' * p.count('/')
        write(p, 'blog.html', title='Блог LovePrint — поради про бірки, упаковку та поліграфію' + (f' — сторінка {i}' if i > 1 else ''),
              description='Корисні статті друкарні LovePrint: як обрати бірки, упаковку, етикетки, календарі та рекламну поліграфію для бізнесу.',
              items=[article_card(x, r) for x in items], pageno=i, pages=NEWS_PAGES, crumbs=[('Головна', '')] + ([('Блог', 'news/')] if i > 1 else []), h1='Блог')
    for n, p in enumerate(NEWS):
        r = '../' * p.count('/')
        pg = PAGES[p]
        name = clean_title(pg['h1'] or pg['title'])
        body, toc = process_body(pg['html'], r, p, name)
        rel = [article_card(x, r) for x in (NEWS[n + 1:n + 4] if n + 4 <= len(NEWS) else NEWS[:3])]
        ims = images_of(pg['html'], 1)
        write(p, 'article.html', title=f'{name} | Блог LovePrint', description=trunc(lead_of(pg['html']), 155),
              name=name, body=Markup(body), date=fmt_date(pg.get('date')), crumbs=crumbs(p), related=rel,
              og_image=ims[0] if ims else None, is_ru=bool(re.search(r'[ыэъё]', text_of(pg['html'])[:600])))

    # ---- redirects
    for old, new in SD.REDIRECTS.items():
        r = '../' * old.count('/')
        write(old, 'redirect.html', target=new, title='Сторінку переміщено', description='', noindex=True)
    for p in PAGES:
        if p.startswith('bwg_gallery/'):
            slug = p.split('/')[1]
            r = '../' * p.count('/')
            write(p, 'redirect.html', target=f'photogallery/#{slug}', title='Фотогалерея', description='', noindex=True)
    # ---- 404
    write('404.html', '404.html', title='Сторінку не знайдено | LovePrint', description='', root='/uk/' if False else '', noindex=True)
    # ---- sitemap.xml
    urls = [BASE + p for p, m in REG.items() if p not in ('order/',)]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
          '\n'.join(f'  <url><loc>{u}</loc></url>' for u in urls) + '\n</urlset>\n'
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(xml)
    print(f'pages: {len(REG)}  warnings: {len(WARN)}')
    for w in sorted(set(WARN))[:40]:
        print('  WARN', w)

MONTHS = ['січня', 'лютого', 'березня', 'квітня', 'травня', 'червня', 'липня', 'серпня', 'вересня', 'жовтня', 'листопада', 'грудня']
def fmt_date(d):
    try:
        y, m, dd = map(int, (d or '')[:10].split('-'))
        return f'{dd} {MONTHS[m-1]} {y}'
    except Exception:
        return ''

def article_card(p, root):
    pg = PAGES[p]
    ims = images_of(pg['html'], 1)
    name = clean_title(pg['h1'] or pg['title'])
    return {'path': p, 'name': name, 'date': fmt_date(pg.get('date')), 'iso': (pg.get('date') or '')[:10],
            'img': Markup(make_img(ims[0], name, root, sizes='(max-width: 700px) 100vw, 400px')) if ims else '',
            'lead': trunc(lead_of(pg['html'], 160), 140)}

def simple_pages(root):
    def body_of(p, title=''):
        r = '../' * p.count('/')
        return process_body(PAGES[p]['html'], r, p, title)
    # design studio
    b, toc = body_of('design-studio/', 'Дизайн-студія LovePrint')
    ds_imgs = images_of(PAGES['design-studio/']['html'], 15)
    write('design-studio/', 'design.html', title='Дизайн-студія LovePrint — дизайн упаковки, етикеток, логотипів',
          description='Дизайн-студія LovePrint: розробка макетів поліграфії, логотипів, фірмового стилю, неймінг і дизайн упаковки. Візитка — від 200 грн, логотип — від 800 грн.',
          body=Markup(b), works=ds_imgs, crumbs=crumbs('design-studio/'), h1='Дизайн-студія')
    write('delivery/', 'delivery.html', title='Доставка та оплата — друкарня LovePrint',
          description='Доставка Новою поштою по всій Україні та в країни Європи й Америки. Для запуску замовлення в друк достатньо 50% передоплати.',
          crumbs=crumbs('delivery/'), h1='Доставка та оплата')
    write('contacts/', 'contacts.html', title='Контакти друкарні LovePrint — Київ, Харків',
          description='LovePrint: Київ, вул. Марганецька, 22; Харків, пр-т Гагаріна, 20. +38 (093) 771-19-46 (Viber, Telegram), +38 (050) 019-01-28. Пн–Пт 09:00–18:00.',
          crumbs=crumbs('contacts/'), h1='Контакти')
    b, _ = body_of('partnership/', 'Партнерство')
    write('partnership/', 'page.html', title='Партнерство з друкарнею LovePrint — умови для агенцій і постійних клієнтів',
          description='Спеціальні умови співпраці для постійних клієнтів, рекламних агентств, посередників і promo-організацій, а також для партнерів з Європи.',
          body=Markup(b), crumbs=crumbs('partnership/'), h1='Партнерство', eyebrow='Співпраця',
          lead='Спеціальні умови для постійних клієнтів, рекламних агентств, посередників і promo-організацій — в Україні та по всьому світу.')
    b, _ = body_of('mission/', 'Про LovePrint')
    write('mission/', 'page.html', title='Про друкарню LovePrint — місія та історія з 2010 року',
          description='LovePrint — друкарня з 2010 року: власна база офсетних і цифрових машин, широкоформатний друк і дизайн-студія. Місія — ідеальні умови обслуговування, якості та ціни.',
          body=Markup(b), crumbs=crumbs('mission/'), h1='Про LovePrint', eyebrow='Місія',
          lead='Головна місія друкарні LovePrint — створити ідеальні умови обслуговування, якості і ціни поліграфічної і рекламної продукції.')
    b, _ = body_of('art-requirements/', 'Вимоги до макетів')
    write('art-requirements/', 'page.html', title='Вимоги до макетів — друкарня LovePrint',
          description='Технічні вимоги LovePrint до макетів: формати файлів, вильоти під обріз, CMYK, роздільна здатність 300 dpi, вимоги до макетів упаковки та коробок.',
          body=Markup(b), crumbs=crumbs('art-requirements/'), h1='Вимоги до макетів', eyebrow='Для дизайнерів',
          lead='Підготуйте файли за цими правилами — і замовлення піде в друк без затримок. Немає можливості підготувати макет? Його зробить наша дизайн-студія.')
    b, _ = body_of('privacy-policy/', 'Політика конфіденційності')
    write('privacy-policy/', 'page.html', title='Політика конфіденційності — LovePrint', description='Політика конфіденційності сайту друкарні LovePrint.',
          body=Markup(b), crumbs=crumbs('privacy-policy/'), h1='Політика конфіденційності', eyebrow='Документи', lead='', narrow=True)
    # promo (Акції) = home promos + discounts table
    b, _ = body_of('discounts/', 'Акції')
    write('promo/', 'promo.html', title='Акції та знижки друкарні LovePrint',
          description='Актуальні акції LovePrint: 100 бірок у подарунок, кріплення в подарунок, комплекти для дизайнерів зі знижкою до 40%, листівки у збірних тиражах до −70%.',
          body=Markup(b), crumbs=crumbs('promo/'), h1='Акції та знижки')
    # testimonials
    write('testimonials/', 'testimonials.html', title='Відгуки клієнтів про друкарню LovePrint',
          description='Листи подяки та відгуки компаній, які друкують у LovePrint: АгроРось, Веко Меблі, Лентер, Agrana Fruit Ukraine та інші.',
          crumbs=crumbs('testimonials/'), h1='Відгуки клієнтів',
          clients=[f'2013/07/logo{n}.gif' for n in range(1, 40) if f'2013/07/logo{n}.gif' in IMAGES])
    # gallery
    gals = []
    for gname, slugs in SD.GALLERY_GROUPS:
        for s in slugs:
            p = f'bwg_gallery/{s}/'
            if p not in PAGES:
                continue
            ks = []
            for src in PAGES[p]['imgs']:
                k = img_key(src)
                if k and k not in ks:
                    ks.append(k)
            if ks:
                gals.append({'slug': s, 'title': SD.GALLERY_TITLES.get(s, s), 'group': gname, 'imgs': ks})
    write('photogallery/', 'gallery.html', title='Фотогалерея робіт друкарні LovePrint',
          description='Фото виготовлених бірок, упаковки, пакетів, етикеток, календарів і поліграфії від LovePrint.',
          gals=gals, groups=[g for g, _ in SD.GALLERY_GROUPS], crumbs=crumbs('photogallery/'), h1='Фотогалерея робіт')
    # order
    write('order/', 'order.html', title='Замовити друк — заявка на прорахунок | LovePrint',
          description='Залиште заявку на прорахунок вартості бірок, упаковки чи поліграфії — менеджер LovePrint зв’яжеться з вами.',
          crumbs=crumbs('order/'), h1='Заявка на прорахунок')
    # html sitemap
    write('sitemap/', 'sitemap.html', title='Карта сайту — LovePrint', description='Усі сторінки сайту друкарні LovePrint.',
          crumbs=crumbs('sitemap/'), h1='Карта сайту',
          landings=[(clean_title(PAGES[l]['h1']), l) for l in LANDING_CAT],
          news=[(clean_title(PAGES[p]['h1'] or PAGES[p]['title']), p) for p in NEWS])

if __name__ == '__main__':
    build()
