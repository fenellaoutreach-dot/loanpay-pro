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
from floy_blog import build_blog, POSTS, PUBLISHED, REVISED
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
    # Phase 4: transparent publishing responsibility and practical calculator improvements.
    phase4_sections = json.loads(r'''{"about/index.html":"<section class=\"article\" id=\"editorial-responsibility\"><h2>Qui publie les contenus ?</h2><p>Les contenus sont publiés sous le nom éditorial Floy Finance. Ce nom désigne le projet, non un conseiller financier agréé. Les articles peuvent être élaborés avec une assistance automatisée. Nous ne présentons pas cette assistance comme une expertise professionnelle ni comme un témoignage de première main.</p><h2>Comment lire et signaler un contenu</h2><p>Consultez les références et la date des règles citées. Les exemples sont fictifs, sauf indication contraire. Pour signaler une erreur, indiquez l’URL, le passage concerné et, si possible, la référence officielle ou un calcul reproductible. Nous examinons les signalements et distinguons les corrections substantielles des simples changements de présentation. <a href=\"/contact/\">Nous contacter</a> · <a href=\"/methodology/\">Méthode et limites</a>.</p></section>","methodology/index.html":"<section class=\"article\" id=\"verification-checklist\"><h2>Vérifier une simulation avant de l’utiliser</h2><ol><li>Identifiez la période fiscale ou réglementaire et le territoire concernés.</li><li>Vérifiez l’unité des données : mois ou année, brut ou net, montant ou pourcentage.</li><li>Reproduisez un exemple simple et contrôlez les valeurs limites, notamment un taux nul.</li><li>Comparez avec le document contractuel ou le simulateur public pertinent.</li></ol><p>Les simulateurs simplifiés ne remplacent pas les décisions d’une administration. Pour la paie et l’impôt en France, utilisez également le <a href=\"https://mon-entreprise.urssaf.fr/simulateurs/salaire-brut-net\">simulateur Urssaf</a> et le <a href=\"https://www.impots.gouv.fr/\">portail fiscal</a>. Pour le préavis locatif, consultez <a href=\"https://www.service-public.gouv.fr/particuliers/vosdroits/F1168\">les règles officielles</a>.</p></section>","prorata-loyer-preavis/index.html":"<section class=\"article\" id=\"calendar-assistant\"><h2>Choisir le nombre de jours du mois</h2><p>Choisissez un mois pour remplir automatiquement le champ « Jours calendaires du mois », y compris en février des années bissextiles. Le nombre de jours dus reste à déterminer à partir du préavis applicable.</p><label for=\"floy-rent-month\">Mois du dernier loyer</label> <input id=\"floy-rent-month\" type=\"month\"><button type=\"button\" id=\"floy-rent-apply\" class=\"secondary-action\">Appliquer le nombre de jours</button><p id=\"floy-rent-calendar-status\" role=\"status\"></p><script>(()=>{const month=document.getElementById(\"floy-rent-month\"),button=document.getElementById(\"floy-rent-apply\"),status=document.getElementById(\"floy-rent-calendar-status\");button.addEventListener(\"click\",()=>{if(!/^\\d{4}-\\d{2}$/.test(month.value)){status.textContent=\"Choisissez un mois valide.\";return}const [y,m]=month.value.split(\"-\").map(Number);if(m<1||m>12)return;const days=new Date(Date.UTC(y,m,0)).getUTCDate();const form=document.getElementById(\"lp-calc\"),fields=form.querySelectorAll(\"input\");fields[1].value=days;status.textContent=days+\" jours calendaires. Vérifiez les jours dus avant de calculer.\"})})()</script><p><a href=\"https://www.service-public.gouv.fr/particuliers/vosdroits/F1168\">Règles officielles du préavis locatif</a>.</p></section>","budget-planner/index.html":"<section class=\"article\" id=\"budget-irregular\"><h2>Préparer les dépenses irrégulières</h2><p>Une assurance annuelle de 480 € correspond à une provision mensuelle de 40 €. Un entretien prévu à 360 € dans six mois exige 60 € par mois si aucune somme n’est déjà réservée. Intégrez les provisions aux dépenses de votre budget sans ajouter une deuxième fois la facture lors de la comparaison annuelle. Un budget mensuel positif ne garantit pas un solde bancaire positif chaque jour : vérifiez aussi les dates de paiement.</p><p>Pour une vue annuelle, consultez le <a href=\"https://www.mesquestionsdargent.fr/budget/calculez-votre-budget\">calculateur de budget de Mes questions d’argent</a> et nos <a href=\"/blog/budget-depenses-irregulieres/\">exemples de dépenses irrégulières</a>.</p></section>"}''')
    extra = phase4_sections.get(rel.as_posix())
    if extra:
        s = s.replace("</main>", extra + "</main>", 1)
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

