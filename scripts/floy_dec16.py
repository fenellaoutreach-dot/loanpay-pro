"""Floy SEO day 09/30 | 2026-12-16."""
NEWS = "allemagne-indice-zew-decembre-2026-anticipations"
TAX = "revenu-exceptionnel-quotient-quatre-comparer-impot"
MOVE = "prime-demenagement-caf-msa-justificatifs-plafond"
EXIT = "prime-depart-volontaire-retraite-anciennete-salaire-calcul"
DED = "deduction-reduction-credit-impot-exemple-difference-remboursement"
FSL = "fsl-aide-logement-depot-garantie-loyer-impaye"
RENT = "preavis-location-demenagement-double-loyer-calcul"
INS = "assurance-habitation-demenagement-deux-logements"
JAPAN = "japon-tankan-decembre-2026-confiance-industrie"
CHINA = "chine-ventes-detail-production-industrielle-novembre-2026"
DATE = "2026-12-16T07:01:20Z"

TOOL = ("Comparer l’impôt au barème avec et sans quotient de quatre", [
    ("A · Impôt au barème sur le revenu ordinaire (€)",2000),
    ("B · Impôt au barème avec un quart du supplément net imposable (€)",2450),
    ("C · Impôt au barème avec tout le supplément net imposable (€)",4300)],
    """if(b<a||c<b)return 'Vérifiez les saisies : A ≤ B ≤ C pour des bases croissantes et un même foyer.';
    const total=a+4*(b-a),difference=c-total;
    return 'Avec quotient : '+eur(total)+' · Sans quotient : '+eur(c)+' · Écart (sans moins avec) : '+eur(difference);""",
    "Trois impôts au barème comparables, avant décote, réductions et crédits. Utilisez le même millésime, les mêmes parts et un revenu exceptionnel éligible au coefficient quatre. Un écart positif indique un impôt au barème inférieur avec quotient.")

