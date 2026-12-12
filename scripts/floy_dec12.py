"""French household guides and UK output release, 12 December 2026."""
GDP = "pib-royaume-uni-octobre-2026-croissance-ons"
LOAN = "retractation-pret-personnel-fonds-deja-verses"
SCHOOL = "reduction-impot-scolarite-college-lycee-superieur"
REV = "credit-renouvelable-resiliation-cout-capital-restant"
EARLY = "credit-consommation-remboursement-anticipe-economies"
SCHOLAR = "bourse-lycee-2026-2027-budget-trimestriel"
AVIS = "avis-impot-verifier"
CARE = "credit-impot-garde-enfant-creche-assistante-maternelle"
FED = "fed-hausse-taux-decembre-2026-dollar-credit"
FX = "paiement-carte-etranger-frais-change-dcc-calcul"
STAMP = "2026-12-12T07:01:00Z"
ONS = "https://www.ons.gov.uk/economy/grossdomesticproductgdp/bulletins/gdpmonthlyestimateuk/october2026"
LAW = "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069565/LEGISCTA000032221969/2026-11-20/"
TAX = "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006303194/"
POSTS = [
    [GDP, "Actualités financières", "Royaume-Uni : le PIB stagne en octobre, malgré une hausse de 0,6 % sur trois mois",
     "L’ONS a publié le 11 décembre son estimation d’octobre 2026. Le repli mensuel des services a compensé les gains de la production et de la construction.",
     ONS, "Office for National Statistics — Bulletin du 11 décembre 2026", "currency-converter", [
        ("L’activité britannique marque une pause en octobre",
         "Le PIB réel du Royaume-Uni est resté stable entre septembre et octobre 2026, selon l’estimation publiée vendredi 11 décembre par l’Office for National Statistics. L’économie avait progressé de 0,2 % en septembre après un mois d’août stable. Les économistes interrogés par Reuters attendaient pour la plupart une hausse de 0,1 % en octobre. Cet écart de 0,1 point mesure la surprise par rapport au sondage, distincte de la croissance elle-même."),
        ("Deux périodes d’observation, deux chiffres compatibles",
         "Le chiffre de 0,6 % compare l’activité moyenne d’août à octobre à celle de mai à juillet. Le chiffre de 0,0 % compare uniquement octobre à septembre. Une économie qui monte d’une marche en septembre peut rester sur cette marche en octobre tout en dépassant encore la moyenne du début de l’été. L’estimation sur trois mois publiée pour la période se terminant en septembre était de 0,7 %. Les deux fenêtres mobiles ont deux mois en commun."),
        ("Des évolutions sectorielles opposées",
         "En octobre, les services reculent de 0,1 %, tandis que la production augmente de 0,3 % et la construction de 0,7 %. Additionner ces trois taux donnerait une image trompeuse : chaque secteur représente une part différente de l’activité. Le détail des services publié séparément par l’ONS permet de comparer les métiers au sein de ce secteur. Un fournisseur français de machines et un prestataire travaillant avec des hôtels britanniques peuvent donc observer des carnets de commandes très différents."),
        ("Ce que peut vérifier une entreprise qui facture en livres",
         "Pour un exportateur, le volume des commandes et leur contre-valeur en euros sont deux variables distinctes. Si une facture de 10 000 £ est convertie à un cours illustratif de 1,15 € par livre, la recette brute vaut 11 500 €. À 1,12 €, elle vaut 11 200 € pour la même quantité livrée. Les 300 € d’écart illustrent le risque de change. Ni l’un ni l’autre de ces cours n’est une cotation du jour ou une prévision tirée du PIB."),
        ("Le prochain point de contrôle",
         "L’ONS a signalé une correction de données de construction, sans effet sur la croissance du PIB à une décimale selon l’institut. La publication des comptes nationaux trimestriels prévue le 22 décembre doit intégrer des mises à jour pour les mois précédents. D’ici là, le chiffre disponible décrit octobre. Novembre et décembre restent nécessaires pour juger l’ensemble du quatrième trimestre.")
     ]],
    [LOAN, "Banques", "Rétractation d’un prêt personnel : que rembourser si les fonds sont déjà versés ?",
     "Repérez le point de départ des 14 jours, conservez une preuve d’envoi et estimez les intérêts entre le versement du prêt et sa restitution.",
     LAW, "Légifrance — Code de la consommation, articles L. 312-19 et L. 312-26", "loan-calculator", [
        ("Quelle date retenir pour les quatorze jours ?",
         "Pour un nouveau prêt personnel relevant du régime entré en vigueur le 20 novembre 2026, l’emprunteur peut revenir sur son acceptation sans donner de motif. Le délai est de quatorze jours calendaires. Repérez le jour de l’acceptation de l’offre complète et celui de la réception des conditions et informations contractuelles requises. Lorsque la réception intervient plus tard, c’est elle qui fait partir le délai. La date du virement du capital sert à un autre calcul, celui des intérêts."),
        ("Que garder lorsque les documents arrivent séparément ?",
         "Conservez le contrat accepté, le message de mise à disposition de l’offre et le document qui indique le droit de rétractation. Un contrat accepté le 2 décembre avec les conditions requises reçues le 4 ne se contrôle pas comme un dossier entièrement reçu le 2. Si l’offre et les informations obligatoires manquent, l’article L. 312-19 prévoit des règles particulières, dont une limite de douze mois et quatorze jours et une exception si le prêteur n’a pas informé l’emprunteur de son droit. Les contrats déjà en cours au 20 novembre relèvent d’abord des règles transitoires."),
        ("Comment informer le prêteur ?",
         "Utilisez le formulaire et les modalités figurant dans votre dossier. Le numéro du contrat, votre identité et une déclaration explicite de rétractation permettent d’identifier la demande. Gardez le texte envoyé et un justificatif daté. La loi retient l’envoi au prêteur avant l’expiration du délai. Un échange commercial avec le vendeur, ou le simple fait de laisser le capital sur le compte, ne donne pas cette preuve. Service Public propose aussi un modèle pour le prêt personnel et le crédit renouvelable."),
        ("Le financement a été débloqué : combien rendre ?",
         "Demandez au prêteur le décompte arrêté à la date prévue de restitution. Vous rendez le capital versé et les intérêts courus au taux débiteur contractuel pour la période concernée, sans retard indu et au plus tard trente jours après l’envoi de la notification. Avec 3 000 € de capital, un taux débiteur annuel fictif de 6 % et dix jours retenus sur une base illustrative de 365 jours, les intérêts représentent environ 4,93 €. Prévoyez donc 3 004,93 € dans cet exemple. Vérifiez les dates exactes et la convention du contrat."),
        ("Si une partie de l’argent est déjà dépensée",
         "Avec 3 000 € versés et 800 € utilisés pour un achat, il ne reste que 2 200 € sur le compte. Dans l’exemple précédent, le montant à mobiliser en plus est d’environ 804,93 €. Informez rapidement le prêteur si la restitution pose difficulté. Après paiement, rapprochez le décompte, la preuve du virement et la confirmation de clôture. En cas d’achat expressément lié à un financement, vérifiez les règles du crédit affecté et les conséquences sur le bon de commande."),
        ("Si le délai est déjà passé",
         "Identifiez le type de crédit. Sur un prêt amortissable, demandez un décompte de remboursement anticipé à une date précise. Sur une réserve renouvelable, demandez aussi le montant utilisé et ce qu’il advient de la réserve. La résiliation d’un ancien contrat, le remboursement d’une échéance et la rétractation d’une offre récente répondent à trois situations différentes. Comparez les sommes demandées sur le document correspondant à la vôtre.")
     ]],
    [SCHOOL, "Fiscalité", "Réduction d’impôt pour frais de scolarité : quel niveau retenir au 31 décembre ?",
     "Collège, lycée ou études supérieures : vérifiez l’enfant à charge, le changement de niveau en septembre et la situation d’un étudiant majeur.",
     TAX, "Légifrance — Article 199 quater F du Code général des impôts", "impot-revenu-france", [
        ("Vérifier l’enfant et l’année avant de chercher la case",
         "Pour un foyer fiscal domicilié en France, l’article 199 quater F prévoit une réduction si un enfant à charge poursuit des études secondaires ou supérieures. Le repère est le niveau suivi au 31 décembre de l’année des revenus. Une déclaration déposée en 2026 sur les revenus 2025 se contrôle donc avec la situation du 31 décembre 2025. En décembre 2026, préparez les justificatifs de l’année en cours et utilisez la notice du millésime concerné lors de la déclaration."),
        ("Votre enfant est passé du collège au lycée en septembre",
         "Un élève termine la troisième en juin et entre en seconde en septembre. S’il est au lycée au 31 décembre, retenez le niveau lycée pour cette année. Les deux établissements fréquentés successivement ne donnent pas deux réductions. Pour une charge principale ou exclusive, les montants prévus par le texte consulté sont de 61 € au collège, 153 € au lycée et 183 € dans le supérieur. Le coût des livres, des transports ou de la cantine ne modifie pas ce forfait."),
        ("Un exemple avec deux enfants",
         "Pour une lycéenne et un étudiant majeur rattaché, tous deux éligibles et à charge exclusive, la réduction calculée est de 153 € + 183 €, soit 336 €. Si l’impôt disponible pour imputer cette seule réduction est de 250 €, l’économie effective est limitée à 250 €. Les 86 € restants ne constituent pas un remboursement. Cette différence explique pourquoi le calcul du forfait peut être correct même si le solde à payer diminue moins que prévu."),
        ("Résidence alternée et rattachement d’un majeur",
         "Pour un enfant dont la charge fiscale est partagée entre deux parents, le montant prévu pour son niveau est divisé par deux. Utilisez la rubrique de charge partagée du formulaire de l’année pour laisser l’administration appliquer les arrondis. Pour un étudiant majeur, vérifiez d’abord qu’il appartient à votre foyer fiscal pour l’année. Financer son loyer ou son inscription ne suffit pas à établir le rattachement. Si l’étudiant fait une déclaration distincte, ne le comptez pas simultanément parmi vos enfants scolarisés à charge."),
        ("Formation rémunérée, bourse et frais de garde",
         "Un étudiant en apprentissage rémunéré au titre de sa formation ne remplit pas la même condition qu’un étudiant suivant des cours ordinaires. Identifiez le contrat et les dates plutôt que de vous fier au seul nom de l’école. Une bourse d’études se distingue d’un salaire d’apprentissage. Pour un enfant en primaire ou en maternelle, ce forfait scolaire ne s’applique pas. Une dépense de garde relève éventuellement d’un autre dispositif, avec ses propres conditions."),
        ("Préparer un contrôle sans refaire toute la déclaration",
         "Créez une ligne par enfant avec le nom, le niveau au 31 décembre, l’établissement, la classe et le mode de prise en charge fiscale. Conservez le certificat de scolarité associé à cette année, puis rapprochez le nombre d’enfants de chaque catégorie de la déclaration et de l’avis. Si un montant manque, cherchez d’abord une erreur de niveau, de millésime ou de rattachement avant de comparer les factures payées.")
     ]]
]

