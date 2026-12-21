"""HTTP-only production health check: does not execute analytics or ad JavaScript."""
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET
import json
BASE='https://floy.pro'
FRAME='https://floy-finance.pages.dev'
def get(url):
    req=Request(url,headers={'User-Agent':'FloyProductionHealthAudit/1.0','Accept':'text/html,application/xml,*/*'})
    try:
        with urlopen(req,timeout=20) as response:
            return response.status,response.geturl(),{k.lower():v for k,v in response.headers.items()},response.read().decode('utf-8','replace')
    except HTTPError as e:
        return e.code,e.geturl(),{k.lower():v for k,v in e.headers.items()},e.read().decode('utf-8','replace')
def check(url):
    status,final,h,body=get(url)
    frame=url.startswith(FRAME)
    out={'url':url,'final':final,'http':status,'challenge':h.get('cf-mitigated',''),'robots_header':h.get('x-robots-tag','')}
    if frame:
        out.update(frame_policy=h.get('content-security-policy',''),x_frame_options=h.get('x-frame-options',''),bootstrap='floy-ad-status' in body)
    else:
        out.update(beacon='static.cloudflareinsights.com/beacon.min.js' in body,ad_loader='/floy-ads.js' in body,canonical=('rel="canonical"' in body and url in body))
    return out
def main():
    status,_,_,xml=get(BASE+'/sitemap.xml')
    assert status==200, 'Sitemap unavailable'
    urls=[x.text for x in ET.fromstring(xml).findall('{*}url/{*}loc')]
    posts=[u for u in urls if '/blog/' in u and u!=BASE+'/blog/']
    targets=[BASE+'/',BASE+'/blog/',BASE+'/salaire-brut-net/',BASE+'/guides/',BASE+'/lending/']+posts[:3]+posts[-2:]
    targets+= [FRAME+'/ad-units/'+name for name in ('native','rectangle','mobile','leaderboard','banner','skyscraper','smallsky')]
    print('Sitemap URLs:',len(urls),flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        result=list(pool.map(check,targets))
    for item in result:print(json.dumps(item,ensure_ascii=False),flush=True)
    failures=[p for p in result if p['http']!=200 or p['challenge'] or (p['url'].startswith(BASE) and (p['url']!=p['final'] or 'noindex' in p['robots_header'].lower() or not p['ad_loader'] or not p['beacon'])) or (p['url'].startswith(FRAME) and (p['x_frame_options'] or 'https://floy.pro' not in p['frame_policy'] or not p['bootstrap']))]
    print('Findings:',json.dumps(failures,ensure_ascii=False),flush=True)
    if failures:raise SystemExit(1)
if __name__=='__main__':main()
