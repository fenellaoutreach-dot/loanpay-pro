"""Check canonical URLs, metadata, crawl links and production responses."""
import concurrent.futures as cf
import pathlib, sys, urllib.parse as u, urllib.request as req, urllib.error, xml.etree.ElementTree as ET
from html.parser import HTMLParser
ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = 'https://loanpay.pro'
errors = []
def check(ok, msg):
    if not ok: errors.append(msg)
class Page(HTMLParser):
    def __init__(self, content):
        super().__init__()
        self.title = ''; self.in_title = False; self.canon = []; self.desc = []; self.h1 = 0
        self.links = []; self.assets = []; self.robots = []; self.lang = None
        self.feed(content)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html': self.lang = a.get('lang')
        if tag == 'title': self.in_title = True
        if tag == 'h1': self.h1 += 1
        if tag == 'link' and 'canonical' in a.get('rel','').split(): self.canon.append(a.get('href'))
        if tag == 'meta' and a.get('name') == 'description': self.desc.append(a.get('content',''))
        if tag == 'meta' and a.get('name') == 'robots': self.robots.append(a.get('content',''))
        if tag == 'a' and a.get('href'): self.links.append(a['href'])
        if tag in ('img','script') and a.get('src'): self.assets.append(a['src'])
        if tag == 'link' and a.get('rel') in ('stylesheet','icon') and a.get('href'): self.assets.append(a['href'])
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
    def handle_data(self, data):
        if self.in_title: self.title += data
def page_path(url):
    p = u.urlsplit(url).path.lstrip('/')
    return ROOT / (p + 'index.html' if not p or p.endswith('/') else p)
def meta(p, url):
    check(p.lang == 'fr', f'{url}: expected lang=fr, got {p.lang}')
    check(p.canon == [url], f'{url}: canonical {p.canon}')
    check(p.h1 == 1, f'{url}: H1 count {p.h1}')
    check(bool(p.title.strip()) and len(p.desc)==1 and bool(p.desc[0].strip()), f'{url}: missing title/description')
    check(not any('noindex' in x.lower() for x in p.robots), f'{url}: noindex')
def sitemap(content):
    return [x.text for x in ET.fromstring(content).findall('{*}url/{*}loc')]
urls = sitemap((ROOT/'sitemap.xml').read_text())
check(len(urls)==len(set(urls)), 'Duplicate sitemap URL')
actual = {BASE+'/'+str(p.relative_to(ROOT)).removesuffix('index.html') for p in ROOT.rglob('index.html') if '.git' not in p.parts}
check(set(urls)==actual, 'Sitemap differs from published index.html pages: '+str(set(urls)^actual))
check('Sitemap: '+BASE+'/sitemap.xml' in (ROOT/'robots.txt').read_text(), 'Missing robots sitemap')
titles, descriptions = set(), set()
for url in urls:
    check(url.startswith(BASE+'/') and url.endswith('/'), f'Noncanonical sitemap URL {url}')
    path = page_path(url)
    if not path.is_file(): errors.append(f'Missing file {path}'); continue
    p = Page(path.read_text())
    meta(p,url)
    check(p.title not in titles, f'Duplicate title: {url}'); titles.add(p.title)
    for d in p.desc:
        check(d not in descriptions, f'Duplicate description: {url}'); descriptions.add(d)
    for href in p.links+p.assets:
        target=u.urljoin(url,href)
        if u.urlsplit(target).netloc != u.urlsplit(BASE).netloc: continue
        check(not u.urlsplit(target).path.endswith('.html'), f'{url}: noncanonical link {href}')
        check(page_path(target).is_file(), f'{url}: broken local target {href}')
print(f'Source audit: {len(urls)} sitemap pages checked.')
def get(url):
    request=req.Request(url,headers={'User-Agent':'LoanPay-SEO-Audit/1.0'})
    try:
        with req.urlopen(request,timeout=25) as response:
            return response.status,response.geturl(),response.headers,response.read().decode('utf-8',errors='replace')
    except urllib.error.HTTPError as e:
        return e.code,e.geturl(),e.headers,e.read().decode('utf-8',errors='replace')
def live(url):
    try:
        status,final,headers,body=get(url)
        check(status==200 and final==url, f'{url}: HTTP {status}, final {final}')
        check('noindex' not in headers.get('X-Robots-Tag','').lower(), f'{url}: X-Robots-Tag noindex')
        meta(Page(body),url)
    except Exception as e: errors.append(f'{url}: {e}')
if '--live' in sys.argv:
    try:
        status,_,_,body=get(BASE+'/sitemap.xml')
        check(status==200 and set(sitemap(body))==set(urls),'Live sitemap differs from repository')
        status,_,_,body=get(BASE+'/robots.txt')
        check(status==200 and 'Sitemap: '+BASE+'/sitemap.xml' in body,'Live robots missing sitemap')
        status,_,_,_=get(BASE+'/.well-known/loanpay-audit-nonexistent-404')
        check(status==404,f'Missing URL returned {status}, expected 404')
        with cf.ThreadPoolExecutor(max_workers=5) as pool: list(pool.map(live,urls))
        print(f'Live audit: {len(urls)} sitemap URLs checked.')
    except Exception as e: errors.append(f'Live audit failed: {e}')
for e in errors: print('FAIL:',e)
if errors: sys.exit(1)
print('All configured SEO checks passed.')
