"""Practical articles for French households, 10 December 2026."""
FUEL = "cout-carburant-trajet-aller-retour-calcul"
RENT = "dossier-location-sans-avis-imposition-francais"
CAR = "achat-voiture-occasion-carte-grise-budget-complet"
SHARE = "covoiturage-partage-frais-revenus-imposables-calcul"
TAX = "avis-impot-verifier"
VISA = "garantie-visale-caution-locataire-dossier-loyer"
APL = "apl-colocation-etudiant-part-loyer-budget"
PASS = "remboursement-transport-employeur-abonnement-fiche-paie"
STAMP = "2026-12-10T06:56:00Z"
PRICES = "https://www.prix-carburants.gouv.fr/rubrique/faq/"
LAW = "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000031444493/"
ANIL = "https://www.anil.org/votre-besoin/louer/trouver-un-logement/dans-le-prive/"

FUEL_TOOL = (
    "Calculer le coût du carburant et le budget par personne",
    [("Distance par trajet simple (km)", 150), ("Nombre de trajets simples (2 pour un aller-retour)", 2),
     ("Consommation moyenne (L/100 km)", 6.4), ("Prix du carburant (€/L)", 1.80),
     ("Nombre de personnes, conducteur compris", 3)],
    """const [km, trajets, conso, prix, personnes] = [a,b,c,d,e];
    if (!Number.isInteger(trajets) || trajets < 1 || !Number.isInteger(personnes) || personnes < 1)
        return 'Indiquez au moins un trajet et une personne, en nombres entiers.';
    if (conso <= 0 || prix <= 0) return 'Indiquez un prix et une consommation supérieurs à zéro.';
    const litres = km * trajets * conso / 100, total = litres * prix;
    return fmt.format(km * trajets) + ' km · ' + fmt.format(litres) + ' L · ' + eur(total) + ' au total · ' + eur(total / personnes) + ' par personne';""",
    "Saisissez le prix relevé dans votre station et la distance dans un seul sens. Le résultat couvre le carburant. Péage et stationnement sont à ajouter séparément."
)

