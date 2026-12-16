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
