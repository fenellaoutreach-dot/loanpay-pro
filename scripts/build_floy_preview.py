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
import floy_pratique
import floy_corporate
import floy_seo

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


# Phase 4: page-specific editorial and calculator improvements.
PHASE4_CALC = json.loads(r'''{"aml-review-coverage":"Si 4 dossiers supplémentaires sont attribués après le premier calcul, le dénominateur passe de 48 à 52. Avec 36 dossiers examinés, la couverture devient 69,23 %, et non 75 %. Distinguez les dossiers clôturés de ceux simplement consultés ; un taux de couverture ne mesure ni l’efficacité de la vigilance ni le respect des obligations.","apy-calculator":"Pour un dépôt de 2 000 € au même taux nominal de 4 %, une capitalisation annuelle donne 80 € et une capitalisation trimestrielle environ 81,21 €. L’écart est de 1,21 € sur un an. Le taux effectif n’inclut pas automatiquement les frais ni l’impôt ; pour un livret réglementé, vérifiez le calcul par quinzaines.","bnpl-calculator":"Avec trois échéances de 64 € et 60 € d’apport, le premier mois coûte 124 € si la première échéance intervient immédiatement. Si elle intervient le mois suivant, le calendrier est différent. Inscrivez aussi les autres achats fractionnés : deux contrats de 64 € et 45 € font 109 € d’échéances cumulées.","business-risk-assessment":"Deux risques notés 2 × 5 et 5 × 2 obtiennent chacun 10. Le premier peut être rare mais très dommageable, le second fréquent et moins grave. Ne leur attribuez pas nécessairement la même action. Documentez les mesures existantes, le responsable et une date de réexamen ; la matrice ne constitue pas un audit réglementaire.","compliance-calendar":"Si les 17 jours de préparation sont en réalité des jours ouvrés, un délai calendaire de 28 jours n’offre pas toujours la marge de six jours annoncée. Convertissez d’abord les durées au même calendrier, en tenant compte des jours fériés et des délais de validation. Vérifiez la date légale auprès de l’autorité compétente.","coverage-gap-calculator":"Si le coût de remplacement passe de 18 000 € à 20 000 € et que le plafond reste à 12 000 €, l’écart augmente de 6 000 € à 8 000 €. Une indemnité effective peut être inférieure au plafond. Dressez un inventaire des biens et vérifiez les exclusions, la vétusté et les sous-plafonds applicables.","credit-card-payoff":"Avec 1 200 € de solde et un taux nominal fictif de 18 %, le premier mois génère environ 18 € d’intérêts selon une division du taux annuel par douze. Sur un paiement de 150 €, 132 € réduisent alors le capital. Si le paiement ne couvre pas les intérêts, le modèle ne permet pas de prévoir un remboursement normal.","credit-utilization-calculator":"Après un nouveau tirage de 250 € dans notre exemple, le solde atteint 1 000 € et le ratio devient 40 %. Un remboursement de 300 € ramènerait ensuite le solde à 700 €, soit 28 %. Ces calculs ignorent les frais et les opérations en attente ; ils ne correspondent pas à un seuil officiel de solvabilité.","data-privacy-checklist":"Une liste peut comporter 24 contrôles, dont 18 examinés et 5 encore non satisfaisants parmi ceux-ci. Le taux d’examen reste 75 %, mais seulement 13 contrôles sont supposés satisfaits dans cet exemple. Suivez ces deux statuts séparément, avec les actions et preuves nécessaires. N’introduisez aucune donnée personnelle dans les champs.","dca-calculator":"Si les neuf jetons de l’exemple valent ensuite 35 € chacun, leur valeur totale est de 315 €, soit une perte de 45 € avant frais. Un coût d’achat moyen de 40 € ne garantit pas une remontée du prix. Le modèle compare exactement trois achats identiques et ne prend pas en compte les commissions.","dividend-calculator":"Si le dividende annuel baisse de 1,20 € à 0,80 € par action, le revenu simulé pour 100 actions devient 80 € au lieu de 120 €. Le rendement au prix hypothétique de 40 € passe à 2 %. Un dividende peut être supprimé ; le rendement affiché exclut la variation de valeur des titres et la fiscalité.","expense-breakdown":"Si le logement augmente de 60 € sans autre changement, le total de l’exemple passe à 1 560 € et le logement représente environ 53,85 %. Pour comparer deux mois, vérifiez également les montants absolus : un pourcentage peut baisser alors que la dépense augmente, si les autres postes augmentent davantage.","gas-fee-estimator":"À un prix hypothétique de 1 500 € par jeton natif, les 0,006 jeton de frais représentent 9 € et non 12 €. Si le coût réseau double, la consommation de jetons double dans ce scénario. Le calcul ne prévoit ni la congestion, ni les frais facturés par un service tiers, ni le succès de la transaction.","gross-up-calculator":"Avec 100 € nets souhaités, 2 % de commission et 0,50 € fixes, le prix brut théorique est (100 + 0,50) / 0,98 = 102,55 € après arrondi. Vérifiez les règles d’arrondi du prestataire. Un tarif comportant des paliers, un abonnement ou des frais de change exige un calcul distinct.","health-plan-comparison":"Si les deux contrats laissent chacun 100 € de soins non remboursés dans une année favorable, A revient à 640 € et B à 760 €. Le classement s’inverse par rapport à l’exemple précédent. Comparez les mêmes actes, les plafonds et le calendrier des remboursements ; l’outil ne calcule pas vos droits à l’Assurance maladie.","international-transfer-cost":"Dans l’exemple, si la banque destinataire retient encore 5 unités cible, le montant réellement disponible serait de 578,20 unités cible. Ce coût n’est pas une commission en devise source. Comparez des devis datés pour un même montant et vérifiez que le taux saisi correspond au sens de conversion demandé.","kyc-readiness":"Si trois éléments manquants sont complétés et examinés, le score passe de 12/15 à 15/15, soit 100 %. Cela n’établit pas que les pièces sont valides ou que les mesures de vigilance sont suffisantes. Conservez séparément les conclusions du contrôle, les risques et les suites, dans un système autorisé et sécurisé.","life-insurance-needs":"Dans l’exemple, une année supplémentaire de remplacement de revenu ajouterait 12 000 € au besoin, soit un écart total de 72 000 €. Vérifiez si les prestations existantes sont réellement accessibles aux bénéficiaires et à quelles conditions. Ce calcul de besoin financier ne constitue ni une recommandation de contrat ni une estimation de prime.","merchant-fee-calculator":"Si les ventes restent à 8 000 € mais que 320 paiements sont effectués, la part fixe devient 64 € et le coût total 184 €, au même taux de 1,5 %. Le nombre d’opérations influence donc le coût même à chiffre d’affaires identique. Comparez séparément les remboursements, litiges et frais d’abonnement.","net-worth-calculator":"Si la valeur estimée des autres actifs baisse de 10 000 € sans changement des dettes, le patrimoine net de 85 000 € devient 75 000 €. Le solde du prêt doit correspondre au capital restant, non au total des échéances futures. Une estimation de patrimoine ne remplace ni un budget de trésorerie ni une évaluation fiscale.","payment-fee-calculator":"Pour 80 € à 1,5 % plus 0,25 €, le taux effectif des frais est 1,45 / 80, soit environ 1,81 %. Pour 20 € aux mêmes conditions, les frais sont de 0,55 €, soit 2,75 %. Le coût fixe pèse davantage sur les petits paiements ; vérifiez le devis de votre prestataire.","portfolio-allocation":"Si les actions passent de 6 000 € à 5 000 € tandis que les autres actifs restent à 4 000 €, leur part devient environ 55,56 %. Une cible de 50 % correspond alors à 4 500 €. L’écart dépend de la valorisation du jour. Un calcul de répartition ne détermine pas le niveau de risque adapté à votre situation.","refinance-calculator":"Après 12 mensualités économisées de 70 €, le gain cumulé est de 840 €, encore inférieur aux 1 450 € de frais de 610 €. Après 24 mensualités, l’écart simple devient positif de 230 €. Comparez également le capital restant dû à ces dates : une économie mensuelle seule ne mesure pas le coût total du changement.","regulatory-readiness":"Si deux actions prioritaires sont clôturées parmi les six actions ouvertes, le total achevé passe à 16 sur 20, soit 80 %. Le tableau doit être rapproché du registre approuvé et des éléments de preuve. Une action déclarée achevée peut nécessiter une validation ; le taux n’établit pas la conformité juridique.","sip-calculator":"Avec 120 € par mois et un rendement nul pendant trois ans, 36 versements donnent 4 320 €. Une interruption de quatre versements réduit le total à 3 840 €. Les rendements saisis sont des hypothèses et non une garantie ; le modèle de versements réguliers ne reproduit pas automatiquement un calendrier interrompu.","staking-rewards-calculator":"Si les 1 010 jetons de l’exemple valent chacun 0,80 € à la fin, leur contre-valeur est de 808 € avant frais, même si le nombre de jetons a augmenté. Comparez avec la valeur initiale et vérifiez les risques de perte, de blocage et de pénalités. Le modèle ne prévoit aucune récompense réelle.","stock-profit-calculator":"Si le prix de vente est de 39 € au lieu de 46 €, les dix actions produisent 390 €, contre 400 € à l’achat. Après 12 € de frais totaux, le résultat économique est une perte de 22 €. Le calcul est distinct de la plus-value fiscale, qui dépend des règles et des opérations réellement effectuées.","cout-employeur":"Avec 2 500 € de brut, 900 € de cotisations patronales avant allègements, 200 € d’allègements et 100 € de frais supplémentaires, le coût simulé est de 3 300 € par mois. Sur douze mois identiques, il atteint 39 600 €. N’ajoutez pas de nouveau un avantage déjà intégré au brut. Pour déterminer les cotisations réelles, utilisez le simulateur Urssaf et les caractéristiques du contrat.","per":"Pour un versement volontaire de 3 000 €, un plafond disponible de 2 000 € et un taux marginal hypothétique de 30 %, la déduction simulée est de 2 000 € et l’économie simplifiée de 600 €. Elle n’est pas nécessairement égale à la diminution réelle de l’impôt si le revenu traverse plusieurs tranches. Vérifiez le plafond personnel et le traitement fiscal à la sortie.","droits-succession":"Pour une part nette de 130 000 € et un abattement restant applicable de 100 000 €, la base taxable est de 30 000 €. Le barème progressif s’applique ensuite à cette base dans le périmètre indiqué par l’outil. Ne saisissez pas le patrimoine brut du défunt comme part individuelle. Les donations antérieures, le lien de parenté, les exonérations et les règles civiles doivent être vérifiés séparément.","revision-loyer-irl":"Pour un loyer hors charges de 700 € et des indices fictifs de 140 et 143,5, le calcul donne 717,50 €, soit 17,50 € supplémentaires par mois. Si les provisions de charges sont de 80 €, elles restent distinctes : le total mensuel serait 797,50 € en l’absence de changement de charges. Avant d’appliquer le résultat, vérifiez que le bail prévoit la révision, le trimestre de référence, le territoire et la date. Une restriction liée au logement peut empêcher l’augmentation malgré un calcul exact. Conservez les deux indices officiels et la demande du bailleur.","indexation-pension-alimentaire":"Avec une pension de 300 € et deux indices fictifs de 110 et 115, le montant calculé est 313,64 € après arrondi. Le supplément mensuel est de 13,64 €. Ne choisissez pas automatiquement l’IRL : le jugement ou la convention indique l’indice et les modalités de révision. Vérifiez aussi la date de référence et le mois de publication de l’indice. Si plusieurs enfants sont concernés, vérifiez si le montant de départ est global ou individuel. L’outil ne modifie pas la décision ni ne calcule automatiquement les arriérés.","depot-garantie-location":"Pour un loyer hors charges de 680 €, des charges de 70 €, un dépôt de 680 € et des frais d’agence de 350 €, les sommes à prévoir atteignent 1 780 € si toutes sont dues à l’entrée. Ajoutez le déménagement et les autres frais réellement prévus. Le dépôt est une somme immobilisée, pas forcément une dépense définitive. Vérifiez le régime de location et le plafond applicable ; le bail mobilité ordinaire ne permet pas de dépôt de garantie. Ne comptez pas la restitution de l’ancien dépôt avant son encaissement.","frais-agence-location":"Pour une surface de 45 m² et un plafond saisi de 10 €/m², la limite calculée est de 450 €, sous réserve du montant payé par le bailleur et de la catégorie de prestation. Si le bailleur paie 360 € pour la même prestation, la part du locataire ne doit pas dépasser ce montant dans le cadre applicable. Vérifiez le plafond officiel à la date du contrat et séparez les frais d’état des lieux. Les valeurs de cet exemple ne sont pas un barème en vigueur ; conservez la facture détaillée et le bail.","heures-supplementaires-brut":"Avec un taux horaire de 15 € et quatre heures majorées à 25 %, le brut correspondant est de 75 €. Si une heure est majorée à 50 % et trois à 25 %, le total devient 78,75 €. Effectuez deux calculs si les majorations diffèrent. Vérifiez la semaine de référence, le temps de travail et la convention applicable. Ce calcul ne tient pas compte des particularités d’exonération, de cotisations ou d’un repos compensateur. Comparez le résultat brut à la ligne du bulletin, non au virement net.","remboursement-transport-salarie":"Pour un abonnement mensuel de 96 € et une participation de 50 %, le remboursement de référence est 48 €. Dans un exemple de travail à 14 heures sur un temps complet de 35 heures, le prorata sous le mi-temps donne 48 × 14 / 17,5 = 38,40 €. Les conditions particulières peuvent modifier ce résultat. Vérifiez l’abonnement éligible, la durée de travail et les justificatifs. Si le remboursement est déjà compris dans le net versé, ne l’ajoutez pas une deuxième fois au budget.","mensualisation-taxe-fonciere":"Un avis précédent de 1 080 € réparti sur dix prélèvements donne 108 € par mois. Si le nouvel avis atteint 1 200 €, la différence estimée est de 120 €, mais le calendrier exact de régularisation est celui communiqué par l’administration. Pour votre budget annuel, une provision de 100 € pendant douze mois permettrait de couvrir 1 200 €. Distinguez le rythme des virements vers votre réserve et les prélèvements fiscaux. Vérifiez l’avis et l’échéancier personnel avant de programmer une dépense.","indemnite-conges-payes":"Pour une rémunération de référence de 30 000 €, 25 jours acquis et cinq jours pris, le dixième réparti sur les jours donne 600 €. Si le maintien de salaire pour les mêmes jours est de 640 €, la comparaison retient 640 € dans ce modèle. Utilisez la même unité de jours pour les deux champs. Le maintien doit être déterminé à partir des règles de paie applicables ; le simulateur ne reconstitue pas les absences, primes ni conventions. Conservez les bulletins et le compteur de congés pour contrôler le calcul."}''')
PHASE4_EDITORIAL = json.loads(r'''{"guides/compte-joint-budget-couple":["Organiser les virements et les dépenses exceptionnelles","Dans le budget proportionnel de 1 500 €, ajoutez 50 € de provision annuelle : les contributions deviennent 930 € et 620 €. Si une réparation commune de 450 € est due dans trois mois, une provision de 150 € par mois augmente temporairement les versements de 90 € et 60 €. Convenez de la catégorie des dépenses, de la date de virement et de la manière de traiter les remboursements. Conservez les relevés et définissez un seuil d’alerte commun. En cas de séparation, contactez la banque pour distinguer dénonciation du compte, opérations en cours et éventuels emprunts communs. Le partage budgétaire n’établit pas les droits de propriété."],"guides/mobilite-bancaire-frais":["Un calendrier de transfert vérifiable","Créez une ligne par opération avec le créancier, le montant, le jour prévu, le compte d’origine et la confirmation de changement. Si l’ancien compte contient 240 € et qu’un chèque de 180 € est encore en circulation, il ne reste que 60 € avant les autres paiements. Demandez à la nouvelle banque le périmètre du mandat et les opérations exclues. Vérifiez les paiements par carte et les chèques séparément. Comparez ensuite deux mois de relevés pour constater les frais réellement évités, y compris les éventuels abonnements et conditions d’usage."],"guides/assurance-emprunteur-comparaison":["Comparer les garanties et les dates","Pour deux emprunteurs, un contrat peut assurer chacun à 50 % ou prévoir une quotité différente selon les exigences du prêteur. Un capital restant dû de 120 000 € et une quotité de 50 % correspondent à 60 000 € dans une illustration du risque décès, sous réserve du contrat. Ce calcul ne vaut pas pour toutes les garanties d’incapacité. Faites une fiche par offre : quotité, exclusions, franchise, carence, échéance et cotisations restant dues. Demandez la confirmation d’équivalence au prêteur et une date de prise d’effet coordonnée. Comparez les coûts seulement après avoir identifié les différences de protection."],"guides/pret-personnel-budget":["Tester le budget et la sortie anticipée","Avec 1 850 € de revenu, 1 420 € de dépenses courantes et une échéance de 190 €, il reste 240 €. Une hausse de charges de 150 € réduit cette marge à 90 €. Une mensualité de 160 € laisse 30 € de plus, mais l’exemple précédent montre un coût cumulé supérieur de 480 €. Demandez les deux tableaux, les éventuels frais hors mensualité et un décompte si vous envisagez un remboursement anticipé. Vérifiez les conditions de l’offre selon sa date et ne confondez pas une simulation avec une acceptation de crédit."],"guides/revision-loyer-irl-bail":["Vérifier la demande ligne par ligne","Préparez une fiche avec la date du bail, la clause de révision, le trimestre de référence, l’ancien indice, le nouvel indice et le loyer hors charges. Dans l’exemple, 820 € au lieu de 800 € représentent 240 € supplémentaires sur douze mois si le montant est applicable pendant toute cette période. Si les charges passent de 70 € à 85 €, l’augmentation totale est de 35 € mais seuls 20 € proviennent de la révision du loyer. Ne mélangez pas ces deux mécanismes. Demandez au bailleur la date d’effet et le détail de son calcul. Vérifiez les restrictions applicables à la performance énergétique et la version officielle de l’indice. Conservez le courrier et les quittances ; en cas de désaccord, une ADIL peut expliquer les démarches."],"guides/pension-alimentaire-indexation":["Préparer le calcul à partir du jugement","Lisez la décision ou la convention : montant de départ, indice prévu, date de révision, mois de référence et règles d’arrondi. Avec 300 € et deux indices fictifs de 110 et 115, le résultat est 313,64 €. Si le paiement est global pour deux enfants, ne le multipliez pas automatiquement par deux. Notez le résultat, la date de prise d’effet et les règlements réellement reçus. Le calcul d’indexation n’est pas une demande de révision du montant pour changement de ressources ; cette dernière suit une démarche distincte. Si les indices ont changé de base ou si la clause est ambiguë, demandez une explication avant de réclamer un arriéré. Conservez la décision et les séries officielles."],"guides/depot-garantie-budget-entree":["Chiffrer la sortie et l’entrée séparément","Un logement fictif à 700 € hors charges avec 75 € de provisions, 700 € de dépôt, 350 € d’honoraires et 250 € de transport nécessite 2 075 € au départ. Un ancien dépôt de 650 € attendu ne ramène pas cette somme à 1 425 € tant que le remboursement n’est pas reçu. Vérifiez le type de bail, car le plafond de dépôt dépend du régime et le bail mobilité suit une règle différente. À la sortie, comparez les états des lieux et conservez la preuve de restitution des clés. Si une retenue est annoncée, demandez son détail et ses justificatifs. Traitez séparément les loyers, les charges restant à régulariser et le dépôt : le dépôt n’est pas un paiement automatique du dernier mois."],"guides/heures-supplementaires-fiche-paie":["Comparer les lignes du bulletin par semaine","Avec un taux horaire de 15 €, quatre heures à 25 % représentent 75 € brut et deux heures à 50 % représentent 45 € brut, soit 120 €. Vérifiez que les taux et le nombre d’heures correspondent à la convention et à la période de décompte. Ne supposez pas que toutes les heures au-delà de l’horaire habituel sont traitées de la même manière, notamment à temps partiel. Conservez le planning, les relevés horaires et le bulletin. Si le salaire net n’augmente pas de 120 €, cela ne prouve pas une erreur : la paie et les prélèvements peuvent modifier l’écart. Demandez au service de paie le détail du taux horaire, de la majoration et de la base utilisée avant de comparer."],"guides/abonnement-transport-employeur":["Suivre les abonnements et les remboursements","Pour un abonnement annuel de 960 €, une prise en charge hypothétique de 50 % répartie sur douze mois représente 40 € par mois. L’achat initial exige pourtant 960 € de trésorerie. Après quatre remboursements, le coût cumulé est encore de 800 €. Conservez l’attestation et la preuve de transmission au service de paie. Pour un mois de changement de trajet, vérifiez le titre réellement utilisé et les modalités de remboursement. Comparez le bulletin au virement net : si celui-ci comprend déjà le remboursement, ne l’ajoutez pas comme recette séparée. Le traitement des agents publics et des déplacements en véhicule personnel relève de règles distinctes ; consultez les fiches adaptées."],"guides/taxe-fonciere-budget-mensualise":["Construire un calendrier sur douze mois","Avec dix prélèvements de 120 € et un nouvel impôt de 1 320 €, le solde arithmétique est de 120 €. Si vous avez déjà constitué une réserve de 100 €, il manque 20 €, mais seul l’échéancier officiel fixe la date de paiement. Pour l’année suivante, une provision de 110 € par mois permettrait de constituer 1 320 € sur douze mois. Si la taxe augmente encore de 60 €, cette provision serait insuffisante de 60 € sur l’année. Vérifiez aussi si un changement de propriété ou une exonération modifie le dossier. Conservez l’avis, le contrat de mensualisation et les relevés. Ne comptez pas deux fois un prélèvement couvert par votre réserve."],"guides/conges-payes-indemnite-comparer":["Rassembler les données avant de comparer","Demandez le nombre de jours acquis et pris exprimé dans la même unité, la période de référence et la rémunération brute admissible. Si la rémunération de référence est de 30 000 € et que cinq jours sur 25 sont pris, la fraction du dixième est de 600 €. Comparez-la au maintien réel des cinq jours, par exemple 640 €. Une prime peut être incluse ou exclue selon sa nature et les règles applicables ; ne reconstituez pas la base avec le seul dernier salaire. Vérifiez le traitement des absences et le compteur de congés, notamment en fin de contrat. Une différence entre brut et net ne suffit pas à établir une erreur. Demandez le détail du calcul au service de paie."],"guides/ldds-epargne-disponible":["Préparer un retrait puis reconstituer la réserve","Si 4 200 € sont réservés aux dépenses indispensables et qu’une réparation urgente coûte 650 €, le solde devient 3 550 €, soit environ 2,54 mois à 1 400 € par mois. Cinq versements de 130 € reconstitueraient la réserve, sans compter les intérêts. Les projets déjà financés doivent être suivis séparément pour éviter de considérer deux fois une même somme comme disponible. Vérifiez le plafond de versement et le taux à la date du calcul ; les intérêts capitalisés peuvent modifier la capacité de dépôt. Le LDDS est distinct d’un produit de placement dont la valeur varie avec les marchés. Consultez la fiche officielle avant l’ouverture ou un transfert."],"guides/pel-cel-comparaison-epargne":["Tester un projet avancé et les conditions de sortie","Dans l’exemple, si l’achat est avancé de six mois, il reste 30 mois pour réunir 9 000 € : il faut 300 € mensuels sans compter les intérêts. Si 4 000 € d’épargne sont placés sur un PEL, vérifiez la conséquence d’un retrait sur le plan et les éventuels droits avant de les inclure dans un acompte immédiat. Faites deux lignes séparées pour PEL et CEL : date d’ouverture, solde, taux, versements requis, disponibilité, fiscalité et droits à prêt. Les règles peuvent dépendre de la génération du produit. Demandez un décompte écrit avant une clôture et ne présumez pas qu’un taux d’épargne garantit l’intérêt du financement associé."],"guides/complementaire-sante-solidaire-budget":["Préparer une demande et le budget de transition","Vérifiez la période de ressources indiquée par l’Assurance maladie, les personnes composant le foyer et les documents demandés. N’envoyez pas vos pièces médicales ou fiscales à un simulateur non officiel. Si votre cotisation actuelle est de 45 € et qu’une participation fictive de 20 € est ensuite confirmée, l’écart est de 25 € par mois, soit 300 € sur douze mois. Mais avant la décision, gardez la cotisation actuelle dans le budget. Demandez les dates de début de la nouvelle couverture et de fin de l’ancien contrat afin d’éviter un chevauchement ou une interruption. Vérifiez les soins couverts et les éventuels restes à charge auprès des organismes concernés."],"guides/dons-associations-reduction-impot":["Comparer les dons et l’effet fiscal sans l’anticiper","Supposons deux dons de 100 € et 150 € qui ouvrent tous deux droit au taux hypothétique de 66 %. La réduction théorique est de 165 € si le plafond et l’impôt disponible le permettent. Le foyer doit néanmoins verser 250 € au moment des dons. Une réduction n’est pas automatiquement remboursable comme un crédit d’impôt ; vérifiez votre situation fiscale. Si les organismes relèvent de catégories différentes, utilisez les règles et plafonds propres à chaque catégorie. Gardez les reçus, la date et la preuve du versement, et vérifiez les montants reportés dans la déclaration. Une éventuelle avance de janvier est régularisée : ne la déduisez pas deux fois du coût."],"guides/remboursement-anticipe-credit-immobilier":["Comparer deux stratégies et garder une réserve","Si un remboursement partiel de 15 000 € réduit les intérêts futurs de 3 600 € et coûte 500 € au total en frais, l’économie nominale est de 3 100 € selon l’exemple. Demandez deux tableaux après remboursement : l’un conservant la mensualité et réduisant la durée, l’autre réduisant la mensualité si cette option existe. Comparez le capital restant à une date de revente possible et le coût de l’assurance. Vérifiez le minimum de remboursement prévu, les indemnités, les éventuelles exonérations et le décompte daté. Avec une réserve passant de 18 000 € à 3 000 €, une dépense urgente de 4 000 € créerait un manque de 1 000 €. La comparaison doit donc inclure la liquidité, pas uniquement les intérêts évités."],"blog/budget-depenses-irregulieres":["Construire un calendrier des provisions","Prenons une assurance de 480 € due dans trois mois, un entretien de 360 € dans six mois et une taxe de 600 € dans dix mois. Sans réserve existante, il faut respectivement 160 €, 60 € et 60 € par mois, soit 280 € pendant les trois premiers mois. Une fois l’assurance réglée, la provision peut revenir à 40 € par mois si le prochain renouvellement intervient douze mois plus tard. Suivez pour chaque enveloppe le solde initial, le versement mensuel, le montant payé et la prochaine échéance. Ne comptez pas la facture comme une dépense non financée lorsqu’elle est déjà couverte par la réserve. Si le budget disponible est de 200 €, le manque temporaire atteint 80 € mensuels ; identifiez les dates et les sommes qui peuvent être ajustées."],"blog/faux-conseiller-bancaire":["Que faire après une validation ou un paiement suspect ?","Si vous avez validé une opération sous la pression d’un appel, contactez immédiatement votre banque via son application ou un numéro officiel déjà connu. Décrivez exactement les actions effectuées et les informations communiquées. Demandez la sécurisation des accès et la contestation ou récupération des fonds selon la nature du paiement. Conservez le relevé, les messages et les références ; ne supprimez pas les preuves. Par exemple, deux débits suspects de 120 € et 380 € représentent 500 € à suivre séparément. Un remboursement annoncé n’est pas acquis avant son crédit effectif. Si des identifiants sont compromis, utilisez les instructions officielles de la banque et les recours adaptés. Ne payez jamais un prétendu agent de récupération."],"blog/frais-placement-sur-dix-ans":["Isoler les frais initiaux et les frais annuels","Sur un investissement fictif de 10 000 €, des frais d’entrée de 2 % réduisent le capital placé à 9 800 €. À un rendement net annuel supposé de 3 % pendant dix ans, ce capital atteindrait environ 13 170 €. Sans frais d’entrée, les 10 000 € atteindraient environ 13 439 €, soit 269 € de différence. Les frais initiaux réduisent aussi le capital qui peut produire un rendement. Demandez la ventilation des coûts ponctuels et récurrents et comparez les montants en euros sur un horizon identique. Un rendement net hypothétique n’est pas une performance garantie, et la fiscalité, les retraits ou les pertes de marché peuvent modifier le résultat."],"blog/achat-copropriete-budget-travaux":["Préparer un dossier avant l’offre","Demandez les derniers procès-verbaux d’assemblée, les charges des exercices disponibles, les décisions de travaux et les documents concernant la copropriété. Pour un projet de 30 000 € de travaux collectifs, une quote-part hypothétique de 4 % représente 1 200 €, avant vérification de la clé de répartition et des décisions applicables. Ajoutez cette somme à votre calendrier d’appels de fonds, pas à la mensualité permanente si elle est ponctuelle. Demandez au notaire qui supporte chaque appel selon la date et les clauses. Un montant de charges communiqué lors de la visite peut exclure des dépenses futures. Comparez le budget mensuel ordinaire et celui des mois de travaux, puis vérifiez les fonds réellement disponibles après les frais d’achat."],"blog/crypto-verifier-avant-transfert":["Vérifier les coûts et la disponibilité avant toute décision","Supposons une opération de 500 € avec 10 € de frais, déduits de la somme envoyée. La valeur initialement exposée est de 490 € ; une baisse de 40 % la ramènerait à 294 €, avant les frais de sortie. Pour retrouver 490 € à partir de 294 €, une hausse d’environ 66,67 % serait nécessaire. Ne confondez pas la valeur affichée et le montant réellement récupérable. Vérifiez les conditions de retrait et l’identité de votre prestataire auprès de l’AMF. Si un interlocuteur promet de récupérer des actifs contre un paiement supplémentaire, interrompez l’échange et utilisez les canaux officiels. Un calcul de rendement ne vérifie ni l’autorisation d’un prestataire ni la sécurité d’une transaction."]}''')
PHASE4_SOURCES = json.loads(r'''{"bank-account-comparison":["https://www.tarifs-bancaires.gouv.fr/les-tarifs-bancaires","Comparateur public des tarifs bancaires"],"bank-fee-calculator":["https://www.banque-france.fr/fr/a-votre-service/particuliers/connaitre-pratiques-bancaires-assurance/compte-frais/les-frais-bancaires","Banque de France — frais bancaires"],"overdraft-cost-calculator":["https://www.banque-france.fr/fr/a-votre-service/particuliers/connaitre-pratiques-bancaires-assurance/compte-frais/les-frais-bancaires","Banque de France — frais bancaires"],"bnpl-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F2435","Service Public — prêt personnel"],"car-loan-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F2435","Service Public — prêt personnel"],"debt-consolidation-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F2435","Service Public — prêt personnel"],"emi-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F2435","Service Public — prêt personnel"],"loan-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F2435","Service Public — prêt personnel"],"loan-comparison-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F2435","Service Public — prêt personnel"],"credit-card-payoff":["https://www.service-public.gouv.fr/particuliers/vosdroits/F2436","Service Public — crédit renouvelable"],"credit-utilization-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F2436","Service Public — crédit renouvelable"],"debt-to-income-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F16123","Service Public — crédit immobilier"],"home-affordability-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F16123","Service Public — crédit immobilier"],"rent-vs-buy-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F16123","Service Public — crédit immobilier"],"extra-payment-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F1669","Service Public — remboursement anticipé immobilier"],"refinance-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F146","Service Public — renégociation de crédit immobilier"],"expense-breakdown":["https://www.mesquestionsdargent.fr/budget/pourquoi-et-comment-faire-un-budget","Mes questions d’argent — construire un budget"],"financial-health":["https://www.mesquestionsdargent.fr/budget/pourquoi-et-comment-faire-un-budget","Mes questions d’argent — construire un budget"],"net-worth-calculator":["https://www.mesquestionsdargent.fr/budget/pourquoi-et-comment-faire-un-budget","Mes questions d’argent — construire un budget"],"emergency-fund-calculator":["https://www.mesquestionsdargent.fr/epargne-et-placements/epargne-de-precaution","Mes questions d’argent — épargne de précaution"],"savings-goal-calculator":["https://www.mesquestionsdargent.fr/epargne-et-placements/epargne-de-precaution","Mes questions d’argent — épargne de précaution"],"apy-calculator":["https://www.amf-france.org/fr/espace-epargnants/lexique-simulateurs-et-outils-pratiques/nos-simulateurs","AMF — simulateurs de frais et d’épargne"],"compound-interest-calculator":["https://www.amf-france.org/fr/espace-epargnants/lexique-simulateurs-et-outils-pratiques/nos-simulateurs","AMF — simulateurs de frais et d’épargne"],"dividend-calculator":["https://www.amf-france.org/fr/espace-epargnants/lexique-simulateurs-et-outils-pratiques/nos-simulateurs","AMF — simulateurs de frais et d’épargne"],"sip-calculator":["https://www.amf-france.org/fr/espace-epargnants/lexique-simulateurs-et-outils-pratiques/nos-simulateurs","AMF — simulateurs de frais et d’épargne"],"stock-profit-calculator":["https://www.amf-france.org/fr/espace-epargnants/lexique-simulateurs-et-outils-pratiques/nos-simulateurs","AMF — simulateurs de frais et d’épargne"],"dca-calculator":["https://www.amf-france.org/fr/espace-epargnants/savoir-bien-investir/cadrer-son-projet/risques-et-rendements-des-placements/connaissez-vous-vraiment-les-risques-des-differents-placements-financiers","AMF — risques et rendements"],"crypto-profit-calculator":["https://www.amf-france.org/fr/espace-epargnants/proteger-son-epargne/crypto-actifs-bitcoin-etc/investir-en-crypto-actifs-les-precautions-pratiques","AMF — précautions relatives aux crypto-actifs"],"gas-fee-estimator":["https://www.amf-france.org/fr/espace-epargnants/proteger-son-epargne/crypto-actifs-bitcoin-etc/investir-en-crypto-actifs-les-precautions-pratiques","AMF — précautions relatives aux crypto-actifs"],"impermanent-loss-calculator":["https://www.amf-france.org/fr/espace-epargnants/proteger-son-epargne/crypto-actifs-bitcoin-etc","AMF — risques des crypto-actifs"],"staking-rewards-calculator":["https://www.amf-france.org/fr/espace-epargnants/proteger-son-epargne/crypto-actifs-bitcoin-etc","AMF — risques des crypto-actifs"],"portfolio-allocation":["https://www.amf-france.org/fr/espace-epargnants/actualites-mises-en-garde/placements-quest-ce-quune-diversification-adequate","AMF — diversification"],"income-tax-calculator":["https://www.impots.gouv.fr/simulateurs","DGFiP — simulateurs fiscaux"],"interest-withholding-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F34913/1_6","Service Public — revenus de placement 2026"],"fixed-deposit-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F2372?code=DANCHU","Service Public — compte à terme"],"salary-calculator":["https://mon-entreprise.urssaf.fr/simulateurs/salaire-brut-net?view=employeur","Urssaf — simulateur de rémunération"],"closing-cost-calculator":["https://www.impots.gouv.fr/particulier/questions/jachete-un-bien-immobilier-quaurai-je-payer-comme-frais-au-notaire","DGFiP — frais d’acquisition"],"property-roi-calculator":["https://www.anil.org/votre-besoin/gerer-un-bien/bailleur/investissement-locatif/","ANIL — précautions en investissement locatif"],"rental-yield-calculator":["https://www.anil.org/votre-besoin/gerer-un-bien/bailleur/investissement-locatif/","ANIL — précautions en investissement locatif"],"retirement-planner":["https://www.info-retraite.fr/portail-info/services/mon-estimation-retraite","Info Retraite — estimation de pension"],"car-insurance-comparison":["https://www.service-public.gouv.fr/particuliers/vosdroits/F2706","Service Public — franchise automobile"],"coverage-gap-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F31257","Service Public — franchise habitation"],"deductible-calculator":["https://www.service-public.gouv.fr/particuliers/vosdroits/F31257","Service Public — franchise habitation"],"insurance-premium-budget":["https://www.service-public.gouv.fr/particuliers/vosdroits/F31257","Service Public — franchise habitation"],"health-plan-comparison":["https://www.ameli.fr/assure/remboursements/rembourse/tableau-recapitulatif-taux-remboursement","Assurance maladie — remboursements"],"life-insurance-needs":["https://www.service-public.gouv.fr/particuliers/vosdroits/F35395","Service Public — assurance décès et assurance-vie"],"currency-converter":["https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.eu.html","BCE — taux de référence, non tarifs de transaction"],"international-transfer-cost":["https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.eu.html","BCE — taux de référence, non tarifs de transaction"],"remittance-comparison":["https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.eu.html","BCE — taux de référence, non tarifs de transaction"],"aml-review-coverage":["https://acpr.banque-france.fr/fr/nos-missions/lutter-contre-le-blanchiment","ACPR — lutte contre le blanchiment"],"kyc-readiness":["https://acpr.banque-france.fr/fr/publications-et-statistiques/publications/mise-en-oeuvre-des-orientations-de-labe-modifiant-les-orientations-abegl202102-sur-les-mesures-de","ACPR — vigilance à l’égard de la clientèle"],"data-privacy-checklist":["https://www.cnil.fr/fr/guide-de-la-securite-des-donnees-personnelles","CNIL — sécurité des données"],"break-even-calculator":["https://www.economie.gouv.fr/facileco/quelques-notions-de-comptabilite","Ministère de l’Économie — notions de comptabilité"],"profit-margin-calculator":["https://www.economie.gouv.fr/facileco/quelques-notions-de-comptabilite","Ministère de l’Économie — notions de comptabilité"],"mining-profitability":["https://www.energie-info.fr/Comparateurs-et-outils/","Médiateur national de l’énergie — prix et comparateurs"]}''')


