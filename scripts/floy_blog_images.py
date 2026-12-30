"""Self-hosted Pexels editorial photographs and legacy social-card sizes."""
from functools import lru_cache
from pathlib import Path
import shutil
import struct
import zlib

ART = {}  # Existing editorial modules register subject hints here.
ROOT = Path(__file__).with_name("journal_photos")
# Keys are Pexels photo IDs (https://www.pexels.com/photo/<id>/).
PHOTOS = {
    "9216590": "Un automobiliste fait le plein à la pompe.",
    "7841414": "Un contrat de location et des stylos sur un bureau.",
    "6862457": "Une personne examine un chèque devant son ordinateur.",
    "7156174": "Un bénévole porte un carton de dons.",
    "8937438": "Des cartes de paiement sur le clavier d’un ordinateur.",
    "35140773": "Des cadeaux de Noël emballés sur une table.",
    "29726524": "Des billets en euros dans un portefeuille en cuir.",
    "8962449": "Une calculatrice sur téléphone et des documents comptables.",
    "36770599": "Fenêtres et stores sur la façade d’un immeuble à Massy.",
    "36755611": "Un professionnel consulte des cours de marché à son bureau.",
    "34164498": "Deux commerçants derrière le comptoir de leur café.",
    "8972561": "Un couple de seniors lit un document ensemble.",
}
SUBJECTS = (
    ("9216590", ("carburant",)), ("6862457", ("cheque-duree",)),
    ("7156174", ("dons-report", "don-association")), ("35140773", ("noel",)),
    ("8972561", ("retraite", "pension", "succession")),
    ("7841414", ("dossier-location", "bail", "locataire", "compromis", "garantie-visale")),
    ("36770599", ("immobili", "logement", "loyer", "propriet", "locatif", "residence")),
    ("8937438", ("prelevement", "virement", "carte-", "paiement", "fraude")),
    ("36755611", ("bitcoin", "crypto", "obligation", "action", "etf", "bourse", "pea-")),
    ("34164498", ("entreprise", "entrepreneur", "urssaf", "commerce")),
    ("8962449", ("impot", "fiscal", "tva", "facture", "declar", "salaire")),
)
CATEGORY = {"Fiscalité":"8962449","Banques":"8937438","Immobilier":"36770599","Logement":"36770599",
            "Investissements":"36755611","Investissement":"36755611","Crypto":"36755611",
            "Entreprises":"34164498","Micro-entreprise":"34164498","Business":"34164498",
            "Assurances":"8962449","Paiements":"8937438","Banques et crédit":"8937438"}

NEWS_PHOTOS = {"fed-hausse-taux-decembre-2026-dollar-credit":"36755611","bns-taux-zero-decembre-2026-franc-suisse":"29726524","hong-kong-fps-unionpay-paiements-qr-decembre-2026":"8937438","petrole-brent-wti-stocks-americains-decembre-2026":"9216590","nissan-investissement-usines-americaines-14-milliard-decembre-2026":"8962449"}

PHOTOS["pib-uk-octobre"] = "PIB réel britannique, août 0,0 %, septembre +0,2 %, octobre 0,0 % sur un mois. Source : ONS."
NEWS_PHOTOS["pib-royaume-uni-octobre-2026-croissance-ons"] = "pib-uk-octobre"

PHOTOS["nasdaq-decembre"] = "Nasdaq-100 : les cinq entrées et cinq sorties prévues le 21 décembre 2026."
NEWS_PHOTOS["nasdaq-100-cinq-entrees-recomposition-decembre-2026"] = "nasdaq-decembre"

PHOTOS["tankan-decembre"] = "Tankan des grandes entreprises : industrie de +24 à +27, hors industrie de +35 à +36 entre septembre et décembre 2026."
NEWS_PHOTOS["japon-tankan-decembre-2026-confiance-industrie"] = "tankan-decembre"

PHOTOS['chine-novembre'] = 'Ventes au détail +0,5 %, valeur ajoutée industrielle +4,6 % sur un an.'
NEWS_PHOTOS['chine-ventes-detail-production-industrielle-novembre-2026'] = 'chine-novembre'