POSTS = [
    [NEWS,"Actualités financières","Allemagne : l’indicateur ZEW des anticipations recule de 35,6 à 24 points",
     "L’enquête publiée le 15 décembre distingue le regard des experts sur les prochains mois et leur appréciation de la situation actuelle.",
     "https://www.zew.de/en/press/latest-press-releases/indicator-of-economic-sentiment-experiences-year-end-decline","ZEW — Enquête de décembre 2026","business-risk-assessment",[
     ("Les attentes se replient, le solde reste positif","Le ZEW a publié le 15 décembre son enquête de décembre auprès d’experts des marchés financiers. Pour l’Allemagne, l’indicateur des anticipations passe de +35,6 points en novembre à +24,0 en décembre. La baisse de 11,6 points traduit un optimisme moins répandu. Un solde positif signifie que les réponses favorables restent plus nombreuses que les défavorables."),
     ("La situation présente recueille un jugement différent","L’indicateur allemand de situation actuelle s’établit à −38,1 points, après −33,2 en novembre. Les deux questions peuvent donc recevoir des réponses de signes opposés : une personne interrogée peut juger la situation actuelle mauvaise tout en attendant une amélioration. Soustraire les deux soldes ne donne pas un taux de croissance attendu."),
     ("Pourquoi la publication a surpris","Le consensus recueilli par Reuters avant la publication s’établissait à +30,8 points pour les anticipations allemandes. Le résultat lui est inférieur de 6,8 points. Ce chiffre mesure la surprise par rapport à une prévision. La baisse de 11,6 points, elle, compare deux observations successives. Pour la zone euro, le ZEW publie un solde d’anticipations distinct, à +21,6 points."),
     ("Un repère pour un fournisseur français","Prenons une PME française dont deux distributeurs allemands ont signé des commandes pour 80 000 €. Retrancher 11,6 % de ce carnet sur la seule base du ZEW ferait disparaître fictivement 9 280 € de ventes. Les contrats signés, les options encore révocables et les nouveaux appels d’offres doivent être suivis séparément. L’enquête peut éclairer les questions à poser aux distributeurs sur leurs intentions, sans modifier les commandes déjà confirmées."),
     ("Ce qui permettra de vérifier le signal","Les prochaines statistiques de production et de commandes porteront sur des quantités ou des transactions observées. Elles permettront d’examiner si le repli du sentiment s’accompagne d’un ralentissement de l’activité. L’indicateur publié mardi ne constitue en lui-même ni une prévision chiffrée de PIB ni une décision de politique monétaire.")]],
    [TAX,"Fiscalité","Revenu exceptionnel : comparer le quotient de quatre à l’imposition ordinaire",
     "Trois calculs au même barème permettent d’isoler l’effet du quotient. Un comparateur et une feuille Excel vous aident à vérifier les montants.",
     "https://www.impots.gouv.fr/particulier/revenu-exceptionnel-ou-differe","DGFiP — Revenus exceptionnels et différés","impot-revenu-france",[
     ("Identifier d’abord la somme éligible","Une rentrée inhabituelle sur le compte ne suffit pas. Vérifiez si le revenu est exceptionnel par sa nature et si son montant dépasse, lorsque cette condition s’applique, la moyenne des revenus nets imposables des trois années précédentes. Certains revenus, dont la fraction imposable de certaines indemnités de départ à la retraite, bénéficient de règles particulières. Isolez la fraction effectivement imposable avant de préparer les simulations."),
     ("Préparer trois montants comparables","Conservez le même foyer fiscal, la même année et le même nombre de parts. Dans A, retenez l’impôt au barème sur le revenu ordinaire. Dans B, ajoutez à cette base un quart du revenu exceptionnel net imposable. Dans C, ajoutez la totalité. Par exemple, pour 12 000 € de supplément net, les ajouts sont respectivement de 0 €, 3 000 € et 12 000 €. Reportez dans l’outil les impôts correspondants, et non ces trois ajouts. Écartez le prélèvement à la source déjà payé et les avantages fiscaux pour cette comparaison du seul barème."),
     ("Multiplier uniquement le supplément d’impôt","Avec trois impôts fictifs de 2 000 €, 2 450 € et 4 300 €, le supplément associé à un quart du revenu est de 450 €. L’impôt au barème avec quotient atteint 2 000 € + 4 × 450 €, soit 3 800 €. L’écart avec l’imposition ordinaire est de 500 €. Multiplier les 2 450 € par quatre compterait quatre fois l’impôt attaché au revenu habituel."),
     ("Dans quels cas l’écart peut-il être nul ?","Si les quatre quarts sont soumis au même taux marginal, lisser le supplément peut laisser l’impôt au barème identique. Par exemple A = 1 000 €, B = 1 150 € et C = 1 600 € donnent 1 600 € dans les deux scénarios. Si vos montants proviennent de résultats nets après crédits ou décote, revenez aux lignes comparables du calcul. Les arrondis peuvent aussi produire de petits écarts."),
     ("Demander le quotient sans déclarer deux fois le revenu","La DGFiP indique la case 0XX de la 2042 C : précisez la nature et le détail du revenu concerné et vérifiez qu’il ne reste pas également dans les revenus ordinaires. Conservez le justificatif, le détail de la fraction imposable et la copie des simulations. Le quotient modifie le calcul de l’impôt de l’année. Les revenus différés relevant de plusieurs échéances suivent une autre règle de coefficient : le comparateur de quatre ne leur est pas destiné.")]],
    [MOVE,"Logement","Prime de déménagement Caf ou MSA : quelles factures garder et combien demander ?",
     "Vérifiez les dates, le droit à l’aide au logement et les frais justifiés avant d’appliquer le plafond correspondant à votre famille.",
     "https://www.service-public.gouv.fr/particuliers/vosdroits/F2008","Service Public — Prime de déménagement","budget-planner",[
     ("Vérifier les trois conditions ensemble","Il faut au moins trois enfants à charge, nés ou à naître, et ouvrir droit à l’APL ou à l’ALF pour le nouveau logement. La date du déménagement doit se situer entre le premier jour du mois civil qui suit la fin du troisième mois de grossesse et le dernier jour du mois précédant le deuxième anniversaire du dernier enfant. Avant d’engager la dépense, rapprochez la date réelle du déménagement de ces bornes et vérifiez le droit pour la nouvelle adresse."),
     ("Justifier un déménagement sans entreprise","Gardez le contrat et la facture acquittée de location du véhicule, les justificatifs de carburant et de péage correspondant au trajet. Classez-les par date avec une courte indication du déplacement. Pour une entreprise de déménagement, conservez la facture payée indiquant les adresses et la date. Un devis renseigne sur le coût prévu ; la caisse a besoin des dépenses effectivement engagées."),
     ("Le plafond ne devient pas un forfait automatique","Au barème du 1er avril 2026, le plafond est de 1 147,58 € pour trois enfants et de 1 243,21 € pour quatre. Avec trois enfants, une location de 390 €, 86 € de carburant et 24 € de péages représentent 500 € de dépenses. Si elles sont toutes retenues et qu’aucune autre aide ne les finance, la base atteint 500 €. À l’inverse, pour 1 300 € de frais admis, le plafond de trois enfants laisse au moins 152,42 € à la charge de la famille."),
     ("Déclarer séparément les autres financements","Si votre employeur ou un autre organisme prend en charge une partie du déménagement, conservez l’attestation précisant son montant et signalez-la à la caisse. Séparez aussi le dépôt de garantie, le premier loyer et l’achat de mobilier des dépenses de transport. Ils pèsent sur la trésorerie de l’installation mais les ajouter aux factures du déménagement fausserait votre demande."),
     ("Déposer au bon endroit et anticiper la trésorerie","Dans les six mois suivant le déménagement, transmettez le formulaire de demande et les pièces à la Caf du nouveau lieu de résidence ou à la MSA si vous relevez du régime agricole. Conservez une preuve du dépôt et la liste des pièces. Dans votre budget, inscrivez le paiement du loueur à sa date réelle et suivez la prime comme somme demandée jusqu’à la décision et au versement.")]]
]

