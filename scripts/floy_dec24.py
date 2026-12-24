"""December 24 — winter sales 2027."""
DATE="2026-12-24T06:07:00Z"
SP="https://www.service-public.gouv.fr/particuliers/vosdroits/F24037"
POSTS=[
["soldes-hiver-2027-dates-budget-prix-reference","Budget","Soldes d’hiver 2027 : dates, budget et vraie remise",
"Soldes d’hiver 2027 à partir du 6 janvier : dates, départements à part, prix de référence, retours et calcul de votre économie réelle.",
SP,"Service-Public — Soldes","budget-planner",[
["Quand commencent les soldes d’hiver 2027 ?","En France métropolitaine, les soldes d’hiver 2027 commencent le mercredi 6 janvier à 8 h et se terminent le mardi 9 février inclus. Cette période de cinq semaines, soit une de plus que d’habitude, a été fixée à titre exceptionnel. La Meurthe-et-Moselle, la Meuse, la Moselle, les Vosges et la Guadeloupe commencent dès le samedi 2 janvier. Plusieurs autres territoires d’outre-mer suivent leur propre calendrier. Les achats en ligne suivent les dates nationales, quel que soit le siège du vendeur. Vérifiez le calendrier de votre département avant de vous déplacer."],
["Fixer le budget avant de regarder les remises","Partez de ce qui restera avant votre prochain revenu, après le loyer, les factures, les courses et les prélèvements attendus. Fixez ensuite un plafond unique pour les soldes, puis une liste courte d’articles réellement utiles avec leur taille et le prix maximal accepté. Exemple fictif : avec un plafond de 150 €, un manteau à 84 € et une paire de chaussures à 49 € totalisent 133 €. Il reste 17 €, qui ne sont pas à dépenser obligatoirement."],
["Comprendre le prix de référence","Le prix barré doit correspondre au prix le plus bas pratiqué par le vendeur au cours des 30 jours précédant la réduction. Relevez dès maintenant les prix des articles de votre liste, avec la date et une capture d’écran. Si le prix barré paraît supérieur à ce que vous avez constaté récemment chez le même vendeur, demandez une explication et conservez vos preuves. Un signalement peut être déposé sur SignalConso, le service de la répression des fraudes."],
["Calculer l’économie réelle","Un manteau fictif passe de 120 € à 84 €, soit une remise affichée de 30 %. Avec 6 € de livraison, vous payez 90 € : l’écart avec le prix de référence, sans livraison, est de 30 €, soit 25 %. Ajoutez aussi les frais de retour s’ils restent à votre charge. Comparez enfin avec le prix d’un article équivalent chez un autre vendeur : une forte remise sur un prix élevé peut rester plus chère."],
["Retours, échanges et garanties","En magasin, le commerçant n’est pas obligé de reprendre ou d’échanger un article conforme simplement parce que vous changez d’avis, qu’il soit soldé ou non. Demandez sa politique avant de payer. Pour un achat en ligne, un droit de rétractation de 14 jours s’applique en principe, avec des exceptions légales. En cas de défaut, les articles soldés bénéficient des mêmes garanties que les autres : la mention « ni repris ni échangé » ne les supprime pas. Gardez le ticket ou la facture."],
["La liste à préparer avant le 6 janvier","Notez pour chaque achat : le besoin, la référence exacte, la taille, le prix observé en décembre, le prix maximal et le vendeur. Vérifiez les frais de livraison et de retour. Pendant les soldes, barrez chaque achat et recalculez le reste disponible. Si un paiement en plusieurs fois est proposé, additionnez toutes les échéances et les frais : elles pèseront sur vos prochains budgets. Un article absent de la liste peut attendre vingt-quatre heures."]
]]
]
VISUALS={POSTS[0][0]:("soldes-hiver-manteau","Exemple fictif : prix de référence 120 €, prix soldé 84 €, total avec livraison 90 €.")}
RELATED={POSTS[0][0]:["budget-depenses-irregulieres","achat-en-ligne-retractation-frais-retour-remboursement"]}
TOOLS={POSTS[0][0]:("Calculer votre remise réelle",[("Prix de référence (€)",120),("Prix soldé (€)",84),("Livraison (€)",6),("Frais de retour à prévoir (€)",0),("Plafond soldes (€)",150)],"if(a===0)return 'Indiquez un prix de référence supérieur à zéro.';const t=b+c+d;return 'Total : '+eur(t)+' · Écart réel : '+eur(a-t)+' ('+fmt.format((a-t)/a*100)+' %) · Reste sur le plafond : '+eur(e-t)+'.';","Exemple fictif. Un résultat négatif signale un surcoût ou un plafond dépassé.")}
def register(blog):
    import floy_blog_images as images
    existing={q[0] for q in blog.POSTS}
    assert not any(p[0] in existing for p in POSTS)
    blog.POSTS[:0]=POSTS
    for slug,(visual,alt) in VISUALS.items():
        blog.PUBLISHED[slug]=DATE;blog.SOURCE_CONSULTED[slug]=DATE[:10]
        blog.ART[slug]=(visual,"chart");images.PHOTOS[visual]=alt;images.NEWS_PHOTOS[slug]=visual
        blog.RELATED_POSTS[slug]=RELATED[slug]
        blog.EXTRA_SOURCES[slug]=[("Service-Public Entreprendre — Dates des soldes d’hiver 2027","https://entreprendre.service-public.gouv.fr/actualites/A17952"),("Institut national de la consommation — Règles des soldes","https://www.inc-conso.fr/content/soldes-dhiver-rappel-des-regles-applicables")]
        for backlink in RELATED[slug]:
            assert backlink in existing,backlink
        backlink=RELATED[slug][0]
        blog.RELATED_POSTS[backlink]=[slug,*[x for x in blog.RELATED_POSTS.get(backlink,[]) if x!=slug]]