def canonicalize_page_links(content, page_path, known_paths):
    # Only normalize aliases of existing canonical pages, never external or asset URLs.
    def anchor(match):
        tag = match[0]
        def href(m):
            raw = m[2]
            if raw.startswith(("#", "mailto:", "tel:", "javascript:")):
                return m[0]
            target = url.urlsplit(url.urljoin(BASE + page_path, raw))
            if target.scheme not in ("http", "https") or target.netloc not in ("floy.pro", "www.floy.pro"):
                return m[0]
            path = target.path or "/"
            if path.endswith("/index.html"):
                path = path[:-len("index.html")]
            elif path.endswith(".html") and path[:-5] + "/" in known_paths:
                path = path[:-5] + "/"
            elif not path.endswith("/") and path + "/" in known_paths:
                path += "/"
            if path not in known_paths:
                return m[0]
            if target.path == path and target.scheme == "https" and target.netloc == "floy.pro":
                return m[0]
            normalized = url.urlunsplit(("", "", path, target.query, target.fragment))
            return "href=" + m[1] + escape(normalized.replace("&amp;", "&"), quote=True) + m[1]
        return re.sub(r'\bhref=(["\x27])([^"\x27]*)\1', href, tag, count=1, flags=re.I)
    return re.sub(r"<a\b[^>]*>", anchor, content, flags=re.I)

def add_editorial_tool_links(paths):
    # Contextual links from existing calculators to articles that actually use them.
    grouped = {}
    for slug, category, title, description, source, organization, tool, sections in POSTS:
        grouped.setdefault("/" + tool + "/", []).append((slug, title))
    count = 0
    for path, articles in grouped.items():
        if path not in paths:
            continue
        file = OUT / path.lstrip("/") / "index.html"
        content = file.read_text(encoding="utf-8")
        if 'id="floy-related-reading"' in content:
            continue
        items = "".join(f'<li><a href="/blog/{escape(slug, quote=True)}/">{escape(title)}</a></li>' for slug, title in articles[:6])
        section = '<section class="article" id="floy-related-reading"><h2>Pour approfondir ce calcul</h2><p>Des guides pratiques expliquent les hypothèses, les démarches et les limites de ce sujet.</p><ul>' + items + '</ul><p><a href="/blog/">Consulter tous les articles Floy Finance</a></p></section>'
        if "</main>" not in content:
            raise ValueError("Missing main closing tag: " + path)
        file.write_text(content.replace("</main>", section + "</main>", 1), encoding="utf-8")
        count += len(articles[:6])
    return count