POSTS = [
    [FUEL, "Budget", "Coût du carburant pour un trajet aller-retour : calcul en euros et par personne",
     "Calculez les litres et les euros nécessaires, comparez deux itinéraires et emportez le tableau Excel pour préparer votre budget de déplacement.",
     PRICES, "Ministère de l’Économie — Prix des carburants", "budget-planner", [
         ("Combien prévoir pour 150 km à l’aller et autant au retour ?",
          "Pour 150 km à l’aller et 150 au retour, une voiture consommant 6,4 L aux 100 km utilise environ 19,2 L. Avec un prix fictif de 1,80 € le litre, comptez 34,56 € pour la voiture, soit 11,52 € chacun si trois personnes partagent également le carburant. Si votre application indique déjà 300 km pour la boucle complète, saisissez 300 km et un seul trajet. Les péages, le parking et l’usure du véhicule restent à ajouter selon votre objectif."),
         ("Où trouver les deux chiffres qui changent le résultat ?",
          "Consultez le site public Prix des carburants, choisissez le carburant compatible avec votre véhicule et vérifiez la date du prix affiché pour la station envisagée. Pour la consommation, utilisez un relevé sur route comparable. Exemple : entre deux pleins effectués au même niveau, 32 litres ajoutés après 500 km donnent 32 ÷ 500 × 100 = 6,4 L/100 km. Un ticket isolé sans distance parcourue ne permet pas cette estimation."),
         ("Un détour pour faire le plein est-il rentable ?",
          "Supposons un plein prévu de 35 L à 1,76 € au lieu de 1,82 €. L’écart à la pompe représente 2,10 €. Un détour total de 12 km à 6,4 L/100 km consomme environ 0,77 L. En valorisant ce litre supplémentaire à 1,76 €, le détour coûte environ 1,35 €. Il reste environ 0,75 € de gain avant le temps passé. Si vous ne prenez que 15 L, l’économie à la pompe tombe à 0,90 € et le même détour devient plus coûteux."),
         ("Route gratuite ou autoroute : comparer deux parcours entiers",
          "Le parcours A fait 140 km par sens avec 6,2 L/100 km. Le parcours B fait 150 km par sens avec 5,8 L/100 km. À 1,80 €/L, l’aller-retour consomme respectivement 17,36 L et 17,40 L, soit 31,25 € et 31,32 €. Ici, un péage de 8 € dans chaque sens ajoute 16 € au parcours concerné. Dans le tableur, placez chaque option sur sa ligne et saisissez le péage total du voyage."),
         ("Que faire si le retour est plus long ou si un passager descend avant ?",
          "Pour un aller de 150 km et un retour de 180 km, saisissez 330 km et un trajet si la consommation est identique. Si l’itinéraire ou le nombre d’occupants change, faites deux calculs. À 6,4 L/100 km et 1,80 €/L, l’aller coûte 17,28 € et le retour 20,74 € après arrondi. Un passager présent seulement à l’aller parmi trois personnes participe à hauteur de 5,76 € selon ce partage égal convenu entre vous."),
         ("Passer du voyage au budget mensuel",
          "Pour 18 jours sur site et un trajet domicile-travail de 22 km dans chaque sens, comptez 36 trajets simples et 792 km. À 6 L/100 km et 1,85 €/L, le budget prévisionnel est de 87,91 €. Remplacez les jours habituels par les jours réellement prévus après congés et télétravail. Gardez séparés le coût estimé du carburant consommé, le montant des pleins débités ce mois-ci et un éventuel remboursement employeur.")
     ]],
    [RENT, "Immobilier", "Dossier de location sans avis d’imposition français : quelles pièces fournir ?",
     "Premier logement, revenus perçus à l’étranger ou hébergement chez un proche : préparez un dossier lisible et répondez à une demande de justificatif.",
     LAW, "Légifrance — Décret du 5 novembre 2015, annexe I", "budget-planner", [
         ("Commencez par identifier la pièce qui manque",
          "Pour louer dans le parc privé à titre de résidence principale, distinguez votre identité, votre domicile actuel, votre activité et vos ressources. Un avis fiscal français est une pièce possible parmi celles prévues pour les ressources. Si vous avez été imposé à l’étranger, la liste prévoit le dernier ou l’avant-dernier avis étranger équivalent, ou un document en tenant lieu délivré par l’administration fiscale concernée. Le justificatif adapté dépend de votre situation et des pièces autorisées que demande le bailleur."),
         ("Revenus étrangers puis premier emploi en France",
          "Prenons une personne installée en France en septembre. Son avis étranger porte sur une année antérieure, ses bulletins français sur les derniers mois et son contrat sur la situation présente. Classez les pièces par période et indiquez en une phrase le changement de pays ou d’emploi. Les documents sont rédigés ou traduits en français et les montants indiqués convertis en euros. Joignez, si utile, une note précisant le taux de conversion et la date retenus sans modifier les chiffres du document original."),
         ("Étudiant hébergé chez un proche : séparer domicile et ressources",
          "L’attestation sur l’honneur de la personne qui héberge le candidat fait partie des justificatifs de domicile prévus. Le certificat de scolarité renseigne l’activité, tandis qu’un avis d’attribution de bourse peut étayer les ressources. Une même pièce ne répond généralement pas aux trois questions. Si vous êtes rattaché au foyer fiscal de vos parents et ne possédez pas d’avis personnel, expliquez-le. Si un parent se porte caution, classez ses justificatifs dans un dossier distinct à son nom."),
         ("Expliquer un écart de revenus sans additionner deux fois le salaire",
          "Exemple fictif : un avis fait apparaître 18 000 € pour une année passée et trois bulletins récents indiquent chacun 1 700 € net à payer. Une note peut simplement préciser la période de l’avis et la date du nouvel emploi. Ajouter 18 000 ÷ 12 à 1 700 donnerait 3 200 € et ferait croire à deux revenus simultanés. Le net à payer d’un bulletin et les revenus fiscaux d’un avis ont aussi des définitions différentes. Laissez leurs libellés visibles."),
         ("Si l’agence demande vos relevés de compte",
          "Un relevé bancaire détaillant vos achats ne figure pas parmi les justificatifs exigibles. Vous pouvez répondre : « Je peux vous transmettre mes justificatifs de ressources prévus pour une candidature locative. Je dispose de [pièces] couvrant [période]. Pouvez-vous préciser l’information que vous souhaitez vérifier ? » Conservez l’échange. En cas de difficulté sur les pièces demandées, l’ADIL peut vous renseigner sur les règles applicables à votre situation."),
         ("Transmettre le dossier et distinguer validation et attribution",
          "DossierFacile permet de constituer et de transmettre un dossier de location gratuit. Avant l’envoi, vérifiez que chaque document se rapporte au bon candidat ou à sa caution et reste lisible sur téléphone. Une validation de cohérence laisse au propriétaire le choix de son locataire dans le respect des règles applicables. Pour une demande de logement social, utilisez la procédure dédiée. La liste et les démarches exposées ici concernent le parc privé.")
     ]]
]

