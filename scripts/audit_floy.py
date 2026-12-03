"""Static link audit of the generated Floy preview."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,unquote
import xml.etree.ElementTree as ET
import json
import sys
import os
ROOT=Path(__file__).resolve().parents[1]/"dist-floy"
BASE="https://floy.pro"
class Page(HTMLParser):
    def __init__(self,s):
        super().__init__();self.links=[];self.ids=set();self.title=0;self.desc=0;self.feed(s)
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if a.get("id"): self.ids.add(a["id"])
        if t=="a" and a.get("href"): self.links.append(a["href"])
        if t in ("script","img") and a.get("src"): self.links.append(a["src"])
        if t=="link" and a.get("rel") in ("stylesheet","icon") and a.get("href"): self.links.append(a["href"])
        if t=="title": self.title+=1
        if t=="meta" and a.get("name")=="description" and a.get("content"): self.desc+=1
def file_for(path):
    p=ROOT/unquote(path.lstrip("/"))
    return p/"index.html" if p.is_dir() else p
paths=[urlsplit(x.text).path for x in ET.parse(ROOT/"sitemap.xml").findall("{*}url/{*}loc")]
pages={p:Page(file_for(p).read_text(encoding="utf-8")) for p in paths}
issues=set()
actual={"/"+p.relative_to(ROOT).as_posix().removesuffix("index.html") for p in ROOT.rglob("index.html")}
if actual!=set(paths): issues.add("Sitemap mismatch: "+str(actual^set(paths)))
if len(paths)!=len(set(paths)): issues.add("Duplicate sitemap URLs")
for p,page in pages.items():
    if page.title!=1 or page.desc!=1: issues.add(f"{p}: metadata counts")
    for h in page.links:
        target=urlsplit(urljoin(BASE+p,h))
        if target.netloc!="floy.pro" or target.scheme not in ("http","https"): continue
        if not file_for(target.path).is_file(): issues.add(f"{p}: missing {h}")
        if target.path.endswith(".html"): issues.add(f"{p}: legacy HTML URL {h}")
        if target.fragment and target.path in pages and unquote(target.fragment) not in pages[target.path].ids:
            issues.add(f"{p}: missing fragment {h}")
# Article-specific structured data and image integrity checks.
from datetime import datetime
import re
import struct
for path in paths:
    if not path.startswith("/blog/") or path=="/blog/": continue
    html=file_for(path).read_text(encoding="utf-8")
    graphs=[json.loads(raw) for raw in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',html,re.S)]
    nodes=[node for graph in graphs for node in graph.get("@graph",[graph])]
    articles=[node for node in nodes if node.get("@type")=="Article"]
    if len(articles)!=1:
        issues.add(f"{path}: Article count"); continue
    art=articles[0]
    dates=[]
    for key in ("datePublished","dateModified"):
        try:
            dt=datetime.fromisoformat(art[key].replace("Z","+00:00"))
            if dt.utcoffset() is None: raise ValueError("timezone missing")
            dates.append(dt)
        except (KeyError,ValueError,TypeError): issues.add(f"{path}: invalid {key}")
    if len(dates)==2 and dates[1]<dates[0]:issues.add(f"{path}: modified before published")
    author=art.get("author",{})
    author_id=author.get("@id")
    author_node=next((n for n in nodes if author_id and n.get("@id")==author_id),{})
    if not (author.get("url") or author_node.get("url")):issues.add(f"{path}: author URL missing")
    if author.get("url") and author_node.get("url"):issues.add(f"{path}: duplicate author Organization URL")
    pub=art.get("publisher",{}).get("@id")
    if not any(n.get("@id")==pub and n.get("@type")=="Organization" and n.get("name") and n.get("url") and n.get("logo") for n in nodes):issues.add(f"{path}: publisher identity unresolved")
    imgs=art.get("image",[])
    if len(imgs)!=3 or len(set(imgs))!=3:issues.add(f"{path}: image variants missing")
    for image,dims in zip(imgs,[(1200,675),(1200,900),(1200,1200)]):
        u=urlsplit(image);f=file_for(u.path)
        if u.netloc!="floy.pro" or not f.is_file():issues.add(f"{path}: missing local schema image");continue
        with f.open("rb") as stream:header=stream.read(24)
        if len(header)!=24 or header[:8]!=b"\x89PNG\r\n\x1a\n" or struct.unpack(">II",header[16:24])!=dims:issues.add(f"{path}: invalid PNG dimensions")
    if imgs and not any(h==urlsplit(imgs[0]).path for h in pages[path].links):issues.add(f"{path}: schema cover not visible in HTML")
report={"pages":len(paths),"blog_articles":sum(p.startswith("/blog/") and p!="/blog/" for p in paths),"links_and_assets_inspected":sum(len(p.links) for p in pages.values()),"findings":sorted(issues)}
print(json.dumps(report,ensure_ascii=False,indent=2))
if os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"],"a",encoding="utf-8") as f: f.write("## Floy static audit\n\n"+str(len(paths))+" pages; "+str(len(issues))+" findings\n\n"+ "\n".join("- "+i for i in sorted(issues))+"\n")
if issues: sys.exit(1)
