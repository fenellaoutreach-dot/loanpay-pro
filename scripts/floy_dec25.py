"""December 25 — reselling Christmas gifts and tax."""
DATE="2026-12-25T18:22:00Z"
SP="https://www.service-public.gouv.fr/particuliers/vosdroits/F31725"
BOFIP="https://bofip.impots.gouv.fr/bofip/13729-PGP.html/identifiant=BOI-INT-AEA-30-10-20230111"
POSTS=[
["revendre-cadeaux-noel-impots-vinted-seuils-30-ventes-2000-euros","Finances personnelles","Revendre ses cadeaux de Noël : faut-il déclarer aux impôts ?",
"Vinted, Leboncoin : quand la revente d’un cadeau est-elle imposable, et que signifient les seuils de 30 ventes et 2 000 euros ? Les repères à connaître.",
SP,"Service-Public — Revenus d’une activité accessoire","budget-planner",[
["La règle pour un cadeau revendu","Vendre d’occasion un objet personnel n’est en général pas imposable. Un pull, un jouet, un livre, un appareil ménager ou un meuble reçu à Noël et revendu sur une plateforme n’entraîne donc pas d’impôt dans le cas courant. Des règles particulières existent pour certains objets précieux et pour les ventes d’un montant élevé."],
["Les exceptions à connaître","Pour les bijoux, objets d’art, de collection ou d’antiquité, une taxe forfaitaire de 6 % s’applique lorsque le prix de vente dépasse 5 000 €. Les métaux précieux relèvent d’une taxe de 11 %. Pour un autre bien vendu plus de 5 000 € et plus cher que son prix d’acquisition, la plus-value peut être imposée à 19 %, avec une exonération après 22 ans de détention prouvée. Ces cas font l’objet d’une déclaration dans le mois qui suit la vente. Les meubles, l’électroménager et les voitures d’occasion sont exonérés."],
["30 ventes et 2 000 euros : un seuil de transmission","Ces chiffres ne sont pas un seuil d’imposition. Ils concernent les informations que la plateforme envoie à l’administration. Selon la doctrine fiscale, un vendeur de biens reste dispensé de cette transmission seulement s’il réalise moins de 30 ventes et que leur total ne dépasse pas 2 000 € sur l’année. Il suffit de franchir l’un des deux critères pour sortir de cette dispense : 28 ventes pour 5 600 €, ou 33 ventes pour 1 900 €, sont transmises."],
["Vos informations sont transmises : et ensuite ?","La transmission ne rend pas à elle seule une vente imposable. La plateforme doit vous remettre un document récapitulant le nombre d’opérations, les montants perçus et les frais. Comparez-le avec votre historique. Si l’administration vous interroge, des preuves simples aident à montrer qu’il s’agissait de vos affaires : photos, tickets cadeau, factures, messages et liste des ventes."],
["Quand la revente devient une activité","Acheter des articles pour les revendre, ou fabriquer des objets destinés à la vente, n’est plus vider ses placards. Une activité exercée de cette façon peut devoir être déclarée comme une activité professionnelle, même avec de petits montants. Distinguez vos objets personnels des achats réalisés dans le but de faire un bénéfice."],
["Avant de publier votre annonce","Vérifiez si la boutique propose un échange ou un bon d’achat : un achat en magasin n’ouvre pas automatiquement un droit au retour, sauf défaut ou engagement commercial. Décrivez l’état réel de l’objet, photographiez-le, conservez la preuve d’envoi et restez sur la messagerie et le paiement de la plateforme. Méfiez-vous d’un lien envoyé par un acheteur pour « recevoir » votre argent. Cet article donne des repères généraux et ne remplace pas l’examen de votre situation."],
["À propos de l’image","Illustration générée par intelligence artificielle. La personne représentée est fictive."]
]]
]
VISUALS={POSTS[0][0]:("revendre-cadeau-noel-photo","Illustration générée par IA : une femme photographie un cadeau de Noël pour le revendre.")}
RELATED={POSTS[0][0]:["cadeau-noel-argent-present-usage-don-manuel-declaration-2026","budget-noel-cadeaux-repas-sans-decouvert"]}
def register(blog):
    import floy_blog_images as images
    existing={q[0] for q in blog.POSTS}
    assert not any(p[0] in existing for p in POSTS)
    blog.POSTS[:0]=POSTS
    for slug,(visual,alt) in VISUALS.items():
        blog.PUBLISHED[slug]=DATE;blog.SOURCE_CONSULTED[slug]=DATE[:10]
        blog.ART[slug]=(visual,"doc");images.PHOTOS[visual]=alt;images.NEWS_PHOTOS[slug]=visual
        blog.RELATED_POSTS[slug]=RELATED[slug]
        blog.EXTRA_SOURCES[slug]=[("BOFiP — obligations des plateformes, vendeurs occasionnels",BOFIP)]
        for backlink in RELATED[slug]:
            assert backlink in existing,backlink
        backlink=RELATED[slug][0]
        blog.RELATED_POSTS[backlink]=[slug,*[x for x in blog.RELATED_POSTS.get(backlink,[]) if x!=slug]]