# Targeted additions for the 7 December Search Console URL inventory.
COVERAGE_CONTENT = json.loads(r'''{"guides/rachat-credit-immobilier-seuil-rentabilite":[["Comparez le capital restant à la même date","Avec 2 400 € de frais et 80 € d’économie mensuelle, après 48 mois le gain de trésorerie simple est de 1 440 €. Mais si le nouveau prêt laisse 2 000 € de capital supplémentaire à cette date, le résultat économique simplifié devient −560 €, à conditions de sortie identiques. Demandez les deux tableaux d’amortissement. Pour chaque horizon, additionnez les échéances avec assurance, les frais payés comptant et le capital à rembourser lors de la vente. Les frais financés sont déjà compris dans les remboursements : ne les ajoutez pas deux fois."],["Préparez trois horizons de comparaison","Testez une vente à 24 mois, à 60 mois et une conservation jusqu’au terme. Pour chaque scénario, relevez le capital initial, la durée, les frais de dossier et de garantie, le coût de l’assurance, les indemnités de sortie et le capital restant. Demandez un avenant écrit en cas de renégociation. Un taux inférieur avec une durée supérieure ne garantit pas un coût plus faible. Vérifiez aussi si la garantie initiale donne lieu à une restitution : ne déduisez pas un montant non confirmé."],["Contrôlez les conditions avant signature","Une assurance moins chère peut comporter des garanties différentes. Comparez les quotités, exclusions et franchises. Demandez la date de validité de l’offre et les frais dus en cas d’abandon. Le seuil simple ne tient pas compte de la valeur temporelle de l’argent. Pour une comparaison précise, utilisez les échéanciers réels et les dates prévues de règlement."]],"guides/credit-renouvelable-suivre-solde":[["Reconstituez le capital mois par mois","Créez six colonnes : capital initial, utilisations nouvelles, intérêts, autres frais, capital remboursé et capital final. Dans l’exemple précédent, 2 000 € − 70 € + 150 € = 2 080 €. Le capital augmente de 80 € malgré le paiement. Si le mois suivant aucun achat n’est effectué et 72 € de capital sont remboursés, le solde descend à 2 008 €. Ne déduisez pas la mensualité entière lorsque celle-ci comprend des intérêts. Rapprochez chaque résultat du relevé."],["Vérifiez les dates et le contrat applicable","Un paiement de fin de mois peut apparaître dans le relevé suivant. Notez les dates des tirages et des prélèvements, puis demandez le détail des commissions. La réforme française du crédit à la consommation s’applique aux offres émises à compter du 20 novembre 2026. Vérifiez la date de votre offre et les règles contractuelles auprès du prêteur, notamment les dispositions de renouvellement et de remboursement. Ne transposez pas automatiquement une règle ancienne à une offre récente."],["Demandez un décompte écrit","Indiquez la référence du crédit, la date du dernier relevé et les mouvements à expliquer. Demandez le capital restant, les intérêts courus et un échéancier sans nouveau tirage. Comparez le paiement prévu à votre budget disponible. Une suspension de la réserve ou une résiliation ne supprime pas les sommes déjà empruntées. Le dossier lié ci-dessous détaille ces options."]],"guides/surendettement-preparer-dossier":[["Préparez un dossier par catégorie","Regroupez les justificatifs d’identité et de foyer, de revenus, de logement, de comptes, de patrimoine et de dettes. Pour chaque créancier, notez le nom, la référence, le capital restant, la mensualité et les retards. Un prêt de 6 200 €, un découvert de 780 € et une facture impayée de 320 € totalisent 7 300 €. Si 200 € d’échéances en retard sont déjà compris dans le solde du prêt, ne les ajoutez pas une seconde fois. Signalez les montants estimés et demandez les relevés manquants."],["Expliquez la chronologie de vos difficultés","Indiquez les événements documentés qui ont modifié le budget : diminution des ressources, séparation, augmentation des charges ou autres circonstances. La commission examine notamment la bonne foi et la situation complète. N’omettez pas un compte ou un actif. Les personnes exerçant une activité indépendante peuvent relever de modalités distinctes ; vérifiez la procédure adaptée. Le déficit mensuel de 150 € de notre exemple représente 450 € sur trois mois sans changement."],["Suivez le dossier après transmission","Notez la date de dépôt, les demandes de pièces et la décision de recevabilité. L’envoi du dossier ne suspend pas automatiquement toutes les dettes. Après notification, appliquez les instructions reçues et gardez la preuve des charges courantes payées. Le guide complémentaire explique le budget avant et après la recevabilité. Un Point conseil budget peut vous accompagner gratuitement."]],"guides/bail-mobilite-budget-sejour":[["Vérifiez la situation et la durée","Le bail mobilité ordinaire concerne des situations temporaires justifiées, telles que des études supérieures, un stage, une formation, un apprentissage ou une mission professionnelle. Sa durée est normalement comprise entre un et dix mois. Un avenant unique peut modifier la durée dans la limite totale applicable. Vérifiez le régime exact sur Service Public avant la signature, notamment les dispositions particulières relatives aux résidences à vocation d’emploi. Préparez le justificatif correspondant à votre situation."],["Charges et dépenses non incluses","Le bail mobilité prévoit des charges forfaitaires. Demandez quelles prestations sont comprises. Pour cinq mois à 780 € charges comprises, un abonnement internet non inclus de 25 € par mois ajoute 125 €. Avec les 250 € d’installation et d’assurance de notre exemple, le total devient 4 275 €. Un trajet quotidien coûtant 45 € par mois ajoute 225 €, portant le budget à 4 500 €. Aucun dépôt de garantie ne peut être demandé dans le régime ordinaire ; une caution éventuelle est différente."],["Anticipez la sortie et les documents","Le locataire peut donner congé avec un préavis d’un mois selon les formalités prévues. Un départ physique anticipé ne suffit pas à modifier les sommes dues. Notez la réception du congé, la restitution des clés et le début du logement suivant. Conservez l’inventaire, l’état des lieux et l’assurance. Si la mission est prolongée, demandez quel contrat sera applicable plutôt que de supposer un renouvellement automatique."]],"guides/frais-agence-location-plafonds":[["Contrôlez chaque catégorie séparément","Pour 40 m², supposons un plafond hypothétique de 12 €/m² pour la visite, le dossier et le bail, et 400 € facturés au bailleur. La limite pour le locataire est min(480, 400), soit 400 €. Pour l’état des lieux d’entrée, supposons 3 €/m² et une part bailleur de 100 € : la limite est min(120, 100), soit 100 €. Le total est 500 €. Les taux au mètre carré sont des hypothèses, non le barème actuel. Vérifiez les plafonds officiels à la date de signature."],["Établissez un budget d’entrée complet","Avec 690 € de loyer, 70 € de provisions, 690 € de dépôt supposé applicable et 500 € d’honoraires, le total est 1 950 €. Ajoutez 230 € de transport et 60 € d’assurance : 2 240 € à avancer. Un ancien dépôt attendu ne réduit pas ce besoin avant encaissement. Demandez une facture TTC ventilée. Les prestations réservées au propriétaire ne doivent pas être transférées au locataire."],["Demandez une correction documentée","Indiquez à l’agence la surface habitable, la commune, les prestations et les montants contestés. Demandez la justification du plafond et de la part du bailleur. Conservez le bail, le devis et le règlement. Une ADIL peut expliquer les recours. Le simulateur associé compare les valeurs saisies, il ne choisit pas automatiquement le barème."]],"interest-withholding-calculator":[["Calculer les intérêts nets à la main","Pour 240 € d’intérêts bruts et un taux de retenue hypothétique de 25 %, la retenue est de 60 € et les intérêts nets de 180 €. À 0 %, le montant net est de 240 €. Si plusieurs comptes ont des régimes différents, calculez séparément leurs intérêts. Le taux est fourni par l’utilisateur, ce n’est pas un taux fiscal actualisé automatiquement."],["Retenue et impôt définitif : deux notions","Une retenue au versement peut ne pas représenter l’impôt définitif. Les intérêts de certains livrets réglementés, notamment le Livret A, sont exonérés. Vérifiez le produit, la résidence fiscale, l’année et le relevé fiscal. Avec 6 000 € de capital investi pendant une année entière et 180 € d’intérêts nets, le rendement net simple est de 3 %. Ce calcul complémentaire ne tient pas compte des mouvements ni d’autres frais."],["Vérifiez les montants saisis","Ne saisissez pas le capital à la place des intérêts bruts. Distinguez les frais bancaires de la retenue fiscale. Comparez le résultat au document de l’établissement et demandez une ventilation en cas d’écart. Le calculateur ne détermine pas votre régime fiscal et ne produit aucune déclaration."]],"currency-converter":[["Sens du taux et montant net","Pour convertir 300 unités source au taux de 1,08 unité cible par unité source, le brut est de 324 unités cibles. Des frais proportionnels de 2 % du brut représentent 6,48 unités cibles : le net est 317,52. Si votre devis exprime le taux dans l’autre sens, inversez-le avant de saisir la valeur : 1 / 1,08 vaut environ 0,925926. Conservez les décimales jusqu’au calcul final."],["Comparez deux devis au même instant","Un prestataire fictif proposant 1,06 sans frais proportionnels donnerait 318 unités cibles, soit 0,48 de plus dans cet exemple. Ajoutez séparément les frais fixes, frais du bénéficiaire et autres coûts non inclus. Comparez des devis portant sur le même montant et le même moyen de paiement. Un taux de référence public ne constitue pas nécessairement un taux de transaction."],["Limites du sélecteur de devise","Le sélecteur modifie le format d’affichage, sans récupérer de cotation ni effectuer une deuxième conversion. Interprétez les montants dans les unités source et cible choisies. L’outil ne réalise aucun transfert. Pour inclure des frais fixes, utilisez aussi le calculateur de coût de transfert international."]],"regularisation-charges-locatives":[["Rapprochez les provisions de la période","Huit versements de 80 € et quatre de 95 € représentent 1 020 €. Si les charges récupérables justifiées atteignent 1 140 €, le complément est de 120 €. Si le décompte corrigé devient 960 €, le résultat est −60 €, soit un crédit. Ne saisissez ni le loyer hors charges ni le dépôt de garantie. Vérifiez que les deux montants correspondent à la même période."],["Examinez les justificatifs","Demandez le détail par nature de charge et la méthode de répartition. Si vous n’avez occupé le logement qu’une partie de l’année, vérifiez le calcul propre à cette période. La liste officielle distingue les charges récupérables des dépenses du propriétaire. Le calculateur ne décide pas de la validité juridique d’un poste."],["Préparez le budget de l’année suivante","Un rappel de 120 € ne représente pas nécessairement une hausse mensuelle de 120 €. Des charges annuelles prévisibles de 1 140 € correspondent à 95 € par mois. Comparez ce chiffre aux nouvelles provisions demandées. Distinguez régularisation et forfait de charges : la méthode du simulateur ne s’applique pas automatiquement à un forfait."]],"financial-health":[["Interprétez les quatre indicateurs","Avec 2 200 € de revenu net, 1 550 € de dépenses hors dettes et 300 € de remboursements, le surplus est de 350 €. Une réserve liquide de 3 700 € couvre deux mois de sorties de 1 850 €. La part des mensualités dans le revenu est de 13,64 %. Avec 24 000 € d’actifs et 9 000 € de passifs, le patrimoine net est de 15 000 €. Les quatre indicateurs ne constituent pas une note officielle."],["Testez une baisse de ressources","Une baisse de revenu de 400 € transforme le surplus en déficit de 50 € par mois. Une réparation de 900 € réduit la réserve à 2 800 €, environ 1,51 mois de sorties dans l’exemple. Le patrimoine net peut rester positif malgré un manque de liquidités. Les actifs totaux incluent déjà la réserve : ne l’ajoutez pas deux fois."],["Préparez des données comparables","Utilisez des flux mensuels et des soldes à une même date. Transformez les dépenses annuelles en provisions mensuelles si nécessaire. Ne comptez pas les remboursements dans les dépenses hors dettes. Recalculez après une modification de revenu ou de charges. L’outil ne fixe aucun seuil universel et ne prédit pas une décision de crédit."]],"insurance":[["Comparez le coût et la protection sur un même scénario","Un contrat fictif A coûte 480 € par an avec 400 € de franchise, et B coûte 600 € avec 150 € de franchise. Sans sinistre, A coûte 120 € de moins. Avec un sinistre couvert de 900 € et une franchise absolue, le coût prime plus franchise est de 880 € pour A et 750 € pour B. Comparez aussi les exclusions, plafonds et modalités d’indemnisation. Ce calcul n’est pas une prévision du nombre de sinistres."],["Choisissez le simulateur selon votre question","Pour comparer les primes, partez du budget annuel. Pour un sinistre couvert, utilisez le calcul de franchise. Pour une couverture insuffisante, comparez le coût de remplacement au plafond prévu. En santé, distinguez cotisations et reste à charge. Une assurance vie destinée à l’épargne ne doit pas être confondue avec une garantie décès. Lisez la notice de chaque contrat avant d’interpréter les chiffres."],["Documents utiles avant une comparaison","Rassemblez devis, conditions particulières, garanties, franchises, exclusions et dates de prise d’effet. Vérifiez si les frais sont compris dans la cotisation. Demandez les conditions de résiliation et de prise en charge. Les outils Floy ne fournissent ni devis commercial ni acceptation de sinistre."]],"guides":[["Quel guide choisir selon votre situation ?","Si votre objectif est de financer un achat immobilier, commencez par la capacité d’emprunt et les frais d’acquisition, puis étudiez le coût complet du prêt. Pour une location, examinez le dépôt, les honoraires, les charges et le préavis. Si votre revenu baisse, construisez d’abord un calendrier de trésorerie puis identifiez les aides et recours possibles. Pour une activité indépendante, distinguez chiffre d’affaires, cotisations, TVA et trésorerie."],["Comment utiliser nos exemples","Les guides associent une méthode de calcul à des exemples fictifs. Remplacez les chiffres par vos données, vérifiez la date des règles officielles et comparez plusieurs scénarios. Les simulateurs fonctionnent comme des outils pédagogiques ; ils ne valident pas l’éligibilité à une aide, un financement ou un avantage fiscal. Les articles du journal complètent les guides avec des démarches et situations plus spécifiques."]],"blog/assurance-auto-malus-accident-responsabilite-partagee":[["Comparez deux échéances à prime de référence constante","Avec un coefficient initial de 0,87 et une base fictive de 720 €, la part calculée est de 626,40 €. Avec 0,97, elle devient 698,40 €, soit 72 € de plus. Si la base tarifaire change également, isolez les deux effets avant de contester. Demandez à l’assureur le coefficient avant et après l’événement et la période de référence."]],"blog/degat-des-eaux-locataire-declaration-assurance":[["Suivez les factures dans un registre","Pour chaque intervention, notez la date, le prestataire, le montant, la personne ayant commandé le travail et celle qui doit régler. Distinguez les dépenses de recherche de fuite, les réparations de la cause et les dommages consécutifs. Si un acompte de 300 € est versé sur un devis de 920 €, le reste à régler au prestataire est 620 €, indépendamment du remboursement annoncé. Conservez les preuves et évitez les travaux définitifs avant accord, sauf urgence."]],"blog/compte-joint-separation-fermeture-refus":[["Checklist des paiements avant la prise d’effet","Relevez le prochain loyer, les prélèvements, les cartes à débit différé et les chèques en circulation. Pour chaque opération, indiquez qui la règle, le compte concerné et la confirmation du changement. Si 140 € d’assurance sont encore dus sur les 140 € disponibles de l’exemple après les paiements engagés, aucune marge ne subsiste. Ne retirez pas une somme uniquement parce qu’elle apparaît sur le relevé. Demandez les règles d’utilisation confirmées par la banque."]],"blog/micro-entreprise-debours-frais-refactures-chiffre-affaires":[["Rapprochement de trois opérations sur le mois","Supposons 900 € d’honoraires, 100 € de dépenses avancées au nom du client sous mandat valide et 80 € de fournitures achetées au nom de l’entreprise puis refacturées. Les encaissements totalisent 1 080 €. Dans ce scénario, seuls les 100 € de débours correctement justifiés sont isolés : le chiffre d’affaires est de 980 € hors TVA éventuelle. Le justificatif au nom du client et le remboursement exact doivent correspondre. En cas de doute sur la qualification, demandez une confirmation à l’administration compétente."]],"blog/paiement-carte-internet-non-autorise-remboursement":[["Sécurisez aussi les dépenses à venir","Vérifiez les cartes enregistrées dans les abonnements et les paiements récurrents après opposition. Si votre carte de remplacement tarde, contactez les fournisseurs par leurs canaux officiels pour éviter un incident. Dans votre registre de contestation, séparez chaque débit, sa date de signalement, le remboursement reçu et les frais bancaires contestés. Ne communiquez pas un code de validation à un appelant prétendant vous rembourser."]],"blog/budget-50-30-20-depenses-essentielles":[["Transformez la répartition en enveloppes concrètes","Si votre budget laisse 380 € d’épargne, distinguez par exemple 200 € pour la précaution et 180 € pour des projets. Un entretien automobile annuel de 360 € oublié représente 30 € de provision mensuelle : l’épargne disponible descend alors à 350 €, toutes choses égales par ailleurs. Une provision pour une facture certaine n’est pas une réserve libre. Comparez vos montants sur trois mois plutôt qu’un seul relevé atypique."]],"blog/achat-en-ligne-retractation-frais-retour-remboursement":[["Contrôlez le coût du retour","Dans l’exemple précédent, si les frais de retour de 8 € vous incombent et que le remboursement est de 95 €, vous avez initialement payé 102 €, puis 8 € pour renvoyer le bien. Votre coût final est de 15 €, soit les 7 € de supplément express et les 8 € de retour. Vérifiez les conditions d’information préalable et gardez la preuve d’expédition. Ne confondez pas ce calcul avec les recours en cas de non-conformité."]],"blog/titres-restaurant-frais-reels-repas-salarie":[["Évitez de compter des jours non travaillés","Préparez un tableau des jours effectivement travaillés hors du domicile, du prix justifié et de la participation de l’employeur. Si 150 repas donnent chacun 3,35 € de frais admissibles, le total est 502,50 €. Si dix repas ne répondent finalement pas aux conditions, le total devient 469 €. Vérifiez le montant du repas à domicile applicable à l’année fiscale concernée et les conditions de remboursement des frais professionnels."]],"blog/resiliation-box-internet-sans-engagement-facture":[["Contrôlez la facture après retour du matériel","Dans notre exemple, 59 € de frais moins 12 € de trop-perçu donnent un solde de 47 €, si aucune autre ligne n’est due. Un débit additionnel de 100 € pour matériel non restitué porterait le total à 147 €. Comparez les numéros de série et le reçu de dépôt avant de contester cette ligne. Ne soustrayez pas un remboursement de votre nouvel abonnement tant qu’il n’a pas été reçu."]]}''')
COVERAGE_LINKS = json.loads(r'''{"guides/rachat-credit-immobilier-seuil-rentabilite":["/blog/taeg-credit-immobilier-comparer-deux-offres/","/blog/credit-immobilier-indemnite-remboursement-anticipe-vente/"],"guides/credit-renouvelable-suivre-solde":["/blog/credit-renouvelable-resiliation-cout-capital-restant/"],"guides/surendettement-preparer-dossier":["/blog/surendettement-dossier-budget-avant-apres-recevabilite/"],"guides/bail-mobilite-budget-sejour":["/blog/preavis-location-demenagement-double-loyer-calcul/"],"guides/frais-agence-location-plafonds":["/blog/depot-garantie-restitution-retenues-retard/"],"interest-withholding-calculator":["/blog/livret-a-interets-quinzaine-verifier-releve/","/blog/compte-a-terme-retrait-anticipe-calcul-interets/"],"currency-converter":["/international-transfer-cost/"],"regularisation-charges-locatives":["/blog/charges-locatives-rappel-annuel-provisions-justificatifs/"],"financial-health":["/blog/budget-50-30-20-depenses-essentielles/","/blog/reconstituer-epargne-precaution-apres-imprevu/"],"insurance":["/blog/franchise-assurance-auto-relative-absolue-comparer/","/blog/assurance-habitation-cambriolage-indemnisation-inventaire/","/blog/assurance-emprunteur-changement-comparaison-garanties/"],"guides":["/blog/"],"blog/assurance-auto-malus-accident-responsabilite-partagee":["/blog/franchise-assurance-auto-relative-absolue-comparer/"],"blog/degat-des-eaux-locataire-declaration-assurance":["/blog/assurance-habitation-cambriolage-indemnisation-inventaire/"],"blog/compte-joint-separation-fermeture-refus":["/blog/mobilite-bancaire-changement-compte-prelevements-budget/"],"blog/micro-entreprise-debours-frais-refactures-chiffre-affaires":["/blog/micro-entrepreneur-compte-dedie-seuil-frais-rapprochement/"],"blog/paiement-carte-internet-non-autorise-remboursement":["/blog/virement-sepa-instantane-verification-beneficiaire-rib/"],"blog/budget-50-30-20-depenses-essentielles":["/financial-health/"],"blog/achat-en-ligne-retractation-frais-retour-remboursement":["/blog/commande-en-ligne-non-livree-annulation-remboursement/"],"blog/titres-restaurant-frais-reels-repas-salarie":["/blog/remboursement-transport-employeur-abonnement-fiche-paie/"],"blog/resiliation-box-internet-sans-engagement-facture":["/blog/budget-depenses-irregulieres/"]}''')
COVERAGE_LABELS = json.loads(r'''{"/international-transfer-cost/":"Calculateur de coût de transfert international","/financial-health/":"Tableau de bord de santé financière","/blog/":"Journal Floy Finance"}''')


