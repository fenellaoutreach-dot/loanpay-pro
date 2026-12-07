"""All-page content inventory: triage signals, not a search ranking or expert certification."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, urljoin
from collections import defaultdict, Counter
import xml.etree.ElementTree as ET
import hashlib
import json
import re
import os

ROOT=Path(__file__).resolve().parents[1]/"dist-floy"
BASE="https://floy.pro"
WORD=re.compile(r"\b[\w’'-]+\b")
class Content(HTMLParser):
    def __init__(self,s):
        super().__init__();self.main=False;self.skip=0;self.text=[];self.sources=set();self.links=set();self.title=False;self.titles=[];self.desc="";self.forms=0;self.h2=0;self.feed(s)
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t=="title":self.title=True
        if t=="meta" and a.get("name")=="description":self.desc=a.get("content","")
        if t=="main":self.main=True
        if t in ("script","style","template"):self.skip+=1
        if not self.main:return
        if t=="form":self.forms+=1
        if t=="h2":self.h2+=1
        if t=="a":
            h=a.get("href","");u=urlsplit(urljoin(BASE,h))
            if u.scheme in ("https","http"):
                if u.hostname=="floy.pro":self.links.add(u.path)
                elif u.hostname!="github.com":self.sources.add(h)
    def handle_endtag(self,t):
        if t=="title":self.title=False
        if t=="main":self.main=False
        if t in ("script","style","template"):self.skip=max(0,self.skip-1)
    def handle_data(self,s):
        if self.title:self.titles.append(s)
        if self.main and not self.skip:self.text.append(s)

paths=[urlsplit(x.text).path for x in ET.parse(ROOT/"sitemap.xml").findall("{*}url/{*}loc")]
rows=[]; inbound=Counter(); groups=defaultdict(list); titles=defaultdict(list); descriptions=defaultdict(list)
for path in paths:
    f=ROOT/path.lstrip("/")/"index.html"
    p=Content(f.read_text(encoding="utf-8"))
    body=" ".join(" ".join(p.text).split())
    words=len(WORD.findall(body))
    kind="blog" if path.startswith("/blog/") and path!="/blog/" else "guide" if path.startswith("/guides/") and path!="/guides/" else "calculator" if p.forms and path != "/" else "hub_or_policy"
    flags=[]
    if kind in ("blog","guide") and not p.sources:flags.append("missing_external_reference")
    if kind in ("blog","guide") and words<350:flags.append("short_editorial_review")
    if kind=="calculator" and words<250:flags.append("calculator_explanation_review")
    if kind=="calculator" and not p.sources:flags.append("calculator_source_review")
    fingerprint=hashlib.sha256(body.casefold().encode()).hexdigest()
    groups[fingerprint].append(path)
    titles[" ".join(p.titles).strip().casefold()].append(path)
    descriptions[p.desc.strip().casefold()].append(path)
    for dest in p.links-{path}:inbound[dest]+=1
    rows.append({"path":path,"kind":kind,"main_words_including_navigation":words,"sources":sorted(p.sources),"contextual_outlinks":len(p.links-{path}),"review_flags":flags})
for row in rows:
    row["contextual_inlinks"]=inbound[row["path"]]
    if row["kind"] in ("blog","guide","calculator") and not row["contextual_inlinks"]:row["review_flags"].append("no_main_content_inlink")
counts=Counter(r["kind"] for r in rows)
flags=Counter(flag for r in rows for flag in r["review_flags"])
report={"scope":"All sitemap pages, static structure only. Word counts include main-area UI and links; short pages are triage signals, not thin-content determinations. No factual accuracy, source reachability, AdSense approval or expert validation is certified.","pages":len(rows),"guides":counts["guide"],"blogs":counts["blog"],"calculators":counts["calculator"],"categories":dict(counts),"review_flag_counts":dict(flags),"pages_without_external_reference":[r["path"] for r in rows if "missing_external_reference" in r["review_flags"]],"duplicate_main_content_groups":[v for v in groups.values() if len(v)>1],"duplicate_title_groups":[v for v in titles.values() if len(v)>1],"duplicate_description_groups":[v for v in descriptions.values() if len(v)>1],"inventory":rows}
Path("floy-editorial-audit.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({k:v for k,v in report.items() if k!="inventory"},ensure_ascii=False,indent=2))
if os.getenv("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"],"a",encoding="utf-8") as f:
        f.write("## Floy Phase 4 content inventory\n\n"+str(len(rows))+" sitemap pages inspected structurally.\n\n")
        f.write("| Review flag | Pages |\n|---|---:|\n")
        for flag,count in sorted(flags.items()):f.write(f"| {flag} | {count} |\n")
        f.write("\nThis inventory prioritizes manual review; it does not certify factual accuracy or AdSense approval.\n")