PHASE4_SOURCES.update(json.loads(r'''{"business-risk-assessment":["https://www.inrs.fr/demarche/document-unique/ce-qu-il-faut-retenir.html","INRS — démarche d’évaluation des risques professionnels (exemple de domaine réglementé)"],"compliance-calendar":["https://entreprendre.service-public.gouv.fr/actualites/agenda/echeances","Service Public Entreprendre — échéances officielles"],"regulatory-readiness":["https://entreprendre.service-public.gouv.fr/vosdroits/R76780","Service Public Entreprendre — suivi des obligations fiscales, sociales et douanières"],"gross-up-calculator":["https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/moyens-de-paiement-quelle-est-la-reglementation-en-vigueur","DGCCRF — règles applicables aux frais selon le moyen de paiement"],"merchant-fee-calculator":["https://www.economie.gouv.fr/entreprises/gerer-son-entreprise-au-quotidien/gerer-un-commerce/comment-proposer-le-paiement-par-carte-bancaire-vos-clients","Ministère de l’Économie — encaisser les paiements par carte"],"payment-fee-calculator":["https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/moyens-de-paiement-quelle-est-la-reglementation-en-vigueur","DGCCRF — réglementation des moyens de paiement"]}'''))
for key, extra in json.loads(r'''{"revision-loyer-irl":" Pour vérifier les arrondis, calculez d’abord le rapport entre les deux indices sans l’arrondir, puis arrondissez le montant final au centime. Un changement du trimestre de référence fausse la comparaison.","indexation-pension-alimentaire":" Si le titre prévoit une révision à une date précise, conservez le montant qui était applicable avant cette date et le nouveau montant à partir de celle-ci. Un relevé des paiements permet de repérer un écart sans confondre une indexation avec une modification judiciaire. En cas de clause particulière, vérifiez le calcul auprès du service compétent.","heures-supplementaires-brut":" Si le bulletin comporte plusieurs catégories de majoration, rapprochez chaque catégorie du relevé d’heures avant de totaliser. Une heure déjà payée ne doit pas être ajoutée une seconde fois au calcul du rappel.","remboursement-transport-salarie":" Pour un abonnement annuel payé en une fois, distinguez le prix d’achat du montant remboursé au fil des mois. Si vous changez d’abonnement, vérifiez les dates de validité et la période couverte par chaque justificatif transmis.","mensualisation-taxe-fonciere":" Si vous modifiez la mensualité estimée, recalculez votre provision en fonction des prélèvements déjà effectués. Par exemple, après six paiements de 108 €, vous avez versé 648 €. Pour une taxe estimée à 1 200 €, il reste 552 € à financer. Le service fiscal fixe les prélèvements effectifs.","gross-up-calculator":" Ce calcul mesure un coût interne et ne donne pas le droit de facturer au client un supplément lié au moyen de paiement. En France, vérifiez notamment l’interdiction de surfacturation selon le moyen de paiement.","merchant-fee-calculator":" Le résultat représente une charge du commerçant selon les conditions de son contrat monétique. Il ne constitue pas un montant que le commerçant peut systématiquement ajouter à la facture du client.","payment-fee-calculator":" En France, distinguez les frais prélevés par le prestataire au commerçant et un supplément imposé au consommateur en raison du moyen de paiement utilisé : ce dernier est interdit dans le cadre applicable."}''').items():
    PHASE4_CALC[key] += extra