# Search performance: related guides and calculators, 7 December 2026.
SEARCH_CONTENT = json.loads(r'''{"guides/comprendre-salaire-brut-net":[["Net imposable et net à payer : vérifiez l’écart sur votre bulletin","Avec un brut de 2 500 €, un net avant impôt de 1 950 € et un net imposable de 2 050 €, l’écart entre ces deux nets est de 100 €. Il peut notamment résulter du traitement fiscal de cotisations ou d’avantages. À 5 %, le prélèvement à la source est de 102,50 € sur 2 050 €, et le virement théorique de 1 847,50 € en l’absence d’autres mouvements. Pour douze mois identiques, le cumul net imposable est de 24 600 € et le net versé de 22 170 €. Ces données fictives ne sont pas des taux de cotisations. Vérifiez les lignes réelles et les éventuels remboursements de frais. Pour le budget, utilisez le virement ; pour le contrôle fiscal, le cumul imposable ; pour les prestations concernées, le montant net social."]],"guides/preavis-location-dernier-loyer":[["Prorata du loyer : 30, 31 ou 28 jours ?","Avec 930 € de loyer et charges mensuels pour dix jours dus, le calcul donne 310 € pour un mois de 30 jours, 300 € pour un mois de 31 jours et environ 332,14 € en février de 28 jours. Identifiez d’abord les dates où le loyer reste dû. Le jour où le congé expire est compris dans le calcul lorsque le logement reste dû ce jour-là. Une relocation anticipée avec l’accord du bailleur peut modifier les sommes dues. La régularisation des charges reste distincte. Utilisez le simulateur lié pour le calcul, puis le dossier sur le déménagement pour le budget d’entrée du logement suivant."]],"prorata-loyer-preavis":[["Exemples de prorata selon le nombre réel de jours","Pour 800 € charges comprises et sept jours dus, saisissez 31 jours en janvier : le résultat est de 180,65 €. Pour un mois de 30 jours, le résultat est de 186,67 €. Pour février de 28 jours, il est de 200 €. Le nombre de jours du mois est celui du calendrier, et non un forfait de trente jours. La date de réception du congé détermine le début du préavis selon les règles applicables. Le simulateur ne fixe pas la date de fin du bail ni les charges récupérables."]],"impot-revenu-france":[["Simulation 2026 : distinguez impôt brut et avis définitif","Ce calculateur porte sur le barème 2026 appliqué aux revenus 2025, dans le périmètre simplifié affiché. Le résultat n’est pas nécessairement le solde bancaire à payer : les prélèvements déjà effectués, crédits, réductions et autres ajustements peuvent changer le montant. Si vous cherchez à vérifier l’authenticité d’un avis d’imposition, utilisez le service officiel Verif Avis présenté dans notre guide, et non un calculateur. Si vous souhaitez vérifier une différence de revenu imposable, commencez par le cumul des bulletins et les montants préremplis."]],"deductible-calculator":[["Exemple d’un dégât des eaux","Pour des dommages couverts évalués à 800 € avec une franchise absolue de 150 €, l’indemnité simulée est de 650 €. Si la réparation coûte 920 €, le reste à charge atteint 270 €. Les 120 € non couverts ne sont pas une franchise. Vérifiez la base d’indemnisation, le type de franchise et les garanties avant de saisir le montant. Notre guide explique comment déclarer le sinistre, quels documents conserver et pourquoi il faut prévenir l’assureur sans attendre le constat amiable."]]}''')
SEARCH_LINKS = json.loads(r'''{"guides/comprendre-salaire-brut-net":["/blog/avis-impot-verifier/","/blog/titres-restaurant-frais-reels-repas-salarie/","/salaire-brut-net/"],"guides/preavis-location-dernier-loyer":["/prorata-loyer-preavis/","/blog/preavis-location-demenagement-double-loyer-calcul/"],"prorata-loyer-preavis":["/guides/preavis-location-dernier-loyer/","/blog/preavis-location-demenagement-double-loyer-calcul/"],"impot-revenu-france":["/blog/avis-impot-verifier/","/blog/titres-restaurant-frais-reels-repas-salarie/","/blog/avance-credit-impot-janvier-2027-modifier-10-decembre/"],"deductible-calculator":["/blog/degat-des-eaux-locataire-declaration-assurance/","/blog/assurance-habitation-cambriolage-indemnisation-inventaire/"]}''')
COVERAGE_LABELS.update({"/salaire-brut-net/":"Simulateur salaire brut et net","/prorata-loyer-preavis/":"Calcul du prorata de loyer pendant le préavis","/guides/preavis-location-dernier-loyer/":"Guide du dernier loyer pendant le préavis"})
for key, sections in SEARCH_CONTENT.items():
    COVERAGE_CONTENT.setdefault(key, []).extend(sections)
    COVERAGE_LINKS.setdefault(key, []).extend(target for target in SEARCH_LINKS[key] if target not in COVERAGE_LINKS.get(key, []))

