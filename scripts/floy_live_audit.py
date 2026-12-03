"""Verify the actual Floy deployment without altering indexing or DNS."""
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from urllib.parse import urlsplit
from html.parser import HTMLParser
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET
import os,json,sys
BASE="https://floy.pro"
INDEXING_ENABLED=os.getenv("FLOY_INDEXING","disabled").lower()=="enabled"
class Page(HTMLParser):
    def __init__(self,body):
        super().__init__();self.canonical=[];self.robots=[];self.h1=0;self.lang="";self.feed(body)
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t=="html":self.lang=a.get("lang","")
        if t=="h1":self.h1+=1
        if t=="link" and "canonical" in a.get("rel","").split():self.canonical.append(a.get("href"))
        if t=="meta" and a.get("name","").lower()=="robots":self.robots.append(a.get("content",""))
def get(url):
    try:
        with urlopen(Request(url,headers={"User-Agent":"FloyFinanceDeploymentAudit/1.0"}),timeout=20) as r:
            return r.status,r.geturl(),dict(r.headers.items()),r.read().decode("utf-8","replace")
    except HTTPError as e:return e.code,e.geturl(),dict(e.headers.items()),e.read().decode("utf-8","replace")
def check(url):
    findings=[]
    try:
        status,final,headers,body=get(url);p=Page(body);h={k.lower():v for k,v in headers.items()}
        if status!=200 or final!=url:findings.append(f"HTTP {status} final {final}")
        if p.canonical!=[url]:findings.append(f"canonical {p.canonical}")
        if p.h1!=1 or p.lang!="fr":findings.append(f"H1/language {p.h1}/{p.lang}")
        header_noindex="noindex" in h.get("x-robots-tag","").lower()
        meta_noindex=any("noindex" in x.lower() for x in p.robots)
        if INDEXING_ENABLED and (header_noindex or meta_noindex):findings.append("unexpected noindex on production")
        if not INDEXING_ENABLED and not (header_noindex and meta_noindex):findings.append("expected preview noindex protection missing")
        if "Nous ne sommes pas un prêteur" in body:findings.append("legacy tagline")
        if "https://loanpay.pro/" in body:findings.append("legacy domain")
    except Exception as e:findings.append(str(e))
    return {"url":url,"findings":findings}
def main():
    report={"site":BASE,"indexing_mode":"production_index" if INDEXING_ENABLED else "preview_noindex","findings":[],"pages":[],"redirects":[]}
    try:
        status,_,_,xml=get(BASE+"/sitemap.xml")
        assert status==200,f"sitemap HTTP {status}"
        urls=[x.text for x in ET.fromstring(xml).findall("{*}url/{*}loc")]
        assert urls and len(urls)==len(set(urls)) and all(x.startswith(BASE+"/") for x in urls),"invalid sitemap URLs"
        status,_,_,robots=get(BASE+"/robots.txt")
        assert status==200 and f"Sitemap: {BASE}/sitemap.xml" in robots,"robots sitemap missing"
        with ThreadPoolExecutor(max_workers=6) as pool:report["pages"]=list(pool.map(check,urls))
        status,_,_,_=get(BASE+"/.well-known/floy-audit-missing-page")
        if status!=404:report["findings"].append(f"missing URL HTTP {status}, expected 404")
    except Exception as e:report["findings"].append(str(e))
    for endpoint in ["http://floy.pro/blog/","https://www.floy.pro/blog/","https://floy-finance.pages.dev/blog/"]:
        try:
            status,final,headers,_=get(endpoint)
            report["redirects"].append({"source":endpoint,"status":status,"final":final,"canonical_target":final==BASE+"/blog/","x_robots_tag":next((v for k,v in headers.items() if k.lower()=="x-robots-tag"),"")})
        except Exception as e:report["redirects"].append({"source":endpoint,"error":str(e)})
    failed=[p for p in report["pages"] if p["findings"]]
    print(json.dumps(report,ensure_ascii=False,indent=2))
    with open("floy-live-audit.json","w",encoding="utf-8") as f:json.dump(report,f,ensure_ascii=False,indent=2)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"],"a",encoding="utf-8") as f:
            f.write(f"## Floy live verification\n\nPages checked: {len(report['pages'])}; failed: {len(failed)}\n\n")
            f.write("\n".join("- "+x for x in report["findings"])+"\n")
            f.write("\n".join("- "+p["url"]+": "+", ".join(p["findings"]) for p in failed)+"\n")
            f.write("\n### Redirect diagnostics (not release assertions)\n"+ "\n".join("- "+str(x) for x in report["redirects"]))
    if report["findings"] or failed or not report["pages"]:sys.exit(1)
if __name__=="__main__":main()