for key, extra in json.loads(r'''{"guides/taxe-fonciere-budget-mensualise":" Pour contrôler la régularisation, additionnez les débits réellement effectués depuis janvier et comparez ce total au montant indiqué sur le nouvel avis. Conservez une provision séparée tant que le calendrier définitif n’est pas confirmé.","guides/dons-associations-reduction-impot":" En présence d’un don remboursé ou annulé, contrôlez le reçu correspondant avant de reporter le montant. Le justificatif doit correspondre au don réellement supporté ; vérifiez les règles propres à l’organisme bénéficiaire."}''').items():
    PHASE4_EDITORIAL[key][1] += extra

def phase4_quality_pages(paths):
    for key in set(PHASE4_CALC) | set(PHASE4_EDITORIAL) | set(PHASE4_SOURCES):
        path = "/" + key + "/"
        if path not in paths:
            raise ValueError("Missing Phase 4 URL " + path)
        file = OUT / key / "index.html"
        content = file.read_text(encoding="utf-8")
        if key in PHASE4_CALC:
            heading, paragraph = "Contrôle complémentaire du résultat", PHASE4_CALC[key]
        elif key in PHASE4_EDITORIAL:
            heading, paragraph = PHASE4_EDITORIAL[key]
        else:
            heading, paragraph = "Référence complémentaire", ""
        inner = f"<h2>{escape(heading)}</h2>"
        if paragraph:
            inner += f"<p>{escape(paragraph)}</p>"
        if key in PHASE4_SOURCES:
            link, label = PHASE4_SOURCES[key]
            inner += f'<p>Pour vérifier les règles ou les risques propres à votre situation : <a href="{escape(link, quote=True)}">{escape(label)}</a>. Cette référence ne certifie pas le simulateur Floy.</p>'
        block = '<section class="article" id="phase4-quality">' + inner + '</section>'
        if key.startswith("blog/"):
            marker = "<h2>Source et limites</h2>"
            if marker not in content:
                raise ValueError("Missing editorial source section " + path)
            content = content.replace(marker, inner + marker, 1)
        else:
            content = content.replace("</main>", block + "</main>", 1)
        file.write_text(content, encoding="utf-8")
    return len(set(PHASE4_CALC) | set(PHASE4_EDITORIAL) | set(PHASE4_SOURCES))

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


