#!/usr/bin/env python3
"""Build a non-indexable Floy Finance preview from the existing static site."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
import json
import os
import re
import shutil
import urllib.parse as url
import xml.etree.ElementTree as ET
from floy_blog import build_blog
from floy_tool_examples import EXAMPLES, REFERENCES

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist-floy"
BASE = "https://floy.pro"
OLD = "https://loanpay.pro"
ISSUES = "https://github.com/fenellaoutreach-dot/loanpay-pro/issues"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
SUPPORT = re.compile(r'<aside\b[^>]*(?:class="support-strip"|id="support-nudge")[^>]*>[\s\S]*?</aside>', re.I)
SUPPORT_LINK = re.compile(r'(?: · )?<a\b[^>]*href=["\x27](?:(?:https://loanpay\.pro|https://floy\.pro)?/support/?|(?:\.\./)+support/?|support/?(?:index\.html)?)["\x27][^>]*>[\s\S]*?</a>', re.I)
MAIL_LINK = re.compile(r'<a\b[^>]*href=["\x27]mailto:contact@loanpay\.pro["\x27][^>]*>[\s\S]*?</a>', re.I)
INDEXING_ENABLED = os.environ.get("FLOY_INDEXING", "disabled").lower() == "enabled"
NOINDEX = '<meta name="robots" content="noindex,follow">'
INDEX = '<meta name="robots" content="index,follow,max-image-preview:large">'
EMAIL = "contact@floy.pro"
LOGO = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256"><title>Floy Finance</title><rect width="256" height="256" rx="56" fill="#5942cb"/><g fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"><path d="M75 195V60h112M75 120h83"/><path d="m137 195 45-45m-30 0h30v30"/></g></svg>'

def brand(s):
    # Preserve the existing issue tracker URL; the repository has not been renamed.
    s = s.replace(ISSUES, "__FLOY_EXISTING_ISSUES__")
    s = re.sub(r'(?i)loanpay\.pro', 'floy.pro', s)
    s = s.replace('LoanPay<b>.pro</b>', 'Floy<b>.pro</b>')
    s = s.replace('LoanPay.', 'Floy.').replace('LoanPay', 'Floy Finance')
    s = s.replace('LOANPAY', 'FLOY FINANCE').replace('loanpay', 'floy')
    return s.replace("__FLOY_EXISTING_ISSUES__", ISSUES)

def transform_html(s, rel):
    s = SUPPORT_LINK.sub("", SUPPORT.sub("", s))
    s = re.sub(r'<meta\b[^>]*(?:google-site-verification|google-adsense-account)[^>]*>', '', s, flags=re.I)
    s = brand(s)
    # The search icon remains visible when the mobile layout hides the text.
    s = s.replace(
        '<a class="ws-search" href="/#tools">',
        '<a class="ws-search" href="/#tools" aria-label="Rechercher un outil financier">',
    )
    s = s.replace('app.js?v=20261130-fr2', 'app.js?v=20261204-breadcrumbs')
    s = re.sub(r"\s*Nous ne sommes pas un pr[êe]teur\s*\.", "", s, flags=re.I)
    s = s.replace("Les contributions facultatives soutiennent le projet indépendant, pas une demande de prêt ou un investissement.", "")
    # Remove possible legacy ownership/analytics/ads integrations from the preview.
    s = re.sub(r'<script\b[^>]*src=["\x27][^"\x27]*(?:googletagmanager|googlesyndication|google-analytics)[^"\x27]*["\x27][^>]*>[\s\S]*?</script>', '', s, flags=re.I)
    s = re.sub(r'<meta\b[^>]*name=["\x27]robots["\x27][^>]*>', '', s, flags=re.I)
    robots_meta = INDEX if INDEXING_ENABLED and rel != Path('404.html') else NOINDEX
    s = re.sub(r'</head>', robots_meta + '</head>', s, count=1, flags=re.I)
    s = re.sub(r'(<kbd>)86 outils(</kbd>)', r'\g<1>96 outils\2', s)
    if rel == Path("index.html"):
        # Keep both homepage styles in cascade order without a network round trip.
        def inline_home_styles(match):
            filename = match[1]
            css = brand((ROOT / filename).read_text(encoding="utf-8"))
            return f'<style data-source="{filename}">{css}</style>'

        s = re.sub(
            r'<link href="\./((?:style|workspace)\.css)(?:\?[^"]*)?" rel="stylesheet"\s*/?>',
            inline_home_styles,
            s,
        )
        s = s.replace('Floy.pro — Calculateurs financiers gratuits en français', 'Floy Finance — Calculateurs financiers gratuits en français')
        s = s.replace('"name":"Floy.pro"', '"name":"Floy Finance"')
    if rel == Path("about/index.html"):
        s = s.replace('</main>', '<section class="article"><h2>Indépendance du projet</h2><p>Floy Finance est un projet éducatif indépendant, sans affiliation avec Floy GmbH ni avec ses logiciels médicaux.</p></section></main>')
    # Receiving address verified by the owner. Keep it distinct from Contact navigation.
    def ensure_footer_email(match):
        footer = match.group(0)
        if 'mailto:contact@floy.pro' not in footer:
            footer = footer.replace('</footer>', '<p class="fine-print"><a href="mailto:contact@floy.pro">contact@floy.pro</a></p></footer>', 1)
        return footer
    s = re.sub(r'<footer\b[^>]*>[\s\S]*?</footer>', ensure_footer_email, s, flags=re.I)
    if rel == Path("privacy/index.html"):
        s = re.sub(r'<p>Un horodatage dans le stockage local[\s\S]*?</p>', '', s, count=1)
        s = s.replace(' Les contributions sur TRON ne sont pas anonymes par défaut. Les données traitées par l’hébergeur et la blockchain peuvent relever de politiques distinctes.', ' Les requêtes HTTP sont traitées par notre hébergeur Cloudflare pour fournir et sécuriser le service. Les images éditoriales hébergées par des tiers peuvent entraîner une requête vers leur serveur.')
        s = s.replace('Les messages sont acheminés vers notre messagerie par un prestataire de routage.', 'Les messages sont acheminés vers notre messagerie par Cloudflare Email Routing. Ils servent à traiter les demandes et à assurer leur suivi.')
    if rel == Path("methodology/index.html"):
        s = s.replace(' ; le soutien volontaire ne conditionne pas l’accès aux outils', '')
        s = s.replace('Les hypothèses figurent sur chaque page.', 'Les hypothèses figurent sur chaque page. La rédaction et les outils peuvent être préparés avec une assistance automatisée ; les références officielles et les limites doivent être examinées avant toute décision. Aucun contrôle par un professionnel agréé n’est revendiqué.')
    if rel == Path("contact/index.html"):
        contact_main = '<main id="main" class="wrap main"><article class="article"><h2>Écrivez à Floy Finance</h2><p>Questions sur les outils, signalements d’erreurs, suggestions éditoriales ou demandes de partenariat : <a href="mailto:contact@floy.pro">contact@floy.pro</a>.</p><p><a href="mailto:contact@floy.pro">Envoyer un e-mail</a></p><p>Ne transmettez pas de coordonnées bancaires, de mots de passe ou de documents financiers confidentiels.</p><p><a href="/privacy/">Confidentialité</a> · <a href="/">Retour aux outils</a></p></article></main>'
        s = re.sub(r'<main\b[^>]*>[\s\S]*?</main>', lambda _: contact_main, s, count=1)
    # Emphasize the visible business email consistently without changing mailto or schema.
    s = re.sub(r'(<a\b[^>]*href=["\x27]mailto:contact@floy\.pro["\x27][^>]*>)\s*contact@floy\.pro\s*(</a>)', r'\1<strong style="font-weight:700">contact@floy.pro</strong>\2', s, flags=re.I)
    slug = rel.parent.name
    if rel == Path(slug) / "index.html" and slug in EXAMPLES:
        heading = '<h2>Fonctionnement de cet outil</h2>'
        section = re.compile('(' + re.escape(heading) + r'[\s\S]*?)(</section>)')
        example, interpretation = EXAMPLES[slug]
        detail = (
            '<h3>Exemple chiffré</h3><p>' + escape(example) + '</p>'
            '<h3>Lire le résultat</h3><p>' + escape(interpretation) + '</p>'
        )
        if slug in REFERENCES:
            link, label = REFERENCES[slug]
            detail += f'<p><a href="{escape(link, quote=True)}">{escape(label)}</a></p>'
        s, replacements = section.subn(lambda match: match[1] + detail + match[2], s)
        if replacements != 1:
            raise ValueError(f"Expected one calculator methodology section on {rel}")
    # Replace old graph identities in inline scripts and align all preview canonicals.
    return s


BREADCRUMB_SECTIONS = {
    "/personal-finance/": "Finances personnelles",
    "/banking/": "Banques",
    "/payments/": "Paiements",
    "/lending/": "Prêts et crédit",
    "/investing/": "Investissements",
    "/crypto/": "Crypto et DeFi",
    "/insurance/": "Assurances",
    "/business/": "Comptabilité et fiscalité",
    "/compliance/": "Conformité",
    "/real-estate/": "Immobilier",
    "/guides/": "Guides financiers",
    "/blog/": "Blog",
}
JSON_LD = re.compile(
    r'<script\b[^>]*type=["\x27]application/ld\+json["\x27][^>]*>([\s\S]*?)</script>',
    re.I,
)

def graph_nodes(data):
    return data if isinstance(data, list) else data.get("@graph", [data])

def schema_nodes(content):
    for match in JSON_LD.finditer(content):
        yield from graph_nodes(json.loads(match[1]))

def is_breadcrumb(node):
    types = node.get("@type")
    return types == "BreadcrumbList" or isinstance(types, list) and "BreadcrumbList" in types

def breadcrumb_lists(content):
    return (node for node in schema_nodes(content) if is_breadcrumb(node))

def add_breadcrumb(content, path, page):
    if path == "/":
        return content

    canonical = BASE + path
    existing = list(breadcrumb_lists(content))
    if existing:
        if len(existing) != 1 or existing[0].get("@id"):
            return content

        # Keep references valid for visitors still running the previous app.js.
        def identify_breadcrumb(match):
            data = json.loads(match[1])
            for node in graph_nodes(data):
                if is_breadcrumb(node):
                    node["@id"] = canonical + "#breadcrumb"
                    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
                    start, end = match.span(1)
                    return content[match.start():start] + payload + content[end:match.end()]
            return match[0]

        return JSON_LD.sub(identify_breadcrumb, content)

    heading = " ".join("".join(page.heading).split())
    if not heading:
        raise ValueError("missing heading for breadcrumb")
    trail = [("Accueil", BASE + "/")]
    if path not in BREADCRUMB_SECTIONS:
        for href in (*page.breadcrumb_links, *page.active_links):
            target = url.urlsplit(url.urljoin(canonical, href))
            if target.netloc == url.urlsplit(BASE).netloc and target.path in BREADCRUMB_SECTIONS:
                trail.append((BREADCRUMB_SECTIONS[target.path], BASE + target.path))
                break
    trail.append((heading, canonical))
    breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "@id": canonical + "#breadcrumb",
        "itemListElement": [
            {"@type": "ListItem", "position": position, "name": name, "item": item}
            for position, (name, item) in enumerate(trail, 1)
        ],
    }
    payload = json.dumps(breadcrumb, ensure_ascii=False).replace("<", "\\u003c")
    markup = f'<script type="application/ld+json">{payload}</script>'
    return re.sub(r"</head>", lambda match: markup + match[0], content, count=1, flags=re.I)

def check_breadcrumbs(content, path):
    lists = list(breadcrumb_lists(content))
    if path != "/" and not lists:
        raise ValueError("missing BreadcrumbList")
    for breadcrumb in lists:
        items = breadcrumb.get("itemListElement")
        if not isinstance(items, list) or len(items) < 2:
            raise ValueError("BreadcrumbList needs at least two itemListElement entries")
        for position, item in enumerate(items, 1):
            if (
                not isinstance(item, dict)
                or item.get("@type") != "ListItem"
                or item.get("position") != position
                or not isinstance(item.get("name"), str)
                or not item["name"].strip()
                or (position < len(items) and not item.get("item"))
            ):
                raise ValueError(f"invalid breadcrumb ListItem at position {position}")

class Page(HTMLParser):
    def __init__(self, content):
        super().__init__()
        self.canon=[]; self.h1=0; self.lang=None; self.robots=[]; self.links=[]
        self.heading = []
        self.reading_heading = False
        self.breadcrumb_links = []
        self.active_links = []
        self.feed(content)
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="html": self.lang=a.get("lang")
        if tag=="h1":
            self.h1 += 1
            self.reading_heading = True
        if tag=="link" and a.get("rel")=="canonical": self.canon.append(a.get("href"))
        if tag=="meta" and a.get("name")=="robots": self.robots.append(a.get("content",""))
        if tag=="a" and a.get("href"):
            href = a["href"]
            self.links.append(href)
            classes = (a.get("class") or "").split()
            if "crumb" in classes:
                self.breadcrumb_links.append(href)
            if "side-link" in classes and "active" in classes:
                self.active_links.append(href)
    def handle_endtag(self, tag):
        if tag == "h1":
            self.reading_heading = False
    def handle_data(self, data):
        if self.reading_heading:
            self.heading.append(data)

def build():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    sitemap = ET.parse(ROOT/"sitemap.xml")
    paths=[]
    for element in sitemap.getroot().findall(NS+"url"):
        loc=element.find(NS+"loc")
        if loc is None or not loc.text or not loc.text.startswith(OLD+"/"):
            raise ValueError("Unexpected source sitemap URL")
        path=url.urlsplit(loc.text).path
        if path=="/support/": continue
        if not path.endswith("/") or ".." in path: raise ValueError(path)
        paths.append(path)
    if len(paths)!=len(set(paths)): raise ValueError("Duplicate source URLs")
    for path in paths:
        rel=Path(path.lstrip("/"))/"index.html"
        dst=OUT/rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(transform_html((ROOT/rel).read_text(encoding="utf-8"),rel),encoding="utf-8")
    for p in ROOT.iterdir():
        if p.is_file() and p.suffix in {".js",".css",".svg"}:
            content=p.read_text(encoding="utf-8")
            if p.name=="app.js":
                content=re.sub(r'^.*getElementById\(\x27copy-wallet\x27\).*$', '', content, flags=re.M)
            if p.name=="workspace.js":
                content=re.sub(r"document\.addEventListener\('DOMContentLoaded',\(\)=>\{const footer=.*$", "", content, flags=re.M)
            (OUT/p.name).write_text(brand(content),encoding="utf-8")
    for name in ("logo.svg","favicon.svg"): (OUT/name).write_text(LOGO,encoding="utf-8")
    if (ROOT/"404.html").exists():
        (OUT/"404.html").write_text(transform_html((ROOT/"404.html").read_text(encoding="utf-8"),Path("404.html")),encoding="utf-8")
    for element in list(sitemap.getroot()):
        loc=element.find(NS+"loc")
        if loc is None: continue
        if loc.text==OLD+"/support/": sitemap.getroot().remove(element)
        else: loc.text=loc.text.replace(OLD,BASE)
    blog_paths = build_blog(OUT, BASE)
    if INDEXING_ENABLED:
        for path in blog_paths:
            f = OUT / path.lstrip("/") / "index.html"
            f.write_text(f.read_text(encoding="utf-8").replace(NOINDEX, INDEX), encoding="utf-8")
    for path in blog_paths:
        element = ET.SubElement(sitemap.getroot(), NS+"url")
        ET.SubElement(element, NS+"loc").text = BASE+path
    paths.extend(blog_paths)
    ET.register_namespace("",NS[1:-1])
    sitemap.write(OUT/"sitemap.xml",encoding="utf-8",xml_declaration=True)
    shutil.copyfile(ROOT / "scripts" / "floy_llms.txt", OUT / "llms.txt")
    (OUT/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+BASE+"/sitemap.xml\n",encoding="utf-8")
    headers=(ROOT/"_headers").read_text(encoding="utf-8")
    headers = headers.rstrip() + "\n"
    if not INDEXING_ENABLED:
        headers += "/*\n  X-Robots-Tag: noindex, nofollow\n"
    headers += "\nhttps://:project.pages.dev/*\n  X-Robots-Tag: noindex\n\nhttps://:version.:project.pages.dev/*\n  X-Robots-Tag: noindex\n\n/404.html\n  X-Robots-Tag: noindex\n"
    (OUT/"_headers").write_text(headers, encoding="utf-8")
    # Basic all-page verification; separate from the editorial and browser audits.
    issues=[]
    for path in paths:
        rel=Path(path.lstrip("/"))/"index.html"
        s=(OUT/rel).read_text(encoding="utf-8")
        p=Page(s)
        if p.canon!=[BASE+path]: issues.append(f"{path}: canonical {p.canon}")
        if path in ("/", "/contact/", "/privacy/") and "mailto:contact@floy.pro" not in s:
            issues.append(f"{path}: missing verified contact email")
        for link in re.findall(r'<a\b[^>]*href=["\x27]mailto:contact@floy\.pro["\x27][^>]*>([\s\S]*?)</a>',s,re.I):
            if re.sub(r'<[^>]+>','',link).strip().lower()=="contact@floy.pro" and not re.search(r'<strong\b[^>]*>',link,re.I):
                issues.append(f"{path}: visible email not bold")
        if path == "/" and not re.search(r'"email"\s*:\s*"contact@floy\.pro"',s):
            issues.append("homepage Organization email missing")
        if "adresse en cours de configuration" in s or "Contact en cours de configuration" in s:
            issues.append(f"{path}: obsolete contact placeholder")
        for footer in re.findall(r'<footer\b[^>]*>[\s\S]*?</footer>',s,re.I):
            if len(re.findall(r'<a\b[^>]*href=["\x27]/contact/["\x27]',footer,re.I))>1:
                issues.append(f"{path}: duplicate footer contact links")
        if p.lang!="fr" or p.h1!=1: issues.append(f"{path}: lang/H1 {p.lang}/{p.h1}")
        if len(p.robots) != 1 or ("noindex" in p.robots[0]) == INDEXING_ENABLED:
            issues.append(f"{path}: wrong robots directive for release mode")
        if any(url.urlsplit(url.urljoin(BASE+path,h)).path.rstrip("/")=="/support" for h in p.links): issues.append(f"{path}: support link")
        if re.search(r'loanpay\.pro',s,re.I): issues.append(f"{path}: old domain")
        if re.search(r"Nous ne sommes pas un pr[êe]teur\s*\.",s,re.I): issues.append(f"{path}: legacy lender tagline")
        try:
            with_breadcrumb = add_breadcrumb(s, path, p)
            check_breadcrumbs(with_breadcrumb, path)
            if with_breadcrumb != s:
                (OUT / rel).write_text(with_breadcrumb, encoding="utf-8")
        except ValueError as e:
            issues.append(f"{path}: JSON-LD {e}")
    guides=sum(p.startswith("/guides/") and p!="/guides/" for p in paths)
    report={"preview_only":not INDEXING_ENABLED,"pages":len(paths),"guides":guides,"issues":issues,"indexing_enabled":INDEXING_ENABLED}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if issues: raise SystemExit(1)

if __name__=="__main__": build()