def improve_coverage_pages(paths):
    by_path = {"/blog/" + post[0] + "/": post[2] for post in POSTS}
    by_path.update(COVERAGE_LABELS)
    for key, sections in COVERAGE_CONTENT.items():
        path = "/" + key + "/"
        if path not in paths:
            raise ValueError("Coverage page missing from sitemap: " + path)
        for target in COVERAGE_LINKS[key]:
            if target not in paths or target not in by_path:
                raise ValueError("Coverage related target missing: " + target)
        file = OUT / key / "index.html"
        content = file.read_text(encoding="utf-8")
        if 'id="coverage-practical-details"' in content:
            continue
        body = "".join(f"<h3>{escape(heading)}</h3><p>{escape(paragraph)}</p>" for heading, paragraph in sections)
        items = "".join(f'<li><a href="{escape(target, quote=True)}">{escape(by_path[target])}</a></li>' for target in COVERAGE_LINKS[key])
        extra = '<section class="article" id="coverage-practical-details"><h2>Contrôles et exemples complémentaires</h2>' + body + '<h3>Pour aller plus loin</h3><ul>' + items + '</ul></section>'
        if key.startswith("blog/"):
            marker = '<h2>Source et limites</h2>'
            if marker not in content:
                raise ValueError("Missing blog source heading: " + path)
            # Keep additions inside the primary article body.
            extra = extra.replace('<section class="article" id="coverage-practical-details">', '<section id="coverage-practical-details">', 1)
            content = content.replace(marker, extra + marker, 1)
        else:
            if "</main>" not in content:
                raise ValueError("Missing main tag: " + path)
            content = content.replace("</main>", extra + "</main>", 1)
        file.write_text(content, encoding="utf-8")
    return len(COVERAGE_CONTENT)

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
    # Mark only materially revised articles with a dated revision.
    for key in COVERAGE_CONTENT:
        if key.startswith("blog/"):
            slug = key.split("/")[-1]
            REVISED[slug] = max(REVISED.get(slug, ""), "2026-12-07T08:20:00Z")
    blog_paths = build_blog(OUT, BASE)
    if INDEXING_ENABLED:
        for path in blog_paths:
            f = OUT / path.lstrip("/") / "index.html"
            f.write_text(f.read_text(encoding="utf-8").replace(NOINDEX, INDEX), encoding="utf-8")
    for path in blog_paths:
        element = ET.SubElement(sitemap.getroot(), NS+"url")
        ET.SubElement(element, NS+"loc").text = BASE+path
        if path != "/blog/":
            slug = path.strip("/").split("/")[-1]
            # Use recorded editorial dates only; never invent a freshness date.
            stamp = REVISED.get(slug) or PUBLISHED[slug]
            ET.SubElement(element, NS+"lastmod").text = stamp[:10]
    paths.extend(blog_paths)
    if len(paths) != len(set(paths)):
        raise ValueError("Duplicate canonical sitemap URLs")
    coverage_improved = improve_coverage_pages(set(paths))
    editorial_links = add_editorial_tool_links(set(paths))
    known_paths = set(paths)
    for path in paths:
        file = OUT / path.lstrip("/") / "index.html"
        content = file.read_text(encoding="utf-8")
        normalized = canonicalize_page_links(content, path, known_paths)
        if normalized != content:
            file.write_text(normalized, encoding="utf-8")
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
        if INDEXING_ENABLED:
            for tag in re.findall(r"<meta\b[^>]*>", s, flags=re.I):
                if re.search(r'\bname=["\x27](?:robots|googlebot)["\x27]', tag, flags=re.I) and re.search(r'\b(?:noindex|none)\b', tag, flags=re.I):
                    issues.append(f"{path}: conflicting indexing directive")
        for href in p.links:
            target = url.urlsplit(url.urljoin(BASE + path, href))
            if target.netloc not in ("floy.pro", "www.floy.pro"):
                continue
            alias = target.path[:-len("index.html")] if target.path.endswith("/index.html") else target.path + "/"
            if (alias in known_paths and target.path not in known_paths) or (target.path in known_paths and (target.scheme != "https" or target.netloc != "floy.pro")):
                issues.append(f"{path}: internal link uses noncanonical URL {href}")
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
    report={"preview_only":not INDEXING_ENABLED,"pages":len(paths),"guides":guides,"issues":issues,"indexing_enabled":INDEXING_ENABLED,"contextual_editorial_links":editorial_links,"dated_blog_sitemap_entries":len(blog_paths)-1,"coverage_pages_improved":coverage_improved}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if issues: raise SystemExit(1)

if __name__=="__main__": build()