# Search Console priority pages, editorial review 11 December 2026.
SEO_DAY = "2026-12-11"
SEO_MICRO = "micro-entrepreneur-compte-dedie-seuil-frais-rapprochement"
SEO_CREDIT = "/guides/credit-renouvelable-suivre-solde/"
SEO_AUTO = "/car-loan-calculator/"
SEO_DONS = "/guides/dons-associations-reduction-impot/"
SEO_DEBT = "/guides/surendettement-preparer-dossier/"
SEO_MICRO_PATH = "/blog/" + SEO_MICRO + "/"
SEO_META = {
    SEO_CREDIT: ("Crédit renouvelable (revolving) : coût et fonctionnement", "Comment fonctionne un crédit renouvelable, combien il coûte et comment le suspendre ou le résilier. Exemple chiffré sur 2 000 €."),
    SEO_AUTO: ("Simulation crédit auto : mensualité et coût", "Simulez votre crédit auto neuf ou d’occasion : mensualité, intérêts totaux et tableau d’amortissement, avec apport et reprise. Gratuit, sans compte."),
    SEO_DONS: ("Don à une association : réduction d’impôt 66 % ou 75 %", "Taux de 66 % ou 75 %, plafonds, reçu et déclaration : ce qu’un don à une association change sur votre impôt, avec des exemples simples."),
    SEO_DEBT: ("Dossier de surendettement : démarches et compte bancaire", "Préparer son dossier Banque de France : conditions, pièces, délais, FICP et droits sur votre compte bancaire. Démarches officielles expliquées."),
    SEO_MICRO_PATH: ("Micro-entrepreneur : le compte pro est-il obligatoire ?", "Pas de compte pro imposé, mais un compte dédié au-delà de 10 000 € de chiffre d’affaires deux années de suite. Règles et frais à comparer.")
}
SEO_LINKS = {
    SEO_DEBT: (SEO_CREDIT, "coût d’un crédit renouvelable"),
    SEO_CREDIT: (SEO_DEBT, "dossier de surendettement"),
    "/blog/achat-voiture-occasion-carte-grise-budget-complet/": (SEO_AUTO, "simulation crédit auto"),
    "/blog/dons-report-cinq-ans-plafond-revenu-imposable/": (SEO_DONS, "réduction d’impôt pour un don"),
    "/blog/micro-entreprise-franchise-tva-seuils-2026-factures/": (SEO_MICRO_PATH, "compte pro obligatoire en micro-entreprise"),
}
SEO_MICRO_ANSWER = "Non : un abonnement bancaire professionnel n’est pas imposé en tant que tel. Un compte réservé à l’activité devient obligatoire si le chiffre d’affaires annuel excède 10 000 € deux années de suite, ou dès le début d’une activité commerciale, quel que soit le chiffre d’affaires. Il peut s’agir d’un compte courant distinct si les conditions de la banque le permettent. Sa dénomination doit comporter « entrepreneur individuel » ou « EI »."