PHOTOS['empreinte-plafond'] = 'Avec 630 € déjà utilisés et une empreinte de 350 €, il reste 220 € sur un plafond de 1 200 €.'
NEWS_PHOTOS['preautorisation-carte-plafond-hotel-station-service'] = 'empreinte-plafond'

PHOTOS['capital-delais'] = 'Un mois pour faire valoir la priorité, deux ans pour demander le capital décès.'
NEWS_PHOTOS['capital-deces-salarie-cpam-delai-priorite-demande'] = 'capital-delais'

PHOTOS['zew-decembre'] = 'Allemagne · Enquête ZEW : Anticipations +35,6 → +24,0, Situation actuelle −33,2 → −38,1.'
NEWS_PHOTOS['allemagne-indice-zew-decembre-2026-anticipations'] = 'zew-decembre'

PHOTOS['quotient-quatre'] = 'Revenu exceptionnel : Sans quotient 4 300 €, Avec quotient 3 800 €.'
NEWS_PHOTOS['revenu-exceptionnel-quotient-quatre-comparer-impot'] = 'quotient-quatre'

PHOTOS['prime-camion'] = 'Déménager en famille : Location du véhicule 390 €, Carburant et péages 110 €.'
NEWS_PHOTOS['prime-demenagement-caf-msa-justificatifs-plafond'] = 'prime-camion'

def photo_id(slug, category):
    if slug in NEWS_PHOTOS:
        return NEWS_PHOTOS[slug]
    for photo, words in SUBJECTS:
        if any(word in slug for word in words):
            return photo
    kind = ART.get(slug, ("", ""))[1]
    fallback = {"building":"36770599","chart":"36755611","doc":"8962449","bank":"8937438"}.get(kind,"29726524")
    return CATEGORY.get(category, fallback)

def photo_url(slug, category):
    return "/images/journal/" + photo_id(slug, category) + ".webp"

def cover_paths(slug):
    return [f"/images/blog/{slug}-{ratio}.png" for ratio in ("16x9","4x3","1x1")]

def chunk(kind, data):
    return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data))

