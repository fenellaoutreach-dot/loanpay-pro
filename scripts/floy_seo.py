"""Final, site-wide SEO normalization and release checks for Floy Finance."""
from collections import Counter
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
import json
import re
from urllib.parse import urlsplit

BASE = "https://floy.pro"
TITLE_MAX = 60
DESC_MIN = 120
DESC_MAX = 159
META_TAG = re.compile(r'<meta\b[^>]*>', re.I)
TITLE_TAG = re.compile(r'(<title\b[^>]*>)(.*?)(</title>)', re.I | re.S)
EMAIL_LINK = re.compile(r'<a\b[^>]*\bhref=["\']mailto:[^"\']+["\'][^>]*>.*?</a>', re.I | re.S)
EMAIL_TEXT = re.compile(r'(?<![\w.-])contact@floy\.pro(?![\w.-])', re.I)
EMAIL_OFF = '<!--email_off-->'
EMAIL_ON = '<!--/email_off-->'
DEFAULT_IMAGE = BASE + "/documents/social-floy.jpg"
STOP_END = set("de du des d la le les un une et ou au aux à en pour par avec sans sur sous dans vers avant après que qui dont si ce ses sa son leur leurs votre vos".split())

def clean(s):
    return " ".join(unescape(s or "").split())

class Metadata(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.meta = {}; self.count = Counter(); self.title = ""; self.h1 = ""; self.paragraphs = []
        self.in_main = False; self.capture = None; self.buffer = []; self.feed(html)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main": self.in_main = True
        if tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta[key] = clean(a.get("content"))
                self.count[key] += 1
        if tag in ("title", "h1") or (tag == "p" and self.in_main):
            self.capture = tag; self.buffer = []
    def handle_endtag(self, tag):
        if tag == "main": self.in_main = False
        if tag == self.capture:
            value = clean(" ".join(self.buffer))
            if tag == "title": self.title = value
            elif tag == "h1": self.h1 = value
            elif value: self.paragraphs.append(value)
            self.capture = None
    def handle_data(self, data):
        if self.capture: self.buffer.append(data)

def shorten_words(s, limit):
    if len(s) <= limit: return s
    words = s.split()
    out = []
    for word in words:
        if len(" ".join(out + [word])) > limit: break
        out.append(word)
    while out and (out[-1].strip(" ,:;–—").lower() in STOP_END or out[-1].endswith(("’", "'"))):
        out.pop()
    return " ".join(out).rstrip(" ,:;–—-/")

def title_for(m, path):
    # Existing long titles have editorial overrides. For future posts, require a
    # concise override when removing the brand does not suffice; never clip prose.
    original = m.title
    if len(original) <= TITLE_MAX:
        return original
    return re.sub(r"\s*(?:\||—|–)\s*(?:Floy Finance|floy\.pro)\s*$", "", original, flags=re.I)

def sentences(text):
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-ÖØ-Þ«])', text) if s.strip()]

def punct(text):
    return text if text.endswith((".", "!", "?")) else text.rstrip(" ;,:") + "."

GENERIC = re.compile(r"^(?:Par floy|Méthodologie|Signaler|Source[s]? (?:officielle[s]? |publique[s]? )?consultée|Références consultées|Ouvrir|Consulter|Lire |Voir |Accéder|Télécharger|Floy Finance ·|Les données sont traitées|Simulations uniquement|Personnalisez votre simulation|Les résultats sont|Tous les résultats|Modifiez les hypothèses|Aucune demande|Outils financiers indépendants|Source consultée|Source et limites|Des guides pratiques|Contactez-nous|Voir aussi|Retour aux outils|Préférences publicitaires|Vos choix publicitaires)", re.I)

def primary_paragraphs(html, path, fallback):
    if path.startswith("/blog/") and path != "/blog/":
        match = re.search(r'<article\b[^>]*class="[^"]*fb-prose[^"]*"[^>]*>(.*?)(?:<h2>Source et limites</h2>|</article>)', html, re.S)
        if match:
            return Metadata("<main>" + match[1] + "</main>").paragraphs
    if path == "/blog/":
        # Index copy should not borrow a headline or description from a particular story.
        return []
    return fallback