def seo_priority_register():
    post = next(p for p in POSTS if p[0] == SEO_MICRO)
    post[2], post[3] = SEO_META[SEO_MICRO_PATH]
    post[7][2][0] = "Quels frais pour un compte d’auto-entrepreneur ?"
    REVISED[SEO_MICRO] = max(REVISED.get(SEO_MICRO, ""), SEO_DAY + "T11:00:00Z")
    import floy_blog
    floy_blog.SOURCE_CONSULTED[SEO_MICRO] = SEO_DAY
    for path in SEO_LINKS:
        if path.startswith("/blog/"):
            slug = path.strip("/").split("/")[-1]
            REVISED[slug] = max(REVISED.get(slug, ""), SEO_DAY + "T11:00:00Z")

def seo_table(headers, rows):
    return '<div class="tablewrap"><table><thead><tr>' + ''.join('<th scope="col">'+escape(h)+'</th>' for h in headers) + '</tr></thead><tbody>' + ''.join('<tr>'+''.join('<td>'+escape(cell)+'</td>' for cell in row)+'</tr>' for row in rows) + '</tbody></table></div>'

def seo_once(s, marker, replacement):
    if marker not in s:
        raise ValueError("SEO anchor missing: " + marker)
    return s.replace(marker, replacement, 1)

