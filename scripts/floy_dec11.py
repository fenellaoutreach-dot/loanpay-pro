"""Guides fiscaux et aides au logement publiés le 11 décembre 2026."""
TAX = "taux-individualise-couple-comparer-deux-bulletins"
CAF = "trop-percu-aide-logement-caf-verifier-rembourser"
AVIS = "avis-impot-verifier"
BAISSE = "baisse-revenus-ajuster-prelevement-source"
IMPAYE = "impots-difficultes-paiement-demander-echeancier"
COLOC = "apl-colocation-etudiant-part-loyer-budget"
CAL = "calendrier-caf-2027-dates-paiement-rsa-apl-prime-activite"
FSL = "fsl-aide-logement-depot-garantie-loyer-impaye"
STAMP = "2026-12-11T07:01:00Z"
DGFIP = "https://www.impots.gouv.fr/particulier/questions/comment-gerer-mon-prelevement-la-source"
OPTION = "https://www.impots.gouv.fr/particulier/lindividualisation-des-taux-de-prelevement"
AIDE = "https://caf.fr/allocataires/aides-et-demarches/ma-situation/logement/je-dois-rembourser-mon-aide-au-logement"
DETTE = "https://www.caf.fr/allocataires/caf-du-var/offre-de-service/thematique-libre/je-dois-rembourser-la-caf"

POSTS = [
    [TAX, "Fiscalité", "Taux individualisé ou taux du foyer : comparer les retenues sur deux salaires",
     "Reprenez les bases et les taux de vos deux bulletins de paie pour comprendre ce que chaque conjoint verse et suivre le budget commun.",
     DGFIP, "Direction générale des finances publiques", "impot-revenu-france", [
        ("Pourquoi les deux taux peuvent-ils être différents ?",
         "Pour les couples mariés ou pacsés qui déclarent ensemble, le prélèvement à la source est individualisé par défaut depuis le 1er septembre 2025. L’administration calcule les taux à partir des informations fiscales du foyer. Les conjoints peuvent opter pour le taux commun du foyer. Le choix organise la répartition des prélèvements sur les revenus personnels. À revenus et situation identiques, il ne change pas l’impôt commun finalement dû."),
        ("Les trois lignes à relever sur chaque bulletin",
         "Prenez deux fiches de paie du même mois. Pour chacun, recopiez la base soumise au prélèvement à la source, le taux appliqué et la retenue en euros. Calculez la base multipliée par le taux, puis divisez par 100. Utilisez la base indiquée sur la ligne du prélèvement. Le virement reçu sur votre compte a déjà subi la retenue et peut comprendre des remboursements de frais. Il ne sert pas de base à ce contrôle."),
        ("Un exemple qui se vérifie au centime",
         "Léa a une base mensuelle de 2 000 € et un taux fictif de 2 %. Sa retenue est de 40 €. Sam a une base de 4 000 € et un taux fictif de 8 %. Sa retenue atteint 320 €. Ensemble, ils avancent 360 € ce mois-là. Si leur espace fiscal affichait un taux commun de 6 %, les retenues seraient respectivement de 120 € et de 240 €. Dans cet exemple construit à bases constantes, 80 € passent d’un bulletin à l’autre. Ces pourcentages illustrent le partage et ne permettent pas de déduire un taux fiscal personnel à partir du seul salaire."),
        ("Pourquoi la moyenne de deux pourcentages trompe",
         "La moyenne simple de 2 % et 8 % est 5 %. Appliquée à 6 000 €, elle donne 300 €, soit 60 € de moins que les prélèvements observés. Pour mesurer la part réellement retenue sur les deux paies de l’exemple, divisez 360 par 6 000 : vous trouvez 6 %. Ce ratio décrit ce mois précis. Une prime, une variation de salaire ou un revenu extérieur à ces paies peut modifier le résultat. Consultez votre espace fiscal pour le taux du foyer proposé par la DGFiP."),
        ("Une prime change le total du mois",
         "Si la base de Sam passe exceptionnellement à 5 000 € et que les taux de l’exemple restent applicables, le couple avance 40 € + 400 €, soit 440 €. Avec le taux commun fictif de 6 %, il avancerait 420 €. Une différence de trésorerie sur un mois peut donc subsister entre les options. Pour le budget commun, reprenez les montants des bulletins effectivement payés. Le calcul annuel tient compte des revenus déclarés et des sommes déjà prélevées."),
        ("Vérifier le choix du couple et son application",
         "Dans votre espace particulier sur impots.gouv.fr, ouvrez « Gérer mon prélèvement à la source ». Consultez le taux proposé et l’option de taux foyer avant de décider à deux. Conservez la date du choix et comparez les bulletins suivants avec les taux transmis. Si le taux affiché sur un bulletin diffère, relevez d’abord le mois, la base et le type de taux avant d’interroger l’employeur ou votre service fiscal. Une baisse durable des revenus relève d’une démarche distincte d’actualisation.")
     ]],
    [CAF, "Logement", "Trop-perçu d’aide au logement : vérifier les mois réclamés et choisir sa démarche",
     "Reconstituez votre dette CAF mois par mois, distinguez erreur de dossier et difficulté de paiement, puis chiffrez une proposition de mensualité.",
     AIDE, "Caisse d’allocations familiales — Aide au logement", "budget-planner", [
        ("Que faire dès la réception du courrier ?",
         "Conservez la notification entière et sa date de réception. Relevez la prestation concernée, les mois de droit, le motif du recalcul, la somme réclamée et les voies de recours. Dans Mon Compte, ouvrez la rubrique des dettes et retrouvez la référence correspondante. Si l’aide était versée au bailleur, consultez aussi les décomptes de loyer : un mois sans virement CAF sur votre compte personnel peut avoir donné lieu à un paiement au propriétaire."),
        ("Refaire le calcul avec trois mois de droits",
         "Exemple fictif : la CAF a initialement versé 245 € pour septembre, 245 € pour octobre et 245 € pour novembre. Après réexamen, les droits indiqués sont de 180 €, 180 € et 210 €. Inscrivez les écarts séparément : 65 €, 65 € et 35 €. Leur somme atteint 165 €. Comparez ensuite ce total au montant initial de la dette. Si 30 € ont déjà été retenus au titre de cette même dette, le solde théorique devient 135 €. Vérifiez que le relevé dont vous disposez est postérieur à cette retenue."),
        ("Une date de départ est erronée",
         "Supposons que le dossier indique un départ en septembre alors que la remise des clés date d’octobre. Relevez la date exacte en cause, demandez quel fait a servi au calcul et transmettez le justificatif correspondant. La CAF présente un droit de rectification des informations incorrectes ou incomplètes dans les vingt jours suivant la réception de la notification. Gardez l’accusé de transmission. Si vous contestez l’application d’une règle, suivez également les instructions de recours inscrites sur votre notification."),
        ("Si vous contestez le bien-fondé de la dette",
         "Précisez par écrit la décision, la période litigieuse et le calcul contesté. Par exemple : « Je retrouve 165 € d’écart sur les trois mois détaillés, alors que la notification mentionne 210 €. Pouvez-vous identifier la période ou l’écriture expliquant les 45 € restants ? » Une demande d’explication facilite la lecture du dossier. Pour exercer votre recours, utilisez le destinataire et les modalités prévus par la notification, en respectant le délai indiqué, généralement deux mois à compter de sa réception pour la contestation."),
        ("Si la dette est correcte mais la retenue trop élevée",
         "Préparez un budget du mois avec ressources encaissées, loyer à votre charge et dépenses essentielles. Si le solde de 135 € est confirmé et que vous pouvez réserver 27 € par mois, une proposition sur cinq mois équilibre cet exemple. Adressez-la à votre caisse avec les éléments utiles et attendez sa réponse avant de considérer le plan comme accepté. Si vos difficultés sont durables, la notification précise aussi les possibilités de demander une remise et les conditions applicables à votre situation."),
        ("Suivre la dette sans compter deux fois une retenue",
         "Notez pour chaque mouvement sa date, sa référence et la dette à laquelle il se rattache. Une aide de 200 € ramenée à 170 € après une retenue de 30 € donne 170 € de trésorerie sur ce versement. Si vous inscrivez 170 € en recette, ajouter encore 30 € en dépense minore votre budget de 30 €. Suivez séparément la dette restante et le loyer effectivement dû. Si le bailleur reçoit l’aide directement, demandez-lui le décompte actualisé avant d’ajuster votre paiement.")
     ]]
]