def description_for(m, path):
    original = m.meta.get("description", "")
    if DESC_MIN <= len(original) <= DESC_MAX: return original
    # Select specific sentences already present in the page, without adding claims.
    candidates = []
    for paragraph in m.paragraphs:
        if GENERIC.search(paragraph) or paragraph == original or len(paragraph) < 30:
            continue
        for sentence in sentences(paragraph):
            if GENERIC.search(sentence) or not 32 <= len(sentence) <= DESC_MAX: continue
            if re.search(r"(?:consultée?s? le|exemple précédent|illustrée?|ci-dessus|ci-dessous|signaler une erreur|méthodologie|ouvrir le simulateur|simulateur gratuit ↗)", sentence, re.I): continue
            if re.match(r"^(?:Il|Elle|Ils|Elles|Cela|Ce|Cette|Ces|Cependant|Ainsi|Donc|En revanche|Sa|Son|Ses|Le premier|Le second|Les deux|Dans l['’]exemple|Supposons|Calcul local|Information pédagogique|Utilisez un outil|Les résultats|Pour distinguer les deux|Demandez laquelle)\s", sentence, re.I): continue
            # Avoid quoting a partial numerical example with no contextual antecedent.
            if re.search(r"\d", sentence) and not re.search(r"\d", original): continue
            if sentence.lower() in original.lower() or original.lower() in sentence.lower(): continue
            candidates.append(punct(sentence))
    if len(original) > DESC_MAX:
        parts = sentences(original)
        text = ""
        for s in parts:
            option = (text + " " + s).strip()
            if len(option) > DESC_MAX: break
            text = option
        if DESC_MIN <= len(text) <= DESC_MAX: return text
        # Keep the first complete clause, not a broken sentence.
        clauses = re.split(r"; | : |, (?=[a-zà-ÿ])", original)
        for i in range(len(clauses), 0, -1):
            a = punct(", ".join(clauses[:i]))
            if DESC_MIN <= len(a) <= DESC_MAX: return a
        original = punct(shorten_words(original, DESC_MAX-1))
    if original:
        prefix = punct(original)
        for extra in candidates:
            combined = prefix + " " + extra
            if DESC_MIN <= len(combined) <= DESC_MAX: return combined
        # A concise final phrase taken from a relevant page sentence.
        room = DESC_MAX - len(prefix) - 2
        if room >= 30:
            for extra in candidates:
                for delim in (" ; ", "; ", " : ", ", "):
                    if delim not in extra: continue
                    phrase = punct(extra.split(delim)[0])
                    if len(phrase) < 35: continue
                    combined = prefix + " " + phrase
                    if DESC_MIN <= len(combined) <= DESC_MAX: return combined
    # A self-contained source sentence can be a better snippet than an abrupt splice.
    for sentence in candidates:
        if DESC_MIN <= len(sentence) <= DESC_MAX: return sentence
    # Preserve topic-specific original text when there is no complete suitable sentence;
    # explicitly parameterize the article versus the simulator rather than inventing facts.
    prefix = punct(original)
    alternatives = (
        (" Retrouvez les repères pratiques et les limites à vérifier dans cet article de Floy Finance.",
         " Découvrez les points à vérifier et les explications de Floy Finance.")
        if path.startswith(("/blog/", "/guides/")) else
        (" Découvrez les explications, les hypothèses et les exemples disponibles sur Floy Finance.",
         " Retrouvez les explications et ressources utiles sur Floy Finance.")
    )
    for tail in alternatives:
        if DESC_MIN <= len(prefix + tail) <= DESC_MAX: return prefix + tail
    return prefix

def meta_key(tag):
    a = Metadata(tag)
    return next(iter(a.meta), "")

def protect_email(html):
    # A Cloudflare edge transformation was turning the public mailto link into a 404 on every page.
    # Preserve the explicitly public contact address and working mailto, not a fake 200 page.
    html = EMAIL_LINK.sub(lambda m: EMAIL_OFF + m[0] + EMAIL_ON, html)
    # Additional visible bare addresses, excluding script/head/attributes.
    pieces = re.split(r'(<script\b[^>]*>.*?</script>|<head\b[^>]*>.*?</head>|<!--email_off-->.*?<!--/email_off-->|<[^>]+>)', html, flags=re.I | re.S)
    for i in range(0, len(pieces), 2):
        pieces[i] = EMAIL_TEXT.sub(lambda m: EMAIL_OFF + m[0] + EMAIL_ON, pieces[i])
    return "".join(pieces)