def seo_priority_page(s, path, known_paths):
    if path in SEO_META:
        title, desc = SEO_META[path]
        old_h1 = re.search(r'<h1\b[^>]*>(.*?)</h1>', s, re.S).group(1)
        h1 = "Simulation de crédit auto" if path == SEO_AUTO else title
        s = re.sub(r'<title>.*?</title>', lambda _: '<title>'+escape(title)+' | Floy Finance</title>', s, count=1, flags=re.S)
        s = re.sub(r'(<h1\b[^>]*>).*?(</h1>)', lambda m:m[1]+escape(h1)+m[2], s, count=1, flags=re.S)
        def meta(m):
            tag=m.group(0)
            k=re.search(r'\b(?:name|property)=["\x27](description|og:title|og:description|twitter:title|twitter:description)["\x27]', tag)
            if not k: return tag
            value=title if k[1].endswith("title") else desc
            return re.sub(r'\bcontent="[^"]*"', lambda _: 'content="'+escape(value,quote=True)+'"', tag, count=1)
        s=re.sub(r'<meta\b[^>]*>',meta,s)
        def structured(m):
            data=json.loads(m[2])
            nodes=data.get("@graph",[data]) if isinstance(data,dict) else data
            for node in nodes:
                typ=node.get("@type")
                if typ in ("Article","BlogPosting","NewsArticle"):
                    node.update(headline=title,description=desc,dateModified=SEO_DAY if path!=SEO_MICRO_PATH else REVISED[SEO_MICRO])
                elif typ in ("WebPage","SoftwareApplication","WebApplication"):
                    node.update(name=title,description=desc)
                elif typ=="BreadcrumbList" and node.get("itemListElement"):
                    node["itemListElement"][-1]["name"]=h1
            return m[1]+json.dumps(data,ensure_ascii=False).replace("<",r"\u003c")+m[3]
        s=re.sub(r'(<script\b[^>]*type="application/ld\+json"[^>]*>)(.*?)(</script>)',structured,s,flags=re.S)
        if path in (SEO_CREDIT,SEO_DONS,SEO_DEBT):
            s=re.sub(r'(Source[s]? consultée[s]? le <time datetime=")[^"]+(">)[^<]+(</time>)',lambda m:m[1]+SEO_DAY+m[2]+"11 décembre 2026"+m[3],s,count=1)
        if path==SEO_CREDIT:
            answer="Un crédit renouvelable (ou revolving) donne accès à une somme réutilisable : les remboursements du capital libèrent à nouveau une partie de la réserve. Les intérêts portent sur le montant utilisé. Vous pouvez demander une réduction de la réserve, sa suspension ou la fin du contrat ; le capital déjà emprunté reste à rembourser."
            s=seo_once(s,"</h1>","</h1><p>"+escape(answer)+"</p>")
            table=seo_table(["Critère","Crédit renouvelable","Prêt amortissable"],[["Montant","Réserve reconstituée par les remboursements","Capital fixé à la souscription"],["Échéancier","Évolue selon les utilisations","Prévu au contrat, sous réserve des modifications convenues"],["Taux","Révisable","Fixe ou variable selon le contrat"]])
            s=seo_once(s,"<h2>Analyser une échéance</h2>",'<h2>Crédit renouvelable ou prêt amortissable : quelle différence ?</h2>'+table+'<p>Comparez le TAEG, la durée et la somme totale à payer. Un plafond disponible ne constitue pas un revenu.</p><h2>Analyser une échéance</h2>')
        elif path==SEO_AUTO:
            import math
            rows=[]
            for n in (48,60,72):
                rate=.05/12
                monthly=16000*rate/(1-(1+rate)**(-n))
                fmt=lambda v: format(v,",.2f").replace(","," ").replace(".",",")+" €"
                rows.append([str(n)+" mois",fmt(monthly),fmt(monthly*n-16000)])
            section='<section class="article" id="seo-auto-exemple"><h2>Exemple : 16 000 € empruntés à 5 % par an</h2>'+seo_table(["Durée","Mensualité","Intérêts totaux"],rows)+'<p>Taux nominal fixe fictif, hors frais et assurance. Les intérêts sont calculés avant arrondi des mensualités. Une durée plus longue réduit ici la mensualité mais augmente les intérêts.</p></section>'
            s=seo_once(s,'<section class="article"><h2>Estimer le coût du financement automobile</h2>',section+'<section class="article"><h2>Estimer le coût du financement automobile</h2>')
            s=seo_once(s,'<h2>Questions fréquentes</h2>','<h2>Questions fréquentes</h2><details><summary>Peut-on simuler un crédit pour une voiture d’occasion ?</summary><p>Oui. Indiquez son prix, votre apport et la reprise nette éventuelle. Ajoutez les frais financés au capital si nécessaire ; prévoyez séparément la carte grise, l’entretien et l’assurance.</p></details><details><summary>Quelle différence entre taux nominal et TAEG ?</summary><p>Le taux nominal sert au calcul des intérêts. Le TAEG intègre les coûts requis pour obtenir le prêt, notamment les frais de dossier et l’assurance imposée le cas échéant. Notre simulation à taux nominal ne calcule pas ce TAEG complet. <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F2456">Définition officielle du TAEG</a>.</p></details>')
            s=re.sub(r'(<select\b[^>]*id="currency"[^>]*>)(.*?)(</select>)',lambda m:m[1]+re.sub(r'\s+selected(?:="[^"]*")?','',m[2]).replace('value="EUR"','value="EUR" selected="selected"',1)+m[3],s,count=1,flags=re.S)
        elif path==SEO_DONS:
            table=seo_table(["Organisme éligible","Taux de réduction","Plafond pour les dons de 2026"],[["Intérêt général / utilité publique","66 %","20 % du revenu imposable"],["Aide aux personnes en difficulté ou aux victimes de violences domestiques","75 % puis 66 %","75 % sur les premiers 2 000 € ; fraction excédentaire au régime de 66 %"]])
            s=seo_once(s,"</h1>","</h1><p>Pour les dons éligibles versés en 2026, le taux ordinaire est de 66 %. Certaines associations d’aide bénéficient du taux majoré de 75 %.</p>"+table+"<p>Un don éligible de 200 € au taux ordinaire donne 132 € de réduction théorique. Un don de 2 200 € relevant du régime d’aide donne 1 500 € + 132 €, soit 1 632 €, si les conditions de plafond et d’impôt sont remplies. Le plafond majoré de 2 000 € est commun aux dons concernés ; le montant retenu à 75 % est hors plafond ordinaire de 20 %. Les excédents du plafond de 20 % peuvent être reportés sur cinq ans.</p>")
            s=seo_once(s,"<h2>Conserver les justificatifs</h2>",'<h2>Quelle case remplir ?</h2><p>Pour la déclaration 2027 des revenus et dons 2026, l’aide du simulateur DGFiP indique la case 7UF pour les dons ordinaires français, et 7UD pour les organismes français d’aide aux personnes en difficulté ou de lutte contre les violences domestiques. Déclarez les versements dans leur catégorie sans les compter deux fois : le calcul fiscal traite la fraction au-delà de 2 000 €. Pour certains dons européens, les rubriques 7VA et 7VC sont distinctes. Vérifiez le formulaire définitif lors de l’ouverture de la déclaration au printemps 2027 ; les dons spécifiques (par exemple Chambord) ont leurs propres règles. <a href="https://simulateur-ir-ifi.impots.gouv.fr/calcul_impot/2027/aides/reductions_s.htm">DGFiP — aide aux réductions 2027</a> · <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F426">Service Public — dons</a>.</p><h2>Conserver les justificatifs</h2>')
        elif path==SEO_DEBT:
            s=seo_once(s,"<h2>Pendant l'instruction</h2>",'<h2>Quel compte bancaire en cas de surendettement ?</h2><p>Après une décision de recevabilité, la banque doit conserver le compte de dépôt sur lequel arrivent vos revenus ; le surendettement seul ne justifie pas sa fermeture. Elle doit vous proposer une offre adaptée à la fragilité financière, à 3 € par mois au plus hors incidents, comprenant notamment une carte à autorisation systématique, des virements et des prélèvements. Pour les neuf catégories de frais d’incident couvertes par cette offre, les plafonds sont de 20 € par mois et 200 € par an. Demandez les conditions écrites à votre banque. <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F22131">Obligations de la banque</a>.</p><h2>Après le dépôt : ce qui se passe</h2><p>Le dépôt entraîne une inscription au FICP. La commission dispose en principe de trois mois pour examiner la recevabilité et orienter le dossier. Avant la décision, continuez à régler les charges courantes et les crédits, sauf mesure spécifique de suspension, et évitez de contracter de nouvelles dettes. Après la recevabilité, les règles de paiement des dettes antérieures changent : suivez la notification et continuez les dépenses courantes autorisées. Banque de France : 34 14. <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F134">Dépôt du dossier</a> · <a href="https://www.service-public.gouv.fr/particuliers/vosdroits/F34642">Effets de la recevabilité</a>.</p><h2>Pendant l’instruction</h2>')
        elif path==SEO_MICRO_PATH:
            s=seo_once(s,"</h1>","</h1><p>"+escape(SEO_MICRO_ANSWER)+"</p>")
            table=seo_table(["Virements mensuels","Offre A : 8 €/mois + 0,30 €/virement","Offre B : 14 €/mois"],[["5","114 €/an","168 €/an"],["20","168 €/an","168 €/an"]])
            marker="<h2>Quels frais pour un compte d’auto-entrepreneur ?</h2>"
            s=seo_once(s,marker,marker+table)
    if path in SEO_LINKS:
        target,label=SEO_LINKS[path]
        if target not in known_paths:
            raise ValueError("SEO link target missing: "+target)
        link='<p>À consulter : <a href="'+target+'">'+escape(label)+'</a>.</p>'
        anchor="<h2>Source et limites</h2>" if path.startswith("/blog/") else "<h2>Source officielle et limites</h2>"
        s=seo_once(s,anchor,link+anchor)
    return s