def register(blog):
    if any(post[0] == FUEL for post in blog.POSTS):
        return
    blog.POSTS[:0] = POSTS
    for slug, alt, kind in [(FUEL, "Voiture et budget de carburant du trajet", "car"),
                            (RENT, "Logement et dossier de candidature", "building")]:
        blog.PUBLISHED[slug] = STAMP
        blog.SOURCE_CONSULTED[slug] = STAMP[:10]
        blog.ART[slug] = (alt, kind)
    blog.EXTRA_SOURCES[RENT] = [
        ("ANIL — Justificatifs exigibles dans le parc privé", ANIL),
        ("Service Public — DossierFacile pour le locataire", "https://www.service-public.gouv.fr/particuliers/vosdroits/R51424"),
    ]
    blog.RELATED_POSTS[FUEL] = [CAR, SHARE, PASS]
    blog.RELATED_POSTS[RENT] = [TAX, VISA, APL]
    revisions = {
        CAR: (FUEL, "Comparer le prix d’achat et le carburant sur trois ans",
              "Deux voitures d’occasion coûtent 7 400 € et 8 100 €. La seconde consomme 1,2 L/100 km de moins. Pour 12 000 km annuels à 1,80 €/L, l’écart représente 259,20 € par an. Il faut environ 2,7 ans à kilométrage et prix constants pour compenser les 700 € supplémentaires par le seul carburant. Ajoutez séparément entretien imminent, assurance et coût d’immatriculation à chaque devis."),
        SHARE: (FUEL, "Partager un aller à trois et rentrer à deux",
                "Sur un trajet dont chaque sens coûte 18 € de carburant, trois occupants dont le conducteur partagent l’aller à 6 € chacun. Au retour, les deux occupants prennent chacun en charge 9 €. Le conducteur supporte donc 15 € et les autres participants 15 € et 6 €. Le total retrouve les 36 € de carburant. Gardez ce détail par tronçon lorsque vous examinez le partage de frais décrit plus haut."),
        TAX: (RENT, "Un candidat présente un avis fiscal étranger",
              "L’outil français de vérification concerne les documents français pris en charge par la DGFiP. Pour apprécier un dossier locatif avec des revenus imposés à l’étranger, repérez l’administration émettrice, l’année et la nature de l’avis ou du document équivalent. Une absence de résultat dans le service français ne rend pas un avis étranger irrégulier. Demandez au candidat la pièce adaptée et conservez les documents de sa caution séparément.")
    }
    for post in blog.POSTS:
        if post[0] in revisions:
            target, heading, paragraph = revisions[post[0]]
            post[-1].append((heading, paragraph))
            blog.REVISED[post[0]] = STAMP
            blog.RELATED_POSTS[post[0]] = [*blog.RELATED_POSTS.get(post[0], []), target]
    blog.EXTRA_SOURCES.setdefault(TAX, []).append(("ANIL — Pièces exigibles", ANIL))
