"""Original, self-hosted editorial illustrations. No external image dependency."""
from pathlib import Path
import math
import struct
import zlib
import hashlib

# Topic-specific pictograms, in a 240 by 240 coordinate system.
ART = {
"commande-en-ligne-non-livree-annulation-remboursement": ("Calendrier illustrant le délai de livraison et de remboursement", "calendar"),
"prelevement-sepa-autorise-remboursement-facture": ("Document illustrant un prélèvement SEPA contesté", "doc"),
"budget-50-30-20-depenses-essentielles": ("Porte-monnaie illustrant la répartition du budget mensuel", "wallet"),
"micro-entreprise-debours-frais-refactures-chiffre-affaires": ("Document illustrant les pièces justificatives des débours", "doc"),
"teom-locataire-frais-gestion-regularisation": ("Document illustrant le décompte de la taxe sur les ordures ménagères", "doc"),
"titres-restaurant-frais-reels-repas-salarie": ("Document illustrant le décompte des frais de repas", "doc"),
"transfert-pea-anciennete-frais-lignes": ("Document illustrant le bordereau de transfert du PEA", "doc"),
"assurance-habitation-demenagement-deux-logements": ("Immeuble illustrant l’assurance habitation lors d’un déménagement", "building"),
"electromenager-occasion-panne-garantie-legale": ("Document illustrant la demande de garantie légale auprès du vendeur", "doc"),
"paiement-carte-internet-non-autorise-remboursement": ("Carte bancaire et relevé illustrant un paiement contesté", "bank"),
"budget-mensuel-positif-decouvert-avant-paie": ("Calendrier illustrant les dates des prélèvements avant la paie", "calendar"),
"micro-entreprise-cfe-premiere-declaration-1447-c": ("Formulaire illustrant la déclaration initiale de CFE", "doc"),
"quittance-loyer-gratuite-paiement-partiel": ("Document représentant une quittance de loyer", "doc"),
"credit-impot-jardinage-plafond-facture": ("Document illustrant la facture de jardinage et le crédit d’impôt", "doc"),
"assurance-auto-malus-accident-responsabilite-partagee": ("Voiture et bouclier représentant le malus d’assurance automobile", "car"),
"compte-a-terme-retrait-anticipe-calcul-interets": ("Document et horloge représentant l’échéance d’un dépôt à terme", "clock"),
"resiliation-box-internet-sans-engagement-facture": ("Box internet et ondes Wi-Fi", "router"),
"compte-joint-separation-fermeture-refus": ("Carte bancaire illustrant la gestion du compte joint après une séparation", "bank"),
"facture-regularisation-electricite-mensualites-budget": ("Éclair et document illustrant la régularisation d’une facture d’électricité", "energy"),
"depot-garantie-restitution-retenues-retard": ("Immeuble illustrant la restitution du dépôt de garantie locatif", "building"),
"achat-en-ligne-retractation-frais-retour-remboursement": ("Récapitulatif de commande et horloge illustrant le délai de retour", "clock"),
"micro-entrepreneur-declarer-zero-urssaf": ("Document et horloge illustrant une échéance de déclaration à l’Urssaf", "clock"),
"baisse-revenus-ajuster-prelevement-source": ("Document fiscal illustrant une demande d’ajustement du prélèvement à la source", "doc"),
"degat-des-eaux-locataire-declaration-assurance": ("Immeuble résidentiel illustrant un dégât des eaux en location", "building"),
"reconstituer-epargne-precaution-apres-imprevu": ("Portefeuille et flèche pour la remise à niveau de l’épargne de précaution", "wallet"),
"reclamation-banque-saisir-mediateur": ("Document de réclamation et horloge pour les délais de médiation bancaire", "clock"),
"facturation-electronique-2027": ("Facture et circuit numérique", "doc"),
"bitcoin-menace-quantique-decembre-2026": ("Bitcoin et orbites quantiques", "btc"),
"cheque-energie-2026-demande-decembre": ("Éclair et chèque énergie", "energy"),
"calendrier-fiscal-decembre-2026": ("Calendrier des échéances fiscales", "calendar"),
"frais-incidents-bancaires-plafonds": ("Carte bancaire et contrôle des frais", "bank"),
"etf-comprendre-dic-risques": ("Graphique de fonds et document d’informations", "chart"),
"assurance-auto-changer-contrat-budget": ("Automobile et bouclier d’assurance", "car"),
"budget-depenses-irregulieres": ("Calendrier et enveloppes de budget", "calendar"),
"faux-conseiller-bancaire": ("Bouclier et alerte de sécurité bancaire", "shield"),
"frais-placement-sur-dix-ans": ("Graphique comparatif des placements", "chart"),
"avis-impot-verifier": ("Document fiscal et coche de vérification", "doc"),
"achat-copropriete-budget-travaux": ("Immeuble et travaux de copropriété", "building"),
"micro-facture-retard-tresorerie": ("Facture et horloge de paiement", "clock"),
"crypto-verifier-avant-transfert": ("Portefeuille numérique et transfert", "wallet"),
}
PALETTES=[((19,26,54),(72,53,135),(184,165,255)),((13,35,49),(26,95,109),(126,230,210)),((46,30,30),(124,67,44),(255,198,119)),((28,34,61),(48,79,138),(158,202,255))]
def chunk(kind,data):
    return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data)&0xffffffff)