def normalize(html, path, overrides=None):
    m = Metadata(html)
    m.paragraphs = primary_paragraphs(html, path, m.paragraphs)
    manual = (overrides or {}).get(path, {})
    title = manual.get("title") or title_for(m, path)
    desc = manual.get("description") or description_for(m, path)
    image = m.meta.get("og:image") or DEFAULT_IMAGE
    width = m.meta.get("og:image:width") or "1200"
    height = m.meta.get("og:image:height") or "630"
    article = m.meta.get("og:type") == "article" or path.startswith("/blog/") and path != "/blog/"
    fields = {
        "description": desc,
        "og:title": title, "og:description": desc, "og:type": "article" if article else "website",
        "og:url": BASE + path, "og:site_name": "Floy Finance", "og:locale": "fr_FR",
        "og:image": image, "og:image:width": width, "og:image:height": height,
        "og:image:alt": m.h1 or title,
        "twitter:card": "summary_large_image", "twitter:title": title,
        "twitter:description": desc, "twitter:image": image, "twitter:image:alt": m.h1 or title,
    }
    html = TITLE_TAG.sub(lambda x: x[1]+escape(title)+x[3], html, count=1)
    # Replace all managed tags to remove duplicates and tolerate either HTML attribute order.
    def keep(tag):
        return "" if meta_key(tag[0]) in fields else tag[0]
    html = META_TAG.sub(keep, html)
    markup = "".join('<meta '+("property" if key.startswith("og:") else "name")+'="'+key+'" content="'+escape(str(val),quote=True)+'">' for key,val in fields.items())
    html = re.sub(r'</head>', lambda x: markup+x[0], html, count=1, flags=re.I)
    html = html.replace('https://adsterra.com/privacy-policy/', 'https://adsterra.com/privacy-policy-managed/')
    return protect_email(html)

def audit(out, paths):
    report = Counter()
    titles = Counter()
    descriptions = Counter()
    findings = []
    for path in paths:
        html = (out / path.lstrip("/") / "index.html").read_text(encoding="utf-8")
        m = Metadata(html)
        titles[m.title.casefold()] += 1
        descriptions[m.meta.get("description","").casefold()] += 1
        if not 1 <= len(m.title) <= TITLE_MAX:
            report["long_titles"] += 1; findings.append(path + " title length " + str(len(m.title)))
        if not DESC_MIN <= len(m.meta.get("description", "")) <= DESC_MAX:
            report["description_length"] += 1; findings.append(path + " description length " + str(len(m.meta.get("description",""))))
        for key in ("description","og:title","og:description","og:type","og:url","og:image","og:image:width","og:image:height","og:locale","twitter:card","twitter:title","twitter:description","twitter:image"):
            if not m.meta.get(key) or m.count[key] != 1:
                report["missing_or_duplicate_meta"] += 1; findings.append(path + " " + key)
        for key in ("og:image","twitter:image"):
            image = urlsplit(m.meta.get(key,""))
            if image.netloc != "floy.pro" or not (out / image.path.lstrip("/")).is_file():
                report["bad_social_images"] += 1; findings.append(path + " missing " + key)
        for match in EMAIL_LINK.finditer(html):
            if html[max(0, match.start()-len(EMAIL_OFF)):match.start()] != EMAIL_OFF:
                report["unprotected_email"] += 1; findings.append(path + " unprotected contact link")
        if "/cdn-cgi/l/email-protection" in html:
            report["broken_email_url"] += 1; findings.append(path + " obfuscated contact link")
    report["duplicate_titles"] = sum(n-1 for n in titles.values() if n>1)
    report["duplicate_descriptions"] = sum(n-1 for n in descriptions.values() if n>1)
    for v, n in titles.items():
        if n>1: findings.append(f"Duplicate title: {v} ({n})")
    for v, n in descriptions.items():
        if n>1: findings.append(f"Duplicate description: {v} ({n})")
    return dict(report), findings
