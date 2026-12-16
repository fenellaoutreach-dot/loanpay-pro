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


# Manual editorial batch — 16 December 2026.
MANUAL_16A = [
  [
    "cpf-reste-a-charge-150-euros-formation-budget-2026",
    "Finances personnelles",
    "CPF : calculer le reste à charge d’une formation en décembre 2026",
    "Participation de 150 €, droits disponibles, plafonds spécifiques et coûts annexes : préparez votre budget avant de vous inscrire.",
    "https://www.moncompteformation.gouv.fr/espace-public/une-participation-financiere-pourquoi-et-comment",
    "Mon Compte Formation — participation financière obligatoire",
    "budget-planner",
    [
      [
        "Pourquoi faut-il payer alors que le solde CPF est suffisant ?",
        "Le compte personnel de formation (CPF) n’est pas un portefeuille d’argent librement retirable. Il permet de financer certaines formations éligibles. Au 16 décembre 2026, la participation forfaitaire de droit commun est de 150 € pour les inscriptions concernées, même lorsque le compte présente un crédit supérieur au prix de la formation. Le montant effectivement mobilisé et le reste à payer sont calculés sur la plateforme officielle au moment de la commande. Il existe des exceptions ; les droits affichés dans l’espace personnel ne suffisent donc pas à prédire le coût final. Ce guide concerne le CPF en euros, notamment pour les salariés du privé."
      ],
      [
        "Trois devis pour le même budget",
        "Une certification fictive coûte 820 € et le titulaire dispose de 1 200 € de droits utilisables. Sans exonération ni plafond particulier, 670 € sont financés par le CPF et 150 € par le titulaire. Avec seulement 740 € disponibles, la participation reste 150 € : il ne suffit pas de calculer 820 moins 740, soit 80 €. Avec 500 € de droits mobilisables, le reste à payer atteint 320 €. Il ne faut pas ajouter encore 150 € à ces 320 €. Le forfait est déjà compris dans le manque de financement. Ces trois situations supposent une formation au-dessus du montant de la participation, sans autre financeur."
      ],
      [
        "Vérifier les plafonds propres à la formation",
        "Depuis février 2026, certaines actions font l’objet d’une limite de mobilisation des droits issus de l’alimentation annuelle du CPF. Pour une certification inscrite au Répertoire spécifique (hors CléA), la limite indiquée par Service Public est de 1 500 € ; pour un bilan de compétences, de 1 600 €. Certaines préparations au permis léger éligibles relèvent d’une limite de 900 €, avec leurs propres conditions d’accès. Ces plafonds ne sont pas une promesse de financement. Ainsi, une certification fictive à 2 100 € plafonnée à 1 500 € laisse potentiellement 600 € à financer, même si le compte indique 3 000 €. Un cofinancement autorisé peut changer le résultat. Examinez l’éligibilité et le devis détaillé avant tout paiement."
      ],
      [
        "Dans quels cas la participation peut-elle être évitée ou remboursée ?",
        "Vérifiez votre statut au moment de la demande. Les demandeurs d’emploi bénéficient notamment d’une exemption ; les abondements de l’employeur et l'utilisation de points du compte professionnel de prévention ou d'un abondement pour reconversion lié à une incapacité permanente d'au moins 10 % après accident du travail ou maladie professionnelle peuvent aussi ouvrir une exemption dans les conditions prévues. Le titulaire non exempté peut demander à son employeur ou à son OPCO une prise en charge du forfait, mais celle-ci n’est pas automatique. Un organisme de formation ne doit pas proposer de rembourser cette participation. Une promesse de remboursement en échange d’une inscription mérite donc une vérification particulière."
      ],
      [
        "Le vrai budget comprend aussi les déplacements",
        "Supposons que le reste pédagogique soit de 150 €, avec quatre journées sur site, un aller-retour de 18 € et un repas de 11 € par journée. Les dépenses annexes s’élèvent à 4 × (18 + 11), soit 116 €. Le besoin personnel total est alors de 266 €, hors éventuelles pertes de revenu ou frais de garde. Si un remboursement confirmé de 150 € arrive le mois suivant, il faut néanmoins avancer 266 € avant de pouvoir ramener le coût net à 116 €. Séparez donc le coût définitif de la trésorerie nécessaire le jour de l’inscription."
      ],
      [
        "Comparer deux formations sans regarder uniquement le montant CPF",
        "Une formation A laisse 150 € à payer et nécessite 160 € de déplacements. La formation B, à distance, laisse 240 € à payer et n’entraîne aucun déplacement. À contenus et certifications supposés comparables, les coûts personnels estimés sont 310 € et 240 €. Vérifiez cependant les heures de cours, les modalités d’évaluation, l’accompagnement et les conditions d’annulation. Ne considérez pas une formation moins coûteuse comme automatiquement meilleure : une certification inadéquate peut rendre l’économie sans intérêt."
      ],
      [
        "Derniers contrôles avant de valider",
        "Ouvrez directement Mon Compte Formation, vérifiez le nom de la certification, son statut, les dates, le tarif complet et les montants détaillés du financement. Conservez l’attestation d’inscription, les échanges sur l’abondement et les justificatifs de dépenses personnelles. Ne transmettez jamais vos identifiants à un interlocuteur prétendant sécuriser vos droits CPF. Pour une nouvelle inscription en 2027, consultez le montant applicable à ce moment-là plutôt que de reconduire automatiquement les 150 € de décembre 2026."
      ]
    ]
  ],
  [
    "vefa-appels-fonds-35-70-95-interets-intercalaires-budget",
    "Immobilier",
    "Achat sur plan en VEFA : appels de fonds, intérêts intercalaires et budget",
    "Calculez les paiements successifs, le dépôt à la réservation et le coût du crédit avant la remise des clés d’un logement neuf.",
    "https://www.service-public.gouv.fr/particuliers/vosdroits/F39743",
    "Service Public — vente en l’état futur d’achèvement",
    "mortgage-calculator",
    [
      [
        "Pourquoi le prix ne se paie pas en une seule fois",
        "En vente en l’état futur d’achèvement (VEFA), l’acheteur acquiert un logement avant qu’il ne soit terminé. Le promoteur organise les travaux et appelle le prix au fur et à mesure des étapes prévues à l’acte authentique. Le financement bancaire peut donc être utilisé progressivement. Le coût mensuel avant livraison n’est pas nécessairement celui de la mensualité après livraison. Demandez le calendrier des appels de fonds, la date prévisionnelle de remise des clés et les conditions précises de votre crédit avant de comparer deux logements."
      ],
      [
        "Calculer les limites cumulées pour un achat à 240 000 €",
        "À la fin des fondations, le plafond cumulé est de 35 % du prix, soit 84 000 €. À la mise hors d’eau, il passe à 70 %, soit 168 000 €. À la fin du chantier, 95 % correspondent à 228 000 €. Le solde est de 12 000 € à la remise du logement, sous réserve des conditions de conformité. Si les paiements atteignent ces maxima, les quatre flux successifs sont donc 84 000 €, 84 000 €, 60 000 € et 12 000 €. Le total reste 240 000 €, et non la somme des quatre montants cumulés. Entre ces étapes, le contrat peut détailler des appels intermédiaires compatibles avec les limites réglementaires."
      ],
      [
        "Réservation : le dépôt dépend de la date prévue de l’acte",
        "Le contrat de réservation peut prévoir un dépôt placé sur un compte séparé au nom de l’acquéreur ou chez un notaire. Le plafond est de 5 % pour un acte définitif prévu dans moins d’un an, de 2 % pour une signature prévue entre un et deux ans ; au-delà de deux ans, il n’y a pas de dépôt exigible selon la fiche officielle. Dans l’exemple à 240 000 €, cela donne 12 000 € ou 4 800 €. Ce dépôt n’est pas automatiquement une charge ajoutée au prix : vérifiez son imputation lors de la vente. Le délai de rétractation de dix jours et les conditions de restitution, notamment en cas de refus du prêt prévu par le contrat, doivent être examinés avec le notaire."
      ],
      [
        "Intérêts intercalaires : un exemple de déblocages progressifs",
        "Imaginons un prêt dont la banque a déjà débloqué 80 000 €, au taux nominal fictif de 3,6 % par an. Si le contrat ne prévoit pendant cette phase que le paiement des intérêts, le montant mensuel approximatif est de 80 000 × 0,036 / 12, soit 240 €, avant assurance. Après un deuxième déblocage de 70 000 €, les intérêts mensuels approximatifs deviennent 450 € sur 150 000 €. Sur trois mois au premier montant puis quatre mois au second, cela représente 2 520 €. Ce calcul simplifié ne tient pas compte des jours exacts, des frais ou de la capitalisation éventuelle. Certains contrats prévoient un amortissement progressif ou un différé total : demandez la simulation écrite correspondant à votre offre."
      ],
      [
        "Le danger budgétaire d’un chantier qui dure plus longtemps",
        "Un ménage règle encore 780 € de loyer et 450 € d’intérêts intercalaires, ainsi que 32 € d’assurance du prêt. Sa dépense de logement et de financement est de 1 262 € chaque mois avant même les charges courantes. Si le calendrier est décalé de trois mois sans nouveau déblocage, le besoin de trésorerie supplémentaire estimé atteint 3 786 €. Si le contrat différencie les intérêts payés et ceux ajoutés au capital, le coût économique peut être différent du débit bancaire. Préparez un scénario de retard de trois à six mois et vérifiez les clauses applicables à la livraison plutôt que de dépendre d’une date commerciale non confirmée."
      ],
      [
        "Remise des clés : le solde et les réserves",
        "Le paiement des 5 % restants intervient à la livraison en l’absence de défaut de conformité faisant l’objet de réserves. Lorsque des défauts de conformité ou des malfaçons sont relevés et inscrits au procès-verbal, les conditions légales permettent de consigner le solde ; il ne s’agit pas de conserver librement l’argent sur son compte. Sur un prix de 240 000 €, il peut s’agir de 12 000 €. Demandez au notaire comment documenter les réserves, choisir le dépositaire et libérer les fonds après résolution. Conservez les preuves de paiement et les documents de livraison."
      ],
      [
        "Préparer un échéancier de trésorerie jusqu’au premier mois habité",
        "Pour chaque appel, notez la date, le pourcentage cumulé, le montant déjà versé, votre apport mobilisé et la part du prêt débloquée. Ajoutez les frais d’acquisition chiffrés par le notaire, l’assurance, le loyer actuel, les intérêts, les équipements non compris et les dépenses de déménagement. Les frais d’acquisition d’un logement neuf sont distincts du prix, même lorsqu’ils sont réduits. Comparez ensuite le dernier mois de construction avec le premier mois de remboursement complet du crédit, charges de copropriété incluses. Vérifiez que le contrat contient les garanties d’achèvement ou de remboursement requises et consultez une ADIL ou votre notaire en cas d’incertitude."
      ]
    ]
  ],
  [
    "vinted-leboncoin-dac7-30-ventes-2000-euros-impots",
    "Fiscalité",
    "Vinted, Leboncoin et impôts : faut-il déclarer 30 ventes ou 2 000 € ?",
    "Comprenez les seuils DAC7, distinguez la revente de biens personnels d’une activité commerciale et vérifiez le relevé annuel.",
    "https://www.impots.gouv.fr/revenus-de-plateformes-collaboratives-0",
    "DGFiP — obligations déclaratives des plateformes",
    "budget-planner",
    [
      [
        "Le seuil de transmission n’est pas un seuil d’imposition",
        "Les opérateurs concernés par le dispositif de déclaration des plateformes transmettent certaines informations à l’administration fiscale. Pour la vente de biens, la dérogation de transmission s’applique lorsque le montant annuel sur la plateforme est au plus de 2 000 € et que le nombre d’opérations reste inférieur à 30. Dès que l’une des limites est franchie — 30 ventes ou davantage, ou plus de 2 000 € — la plateforme doit transmettre les données dans les conditions prévues. Ce signal administratif ne rend pas, à lui seul, les encaissements imposables. Pour déterminer votre impôt, il faut examiner la nature exacte des ventes."
      ],
      [
        "Quatre cas pour comprendre les deux limites",
        "Un vendeur réalise 29 ventes pour exactement 2 000 € : les deux conditions de la dispense sont remplies. Avec 30 ventes pour 300 €, la limite de nombre est atteinte et la dispense ne joue plus. Avec 12 ventes pour 2 100 €, c’est la limite de montant qui est dépassée. Avec 45 ventes pour 2 800 €, les deux critères sont franchis. Ces situations concernent uniquement la transmission par une plateforme ; elles ne constituent pas quatre calculs d’impôt. En particulier, réduire artificiellement le nombre d’annonces ou répartir des achats destinés à la revente entre plateformes ne transforme pas une activité commerciale en vente personnelle non imposable."
      ],
      [
        "Vendre les vêtements de sa famille",
        "Une personne a acheté au fil du temps des habits pour son propre usage et celui de ses enfants. Elle revend 38 pièces devenues trop petites pour une recette totale de 570 €. Bien que le nombre d’opérations puisse déclencher une déclaration de la plateforme, la vente de biens personnels ordinaires dont elle se sépare n’est en général pas soumise à l’impôt sur le revenu. Des justificatifs d’achat, les annonces et des photos cohérentes de biens utilisés peuvent aider à expliquer les opérations si une question est posée. Il ne s’agit pas de déclarer les sommes comme un salaire simplement parce qu’elles sont remontées."
      ],
      [
        "Acheter ou fabriquer pour revendre : changer de raisonnement",
        "Imaginons un vendeur qui achète régulièrement des lots de produits afin de les revendre. Il encaisse 1 450 €, pour 900 € de marchandises, 80 € de frais de vente et 50 € d’emballage. Son écart économique avant fiscalité et autres coûts est de 420 €. Parce que les articles ont été acquis avec l’intention de les revendre, ces revenus doivent être examinés selon le régime des activités commerciales, même si le montant est inférieur à 2 000 €. L’écart économique de 420 € n’est pas automatiquement la base imposable : les régimes de déclaration et de déduction diffèrent. Vérifiez les obligations professionnelles et sociales applicables."
      ],
      [
        "Les exceptions pour les objets de valeur",
        "La vente occasionnelle d’un objet personnel n’est pas toujours exonérée. Les métaux précieux, les bijoux, les œuvres d’art, objets d’antiquité ou de collection et certains autres biens de valeur répondent à des régimes distincts. Un prix de cession dépassant 5 000 € peut entraîner une obligation propre à la catégorie du bien ; les meubles meublants, appareils ménagers et automobiles bénéficient d’exceptions dans le régime des biens meubles ordinaires. Ne confondez pas le prix d’une cession individuelle, le total annuel enregistré par un opérateur et une éventuelle plus-value. Avant de vendre un objet précieux, demandez au service fiscal la catégorie et les formalités applicables."
      ],
      [
        "Rapprocher les ventes et les virements avant la déclaration",
        "Téléchargez le récapitulatif annuel que l’opérateur concerné doit vous adresser avant le 31 janvier. Préparez un tableau par plateforme : date, article, motif de la vente, montant de l’opération, frais, annulation ou remboursement, somme réellement perçue. Si 680 € de montants de vente aboutissent à 628 € crédités après 52 € de frais hypothétiques, vous devez pouvoir expliquer l’écart. Le relevé bancaire peut aussi contenir un virement regroupant plusieurs transactions. Comparez les éléments préremplis de votre déclaration avec les justificatifs, sans les reproduire aveuglément sous une rubrique de revenu imposable."
      ],
      [
        "FAQ : plusieurs plateformes, objets personnels et année fiscale",
        "Le relevé de chaque plateforme répond à ses propres opérations, mais la fiscalité s’apprécie selon l’ensemble de votre situation. Pour un mélange de vêtements personnels et de biens acquis pour revente, séparez ces ventes dès l’origine. Si un remboursement intervient au changement d’année ou si le relevé contient une erreur, demandez une rectification à l’opérateur et conservez sa réponse. Les règles de transmission et de déclaration peuvent évoluer : vérifiez les consignes de la campagne fiscale 2027 pour les opérations de 2026. En cas de doute sur une série de ventes, utilisez la messagerie sécurisée d’impots.gouv.fr."
      ]
    ]
  ],
  [
    "cheques-cadeaux-noel-cse-2026-plafond-200-euros-cotisations",
    "Entreprises",
    "Chèques cadeaux de Noël 2026 : plafond de 200 €, enfants et cotisations",
    "Vérifiez les conditions Urssaf des bons d’achat du CSE, les cumuls par événement et le montant à prévoir dans le budget des fêtes.",
    "https://www.urssaf.fr/files/live/sites/urssaffr/files/outils-documentation/guides/Guide-CSE.pdf",
    "Urssaf — guide pratique CSE 2026",
    "budget-planner",
    [
      [
        "Le montant de 200 € représente un seuil social",
        "En décembre 2026, le montant de référence indiqué par l’Urssaf pour les cadeaux et bons d’achat attribués aux salariés est de 200 €, soit 5 % du plafond mensuel de la Sécurité sociale. Il intervient dans une tolérance d’exonération de cotisations et contributions sociales. Ce n’est ni une prime obligatoire, ni une somme que chaque salarié peut réclamer, ni un plafond universel d’exonération fiscale. Le comité social et économique (CSE), ou l’employeur dans certaines configurations, détermine les attributions selon les règles et critères applicables. Le régime de paie doit être vérifié au regard des circonstances."
      ],
      [
        "Commencer par additionner les avantages de l’année",
        "Supposons qu’un salarié ait reçu un bon de 80 € en juin et un bon de Noël de 120 € en décembre. La somme atteint 200 €. Le seuil annuel de la tolérance générale n’est pas dépassé dans cet exemple. Si le total est supérieur à 200 €, il faut examiner chaque attribution : son lien avec un événement admis, son utilisation et le montant selon les usages. Dépasser le seuil annuel ne signifie donc pas immédiatement que tous les bons sont soumis. Mais rester dans les limites par événement ne suffit pas non plus si l’utilisation prévue ne correspond pas à l’événement."
      ],
      [
        "Noël des salariés et Noël des enfants : calculer séparément",
        "Pour Noël, le guide Urssaf prévoit un seuil propre au salarié et un seuil pour chaque enfant jusqu’à 16 ans révolus pendant l’année civile. Imaginons 180 € pour le salarié et 100 € pour chacun de ses deux enfants éligibles. Le total distribué est de 380 € ; chaque montant pris pour la personne concernée reste sous 200 €. Sous réserve que les bons répondent également aux autres conditions, cette situation peut relever de la tolérance d’exonération. Un enfant qui n’entre pas dans la limite d’âge ne bénéficie pas automatiquement d’un seuil supplémentaire. Demandez au CSE comment l’attribution et l’âge ont été documentés."
      ],
      [
        "Un bon et un cadeau pour le même événement se cumulent",
        "Un salarié reçoit pour son Noël un bon de 180 € et un cadeau en nature valorisé à 35 €. Pour vérifier le plafond de cet événement, il faut retenir 215 €. Si l’exonération ne peut pas s’appliquer au titre des règles prévues, ce n’est pas seulement l’excédent de 15 € qui est soumis aux cotisations : le montant global doit être examiné. Pour l'employeur, une provision calculée uniquement sur les 15 € sous-estimerait le risque social. Les cas particuliers, notamment certains chèques culture, doivent être examinés séparément et non traités par défaut comme des bons d’achat ordinaires."
      ],
      [
        "Quels achats peut-on régler avec le bon ?",
        "Lorsque le contrôle par événement est nécessaire, la destination du bon doit correspondre à l’événement. Une liste d’enseignes ou de rayons permet de définir les achats autorisés ; les achats de carburant et les produits alimentaires courants ne répondent en principe pas à cette condition. Vérifiez donc les enseignes, le type de marchandises, la durée de validité et les conditions d’utilisation partielle. Un bon de 140 € utilisé sur 100 € de cadeaux doit encore avoir une valeur de 40 € seulement si l’émetteur prévoit l’utilisation fractionnée. Une carte expirée ou non utilisable pour le besoin prévu n’équivaut pas à 140 € en espèces."
      ],
      [
        "Préparer le budget de fêtes sans confondre les bons et l’argent",
        "Pour un foyer qui prévoit 320 € de cadeaux, dont 180 € peuvent être réglés dans des enseignes acceptées par le bon, il reste 140 € à financer en argent. Si le foyer prévoit aussi 160 € de repas et de déplacements non couverts par le bon, le besoin en argent atteint 300 €. Le bon réduit les achats éligibles mais ne crédite pas le compte bancaire. Dans le planificateur, inscrivez distinctement les dépenses couvertes, les remboursements éventuels et les dépenses que vous devez encore payer. Évitez de dépasser le budget uniquement pour épuiser une carte."
      ],
      [
        "Contrôles à réaliser avant les distributions de décembre",
        "Le CSE ou le service de paie doit conserver le détail de la valeur de chaque prestation, de la date d’attribution, de l’événement et des bénéficiaires, ainsi que les restrictions du titre. Faites vérifier les critères de distribution, le cumul annuel et les limites adaptées aux enfants concernés. Le salarié peut contrôler les modalités d’utilisation auprès du fournisseur du bon et demander des explications en cas de traitement différent annoncé sur la paie. Pour les bons attribués en 2027, attendez le plafond applicable à cette année : le seuil de 200 € est celui retenu pour 2026."
      ]
    ]
  ],
  [
    "succession-dettes-accepter-actif-net-renoncer-inventaire",
    "Finances personnelles",
    "Succession avec des dettes : accepter à concurrence de l’actif net ou renoncer ?",
    "Comparez les trois options successorales, le délai de décision, l’inventaire et les risques pour votre patrimoine personnel.",
    "https://www.service-public.gouv.fr/particuliers/vosdroits/F1199",
    "Service Public — option successorale",
    "net-worth-calculator",
    [
      [
        "Trois options et trois conséquences différentes",
        "Lorsqu’une succession s’ouvre, un héritier peut accepter purement et simplement, avec une responsabilité des dettes successorales pouvant dépasser la valeur des biens reçus, limiter sa responsabilité au moyen d’une acceptation à concurrence de l’actif net, ou renoncer. La première option peut engager son patrimoine propre lorsque les sommes dues excèdent les biens reçus, sous réserve des règles et recours applicables. La deuxième repose sur une procédure formelle qui maintient une séparation des patrimoines. La renonciation écarte en principe la qualité d’héritier, sans faire disparaître toutes les obligations éventuelles qui existent indépendamment de cette qualité. Le calcul présenté ici ne tient pas lieu de conseil notarial."
      ],
      [
        "Cas d’une succession déficitaire : 70 000 € de biens, 95 000 € de dettes",
        "Imaginons un seul héritier majeur dont le défunt possède 12 000 € sur des comptes, un véhicule évalué à 8 000 € et un autre bien estimé à 50 000 €. Les biens totalisent 70 000 €. Les dettes confirmées totalisent 95 000 €. Le solde brut estimé est de moins 25 000 €, avant les autres frais, garanties et certains éléments à vérifier. En cas d’acceptation pure et simple, cette différence illustre une exposition possible du patrimoine propre. Si une acceptation à concurrence de l’actif net est valablement accomplie, le règlement des dettes successorales se limite en principe à la valeur des biens transmis. La renonciation peut empêcher tout bénéfice des biens. Des cohéritiers, dettes contestées ou engagements personnels rendent la situation plus complexe."
      ],
      [
        "Faire un inventaire avant de confondre valeur et liquidité",
        "Un logement évalué à 60 000 € n’est pas équivalent à 60 000 € disponibles immédiatement en banque. Le prix de cession peut changer, et le règlement de dettes peut exiger des démarches et délais. Rassemblez les soldes datés, contrats de prêt, échéanciers, factures, avis fiscaux, garanties, titres de propriété et éventuelles créances du défunt. Une dette présumée doit être séparée des dettes confirmées et des montants contestés. Dans l’exemple précédent, si une dette supplémentaire de 5 000 € est découverte, le déficit apparent atteint 30 000 €. Une assurance de prêt pouvant régler une dette doit être vérifiée avant de réduire le passif."
      ],
      [
        "Le calendrier de l’option successorale",
        "Durant les quatre premiers mois suivant l’ouverture de la succession, personne ne peut imposer le choix. Après ce délai, certaines personnes, comme un créancier ou un cohéritier, peuvent contraindre l’héritier à se prononcer. La réception d’un acte de sommation ouvre normalement un délai de deux mois pour décider ou solliciter un délai supplémentaire auprès du juge. L’absence de réponse peut alors conduire à une acceptation pure et simple. Si aucune sommation n’intervient, le délai général maximal est de dix ans, sous réserve des exceptions légales. Ces délais ne se confondent pas avec le calendrier de déclaration fiscale d’une succession ou de règlement des obsèques."
      ],
      [
        "Accepter sous réserve de l’actif net : une procédure à respecter",
        "Pour une succession récente en France, déposez la déclaration d’acceptation à concurrence de l’actif net auprès du greffe compétent ou d’un notaire, selon les modalités officielles. La déclaration doit être publiée et un inventaire établi par un professionnel habilité. En principe, le dépôt de cet inventaire doit intervenir dans les deux mois qui suivent la déclaration, sauf prolongation accordée. L’omission de ce dépôt dans le délai peut entraîner une acceptation pure et simple. À partir de la publicité de la déclaration, les créanciers disposent de quinze mois pour notifier leurs créances selon la procédure prévue. Faites préciser les formalités de publicité et frais par le professionnel chargé du dossier."
      ],
      [
        "Éviter une acceptation tacite avant d’avoir décidé",
        "La vente d’un bien appartenant à la succession peut constituer un acte d’acceptation tacite. Au contraire, certains actes conservatoires restent possibles sans prendre la qualité d’héritier acceptant. La distinction dépend des circonstances. Avant de vendre le véhicule du défunt, répartir l’argent entre proches ou utiliser un bien comme s’il vous appartenait, demandez au notaire si cet acte vous engage. Une acceptation pure et simple est normalement définitive. Une acceptation à concurrence de l’actif net ne permet plus de renoncer ; elle peut toutefois être convertie en acceptation pure et simple dans les conditions légales."
      ],
      [
        "Renoncer : examiner aussi les héritiers suivants et les obsèques",
        "La renonciation doit être formalisée auprès du tribunal compétent ou d’un notaire selon les règles applicables. Elle peut faire venir d’autres héritiers, notamment des descendants, et des règles particulières protègent les mineurs. Un renonçant peut aussi être concerné par certains frais funéraires en vertu d’obligations familiales propres. N’inscrivez pas zéro dépense dans votre budget avant d’avoir vérifié ces éléments. Prenez rendez-vous avec un notaire pour examiner l’actif, les dettes, vos propres engagements et les conséquences sur la famille. Conservez les dates de réception et de dépôt des documents, y compris si vous renoncez."
      ]
    ]
  ]
]
MANUAL_16A_LINKS = [["budget-premier-salaire-mois-incomplet-installation","conge-sans-solde-budget-trois-mois-salaire-reprise"],["offre-credit-immobilier-delai-reflexion-calendrier-signature","frais-acquisition-notaire-budget-apport-departement","pret-relais-immobilier-vente-retard-prix-baisse-calcul"],["budget-achat-occasion-prix-reparation-garantie-cout","micro-entreprise-activite-mixte-vente-services-declarations"],["cheques-vacances-participation-employeur-budget-validite","prime-partage-valeur-ppv-2026-2027-brut-net-impot"],["declaration-succession-six-mois-budget-droits-liquidites","deces-compte-bancaire-depenses-succession-budget"]]
MANUAL_16A_EXTRA = [[["Service Public — prise en charge et plafonds CPF","https://www.service-public.gouv.fr/particuliers/vosdroits/F10705"],["Mon Compte Formation — remboursement de la participation","https://www.moncompteformation.gouv.fr/espace-public/je-veux-demander-un-remboursement-de-ma-participation-financiere-obligatoire"]],[["Service Public — contrat de réservation","https://www.service-public.gouv.fr/particuliers/vosdroits/F2963"]],[["DGFiP — fiscalité de l’économie collaborative","https://www.impots.gouv.fr/particulier/questions/comment-declarer-mes-revenus-issus-de-leconomie-collaborative"],["DGFiP — fiche de vente de biens","https://www.impots.gouv.fr/sites/default/files/media/1_metier/1_particulier/EV/1_declarer/141_autres_revenus/eco-collabo-fiscal-vente-biens.pdf"]],[["Urssaf — conditions des prestations du CSE","https://www.urssaf.fr/accueil/employeur/gerer-entreprise/comite-social-et-economique/prestations-cse-exo-conditions.html"]],[["Service Public — formulaire et notice d’acceptation","https://www.service-public.gouv.fr/simulateur/calcul/15455"]]]
MANUAL_16A_VISUALS = [["cpf-decembre-2026","Formation fictive de 820 € : 670 € financés par le CPF et 150 € à payer."],["vefa-appels","VEFA de 240 000 € : paiements cumulés maximaux de 84 000 €, 168 000 €, 228 000 €, puis 240 000 € à la livraison."],["dac7-seuils","Ventes sur une plateforme : dispense de transmission si moins de 30 ventes et au plus 2 000 € sur l’année ; transmission et imposition sont distinctes."],["noel-cse-2026","Noël 2026 : seuil social de 200 € pour le salarié et pour chaque enfant éligible, sous conditions."],["succession-inventaire","Succession fictive : actifs de 70 000 € et dettes de 95 000 €, déficit de 25 000 €."]]
MANUAL_16A_DATE = "2026-12-16T09:27:26Z"
_prev16a = register

def register(blog):
    _prev16a(blog)
    import floy_blog_images
    existing = {post[0] for post in blog.POSTS}
    wanted = {post[0] for post in MANUAL_16A}
    if wanted <= existing:
        return
    if wanted & existing:
        raise ValueError("Partial duplicate in manual 16A")
    for i, post in reversed(list(enumerate(MANUAL_16A))):
        slug = post[0]
        visual, alt = MANUAL_16A_VISUALS[i]
        blog.POSTS.insert(0, post)
        blog.PUBLISHED[slug] = MANUAL_16A_DATE
        blog.SOURCE_CONSULTED[slug] = MANUAL_16A_DATE[:10]
        blog.ART[slug] = (post[2], "chart")
        blog.RELATED_POSTS[slug] = MANUAL_16A_LINKS[i]
        blog.EXTRA_SOURCES[slug] = MANUAL_16A_EXTRA[i]
        floy_blog_images.PHOTOS[visual] = alt
        floy_blog_images.NEWS_PHOTOS[slug] = visual
        for related in MANUAL_16A_LINKS[i][:1]:
            old = blog.RELATED_POSTS.get(related, [])
            if slug not in old:
                blog.RELATED_POSTS[related] = [slug, *old]