def register(blog):
    if any(p[0] == NEWS for p in blog.POSTS):
        return
    blog.POSTS[:0] = POSTS
    for slug,kind in [(NEWS,"chart"),(TAX,"doc"),(MOVE,"building")]:
        blog.PUBLISHED[slug] = DATE
        blog.SOURCE_CONSULTED[slug] = DATE[:10]
        blog.ART[slug] = (slug,kind)
    blog.EXTRA_SOURCES[NEWS] = [("Reuters — Résultat et consensus du 15 décembre","https://www.reuters.com/business/retail-consumer/german-investor-morale-falls-more-than-expected-december-zew-finds-2026-12-15/")]
    blog.EXTRA_SOURCES[TAX] = [("DGFiP — Indemnités de départ et calcul du quotient","https://www.impots.gouv.fr/particulier/questions/afin-deviter-une-imposition-importante-puis-je-beneficier-du-systeme-de")]
    blog.EXTRA_SOURCES[MOVE] = [("Caf — Barème de la prime","https://www.caf.fr/professionnels/offres-et-services/accompagnement-des-allocataires/bareme-prime-de-demenagement")]
    blog.RELATED_POSTS.update({NEWS:[JAPAN,CHINA],TAX:[EXIT,DED],MOVE:[FSL,RENT,INS]})
    changes = {
        EXIT:(TAX,"Reprendre seulement la fraction imposable dans une comparaison","Sur une indemnité dont l’employeur distingue plusieurs composantes, reportez dans un tableau le brut, les éléments exonérés et la somme retenue pour l’impôt. Pour un supplément net imposable de 8 000 € éligible au quotient de quatre, testez l’ajout intermédiaire de 2 000 € à la base ordinaire. Conservez l’indemnité totale sur une ligne distincte pour contrôler le solde de tout compte."),
        RENT:(MOVE,"Isoler les frais du camion dans le budget de changement de logement","Une famille peut devoir 420 € de loyer au titre du chevauchement et 500 € de transport le même mois. Le besoin de trésorerie atteint alors 920 €. Pour préparer une demande de prime de déménagement, gardez la facture du camion et les justificatifs de trajet dans un dossier distinct : le chevauchement des loyers ne fait pas partie de ces 500 €."),
        JAPAN:(NEWS,"Comparer deux enquêtes sans additionner leurs scores","Le Tankan interroge des entreprises japonaises. Le ZEW allemand recueille le point de vue d’experts financiers. Avant de rapprocher deux soldes, notez le pays, la population interrogée et la question posée. Un écart entre les deux valeurs ne mesure pas une différence de croissance entre les deux pays.")
    }
    for post in blog.POSTS:
        if post[0] in changes:
            target,title,paragraph = changes[post[0]]
            post[-1].append((title,paragraph))
            blog.REVISED[post[0]] = DATE
            blog.RELATED_POSTS[post[0]] = [target,*blog.RELATED_POSTS.get(post[0],[])]