@lru_cache(maxsize=None)
def social_cover(photo, height):
    # Masters are indexed 8-bit PNGs with unfiltered rows. Production uses
    # the standard library, so these crops also build on a plain Python runner.
    data = (ROOT / (photo+".png")).read_bytes()
    offset, payload = 8, bytearray()
    while offset < len(data):
        size = int.from_bytes(data[offset:offset+4], "big")
        kind = data[offset+4:offset+8]
        value = data[offset+8:offset+8+size]
        if kind == b"IHDR":
            width, source_height, depth, colour, _, _, interlace = struct.unpack(">IIBBBBB",value)
            if (depth,colour,interlace)!=(8,3,0) or width!=source_height:
                raise ValueError("Invalid indexed photo master")
        elif kind == b"PLTE": palette = value
        elif kind == b"IDAT": payload.extend(value)
        offset += size+12
    pixels = zlib.decompress(payload)
    stride = width+1
    if any(pixels[::stride]): raise ValueError("Expected unfiltered source rows")
    xs = [x*width//1200+1 for x in range(1200)]
    crop = (1200-height)//2
    rows = []
    for y in range(height):
        start = ((y+crop)*source_height//1200)*stride
        row = pixels[start:start+stride]
        rows.append(b"\0"+bytes(row[x] for x in xs))
    return (data[:8]+chunk(b"IHDR",struct.pack(">IIBBBBB",1200,height,8,3,0,0,0))
            +chunk(b"PLTE",palette)+chunk(b"IDAT",zlib.compress(b"".join(rows),6))+chunk(b"IEND",b""))

def make_cover(out, slug, category):
    photo = photo_id(slug,category)
    hero = out / photo_url(slug,category).lstrip("/")
    if not hero.exists():
        hero.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT/(photo+".webp"),hero)
    for path,height in zip(cover_paths(slug),(675,900,1200)):
        dest=out/path.lstrip("/")
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(social_cover(photo,height))
    return PHOTOS[photo]

# --- Unique branded editorial covers (2026-12-28) ---
# Every blog post gets its own generated SVG cover: category palette,
# serif title typography and Floy branding. This replaces the repeated
# stock photos and templated infographics on cards and article heroes.
# Social/OG images stay raster (cover_paths) for platform compatibility.
from html import escape as _esc
import hashlib as _hashlib
import textwrap as _textwrap

_PALETTES = {
    "Budget": ("#1d2a4a", "#2e4370", "#e8b34b"),
    "Finances personnelles": ("#17352e", "#1f4d40", "#7fd1ae"),
    "Investissements": ("#14273d", "#1d3d5f", "#6fc3df"),
    "Investissement": ("#14273d", "#1d3d5f", "#6fc3df"),
    "Droits des consommateurs": ("#3d1f2e", "#5c2d45", "#f0a6c0"),
    "Entreprises": ("#2b2118", "#46351f", "#e0a458"),
    "Micro-entreprise": ("#2b2118", "#46351f", "#e0a458"),
    "Business": ("#2b2118", "#46351f", "#e0a458"),
    "Immobilier": ("#33241a", "#523a28", "#e8c39a"),
    "Logement": ("#33241a", "#523a28", "#e8c39a"),
    "Fiscalité": ("#26264a", "#3a3a6e", "#b9b9f2"),
    "Assurances": ("#12303a", "#1a4757", "#7fd4e8"),
    "Actualités financières": ("#3a1a1a", "#5c2828", "#f2a65a"),
    "Épargne": ("#1e3a24", "#2c5636", "#a8e063"),
    "Banques et crédit": ("#1a2e4a", "#274a75", "#8fb8e8"),
    "Banques": ("#1a2e4a", "#274a75", "#8fb8e8"),
    "Prêts et crédit": ("#1a2e4a", "#274a75", "#8fb8e8"),
    "Paiements": ("#2e1a4a", "#462a75", "#c39af2"),
    "Crypto": ("#101828", "#1d2b45", "#f2c14e"),
}
_DEFAULT_PALETTE = ("#1d2a4a", "#2e4370", "#e8b34b")

def cover_svg_url(slug):
    return f"/images/covers/{slug}.svg"

def _wrap_title(title):
    lines = _textwrap.wrap(title, width=26)
    if len(lines) > 4:
        lines = _textwrap.wrap(title, width=30)
    return lines[:5]

def branded_cover_svg(slug, category, title):
    dark, mid, accent = _PALETTES.get(category, _DEFAULT_PALETTE)
    seed = int(_hashlib.md5(slug.encode()).hexdigest()[:6], 16)
    cx = 980 + (seed % 160) - 80
    cy = 90 + (seed % 120)
    lines = _wrap_title(title)
    size = 64 if len(lines) <= 3 else 54 if len(lines) == 4 else 46
    leading = int(size * 1.18)
    start_y = 300 - (len(lines) - 1) * leading // 2
    tspans = "".join(
        f'<tspan x="84" dy="{0 if i == 0 else leading}">{_esc(line)}</tspan>'
        for i, line in enumerate(lines))
    arcs = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{accent}" stroke-opacity="{0.20 - i * 0.03:.2f}" stroke-width="1.6"/>'
        for i, r in enumerate((150, 230, 310, 390, 470)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675" role="img" aria-label="{_esc(title)}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{mid}"/><stop offset="1" stop-color="{dark}"/>
</linearGradient></defs>
<rect width="1200" height="675" fill="url(#g)"/>
{arcs}
<circle cx="{cx}" cy="{cy}" r="7" fill="{accent}"/>
<rect x="84" y="96" width="56" height="5" fill="{accent}"/>
<text x="84" y="150" font-family="Helvetica,Arial,sans-serif" font-size="25" font-weight="700" letter-spacing="5" fill="{accent}">{_esc(category.upper())}</text>
<text y="{start_y}" font-family="Georgia,'Times New Roman',serif" font-size="{size}" font-weight="600" fill="#f7f3ea">{tspans}</text>
<text x="84" y="606" font-family="Georgia,'Times New Roman',serif" font-size="34" font-weight="700" fill="#f7f3ea">Floy<tspan fill="{accent}">.</tspan><tspan font-family="Helvetica,Arial,sans-serif" font-size="21" font-weight="400" letter-spacing="3" fill="#cfd6e4"> FINANCE</tspan></text>
<text x="1116" y="606" text-anchor="end" font-family="Helvetica,Arial,sans-serif" font-size="20" letter-spacing="2" fill="#aeb8cc">floy.pro</text>
</svg>
'''

def write_branded_cover(out, slug, category, title):
    dest = out / "images" / "covers" / f"{slug}.svg"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(branded_cover_svg(slug, category, title), encoding="utf-8")
    return cover_svg_url(slug)


# --- Curated Pexels photo library (2026-12-28) ---
# Real photographs (Pexels licence, https://www.pexels.com/license/),
# served from the Pexels CDN. Each post is assigned a topic pool by
# category/keywords and a photo within it by slug hash, so no photo
# repeats near itself and reuse stays in single digits.
PHOTO_LIBRARY = {
    "budget": ['5900228', '6963867', '5466800', '6694533', '4386292', '9869374', '6964353', '6207722', '4307956', '5711500', '9869635', '3912439', '8770654', '5554761', '8532928', '7691255', '5546886', '5546868', '5546909'],
    "tax": ['6863184', '6863329', '6863332', '8872622', '7821714', '16282306', '8962519', '1029233', '7821712', '955389', '5387258', '8730374', '9870227', '8815849', '8439700', '7979432'],
    "apartment": ['4059130', '4915608', '32241108', '13760787', '32241083', '16978829'],
    "house": ['7937691', '7641900', '8730055', '8470805', '7415055', '7578907'],
    "card": ['5239812', '8834114', '6684769', '8475145', '4968634', '8657363', '12935071', '37594396', '5332472', '6612714', '4921266', '915915', '8062357', '7085773'],
    "stocks": ['5831674', '35118250', '5833762', '5833750', '39334008', '30268012', '29828496', '16594723', '5784807', '7567228'],
    "savings": ['6863252', '11170467', '3848193', '9755383', '3943735', '34975711', '30991552', '29697760', '4968550', '5900228', '6266280', '5900228', '6963867', '5466800', '6694533', '4386292', '9869374'],
    "groceries": ['2447042', '30254262', '8201206', '8386643', '5082874', '5082624'],
    "car": ['28688185', '11876186', '5763199', '21811094', '9216589', '2413893'],
    "train": ['1959099', '16171631', '4901999', '8554621', '32487493', '4901971', '880806', '12418403', '4901997', '11233478', '4901985', '26443229'],
    "business": ['8425197', '3906984', '4350169', '19560976', '6205518', '5920628'],
    "senior": ['8791211', '5790809', '7330130', '6975859', '8057096', '5790732', '8057099', '8057100', '7545149', '5710575', '5790735', '6667747', '6148905', '20685791', '7551598', '7728047'],
    "insurance": ['7734569', '7734611', '8943325', '7735624'],
    "crypto": ['5975340', '6764229', '14832166', '6778581', '12063230', '6765365'],
    "phone": ['7821762', '6969809', '6347733', '7821899'],
    "euro": ['3943735', '34975711', '30991552', '29697760', '4968550', '5900228', '6266280'],
    "work": ['4065889', '5882683', '8472564', '4065864', '4065877', '7794017', '8546801', '7279350', '461064', '4064855'],
    "renovation": ['5493654', '5767799', '6474343', '5691502', '6473982'],
    "family": ['5082874', '5082624', '3875478', '4609038', '6338457', '4609094', '6338482', '5082383', '5471925', '8770555', '4941812'],
    "shopping": ['2447042', '30254262', '8201206', '8386643', '36712934', '36712922', '4440839', '4440846', '6348050', '6667680', '6407558', '4464482'],
    "bank": ['14828570', '11962348', '18804129', '18804128', '27700280', '11284045', '14610975'],
    "energy": ['30440447', '9875441', '12224996', '9875408', '9875438', '9875418', '9875683', '9875420', '9875685', '2112645', '132340', '7140400', '672082', '16869759', '11605252'],
    "health": ['8949853', '8376236', '8657294', '8657300', '8657295', '8657358', '8657301', '8667525', '19471016', '6129144', '6129149', '6129240', '6129655'],
    "education": ['8199167', '5553057', '8199165', '9159071', '9158760', '8199249', '5553059']
,
    "concert": ['1120162', '1047442', '36675302', '154147', '518389', '2263436', '2990835', '1763068', '7991582', '38131980', '7234215', '35382713', '7234227', '7234225'],
    "travel": ['3885490', '39531347', '3885519', '2519211', '36526183', '3989821', '20170317', '27864533', '16824094', '38592405', '16126356'],
    "home": ['36777526', '6835124', '2062426', '15124870', '8031970', '3958962', '534151', '36813403', '36715250'],
    "food": ['39490291', '4344429', '15372564', '4393018', '682503', '414720', '14084503', '29799615', '2096840'],
    "sport": ['14037022', '5327476', '14623739', '3838857', '3775597', '14616294', '7523366', '7523372', '4719945', '2479184', '17979426', '7523360']
}
_TOPIC_ALT = {
    "budget": "Une personne organise son budget et ses factures",
    "tax": "Documents fiscaux et calculatrice sur un bureau",
    "apartment": "Façade d’un immeuble d’habitation",
    "house": "Remise de clés lors d’un achat immobilier",
    "card": "Paiement par carte bancaire",
    "stocks": "Graphiques boursiers sur un écran",
    "savings": "Épargne et pièces mises de côté",
    "groceries": "Courses et achats du quotidien",
    "car": "Voiture et dépenses de transport",
    "train": "Voyage en train",
    "business": "Commerçant dans sa boutique",
    "senior": "Couple de seniors à la maison",
    "insurance": "Signature d’un document d’assurance",
    "crypto": "Pièces de cryptomonnaie",
    "phone": "Banque et paiements sur smartphone",
    "euro": "Billets en euros",
    "work": "Personne travaillant sur un ordinateur portable",
    "renovation": "Travaux de rénovation dans un logement",
    "family": "Famille à la maison",
    "shopping": "Achats en magasin",
    "bank": "Bâtiment bancaire",
    "energy": "Énergie et logement",
    "health": "Santé et soins",
    "education": "Étudiant travaillant sur ses cours",
    "concert": "Concert et spectacle",
    "travel": "Voyage et bagages",
    "home": "Intérieur de logement",
    "food": "Repas et restauration",
    "sport": "Sport et activité physique",
}
_CATEGORY_TOPICS = {
    "Budget": ["budget", "groceries", "shopping", "euro", "phone"],
    "Finances personnelles": ["budget", "savings", "euro", "phone", "family"],
    "Investissements": ["stocks", "euro", "work"],
    "Investissement": ["stocks", "euro", "work"],
    "Droits des consommateurs": ["shopping", "card", "phone", "groceries"],
    "Entreprises": ["business", "work", "tax"],
    "Micro-entreprise": ["business", "work", "tax"],
    "Business": ["business", "work", "tax"],
    "Immobilier": ["apartment", "house", "renovation"],
    "Logement": ["apartment", "house", "renovation", "energy"],
    "Fiscalité": ["tax", "budget", "work"],
    "Assurances": ["insurance", "health", "car", "family"],
    "Actualités financières": ["stocks", "bank", "euro", "work"],
    "Épargne": ["savings", "euro", "budget"],
    "Banques et crédit": ["card", "bank", "phone", "euro"],
    "Banques": ["card", "bank", "phone", "euro"],
    "Prêts et crédit": ["card", "bank", "house", "euro"],
    "Paiements": ["card", "phone", "shopping"],
    "Crypto": ["crypto", "stocks", "phone"],
}
_KEYWORD_TOPICS = [
    ("concert", ("concert", "cinema", "spectacle", "billet-", "museum", "musee", "theatre")),
    ("travel", ("bagage", "voyage", "hotel", "avion", "vacances", "sejour", "tourisme")),
    ("food", ("restaurant", "repas", "cafe-", "cuisine", "alimentation", "courses-alimentaires")),
    ("sport", ("sport", "salle-de-sport", "fitness", "velo", "course-a-pied")),
    ("home", ("piles", "electromenager", "menage", "maison", "appareil", "reparer", "remplacer")),
    ("train", ("sncf", "train", "trajet")),
    ("car", ("voiture", "carburant", "essence", "auto-", "permis", "stationnement", "peage")),
    ("senior", ("retraite", "pension", "senior", "succession", "dependance")),
    ("crypto", ("bitcoin", "crypto", "ethereum")),
    ("house", ("achat-immobilier", "notaire", "compromis", "pret-immobilier", "credit-immobilier")),
    ("apartment", ("loyer", "location", "bail", "locataire", "copropriete", "appartement", "logement", "apl", "charges-locatives")),
    ("renovation", ("travaux", "renovation", "isolation", "chauffage", "chaudiere")),
    ("energy", ("electricite", "energie", "gaz-", "facture-energie", "panneaux")),
    ("health", ("sante", "mutuelle", "medecin", "pharmacie", "maladie", "arret-maladie")),
    ("education", ("etudiant", "bourse-crous", "universite", "formation", "scolarite", "rentree")),
    ("family", ("enfant", "famille", "caf", "naissance", "parental", "creche")),
    ("shopping", ("soldes", "achat", "commande", "remboursement", "retractation", "cadeau", "noel")),
    ("card", ("carte", "prelevement", "virement", "paiement", "fraude", "decouvert", "agios")),
    ("tax", ("impot", "fiscal", "tva", "declaration", "taxe", "prelevement-source")),
    ("savings", ("epargne", "livret", "placement", "interets", "capital")),
    ("stocks", ("bourse", "etf", "action", "pea", "obligation", "dividende")),
    ("business", ("entreprise", "micro-entrepreneur", "auto-entrepreneur", "urssaf", "commerce", "facture-client")),
    ("work", ("salaire", "emploi", "chomage", "travail", "contrat", "rupture", "are-", "licenciement")),
    ("phone", ("mobile", "forfait", "internet", "box-", "abonnement", "smartphone")),
    ("insurance", ("assurance", "sinistre", "garantie", "indemnisation")),
]
_KEEP_LOCAL = {"budget-janvier-2027-apres-fetes-plan-reprise": ("/images/journal/budget-janvier-2027-reprise-photo.webp", "Une femme prépare son budget de janvier à son bureau")}

_PHOTO_CACHE = {}
_RECENT_PHOTOS = []

def library_photo(slug, category):
    if slug in _PHOTO_CACHE:
        return _PHOTO_CACHE[slug]
    if slug in _KEEP_LOCAL:
        return _KEEP_LOCAL[slug]
    topic = None
    for name, words in _KEYWORD_TOPICS:
        if any(w in slug for w in words):
            topic = name
            break
    if topic is None:
        topics = _CATEGORY_TOPICS.get(category, ["budget", "euro", "work"])
        topic = topics[int(_hashlib.md5(slug.encode()).hexdigest()[:4], 16) % len(topics)]
    pool = PHOTO_LIBRARY[topic]
    start = int(_hashlib.md5(slug.encode()).hexdigest()[4:10], 16) % len(pool)
    photo_id = pool[start]
    for step in range(len(pool)):
        candidate = pool[(start + step) % len(pool)]
        if candidate not in _RECENT_PHOTOS[-9:]:
            photo_id = candidate
            break
    _RECENT_PHOTOS.append(photo_id)
    url = (f"https://images.pexels.com/photos/{photo_id}/pexels-photo-{photo_id}.jpeg"
           "?auto=compress&cs=tinysrgb&w=1200&h=675&fit=crop")
    result = (url, _TOPIC_ALT[topic])
    _PHOTO_CACHE[slug] = result
    return result

def library_photo_url(slug, category):
    return library_photo(slug, category)[0]