# User-supplied advertising placements. Production only; no network calls in build or CI.
FLOY_AD_CSS = "/* Floy advertising: non-overlay, responsive and isolated. */\n.floy-ad-slot[hidden],.floy-ad-consent[hidden]{display:none!important}\n.floy-ad-slot{box-sizing:border-box;max-width:100%;min-width:0;width:100%;margin:30px auto;display:grid;justify-items:center;gap:8px;overflow:hidden;text-align:center;clear:both}\n.floy-ad-slot .floy-ad-label{font:500 11px/1.4 system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:var(--muted,#556575)}\n.floy-ad-host{display:flex;justify-content:center;width:100%;max-width:100%;min-width:0;overflow:hidden}\n.floy-ad-host iframe{display:block;border:0;max-width:100%;flex:none;background:transparent}\n.floy-ad-slot[data-placement=rail-long],.floy-ad-slot[data-placement=rail-short]{margin:36px auto}\n.floy-ad-consent{position:fixed;z-index:1000;left:16px;right:16px;bottom:16px;width:auto;max-width:680px;margin:auto;box-sizing:border-box;background:var(--surface,#fff);color:var(--ink,#14263a);border:1px solid var(--line,#dce2e8);padding:16px 20px;border-radius:10px;box-shadow:0 8px 36px #0002;font:14px/1.5 system-ui,sans-serif}\n.floy-ad-consent p{margin:0 0 10px;color:inherit}.floy-ad-consent a{color:var(--accent,#205bab);text-decoration:underline}\n.floy-ad-consent-actions{display:flex;gap:10px;flex-wrap:wrap}\n.floy-ad-consent-actions button,.floy-ad-settings{font:600 13px/1.4 system-ui,sans-serif;cursor:pointer;min-height:42px;color:var(--ink,#14263a);background:var(--surface2,#f3f6fa);border:1px solid var(--line,#dce2e8);border-radius:5px;padding:9px 14px}\n.floy-ad-consent-actions button{flex:1;min-width:116px}.floy-ad-settings{margin:12px auto;display:block}\n@media(max-width:600px){.floy-ad-consent{left:8px;right:8px;bottom:8px;padding:12px 14px}.floy-ad-slot{margin:22px auto}}\n@media print{.floy-ad-slot,.floy-ad-consent,.floy-ad-settings{display:none!important}}\n"
FLOY_AD_JS = "/* No advertising requests until a visitor explicitly allows them.\n * Each tag runs in a separate-origin sandbox, never in the calculator document.\n */\n(() => {\n  'use strict';\n  const placements = {\n    native: {key:'606f46f526754a8f6a84c36cfda87cbd',w:0,h:320,kind:21},\n    rectangle:{key:'977b4d7fefc2315a2616efd4a9159cff',w:300,h:250,kind:22},\n    skyscraper:{key:'a717db73f8ba37ea0043becd5d473d86',w:160,h:600,kind:22},\n    leaderboard:{key:'220ae9d3a2122b923f4978c0187f4605',w:728,h:90,kind:22},\n    mobile:{key:'dab1bdff554df1fad0df3cad8bac5ecc',w:320,h:50,kind:22},\n    banner:{key:'1196cff783073a7eac741dbb9dd19039',w:468,h:60,kind:22},\n    smallsky:{key:'dbc473085dda763c68b2da0cf4bc6a7d',w:160,h:300,kind:22}\n  };\n  const frameOrigin='https://floy-finance.pages.dev';\n  const frameRecords=new Map();\n  const storageKey='floy-ad-preferences-v1';\n  const duration=180*24*60*60*1000;\n  const slots=[...document.querySelectorAll('.floy-ad-slot')];\n  const settings=document.querySelector('.floy-ad-settings');\n  const panel=document.querySelector('.floy-ad-consent');\n  if(!panel || !settings)return;\n  let allowed=false, choice=null, observer=null;\n  function getChoice(){\n    try {const v=JSON.parse(localStorage.getItem(storageKey)||'null');return v && (v.value==='yes'||v.value==='no') && v.until>Date.now()?v.value:null;} catch(_){return null;}\n  }\n  function save(value){choice=value;try{localStorage.setItem(storageKey,JSON.stringify({value,until:Date.now()+duration}));}catch(_){}}\n  function select(slot){\n    const parent=slot.parentElement;\n    if(!parent)return null;\n    const available=Math.floor(parent.getBoundingClientRect().width) - parseFloat(getComputedStyle(parent).paddingLeft||0) - parseFloat(getComputedStyle(parent).paddingRight||0);\n    const type=slot.dataset.placement;\n    if(type==='horizontal')return available>=728?'leaderboard':available>=468?'banner':available>=320?'mobile':null;\n    if(type==='rectangle')return available>=300?'rectangle':null;\n    if(type==='native')return available>=300?'native':null;\n    if(type==='rail-long')return window.innerWidth>=1100&&available>=160?'skyscraper':null;\n    if(type==='rail-short')return window.innerWidth>=1100&&available>=160?'smallsky':null;\n    return null;\n  }\n  function mount(slot){\n    if(!allowed||slot.hidden||slot.dataset.loaded)return;\n    const type=select(slot), ad=placements[type];\n    if(!ad)return;\n    const host=slot.querySelector('.floy-ad-host');\n    const frame=document.createElement('iframe');\n    frame.title='Publicité — réseau externe';\n    frame.setAttribute('sandbox','allow-scripts allow-same-origin allow-popups');\n    frame.referrerPolicy='strict-origin-when-cross-origin';\n    frame.width=ad.w||Math.floor(host.getBoundingClientRect().width);\n    frame.height=ad.kind===21&&window.innerWidth<600?380:ad.h;\n    frame.loading='eager';\n    frame.src=frameOrigin+'/ad-units/'+type+'?v=3';\n    host.appendChild(frame);\n    slot.dataset.loaded=type;\n    const record={slot,frame,ready:false,timer:null};\n    frameRecords.set(frame.contentWindow,record);\n    record.timer=setTimeout(()=>{if(!record.ready && frame.isConnected)collapse(slot,frame,'frame-not-ready');},20000);\n    frame.addEventListener('error',()=>collapse(slot,frame,'frame-error'),{once:true});\n  }\n  function collapse(slot,frame,reason){\n    slot.dataset.adStatus=reason;\n    const record=frameRecords.get(frame.contentWindow);\n    if(record)clearTimeout(record.timer);\n    frameRecords.delete(frame.contentWindow);\n    frame.remove();\n    slot.hidden=true;\n    console.warn('[Floy ads]',slot.dataset.loaded,reason);\n  }\n  window.addEventListener('message',event=>{\n    if(event.origin!==frameOrigin || !event.data || event.data.kind!=='floy-ad-status')return;\n    const record=frameRecords.get(event.source);\n    if(!record)return;\n    const {slot,frame}=record;\n    const state=event.data.state;\n    if(state==='frame-ready'){record.ready=true;clearTimeout(record.timer);}\n    slot.dataset.adStatus=state;\n    if(state==='script-error'||state==='no-creative')collapse(slot,frame,state);\n    else if(state==='creative-detected')console.info('[Floy ads]',slot.dataset.loaded,state);\n  });\n  function clear(){\n    for(const record of frameRecords.values())clearTimeout(record.timer);\n    frameRecords.clear();\n    if(observer){observer.disconnect();observer=null;}\n    for(const slot of slots){slot.querySelector('.floy-ad-host').replaceChildren();delete slot.dataset.loaded;delete slot.dataset.adStatus;slot.hidden=true;}\n  }\n  function enable(){\n    clear();\n    allowed=true;\n    if('IntersectionObserver' in window){\n      observer=new IntersectionObserver(entries=>{for(const entry of entries)if(entry.isIntersecting){mount(entry.target);observer.unobserve(entry.target);}}, {rootMargin:'600px 0px'});\n    }\n    for(const slot of slots){\n      const type=select(slot);\n      if(!type)continue;\n      slot.hidden=false;\n      const ad=placements[type];\n      slot.querySelector('.floy-ad-host').style.minHeight=(ad.kind===21&&window.innerWidth<600?380:ad.h)+'px';\n      if(observer)observer.observe(slot);else mount(slot);\n    }\n  }\n  function apply(value){\n    save(value);panel.hidden=true;\n    if(value==='yes'){if(!allowed)enable();}else{allowed=false;clear();}\n    settings.textContent='Préférences publicitaires';\n  }\n  panel.querySelector('[data-floy-choice=yes]').addEventListener('click',()=>apply('yes'));\n  panel.querySelector('[data-floy-choice=no]').addEventListener('click',()=>apply('no'));\n  settings.addEventListener('click',()=>{panel.hidden=false;panel.querySelector('[data-floy-choice=no]').focus();});\n  choice=getChoice();\n  if(choice==='yes'&&slots.length)enable();\n  else if(choice===null&&slots.length)panel.hidden=false;\n  let timer;\n  window.addEventListener('resize',()=>{if(!allowed)return;clearTimeout(timer);timer=setTimeout(()=>{\n    // Avoid refreshing already served creatives on ordinary resizes.\n    for(const slot of slots){\n      const wanted=select(slot);\n      if(slot.dataset.adStatus==='script-error'||slot.dataset.adStatus==='no-creative'||slot.dataset.adStatus==='frame-error'||slot.dataset.adStatus==='frame-not-ready')continue;\n      if(slot.dataset.loaded){\n        // Preserve the already served creative; resizing must not refresh impressions.\n        slot.hidden=!wanted||slot.dataset.loaded!==wanted;\n        continue;\n      }\n      if(!wanted){if(observer)observer.unobserve(slot);slot.hidden=true;continue;}\n      const ad=placements[wanted];\n      slot.querySelector('.floy-ad-host').style.minHeight=(ad.kind===21&&window.innerWidth<600?380:ad.h)+'px';\n      slot.hidden=false;\n      if(observer)observer.observe(slot);else mount(slot);\n    }\n  },250);});\n})();\n"

AD_UNITS = [["native","606f46f526754a8f6a84c36cfda87cbd",0,320,21],["rectangle","977b4d7fefc2315a2616efd4a9159cff",300,250,22],["skyscraper","a717db73f8ba37ea0043becd5d473d86",160,600,22],["leaderboard","220ae9d3a2122b923f4978c0187f4605",728,90,22],["mobile","dab1bdff554df1fad0df3cad8bac5ecc",320,50,22],["banner","1196cff783073a7eac741dbb9dd19039",468,60,22],["smallsky","dbc473085dda763c68b2da0cf4bc6a7d",160,300,22]]

def build_ad_frames():
    # A separate origin permits the vendor's internal iframe operations without
    # granting its scripts access to floy.pro or its financial form fields.
    folder = OUT / "ad-units"
    folder.mkdir(exist_ok=True)
    bootstrap = """<script>
(function(){
  var parentOrigin;
  try { parentOrigin=new URL(document.referrer).origin; } catch(e){return;}
  if(window.parent===window || location.origin!=='https://floy-finance.pages.dev' ||
     !['https://floy.pro','https://www.floy.pro'].includes(parentOrigin))return;
  function send(state){parent.postMessage({kind:'floy-ad-status',state:state},parentOrigin);}
  var vendorFailed=false;
  window.addEventListener('error',function(e){
    if(e.target && e.target.tagName==='SCRIPT' && e.target.src.indexOf('https://bauval.org/')===0){
      vendorFailed=true; send('script-error');
    }
  },true);
  window.addEventListener('load',function(){
    if(vendorFailed)return;
    setTimeout(function(){
      // This detects creation of an ad element, not a paid or viewable impression.
      var creative=Array.from(document.querySelectorAll('iframe,img,video,object')).some(function(el){
        var box=el.getBoundingClientRect();
        return box.width>=20 && box.height>=20 &&
          (el.tagName!=='IMG' || (el.complete && el.naturalWidth>0));
      });
      send(creative?'creative-detected':'no-creative');
    },15000);
  });
  send('frame-ready');
  document.write(__TAG__);
})();
</script>"""
    for name, key, width, height, kind in AD_UNITS:
        vendor = "https://bauval.org/" + str(kind) + "/" + key
        if kind == 21:
            markup = '<div id="container-' + key + '"></div><script async data-cfasync="false" src="' + vendor + '"></script>'
        else:
            config = json.dumps({"key":key,"format":"iframe","height":height,"width":width,"params":{}},separators=(",",":"))
            markup = '<script>var atOptions=' + config + ';</script><script data-cfasync="false" src="' + vendor + '"></script>'
        escaped = json.dumps(markup).replace("<", r"\u003c")
        body = bootstrap.replace("__TAG__",escaped)
        page = '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="origin"><title>Publicité</title><style>html,body{margin:0;padding:0;background:transparent;overflow:hidden}body{width:100%;text-align:center}iframe{max-width:100%;border:0}</style></head><body>' + body + '</body></html>'
        (folder / (name + ".html")).write_text(page,encoding="utf-8")
        if key not in page or 'noindex,nofollow' not in page:
            raise ValueError("Ad frame generation failed: " + name)


AD_EXCLUDED = {"/about/","/contact/","/privacy/","/disclaimer/","/methodology/","/support/","/terms/"}
AD_PRIVACY = """<section class="article" id="publicite-traceurs"><h2>Publicité et choix des traceurs</h2><p>Floy Finance propose des espaces publicitaires externes fournis via bauval.org (codes de la régie Adsterra communiqués par l’éditeur). En autorisant ces espaces, vous permettez au réseau et à ses partenaires de recevoir des informations de connexion, d’afficher et de mesurer des publicités et, selon leurs pratiques, d’utiliser des traceurs pour personnaliser les annonces et prévenir la fraude. Les scripts ne sont pas chargés avant votre autorisation. Les annonces sont isolées du document principal : les champs des simulateurs ne leur sont pas transmis par Floy.</p><p>Le refus ne limite pas l’accès aux articles et aux simulateurs. Votre choix est conservé localement pendant six mois au maximum et peut être modifié à tout moment via « Préférences publicitaires » en pied de page. Le retrait arrête le chargement de nouvelles annonces et retire les cadres affichés ; il ne supprime pas les données déjà traitées par les tiers. Pour les responsables, destinataires, durées de conservation, transferts et droits, consultez la <a href="https://adsterra.com/privacy-policy-managed/">politique de confidentialité de la régie</a> et sa <a href="https://adsterra.com/cookies/">politique de cookies</a>. Les partenaires et les destinations publicitaires peuvent varier. Vous pouvez également écrire à <a href="mailto:contact@floy.pro">Floy Finance</a>.</p></section>"""
AD_PANEL = """<section class="floy-ad-consent" hidden role="region" aria-label="Choix publicitaires"><p><strong>Vos choix publicitaires</strong></p><p>Avec votre accord, le réseau Adsterra (via bauval.org) et ses partenaires peuvent afficher et mesurer des publicités, utiliser des traceurs pour les personnaliser et prévenir la fraude. Vous pouvez refuser sans perdre l’accès au site ou retirer votre accord en pied de page. <a href="/privacy/#publicite-traceurs">En savoir plus</a> · <a href="https://adsterra.com/privacy-policy-managed/">Confidentialité de la régie</a>.</p><div class="floy-ad-consent-actions"><button type="button" data-floy-choice="no">Tout refuser</button><button type="button" data-floy-choice="yes">Tout accepter</button></div></section>"""