def register(blog):
    if any(p[0] == TAX for p in blog.POSTS):
        return
    blog.POSTS[:0] = POSTS
    for slug, kind in [(TAX, "doc"), (CAF, "building")]:
        blog.PUBLISHED[slug] = STAMP
        blog.SOURCE_CONSULTED[slug] = STAMP[:10]
        blog.ART[slug] = (slug, kind)
    blog.EXTRA_SOURCES[TAX] = [("DGFiP — Choisir le taux du foyer", OPTION)]
    blog.EXTRA_SOURCES[CAF] = [("CAF — Rectification et contestation après notification", DETTE)]
    blog.RELATED_POSTS[TAX] = [AVIS, BAISSE, IMPAYE]
    blog.RELATED_POSTS[CAF] = [COLOC, CAL, FSL]
    updates = {
        BAISSE: (TAX, "Deux bulletins à contrôler après une baisse d’activité",
                 "Dans un couple imposé en commun, la baisse du salaire d’un conjoint et le choix du partage des retenues sont deux questions distinctes. Si une base passe de 2 000 € à 1 600 € à taux inchangé de 4 %, la retenue passe déjà de 80 € à 64 €. Notez ces 16 € avant d’estimer l’effet d’un nouveau taux. Conservez le bulletin de l’autre conjoint pour mesurer le changement de trésorerie du foyer entier."),
        COLOC: (CAF, "Identifier le destinataire du paiement en colocation",
                "En reprenant le budget d’un colocataire qui doit 420 € et dont le bailleur reçoit 110 € d’aide, sa sortie de compte attendue est de 310 €. Si le bailleur ne reçoit finalement que 85 €, demandez le détail du décompte : l’écart de 25 € peut modifier la somme à verser. Rapprochez votre décompte individuel de votre dossier CAF avant d’attribuer cet écart à un autre colocataire."),
        CAL: (CAF, "Quand la somme créditée diffère de la somme attendue",
              "Une date de paiement vous aide à situer le mouvement. Pour en vérifier le montant, relevez le mois de droit, le bénéficiaire du virement et les retenues mentionnées par la caisse. Exemple : sur un droit de 230 €, une retenue de 35 € laisse 195 € versés. Si vous attendiez 230 €, comparez les 35 € avec la référence inscrite dans la rubrique des dettes avant de signaler un retard.")
    }
    for post in blog.POSTS:
        if post[0] in updates:
            target, heading, paragraph = updates[post[0]]
            post[-1].append((heading, paragraph))
            blog.REVISED[post[0]] = STAMP
            blog.RELATED_POSTS[post[0]] = [*blog.RELATED_POSTS.get(post[0], []), target]