def draw_cover(file,slug,kind,w,h):
    key=int.from_bytes(hashlib.sha256(slug.encode()).digest()[:2],"big")
    a,b,ink=PALETTES[key%len(PALETTES)]
    rows=[]
    for y in range(h):
        t=y/max(1,h-1)
        rgb=bytes(round(a[i]*(1-t)+b[i]*t) for i in range(3))
        rows.append(bytearray(rgb*w))
    scale=min(w,h)/360; ox=w/2-120*scale; oy=h/2-120*scale
    pale=(244,239,255); soft=tuple((x+y)//2 for x,y in zip(a,b))
    def span(y,x1,x2,c):
        if 0<=y<h:
            l=max(0,int(x1));r=min(w,int(x2)+1)
            if r>l: rows[y][3*l:3*r]=bytes(c)*(r-l)
    def disk(x,y,r,c):
        for yy in range(max(0,math.ceil(y-r)),min(h,math.floor(y+r)+1)):
            dx=math.sqrt(max(0,r*r-(yy-y)**2));span(yy,x-dx,x+dx,c)
    def point(x,y):return ox+x*scale,oy+y*scale
    def line(x,y,X,Y,c=ink,th=5):
        x,y=point(x,y);X,Y=point(X,Y);n=max(1,int(math.hypot(X-x,Y-y)/(max(1,th*scale/3))))
        for i in range(n+1):disk(x+(X-x)*i/n,y+(Y-y)*i/n,th*scale/2,c)
    def poly(pts,c=ink,th=5):
        for (x,y),(X,Y) in zip(pts,pts[1:]):line(x,y,X,Y,c,th)
    def ring(x,y,r,c=ink,th=5):
        x,y=point(x,y);R=r*scale;T=th*scale
        for yy in range(max(0,math.ceil(y-R)),min(h,math.floor(y+R)+1)):
            dy=yy-y;dx=math.sqrt(max(0,R*R-dy*dy));inner=R-T
            if abs(dy)>=inner:span(yy,x-dx,x+dx,c)
            else:
                d=math.sqrt(inner*inner-dy*dy);span(yy,x-dx,x-d,c);span(yy,x+d,x+dx,c)
    def rect(x,y,X,Y,c=ink,th=5):poly([(x,y),(X,y),(X,Y),(x,Y),(x,y)],c,th)
    def dot(x,y,r=4,c=pale):
        X,Y=point(x,y);disk(X,Y,r*scale,c)
    # Decorative concentric rings and a bounded editorial composition.
    ring(120,120,112,soft,2);ring(120,120,100,soft,1.5)
    for x,y in [(24,24),(216,24),(24,216),(216,216)]:dot(x,y,2.5,ink)
    if kind=="btc":
        ring(120,120,48,ink,7)
        poly([(104,91),(131,91),(141,102),(131,116),(104,116),(135,116),(146,130),(135,146),(104,146),(104,91)],pale,6)
        for x in (111,125):
            line(x,80,x,91,pale,4);line(x,146,x,158,pale,4)
        for angle in (0,math.pi/3,2*math.pi/3):
            pts=[]
            for i in range(73):
                t=i*2*math.pi/72;u=87*math.cos(t);v=31*math.sin(t)
                pts.append((120+u*math.cos(angle)-v*math.sin(angle),120+u*math.sin(angle)+v*math.cos(angle)))
            poly(pts,ink,2)
    elif kind=="energy":
        rect(53,68,187,172,pale,5)
        poly([(130,76),(91,123),(117,123),(105,159),(151,109),(124,109),(130,76)],ink,7)
        line(65,82,86,82);line(151,158,174,158)
    elif kind=="calendar":
        rect(60,63,180,180,pale);line(60,91,180,91,pale);line(88,52,88,75);line(151,52,151,75)
        for x in (86,120,154):
            for y in (112,139,164):dot(x,y,4,ink)
        ring(154,139,13,ink,3)
    elif kind=="router":
        rect(49,129,191,164,pale,5)
        for x in (65,81,97):
            dot(x,146,3,ink)
        line(162,146,176,146,ink,3)
        for radius in (25,43,61):
            arc = [(120+radius*math.cos(angle),113-radius*math.sin(angle))
                   for angle in (math.pi/4+i*math.pi/32 for i in range(17))]
            poly(arc,ink,5)
        dot(120,113,4,pale)
    elif kind=="bank":
        rect(48,76,192,160,pale);line(50,100,190,100);rect(66,118,91,137,ink,3)
        poly([(121,135),(138,149),(169,117)],ink,6)
    elif kind=="chart":
        poly([(54,54),(54,181),(191,181)],pale,5)
        for x,y in [(82,151),(112,131),(142,145),(174,82)]:line(x,178,x,y,soft,12)
        poly([(72,157),(108,115),(139,129),(183,67)],ink,6)
        for x,y in [(72,157),(108,115),(139,129),(183,67)]:dot(x,y,4,pale)
    elif kind=="car":
        poly([(49,147),(49,115),(68,108),(87,77),(151,77),(172,108),(191,115),(191,147),(49,147)],pale,5)
        ring(80,153,15,ink,5);ring(160,153,15,ink,5);line(80,108,160,108)
        poly([(109,119),(120,130),(134,113)],ink,5)
    elif kind=="shield":
        poly([(120,51),(181,74),(175,132),(153,163),(120,187),(87,163),(65,132),(59,74),(120,51)],pale,5)
        line(120,89,120,132,ink,9);dot(120,150,5,ink)
    elif kind=="building":
        rect(67,57,173,183,pale);rect(110,151,131,183,ink,3)
        for x in (83,135):
            for y in (76,111):rect(x,y,x+23,y+20,ink,3)
        line(51,187,189,187)
    elif kind=="wallet":
        rect(50,77,190,166,pale);rect(138,103,190,139,ink,4);dot(153,121,4,ink)
        poly([(73,57),(129,57),(117,45)],ink,4);line(129,57,117,69)
    else:
        poly([(76,46),(145,46),(174,75),(174,184),(76,184),(76,46)],pale,5)
        poly([(145,46),(145,75),(174,75)],pale,4)
        for y in (92,111,130):line(92,y,150,y,ink,3)
        if kind=="clock":
            ring(157,157,32,ink,6);poly([(157,137),(157,157),(174,157)],pale,4)
        else:poly([(102,155),(114,168),(147,143)],ink,6)
    raw=b"".join(b"\0"+r for r in rows)
    file.write_bytes(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",w,h,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw,6))+chunk(b"IEND",b""))

def cover_paths(slug):
    return [f"/images/blog/{slug}-{ratio}.png" for ratio in ("16x9","4x3","1x1")]
def make_cover(out,slug,category):
    alt,kind=ART.get(slug,(f"Illustration éditoriale : {category}","doc"))
    for path,(w,h) in zip(cover_paths(slug),((1200,675),(1200,900),(1200,1200))):
        f=out/path.lstrip("/");f.parent.mkdir(parents=True,exist_ok=True);draw_cover(f,slug,kind,w,h)
    return alt