def register(blog):
    if any(p[0] == GDP for p in blog.POSTS):
        return
    blog.POSTS[:0] = POSTS
    for slug,kind in [(GDP,"chart"),(LOAN,"bank"),(SCHOOL,"doc")]:
        blog.PUBLISHED[slug] = STAMP
        blog.SOURCE_CONSULTED[slug] = STAMP[:10]
        blog.ART[slug] = (slug,kind)
    blog.EXTRA_SOURCES[GDP] = [
        ("ONS — Indice des services, octobre 2026","https://www.ons.gov.uk/economy/economicoutputandproductivity/output/bulletins/indexofservices/october2026"),
        ("Reuters — Enquête et réaction à la publication, 11 décembre","https://www.reuters.com/world/uk/uk-economy-shows-no-growth-october-2026-12-11/")]
    blog.EXTRA_SOURCES[LOAN] = [("Service Public — Modèle de notification","https://www.service-public.gouv.fr/simulateur/calcul/RetractationCreditPretPersonnelCreditConso")]
    blog.EXTRA_SOURCES[SCHOOL] = [("Service Public — Conditions de la réduction","https://www.service-public.gouv.fr/particuliers/vosdroits/F9")]
    blog.RELATED_POSTS[GDP] = [FED, FX]
    blog.RELATED_POSTS[LOAN] = [REV, EARLY]
    blog.RELATED_POSTS[SCHOOL] = [SCHOLAR, AVIS, CARE]
    changes = {
        REV:(LOAN,"Une réserve vient d’être ouverte : vérifier la date du contrat","Une demande de fermeture peut concerner une ancienne réserve inutilisée ou une offre que vous venez d’accepter. Dans le second cas, relevez la date d’acceptation et celle de la réception des informations contractuelles avant de choisir le courrier. Avec une limite de 2 000 € mais seulement 300 € effectivement débloqués, distinguez ces 300 € du plafond disponible dans votre demande de décompte."),
        SCHOLAR:(SCHOOL,"Séparer la bourse encaissée et la réduction fiscale","Pour une famille qui paie 95 € de fournitures en septembre et attend un versement de bourse en fin de trimestre, inscrivez ces mouvements aux mois correspondants. La réduction fiscale éventuelle du lycée sera prise en compte dans l’impôt du foyer. L’ajouter aux recettes de septembre surestimerait le solde bancaire disponible pour régler les achats."),
        FX:(GDP,"Facture en livres : isoler la conversion du prix payé","Pour une réservation à 400 £, un taux illustratif de 1,15 € pour une livre donne 460 € avant commission. Avec une commission proportionnelle fictive de 2 %, le débit devient 469,20 €. Si le terminal propose un montant définitif en euros, comparez les montants totaux correspondant au même achat et vérifiez les frais éventuels de votre banque dans chaque cas.")
    }
    for p in blog.POSTS:
        if p[0] in changes:
            target,heading,para = changes[p[0]]
            p[-1].append((heading,para))
            blog.REVISED[p[0]] = STAMP
            blog.RELATED_POSTS[p[0]] = [*blog.RELATED_POSTS.get(p[0],[]),target]
