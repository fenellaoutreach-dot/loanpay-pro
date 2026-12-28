"""December 28 — household costs changing on 1 January 2027."""
DATE="2026-12-28T07:55:00Z"
SP="https://www.service-public.gouv.fr/particuliers/actualites/A18706"
IDF="https://www.service-public.gouv.fr/particuliers/actualites/A18679"
PREF="https://www.isere.gouv.fr/Actualites/Actualites2/Ce-qui-change-en-janvier-2027"
AP="https://www.animapro.fr/vie-pratique/ce-qui-change-1er-janvier-2027-retraites-carte-invalidite-timbre-gaz.html"
POSTS=[
["ce-qui-change-1er-janvier-2027-budget-gaz-timbre-navigo-soins","Finances personnelles","Ce qui change au 1er janvier 2027 pour votre budget",
"Gaz, timbre, Navigo, remboursements de santé : les hausses et les dates à noter pour préparer le budget de janvier 2027.",
SP,"Service-Public — Ce qui change en janvier 2027","budget-planner",[
["Gaz : le prix repère augmente de 3,9 %","Le prix repère de vente du gaz augmente de 3,9 % TTC au 1er janvier 2027, soit environ 12 € en moyenne sur les factures des contrats indexés. Si vous avez un contrat à prix fixe, cette évolution ne s’applique pas de la même façon. Relisez votre offre avant de modifier vos mensualités."],
["Courrier : la lettre verte passe à 1,67 €","La lettre verte de 20 g passe de 1,52 € à 1,67 €, soit 15 centimes de plus. La hausse moyenne des tarifs postaux est de 6,73 %. La lettre recommandée devient également plus chère."],
["Transports en Île-de-France : + 2,8 %","Le forfait Navigo Mois toutes zones passe à 93,40 €, le Navigo Semaine à 33,40 € et le ticket métro-train-RER à 2,60 €. Avec Navigo Liberté+, le trajet métro-train-RER est facturé 2,10 €. Comparez votre nombre réel de trajets mensuels avec le prix du forfait et vérifiez la prise en charge par votre employeur."],
["Santé : certains remboursements baissent","Un arrêté publié en décembre réduit la part remboursée par l’Assurance maladie pour plusieurs dépenses, notamment les soins dentaires, certains dispositifs médicaux, les transports sanitaires et certains médicaments. L’effet sur votre reste à charge dépend de votre complémentaire et de votre situation, par exemple d’une affection de longue durée. Demandez un devis avant des soins coûteux et interrogez votre mutuelle."],
["Deux dates utiles en janvier","Les soldes d’hiver commencent le mercredi 6 janvier à 8 h et durent exceptionnellement jusqu’au 9 février inclus. La campagne 2027 du chèque énergie débute à partir du 14 janvier pour les foyers éligibles. Aucun paiement ni frais n’est à verser pour le recevoir : méfiez-vous des SMS qui vous en demandent."],
["Impôts : attendez la version définitive","Certaines mesures fiscales et budgétaires pour 2027 restent à confirmer au moment de la rédaction. Ne modifiez pas votre budget sur la base d’une annonce qui n’est pas encore définitive."],
["Préparez votre budget en trois gestes","Relevez le montant actuel de vos contrats de gaz et de transport. Ajoutez une petite réserve pour les dépenses de santé non remboursées. Puis contrôlez vos premiers prélèvements de janvier et conservez les avis envoyés par vos fournisseurs."],
["À propos de l’image","Illustration générée par intelligence artificielle. Les personnes et les documents représentés sont fictifs."]
]]
]
VISUALS={POSTS[0][0]:("changements-janvier-2027-budget-photo","Illustration générée par IA : un couple examine ses factures à la table de la cuisine.")}
RELATED={POSTS[0][0]:["facture-regularisation-electricite-mensualites-budget","calendrier-caf-2027-dates-paiement-rsa-apl-prime-activite"]}
def register(blog):
    import floy_blog_images as images
    existing={q[0] for q in blog.POSTS}
    assert not any(p[0] in existing for p in POSTS)
    blog.POSTS[:0]=POSTS
    for slug,(visual,alt) in VISUALS.items():
        blog.PUBLISHED[slug]=DATE;blog.SOURCE_CONSULTED[slug]=DATE[:10]
        blog.ART[slug]=(visual,"doc");images.PHOTOS[visual]=alt;images.NEWS_PHOTOS[slug]=visual
        blog.RELATED_POSTS[slug]=RELATED[slug]
        blog.EXTRA_SOURCES[slug]=[("Service-Public — tarifs des transports franciliens",IDF),("Préfecture de l’Isère — ce qui change en janvier 2027",PREF),("Animapro — remboursements et autres changements",AP)]
        for backlink in RELATED[slug]:
            assert backlink in existing,backlink
        backlink=RELATED[slug][0]
        blog.RELATED_POSTS[backlink]=[slug,*[x for x in blog.RELATED_POSTS.get(backlink,[]) if x!=slug]]
