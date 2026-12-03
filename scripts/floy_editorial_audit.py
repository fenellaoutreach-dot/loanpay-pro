"""Inventory editorial material for human review, not professional certification."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json
import re
import os
ROOT=Path(__file__).resolve().parents[1]/"dist-floy"
class Content(HTMLParser):
    def __init__(self,s):
        super().__init__();self.main=False;self.text=[];self.sources=set();self.feed(s)
    def handle_starttag(self,t,attrs):
        if t=="main":self.main=True
        a=dict(attrs)
        if self.main and t=="a":
            h=a.get("href","");u=urlsplit(h)
            if u.scheme=="https" and u.hostname not in ("floy.pro","github.com"):self.sources.add(h)
    def handle_endtag(self,t):
        if t=="main":self.main=False
    def handle_data(self,s):
        if self.main:self.text.append(s)
rows=[]
for section in ("guides","blog"):
    for f in sorted((ROOT/section).glob("*/index.html")):
        p=Content(f.read_text(encoding="utf-8"))
        body=" ".join(p.text)
        rows.append({"path":"/"+str(f.parent.relative_to(ROOT))+"/","main_words_including_navigation":len(re.findall(r"\b[\w’'-]+\b",body)),"sources":sorted(p.sources),"review_flags":(["missing_external_reference"] if not p.sources else [])})
report={"scope":"structural inventory only; external URL reachability, factual accuracy and expert validation are not certified","pages":len(rows),"guides":sum(x["path"].startswith("/guides/") for x in rows),"blogs":sum(x["path"].startswith("/blog/") for x in rows),"pages_without_external_reference":[x["path"] for x in rows if not x["sources"]],"inventory":rows}
Path("floy-editorial-audit.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({k:v for k,v in report.items() if k!="inventory"},ensure_ascii=False,indent=2))
if os.getenv("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"],"a",encoding="utf-8") as f:
        f.write("## Editorial inventory\n\n"+str(len(rows))+" pages inspected structurally; "+str(len(report["pages_without_external_reference"]))+" lack external reference. This does not certify factual accuracy.\n")