def ad_slot(placement):
    return '<aside class="floy-ad-slot" data-placement="' + placement + '" aria-label="Publicité" hidden><span class="floy-ad-label">Publicité</span><div class="floy-ad-host"></div></aside>'

def add_floy_ads(html, path):
    # No monetisation on legal or contact pages. Consent management remains accessible.
    if 'class="floy-ad-consent"' in html:
        raise ValueError("Duplicate advertising integration: " + path)
    if path == "/privacy/":
        html = html.replace("Aucun compte, script publicitaire ou d’analyse n’est inclus.", "Aucun compte n’est requis. Les annonces externes ne sont chargées qu’après votre autorisation.")
        html = html.replace("</main>", AD_PRIVACY + "</main>", 1)
    if path not in AD_EXCLUDED:
        if path == "/":
            marker = '<section id="simulateurs-france"'
            if marker not in html:
                raise ValueError("Homepage advertising anchor missing")
            hero_end = html.find("</section>", html.index('class="fc-hero"')) if 'class="fc-hero"' in html else -1
            if hero_end >= 0:
                offset = hero_end + len("</section>")
                html = html[:offset] + ad_slot("horizontal") + html[offset:]
            else:
                html = html.replace(marker, ad_slot("horizontal") + marker, 1)
            html = html.replace("</main>", ad_slot("native") + "</main>", 1)
        elif path == "/blog/":
            marker = '<section class="fb-library">'
            html = html.replace(marker, ad_slot("horizontal") + marker, 1)
            html = html.replace("</main>", ad_slot("native") + "</main>", 1)
        elif path.startswith("/blog/"):
            # Leave hero and first paragraphs unobstructed. Never put ads inside a form.
            marker = '<h2>Source et limites</h2>'
            html = html.replace(marker, ad_slot("rectangle") + marker, 1)
            rail = '<aside class="fb-related-tool">'
            if rail in html:
                end = html.find("</aside>", html.index(rail))
                if end < 0:
                    raise ValueError("Blog rail anchor missing: " + path)
                html = html[:end] + ad_slot("rail-long") + html[end:]
            html = html.replace('<div class="fb-reader">', ad_slot("horizontal") + '<div class="fb-reader">', 1)
        elif path.startswith("/guides/"):
            html = html.replace("</main>", ad_slot("rectangle") + "</main>", 1)
        elif 'data-mode=' in html or 'class="calculator"' in html or 'class="article"' in html:
            # Below all interactive content and its results, not next to a submit button.
            html = html.replace("</main>", ad_slot("horizontal") + ad_slot("rail-short") + "</main>", 1)
    html = html.replace("</head>", '<meta http-equiv="Content-Security-Policy" content="frame-src https://floy-finance.pages.dev"><link rel="stylesheet" href="/floy-ads.css?v=3"><script defer src="/floy-ads.js?v=4"></script></head>', 1)
    html = html.replace("</footer>", '<button class="floy-ad-settings" type="button">Préférences publicitaires</button></footer>', 1)
    html = html.replace("</body>", AD_PANEL + "</body>", 1)
    return html

def verify_floy_ads(html, path, enabled):
    count = html.count('class="floy-ad-slot"')
    if not enabled:
        if count or "/floy-ads.js" in html:
            raise ValueError("Advertising in protected preview: " + path)
        return
    if count > 3 or (path in AD_EXCLUDED and count):
        raise ValueError("Advertising density violation: " + path)
    if html.count('class="floy-ad-consent"') != 1 or html.count('class="floy-ad-settings"') != 1:
        raise ValueError("Advertising preference controls missing: " + path)
    if re.search(r'<script\b[^>]*src=["\x27]https://bauval\.org', html, re.I):
        raise ValueError("Unconditional advertising request: " + path)
    if path == "/privacy/" and 'id="publicite-traceurs"' not in html:
        raise ValueError("Missing advertising privacy notice")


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
    if INDEXING_ENABLED:
        (OUT / "floy-ads.js").write_text(FLOY_AD_JS, encoding="utf-8")
        (OUT / "floy-ads.css").write_text(FLOY_AD_CSS, encoding="utf-8")
        build_ad_frames()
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
    for key in PHASE4_EDITORIAL:
        if key.startswith("blog/"):
            slug = key.split("/")[-1]
            REVISED[slug] = max(REVISED.get(slug, ""), "2026-12-07T13:52:00Z")
    floy_pratique.register()
    seo_priority_register()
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
    phase4_improved = phase4_quality_pages(set(paths))
    editorial_links = add_editorial_tool_links(set(paths))
    floy_pratique.enrich(OUT)
    known_paths = set(paths)
    seo_overrides = json.loads((ROOT / 'scripts/floy_seo_overrides.json').read_text(encoding='utf-8'))
    for path in paths:
        file = OUT / path.lstrip("/") / "index.html"
        content = file.read_text(encoding="utf-8")
        content = seo_priority_page(content, path, known_paths)
        normalized = canonicalize_page_links(floy_corporate.apply_layout(content, path), path, known_paths)
        # Give returning readers the current workspace stylesheet after a theme update.
        normalized = re.sub(r'(href="(?:[^"?#]*/)?workspace\.css)(?:\?[^"]*)?"', r'\1?v=20261210-editorial"', normalized)
        # Keep publisher verification on every canonical production page, including future blogs.
        normalized = re.sub(r'<meta\b[^>]*\bname=["\x27]google-adsense-account["\x27][^>]*>', '', normalized, flags=re.I)
        if INDEXING_ENABLED:
            normalized = re.sub(r'</head>', '<meta name="google-adsense-account" content="ca-pub-8840732022208684">' + '</head>', normalized, count=1, flags=re.I)
        if INDEXING_ENABLED:
            normalized = add_floy_ads(normalized, path)
        normalized = floy_seo.normalize(normalized, path, seo_overrides)
        normalized = normalized.replace('/floy-blog.css?v=journal2', '/floy-blog.css?v=journal3')
        if normalized != file.read_text(encoding="utf-8"):
            file.write_text(normalized, encoding="utf-8")
    for element in sitemap.getroot().findall(NS+"url"):
        loc = element.find(NS+"loc")
        if loc is not None and loc.text and loc.text[len(BASE):] in (set(SEO_META) | set(SEO_LINKS)):
            lastmod = element.find(NS+"lastmod")
            if lastmod is None: lastmod = ET.SubElement(element, NS+"lastmod")
            lastmod.text = SEO_DAY
    ET.register_namespace("",NS[1:-1])
    sitemap.write(OUT/"sitemap.xml",encoding="utf-8",xml_declaration=True)
    # Public IndexNow ownership key: production only; never submit preview URLs.
    if INDEXING_ENABLED:
        (OUT / "6e2c9a47f18b43d9a72c5e6d3108f4ab.txt").write_text("6e2c9a47f18b43d9a72c5e6d3108f4ab", encoding="ascii")

    shutil.copyfile(ROOT / "scripts" / "floy_llms.txt", OUT / "llms.txt")
    (OUT/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+BASE+"/sitemap.xml\n",encoding="utf-8")
    headers=(ROOT/"_headers").read_text(encoding="utf-8")
    headers = headers.rstrip() + "\n"
    if not INDEXING_ENABLED:
        headers += "/*\n  X-Robots-Tag: noindex, nofollow\n"
    headers += "\nhttps://:project.pages.dev/*\n  X-Robots-Tag: noindex\n\nhttps://:version.:project.pages.dev/*\n  X-Robots-Tag: noindex\n\n/404.html\n  X-Robots-Tag: noindex\n"
    if INDEXING_ENABLED:
        headers += "\n/ad-units/*\n  ! X-Frame-Options\n  Content-Security-Policy: frame-ancestors https://floy.pro https://www.floy.pro; sandbox allow-scripts allow-same-origin allow-popups\n  Referrer-Policy: origin\n  X-Robots-Tag: noindex, nofollow\n"
    headers += "\n/images/*\n  Cache-Control: public, max-age=86400\n"
    for asset in ("floy-corporate.css", "floy-blog.css", "floy-blog.js", "workspace.css", "style.css", "workspace.js", "app.js"):
        headers += f"\n/{asset}\n  Cache-Control: public, max-age=3600\n"
    headers += "\n/documents/social-floy.jpg\n  Cache-Control: public, max-age=86400\n"
    (OUT/"_headers").write_text(headers, encoding="utf-8")
    # Basic all-page verification; separate from the editorial and browser audits.
    issues=[]
    for path in paths:
        rel=Path(path.lstrip("/"))/"index.html"
        s=(OUT/rel).read_text(encoding="utf-8")
        p=Page(s)
        verify_floy_ads(s, path, INDEXING_ENABLED)
        adsense_tags = re.findall(r'<meta\b[^>]*\bname=["\x27]google-adsense-account["\x27][^>]*>', s, flags=re.I)
        if adsense_tags != (['<meta name="google-adsense-account" content="ca-pub-8840732022208684">'] if INDEXING_ENABLED else []):
            issues.append(f"{path}: AdSense publisher verification mismatch")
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
    seo_summary, seo_findings = floy_seo.audit(OUT, paths)
    issues.extend(seo_findings)
    guides=sum(p.startswith("/guides/") and p!="/guides/" for p in paths)
    report={"preview_only":not INDEXING_ENABLED,"pages":len(paths),"guides":guides,"issues":issues,"indexing_enabled":INDEXING_ENABLED,"contextual_editorial_links":editorial_links,"dated_blog_sitemap_entries":len(blog_paths)-1,"coverage_pages_improved":coverage_improved,"phase4_pages_improved":phase4_improved,"seo_metadata_validation":seo_summary}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if issues: raise SystemExit(1)

if __name__=="__main__": build()
