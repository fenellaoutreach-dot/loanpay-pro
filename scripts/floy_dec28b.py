"""December 28 — January budget recovery after the holidays."""
DATE="2026-12-28T10:15:00Z"
SP="https://www.mesquestionsdargent.fr/budget/pilote-budget-pilote-depenses"
SLUG="budget-janvier-2027-apres-fetes-plan-reprise"
POSTS=[
[SLUG,"Budget","Budget de janvier 2027 : reprise après les fêtes",
"Découvert, paiements fractionnés, soldes : reprenez votre budget en janvier 2027 avec un plan semaine par semaine et un exemple chiffré.",
SP,"Mes questions d’argent — Piloter son budget","budget-planner",[
["Semaine 1 : faites l’inventaire réel, pas celui que vous espérez","Entre le 28 décembre et le 4 janvier, listez tout ce qui va encore sortir de votre compte : débits différés des fêtes, échéances de paiement en trois ou quatre fois, prélèvements de janvier et dépenses incompressibles (loyer, énergie, transport, assurances). Comparez ce total à votre solde disponible et à la date de votre prochain revenu. Exemple fictif : solde de 640 €, 210 € de débits différés, 90 € d’échéances fractionnées et 480 € de charges avant la paie du 29 janvier. Le compte passerait à -140 € sans revenu intermédiaire : c’est ce chiffre, et non le solde du jour, qui doit guider vos décisions de janvier."],
["Semaine 2 : soldes oui, mais avec une enveloppe fermée","Les soldes d’hiver commencent le mercredi 6 janvier 2027. Si votre inventaire montre un solde tendu, fixez une enveloppe soldes unique, par exemple 80 €, et une liste d’achats utiles écrite avant l’ouverture. Chaque achat réduit l’enveloppe ; quand elle atteint zéro, les soldes sont terminées pour vous, même si elles durent jusqu’au 9 février. Évitez tout nouveau paiement fractionné en janvier : une échéance de plus en février et mars retarde d’autant la sortie du découvert."],
["Semaine 3 : renégociez ce qui peut l’être","À mi-janvier, passez en revue les abonnements et contrats : box, mobile, assurances, plateformes. Un abonnement de 12 € par mois inutilisé représente 144 € par an. Vérifiez aussi vos autorisations de prélèvement et vos frais bancaires de décembre : agios et commissions d’intervention peuvent parfois être discutés avec votre banque, surtout si le découvert était exceptionnel. Si un créancier doit être payé et que le compte ne le permet pas, contactez-le avant l’échéance pour demander un étalement écrit plutôt que de subir un rejet et ses frais."],
["Semaine 4 : reconstruisez le matelas, même petit","Dès le revenu de fin janvier, programmez un virement automatique, même de 30 ou 50 €, vers un livret d’épargne, le lendemain de la paie. L’objectif n’est pas le montant mais la régularité : 50 € par mois reconstituent 600 € en un an, de quoi absorber un imprévu sans crédit. Notez aussi le coût total de vos fêtes 2026 : si elles ont coûté 720 €, épargner 60 € par mois de février à novembre finance Noël 2027 sans découvert. Le planificateur de budget Floy vous aide à placer ces montants mois par mois."],
["Quand demander de l’aide plutôt que d’attendre","Si, malgré ce plan, les charges incompressibles dépassent durablement vos revenus, ou si vous accumulez les crédits à la consommation pour payer les dépenses courantes, ne restez pas seul. Les Points conseil budget, gratuits et confidentiels, aident à faire le point. En cas de surendettement avéré, la Banque de France peut être saisie gratuitement. Demander conseil tôt coûte moins cher que des mois d’agios et de frais d’incident."],
]]
]
VISUALS={SLUG:("budget-janvier-2027-reprise-photo","Illustration générée par IA : une femme prépare son budget de janvier, sapin de Noël en arrière-plan.")}
RELATED={SLUG:["budget-50-30-20-depenses-essentielles","reconstituer-epargne-precaution-apres-imprevu"]}
TOOLS={SLUG:("Votre janvier tient-il jusqu’à la paie ?",[("Solde disponible (€)",640),("Débits différés des fêtes (€)",210),("Échéances fractionnées de janvier (€)",90),("Charges incompressibles avant la paie (€)",480),("Enveloppe soldes envisagée (€)",80)],"const r=a-b-c-d;return 'Solde projeté avant paie : '+eur(r)+' · Après enveloppe soldes : '+eur(r-e)+'.';","Exemple fictif. Un résultat négatif signale un découvert probable avant le prochain revenu : réduisez l’enveloppe ou étalez une charge.")}
def register(blog):
    import base64
    from pathlib import Path
    import floy_blog_images as images
    import floy_dec28b_assets as assets
    root = Path(__file__).with_name("journal_photos")
    for ext, data in (("webp", assets.WEBP), ("png", assets.PNG)):
        target = root / f"budget-janvier-2027-reprise-photo.{ext}"
        if not target.exists():
            target.write_bytes(base64.b64decode(data))
    existing={q[0] for q in blog.POSTS}
    assert not any(p[0] in existing for p in POSTS)
    blog.POSTS[:0]=POSTS
    for slug,(visual,alt) in VISUALS.items():
        blog.PUBLISHED[slug]=DATE;blog.SOURCE_CONSULTED[slug]=DATE[:10]
        blog.ART[slug]=(visual,"chart");images.PHOTOS[visual]=alt;images.NEWS_PHOTOS[slug]=visual
        blog.RELATED_POSTS[slug]=RELATED[slug]
        blog.EXTRA_SOURCES[slug]=[("Service Public — Points conseil budget","https://www.service-public.gouv.fr/particuliers/vosdroits/F35464"),("Banque de France — Surendettement","https://www.banque-france.fr/fr/a-votre-service/particuliers/surendettement")]
        for backlink in RELATED[slug]:
            assert backlink in existing,backlink
        backlink=RELATED[slug][0]
        blog.RELATED_POSTS[backlink]=[slug,*[x for x in blog.RELATED_POSTS.get(backlink,[]) if x!=slug]]
