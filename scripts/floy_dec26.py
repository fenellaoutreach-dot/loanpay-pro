"""December 26 — legal interest rate for the first half of 2027."""
DATE="2026-12-26T08:15:00Z"
JO="https://www.legifrance.gouv.fr/jorf/jo/2026/12/24/0300"
MV="https://www.moneyvox.fr/credit/actualites/111886/taux-de-interet-legal-2027-une-tres-forte-hausse-des-le-1er-janvier"
JG="https://www.juriguide.com/2026/12/24/taux-interet-legal-premier-semestre-2027-creancier-calcul/"
POSTS=[
["taux-interet-legal-2027-7-57-pourcent-particuliers-somme-due","Finances personnelles","Taux d’intérêt légal 2027 : 7,57 % pour les particuliers",
"Au 1er janvier 2027, le taux d’intérêt légal passe à 7,57 % pour les sommes dues aux particuliers. Ce que cela change quand on vous doit de l’argent.",
JO,"Légifrance — Journal officiel du 24 décembre 2026","budget-planner",[
["Les nouveaux taux","Un arrêté du 17 décembre 2026, publié au Journal officiel le 24 décembre, fixe les taux applicables du 1er janvier au 30 juin 2027. Quand la somme est due à un particulier qui n’agit pas pour des besoins professionnels, le taux passe de 6,84 % à 7,57 %. Dans tous les autres cas, il passe de 2,75 % à 3,33 %. Le taux dépend donc de la personne à qui l’argent est dû, le créancier."],
["À quoi sert ce taux ?","Il sert de référence pour calculer des intérêts sur une somme payée en retard, par exemple une pension alimentaire impayée. Il n’autorise pas à ajouter automatiquement 7,57 % à toute facture ou à tout remboursement. Le point de départ des intérêts dépend de la nature de la dette et, selon les cas, d’une mise en demeure ou d’une décision de justice. Certains retards relèvent de règles particulières, et les pénalités prévues entre entreprises suivent leur propre régime."],
["Un exemple de calcul","La formule courante est : somme due × nombre de jours × taux, divisé par 365. Pour 1 000 € dus à un particulier pendant les 90 premiers jours de 2027, on obtient environ 18,67 €. Sur la même durée à 6,84 %, on aurait obtenu environ 16,87 €. Cet exemple suppose que les intérêts courent bien pendant toute la période."],
["Si le retard chevauche deux années","Le nouveau taux n’est pas rétroactif. Pour un retard qui commence en 2026 et se poursuit en 2027, on calcule chaque période avec le taux alors en vigueur : 6,84 % jusqu’au 31 décembre 2026, puis 7,57 % à partir du 1er janvier 2027 pour un particulier. Un paiement partiel réduit ensuite le capital restant à prendre en compte."],
["Après une décision de justice","Lorsqu’une condamnation à payer est devenue exécutoire et n’est pas réglée dans les deux mois, le taux est en principe majoré de cinq points. Le juge de l’exécution peut réduire ou supprimer cette majoration sur demande."],
["Ce que vous pouvez faire","Rassemblez le contrat, la facture ou le jugement, la preuve de l’échéance et les courriers envoyés. Demandez d’abord le paiement par écrit en indiquant le montant et la date limite. Pour une somme importante ou contestée, renseignez-vous auprès d’un point-justice, d’une association de consommateurs ou d’un avocat. Cet article donne des repères généraux et ne remplace pas un conseil sur votre dossier."],
["À propos de l’image","Illustration générée par intelligence artificielle. La personne et les documents représentés sont fictifs."]
]]
]
VISUALS={POSTS[0][0]:("taux-interet-legal-2027-photo","Illustration générée par IA : un homme vérifie une facture et un calendrier à son bureau.")}
RELATED={POSTS[0][0]:["depot-garantie-restitution-retenues-retard","budget-mensuel-positif-decouvert-avant-paie"]}
def register(blog):
    import floy_blog_images as images
    existing={q[0] for q in blog.POSTS}
    assert not any(p[0] in existing for p in POSTS)
    blog.POSTS[:0]=POSTS
    for slug,(visual,alt) in VISUALS.items():
        blog.PUBLISHED[slug]=DATE;blog.SOURCE_CONSULTED[slug]=DATE[:10]
        blog.ART[slug]=(visual,"doc");images.PHOTOS[visual]=alt;images.NEWS_PHOTOS[slug]=visual
        blog.RELATED_POSTS[slug]=RELATED[slug]
        blog.EXTRA_SOURCES[slug]=[("MoneyVox — taux de l’intérêt légal 2027",MV),("Juriguide — calcul au premier semestre 2027",JG)]
        for backlink in RELATED[slug]:
            assert backlink in existing,backlink
        backlink=RELATED[slug][0]
        blog.RELATED_POSTS[backlink]=[slug,*[x for x in blog.RELATED_POSTS.get(backlink,[]) if x!=slug]]
