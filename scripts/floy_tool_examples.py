"""Worked examples and interpretation for Floy's general-purpose calculators."""

EXAMPLES = {
    "aml-review-coverage": (
        "Si 36 des 48 dossiers attribués ont été examinés, la couverture est de 75 % et il reste 12 dossiers.",
        "Comptez les dossiers selon la même période et le même périmètre. Suivez séparément les dossiers urgents : le pourcentage ne dit rien sur leur priorité ni sur le résultat de l’examen.",
    ),
    "apy-calculator": (
        "Pour 2 000 € à 4 % nominal avec capitalisation trimestrielle, chaque trimestre ajoute 1 % au solde. Après un an, le rendement effectif est d’environ 4,06 %, soit 81,21 € d’intérêts avant frais et impôts.",
        "Le taux nominal est le taux annoncé avant l’effet de la capitalisation. Pour un livret français, vérifiez les dates de valeur et la méthode prévue par le produit avant d’utiliser ce modèle.",
    ),
    "bank-account-comparison": (
        "Avec 5 000 € de solde moyen, le compte A à 2 % et 36 € de frais rapporte 64 €. Le compte B à 1,5 % et 5 € de frais rapporte 70 €. L’écart A moins B est de −6 € sur l’année.",
        "Utilisez les frais du même périmètre pour chaque compte. Si un taux n’est valable que quelques mois ou jusqu’à un plafond de solde, calculez d’abord sa rémunération sur une année comparable.",
    ),
    "bank-fee-calculator": (
        "Avec 3 € de tenue de compte par mois, deux opérations facturées 1,50 € chacune par mois et 18 € de frais annuels, le total est de 12 × (3 € + 3 €) + 18 €, soit 90 € par an.",
        "Relevez les frais sur une même période et comptez les opérations réellement facturées. Pour vérifier des frais d’incidents, comparez-les séparément à la règle applicable : cet outil additionne les frais saisis.",
    ),
    "bnpl-calculator": (
        "Un achat de 240 €, avec 60 € d’apport et 12 € de frais répartis sur trois échéances, donne trois paiements de 64 €. Le coût total avec l’apport est de 252 €.",
        "Vérifiez sur l’échéancier si l’apport est débité le jour de commande. Si les frais sont prélevés d’un coup ou les échéances sont inégales, reportez leurs dates et montants réels dans votre budget.",
    ),
    "break-even-calculator": (
        "Avec 600 € de charges fixes, un prix de 25 € et un coût variable de 15 € par unité, chaque vente couvre 10 € de charges fixes. Il faut vendre 60 unités pour atteindre l’équilibre.",
        "Utilisez le même périmètre de taxe pour le prix et le coût. Si votre capacité est de 50 ventes, testez un tarif, un coût ou un niveau de charges fixes différent avant de retenir ce scénario.",
    ),
    "budget-planner": (
        "Pour 2 050 € de revenu net, 1 420 € de dépenses essentielles, 230 € de dépenses facultatives et 160 € de remboursements, il reste 240 €, soit environ 11,7 % du revenu.",
        "Ramenez les factures annuelles à une provision mensuelle, puis vérifiez leurs dates à part. Un excédent sur le mois ne garantit pas que le compte sera approvisionné avant la paie.",
    ),
    "business-risk-assessment": (
        "Si votre méthode donne 3 sur 5 pour la probabilité et 4 sur 5 pour l’impact, le produit donne 12 sur 25.",
        "Comparez uniquement des scores évalués avec les mêmes définitions. Deux scores de 12 peuvent correspondre à des situations différentes : conservez les deux notes et les raisons qui les justifient.",
    ),
    "car-insurance-comparison": (
        "Le contrat A coûte 420 € par an avec 450 € de franchise. Le contrat B coûte 520 € avec 200 € de franchise. Pour un sinistre couvert de 900 €, le coût simulé est de 870 € avec A et de 720 € avec B.",
        "Sans sinistre, l’écart entre les primes est de 100 € en faveur de A. Avant de comparer les devis, vérifiez que le sinistre choisi est couvert dans les deux contrats et que les franchises portent sur la même garantie.",
    ),
    "closing-cost-calculator": (
        "Pour un achat à 220 000 €, avec 10 % d’apport, 7 % de frais d’acquisition saisis et 1 600 € d’autres frais, il faut prévoir 39 000 € : 22 000 € d’apport et 17 000 € de frais.",
        "Le taux de 7 % est une hypothèse. Remplacez-le par un devis ou une estimation adaptée au bien et n’ajoutez dans les autres frais que ceux qui ne sont pas déjà comptés.",
    ),
    "compliance-calendar": (
        "Avec 28 jours calendaires avant une échéance, 17 jours prévus pour préparer le dossier et 5 jours de marge, il reste 6 jours dans le planning.",
        "Incluez dans la durée de préparation les périodes où le dossier attend une validation. Si vos estimations sont exprimées en jours ouvrés, convertissez-les avant de les comparer à une échéance en jours calendaires.",
    ),
    "compound-interest-calculator": (
        "Avec 1 000 € au départ, aucun versement, un taux nominal hypothétique de 6 % et un an, la capitalisation mensuelle donne 1 000 € × 1,005¹², soit 1 061,68 €.",
        "La croissance affichée exclut les sommes versées. Testez un rendement plus faible et comparez les écarts en euros, notamment si des frais sont prélevés chaque année.",
    ),
    "coverage-gap-calculator": (
        "Pour des biens dont le remplacement coûterait 18 000 € et un plafond de 12 000 €, l’écart est de 6 000 €. Le plafond représente environ 66,7 % du coût estimé.",
        "Comparez le coût et le plafond pour les mêmes biens ou la même garantie. Vérifiez aussi les sous-plafonds, la vétusté et la franchise : ils peuvent réduire l’indemnisation même si le plafond global paraît suffisant.",
    ),
    "credit-card-payoff": (
        "Pour un solde de 1 200 €, un taux de 0 % et un paiement fixe de 150 €, il faut huit mensualités sans nouvel achat ni frais.",
        "Si le taux est positif, une partie de la mensualité couvre d’abord les intérêts. Pour vérifier le plan réel, reprenez le taux, les frais et le calendrier indiqués sur votre relevé.",
    ),
    "credit-utilization-calculator": (
        "Un solde de 750 € sur une limite de 2 500 € donne un taux d’utilisation de 30 % et 1 750 € d’écart jusqu’au plafond.",
        "Prenez le solde et la limite du même relevé. Les opérations en attente peuvent modifier le montant disponible en pratique. Ce ratio décrit l’usage de la ligne et n’évalue pas votre solvabilité.",
    ),
    "crypto-profit-calculator": (
        "Si 2 jetons sont achetés à 125 € puis vendus à 150 € chacun, avec 8 € de frais au total, le gain simulé est de 42 €, soit 16,8 % du coût d’achat hors frais.",
        "Utilisez vos prix d’exécution et rassemblez les frais d’achat et de vente. Il s’agit d’un résultat économique avant impôt, distinct d’un calcul de plus-value imposable en France.",
    ),
    "currency-converter": (
        "Avec 200 unités source, 1,20 unité cible par unité source et 2 % de frais, la conversion produit 240 unités cible avant frais et 235,20 après.",
        "Vérifiez le sens du taux sur le devis : le champ attend des unités cible par unité source. Si le prestataire annonce un taux qui intègre déjà sa marge, évitez de déduire cette marge une seconde fois.",
    ),
    "data-privacy-checklist": (
        "Sur 24 contrôles internes prévus, 18 examinés correspondent à 75 % d’avancement et laissent 6 contrôles à examiner.",
        "Décidez séparément ce que signifie « examiné » et quelles corrections restent ouvertes. Un contrôle revu peut encore nécessiter une action, même si le tableau affiche 100 %.",
    ),
    "dca-calculator": (
        "Trois achats de 120 € aux prix unitaires de 60 €, 40 € et 30 € donnent respectivement 2, 3 et 4 jetons. Le coût moyen est de 360 € ÷ 9, soit 40 € par jeton.",
        "Le coût moyen se calcule sur les quantités acquises. Les trois prix n’ont pas le même poids, car une somme identique permet d’acheter davantage quand le prix baisse.",
    ),
    "debt-consolidation-calculator": (
        "Pour 6 000 € à regrouper, 6 700 € à payer en restant sur les prêts actuels et un nouveau prêt à 0 % sur 24 mois avec 300 € de frais, la mensualité serait de 250 € et l’économie de 400 €.",
        "Comparez les totaux à partir de la même date. Ajoutez séparément les frais ou indemnités liés à la sortie des anciens prêts lorsqu’ils figurent dans le devis et ne sont pas encore inclus.",
    ),
    "debt-to-income-calculator": (
        "Avec 3 000 € brut par mois, 650 € de dette immobilière et 250 € d’autres mensualités, le rapport simulé est de 900 € ÷ 3 000 €, soit 30 %.",
        "Ce résultat montre le poids des mensualités saisies sur le brut. Pour étudier un crédit immobilier français, utilisez les revenus et les charges tels que définis par le prêteur et demandez comment l’assurance est traitée.",
    ),
    "deductible-calculator": (
        "Pour un sinistre couvert de 900 €, une franchise de 150 € et une participation de 20 % sur le reste, vous payez 150 € + 20 % de 750 €, soit 300 €. L’assureur verse 600 € dans ce modèle.",
        "Appliquez l’exemple seulement si le contrat prévoit cet ordre de calcul. Une franchise différente par garantie ou un plafond d’indemnisation change le reste à charge.",
    ),
    "dividend-calculator": (
        "Cent actions à 40 € avec un dividende annuel de 1,20 € par action donnent 120 € par an, un rendement de 3 % et une moyenne mensuelle de 10 €.",
        "La moyenne mensuelle lisse les versements. Pour votre trésorerie, reportez chaque dividende à la date attendue et tenez compte des frais ou retenues applicables.",
    ),
    "emergency-fund-calculator": (
        "Avec 1 300 € de dépenses essentielles par mois, une cible de trois mois et 1 600 € déjà disponibles, l’objectif est de 3 900 €. Il reste 2 300 € à constituer et la réserve couvre déjà environ 1,23 mois.",
        "Retenez les dépenses qui continueraient pendant un imprévu. Pour le montant existant, comptez uniquement les sommes accessibles et disponibles pour cette réserve.",
    ),
    "expense-breakdown": (
        "Un budget comprenant 780 € de logement, 420 € d’alimentation et de charges, 200 € de transport et 100 € d’autres dépenses totalise 1 500 €. Le logement en représente 52 %.",
        "Si vous incluez les charges locatives avec le loyer, retirez-les de la rubrique alimentation et charges. Comparez deux mois avec le même classement pour isoler l’évolution réelle de chaque poste.",
    ),
    "financial-health": (
        "Un revenu net de 2 500 €, 1 650 € de dépenses hors dettes et 350 € de mensualités laissent 500 €. Une réserve de 4 000 € couvre deux mois au rythme de dépenses saisi.",
        "Saisissez les dettes à deux niveaux : les mensualités pour le budget, le capital encore dû pour le patrimoine. Dans les actifs totaux, comptez l’épargne une seule fois.",
    ),
    "fixed-deposit-calculator": (
        "Un dépôt de 4 000 € à 3 % nominal pendant deux ans, avec capitalisation annuelle, atteint 4 243,60 € avant prélèvements, soit 243,60 € d’intérêts.",
        "Vérifiez si les intérêts sont réinvestis ou versés sur un autre compte. Pour un retrait anticipé, consultez la clause du contrat et comparez le montant réellement versé à la projection à échéance.",
    ),
    "gas-fee-estimator": (
        "Trois transferts à 0,002 jeton natif chacun consomment 0,006 jeton. Si un jeton vaut 2 000 € dans votre simulation, cela représente 12 €.",
        "Reprenez l’estimation propre à chaque transaction si elles diffèrent. Les frais affichés par votre portefeuille sont plus utiles pour vérifier le coût immédiat que le prix retenu lors d’un ancien calcul.",
    ),
    "gross-up-calculator": (
        "Pour recevoir 97,50 € après des frais de 2 % et 0,50 €, saisissez ces trois valeurs. Le brut requis est de 100 € : la commission de 2 € et les 0,50 € fixes laissent 97,50 €.",
        "Prenez les frais du moyen de paiement réellement utilisé. Le montant obtenu est un prix avant ces frais ; vérifiez séparément le traitement de la TVA et les règles de facturation si vous établissez une facture.",
    ),
    "health-plan-comparison": (
        "Un contrat A à 45 € par mois et 320 € de dépenses annuelles restant à votre charge revient à 860 €. Un contrat B à 55 € avec 160 € de reste à charge revient à 820 €.",
        "Utilisez la même liste de soins pour les deux estimations, puis testez une année avec moins de soins. Vérifiez les plafonds du devis et le montant qui reste effectivement à votre charge.",
    ),
    "home-affordability-calculator": (
        "Avec 800 € par mois pour le capital et les intérêts, sur quinze ans à 0 % dans un scénario purement illustratif, le capital serait de 144 000 €. Avec 25 000 € d’apport, le prix estimé serait de 169 000 €.",
        "Retirez d’abord assurance et autres coûts de logement du budget mensuel si vous les avez inclus. Un changement de taux réduit le capital finançable à mensualité identique.",
    ),
    "impermanent-loss-calculator": (
        "Si le rapport de prix passe à 4 et que la simple détention vaut 1 000 €, le modèle valorise la position dans le pool à 800 €. L’écart est de 200 €, soit 20 %.",
        "Le second champ représente la valeur finale de la détention des mêmes actifs. Il ne s’agit pas du dépôt initial. Le résultat ne tient pas compte de commissions perçues ni du risque du protocole.",
    ),
    "income-tax-calculator": (
        "Avec 30 000 € de revenu, une déduction hypothétique de 3 000 € et un taux effectif saisi de 10 %, la base simulée est de 27 000 €. L’impôt simulé est de 2 700 €.",
        "Utilisez ce modèle pour isoler l’effet d’une hypothèse. Pour une estimation française au barème progressif, prenez le simulateur dédié et renseignez le revenu net imposable et la situation du foyer.",
    ),
    "insurance-premium-budget": (
        "Avec 45 € de santé, 15 € d’assurance vie et 38 € d’auto par mois, plus 264 € d’habitation par an, le budget annuel est de 1 440 €. Cela représente 120 € par mois en moyenne.",
        "Saisissez la prime habitation en annuel. Si elle est prélevée d’un coup, inscrivez aussi sa date dans votre budget de trésorerie. Le reste à charge en cas de sinistre se calcule à part.",
    ),
    "interest-withholding-calculator": (
        "Si un relevé prévoit 200 € d’intérêts bruts et que vous saisissez un taux hypothétique de 15 %, la retenue estimée est de 30 € et le montant net de 170 €.",
        "Indiquez un taux adapté au placement et à la retenue que vous voulez isoler. Le simulateur n’établit ni l’impôt total ni le traitement des placements exonérés.",
    ),
    "international-transfer-cost": (
        "Pour envoyer 500 unités source avec 4 unités de frais fixes, 2 % de frais et un taux de 1,20 unité cible par unité source, il reste 486 unités à convertir, soit 583,20 unités cible.",
        "Comparez ce résultat au montant reçu annoncé sur le devis. Si la banque destinataire prélève des frais après conversion, soustrayez-les dans la devise où ils sont facturés.",
    ),
    "investment-return-calculator": (
        "Un placement de 1 000 € qui vaut 1 210 € après deux ans donne un gain de 210 €, un rendement total de 21 % et un rendement annualisé de 10 %.",
        "Incluez les distributions dans la valeur finale selon l’hypothèse retenue. Si vous avez ajouté ou retiré des sommes à des dates différentes, ce modèle sans flux intermédiaires ne mesure pas leur effet.",
    ),
    "invoice-total-calculator": (
        "Six unités à 50 € donnent 300 €. Une remise de 10 % ramène la base à 270 €. Avec un taux saisi de 20 %, la taxe simulée est de 54 € et le total de 324 €.",
        "Le calcul applique le taux après la remise. Si des articles ont des taux différents, faites un sous-total par taux et additionnez-les. Vérifiez vos obligations de facturation avec la source officielle.",
    ),
    "kyc-readiness": (
        "Si votre liste interne comporte 15 éléments requis et que 12 ont été terminés et examinés, le taux est de 80 %. Il reste trois éléments.",
        "Maintenez la liste et les critères d’examen dans votre procédure interne. Ne saisissez dans cet outil que des nombres, sans nom ni document d’identité.",
    ),
    "life-insurance-needs": (
        "Avec 45 000 € de dettes, 12 000 € de revenu annuel à remplacer pendant trois ans et 9 000 € d’autres besoins, le total est de 90 000 €. En présence de 30 000 € déjà réservés, l’écart simulé est de 60 000 €.",
        "Comptez seulement les garanties et actifs disponibles pour le même besoin. Vérifiez les bénéficiaires et les conditions du contrat. La projection ne tient pas compte de l’évolution des dépenses.",
    ),
    "merchant-fee-calculator": (
        "Sur 8 000 € de ventes et 160 transactions, un tarif de 1,5 % plus 0,20 € par paiement coûte 152 € dans le mois. Le produit net après ces frais est de 7 848 €.",
        "Séparez les ventes par tarif si les cartes, le paiement en ligne et les achats en magasin sont facturés différemment. Ajoutez les abonnements de plateforme à votre comparaison hors de cet outil.",
    ),
    "mining-profitability": (
        "Un équipement de 1 500 W allumé 24 heures consomme 36 kWh. À 0,20 € par kWh, cela coûte 7,20 € par jour. Avec 9 € de recette et 1 € d’autres charges, il reste 0,80 € par jour dans ce scénario.",
        "Prenez une mesure de consommation à la prise si vous en disposez. Testez comment un changement du prix de l’électricité, des recettes ou du temps de fonctionnement modifie le résultat.",
    ),
    "net-worth-calculator": (
        "Avec 12 000 € de liquidités et placements, 190 000 € d’autres actifs, 112 000 € restant sur le prêt immobilier et 5 000 € d’autres dettes, le patrimoine net estimé est de 85 000 €.",
        "Fixez une date d’évaluation et reprenez les capitaux restant dus à cette date. Un bien estimé à la revente contribue au patrimoine sans fournir immédiatement la même somme en espèces.",
    ),
    "overdraft-cost-calculator": (
        "Un découvert stable de 400 € pendant 10 jours à 12 % par an donne environ 1,32 € d’intérêts sur une base de 365 jours. Avec 5 € de frais fixes saisis, le coût estimé est de 6,32 €.",
        "Si le solde change, distinguez les périodes à soldes différents. Vérifiez dans le tarif bancaire quels frais relèvent du découvert et lesquels correspondent à un incident distinct.",
    ),
    "payment-fee-calculator": (
        "Avec un paiement de 80 €, des frais de 1,5 % et 0,25 € fixes, le traitement coûte 1,45 € et le montant net reçu est de 78,55 €.",
        "Si vous connaissez le montant net recherché et voulez retrouver le prix à facturer avant frais, utilisez le calculateur de montant brut. Vérifiez séparément le prix des remboursements.",
    ),
    "portfolio-allocation": (
        "Avec 6 000 € d’actions et 4 000 € d’autres actifs, les actions pèsent 60 %. Pour une cible saisie de 50 % à valeur totale constante, la valeur cible est de 5 000 €, soit un écart de −1 000 €.",
        "Une cible peut aussi être approchée avec de nouveaux versements. L’écart affiché repose sur un portefeuille de valeur constante et n’intègre ni frais ni conséquences fiscales.",
    ),
    "profit-margin-calculator": (
        "Avec 1 000 € de ventes et 650 € de coût des marchandises, le bénéfice brut est de 350 €. La marge brute est de 35 % des ventes et le taux de marge sur coût de 53,85 %.",
        "Employez la même base, par exemple des montants hors taxes, dans les deux champs. Le bénéfice net nécessite ensuite de retirer les autres charges qui ne figurent pas dans le coût des marchandises.",
    ),
    "property-roi-calculator": (
        "Avec 40 000 € de liquidités investies, 9 000 € de flux locatifs nets cumulés et 37 000 € nets récupérés à la vente, le gain total est de 6 000 €, soit 15 % des liquidités investies.",
        "Le résultat couvre toute la détention. Veillez à ne pas déduire deux fois un même remboursement de dette si le produit de vente est déjà net du capital restant dû.",
    ),
    "refinance-calculator": (
        "Si la mensualité passe de 820 € à 750 € et que les frais sont de 1 450 €, l’économie mensuelle est de 70 €. Il faut 21 mensualités pour dépasser les frais.",
        "Vérifiez combien de mois vous comptez garder le nouveau prêt. Une mensualité inférieure peut cacher une durée plus longue : comparez aussi les montants restant à payer avec assurance et frais.",
    ),
    "regulatory-readiness": (
        "Sur 20 actions recensées, 14 achevées correspondent à 70 %. Il reste 6 actions ouvertes, dont 2 prioritaires si tel est votre classement.",
        "Les actions prioritaires ouvertes font partie du total ouvert. Documentez leur contenu et leurs échéances dans votre registre : un pourcentage élevé peut coexister avec un blocage important.",
    ),
    "remittance-comparison": (
        "Pour 200 unités source, A facture 5 unités et propose un taux de 1,10, ce qui donne 214,50 unités cible. B facture 2 unités avec un taux de 1,07 et donne 211,86. A livre 2,64 unités cible de plus.",
        "Vérifiez que les devis couvrent le même mode de réception et saisissez les frais retenus avant conversion. Un montant reçu garanti et un montant indicatif ne s’interprètent pas de la même façon.",
    ),
    "rent-vs-buy-calculator": (
        "Avec un loyer de 800 €, un prêt à 850 € par mois et 100 € de charges mensuelles de propriété, les flux sur deux ans sont de 19 200 € en location et 22 800 € à l’achat.",
        "L’écart de 3 600 € concerne les sorties mensuelles saisies. Une partie des mensualités rembourse le capital. Pour comparer le patrimoine final, intégrez séparément ce capital, les frais initiaux et une hypothèse de revente.",
    ),
    "rental-yield-calculator": (
        "Sur un prix d’achat de 180 000 €, un loyer mensuel de 750 € donne 9 000 € par an et un rendement brut de 5 %. Après 1 800 € de charges annuelles, le rendement net d’exploitation est de 4 %.",
        "Utilisez des charges qui restent à votre charge et testez une hypothèse de vacance. Le résultat d’exploitation se calcule avant remboursement de prêt et impôt sur le revenu.",
    ),
    "retirement-planner": (
        "Avec 5 000 € d’épargne, 150 € versés mensuellement pendant dix ans et un rendement de 0 %, la projection est de 23 000 €, dont 18 000 € de nouveaux versements.",
        "Ce scénario donne une base pour comparer l’effet de vos versements à celui du rendement supposé. Pour évaluer le pouvoir d’achat futur, rapprochez les montants d’une hypothèse d’inflation.",
    ),
    "salary-calculator": (
        "Sur 2 500 € brut, avec 20 % de cotisations, 5 % de retenue fiscale et 50 € d’autres retenues, le modèle donne 1 825 € nets mensuels.",
        "Les pourcentages de l’exemple s’appliquent tous deux au brut dans cet outil. Pour rapprocher le calcul d’une fiche de paie française, repérez d’abord le net imposable et la base utilisée pour le prélèvement à la source.",
    ),
    "savings-goal-calculator": (
        "Pour atteindre 2 400 € avec 600 € déjà de côté et neuf mois devant vous, il reste 1 800 € à réunir, soit 200 € par mois.",
        "Ne comptez dans l’épargne déjà constituée que les fonds réservés à cet objectif. Si un mois ne permet que 100 € de versement, recalculez avec le nouveau solde et le nombre de mois restant.",
    ),
    "sip-calculator": (
        "Avec 120 € versés chaque mois pendant trois ans et un rendement supposé de 0 %, la valeur finale est de 4 320 €, entièrement issue des versements.",
        "Comparez cette référence à un scénario de rendement différent. Le modèle suit des versements réguliers en fin de mois ; des interruptions ou un calendrier différent modifient la projection.",
    ),
    "staking-rewards-calculator": (
        "Pour 1 000 jetons, un taux hypothétique de 5 % et 73 jours, le modèle estime 10 jetons de récompense et un total de 1 010 jetons.",
        "La récompense est exprimée en jetons. Pour estimer sa contre-valeur en euros, retenez un prix distinct et vérifiez les éventuels frais et délais de déblocage.",
    ),
    "stock-profit-calculator": (
        "Dix actions achetées à 40 € et vendues à 46 €, avec 12 € de frais au total, donnent un gain économique de 48 €, soit 12 % du prix d’achat de 400 €.",
        "Additionnez les frais d’achat et de vente et reprenez les prix exécutés. Traitez les dividendes et la fiscalité à part pour calculer votre résultat global.",
    ),
    "vat-gst-calculator": (
        "Avec 100 € hors taxe et un taux saisi de 20 %, le prix TTC est de 120 € et la taxe de 20 €. Pour retrouver la taxe incluse dans 120 €, l’outil divise d’abord le TTC par 1,20.",
        "Le taux doit correspondre à votre opération. Vérifiez les règles de taux et de franchise avant de facturer. Faites des simulations séparées si plusieurs taux figurent sur le même devis.",
    ),
}

REFERENCES = {
    "apy-calculator": ("/guides/livret-a-calcul-interets/", "Calcul des intérêts du Livret A"),
    "bank-fee-calculator": ("/blog/frais-incidents-bancaires-plafonds/", "Plafonds des frais d’incidents bancaires"),
    "budget-planner": ("/blog/budget-mensuel-positif-decouvert-avant-paie/", "Suivre son solde avant la paie"),
    "closing-cost-calculator": ("/guides/budget-achat-frais-notaire/", "Préparer les frais d’un achat immobilier"),
    "emergency-fund-calculator": ("/blog/reconstituer-epargne-precaution-apres-imprevu/", "Reconstituer une réserve après un imprévu"),
    "fixed-deposit-calculator": ("/blog/compte-a-terme-retrait-anticipe-calcul-interets/", "Calculer l’effet d’un retrait anticipé"),
    "income-tax-calculator": ("/impot-revenu-france/", "Simulateur français d’impôt sur le revenu"),
    "insurance-premium-budget": ("/guides/assurance-habitation-budget-franchise/", "Prime et franchise en assurance habitation"),
    "invoice-total-calculator": ("https://www.service-public.gouv.fr/entreprendre/vosdroits/F31808", "Service Public Entreprendre — Mentions obligatoires d’une facture"),
    "overdraft-cost-calculator": ("/blog/frais-incidents-bancaires-plafonds/", "Vérifier quels frais entrent dans un plafond"),
    "payment-fee-calculator": ("/gross-up-calculator/", "Retrouver le brut à partir du montant net"),
    "salary-calculator": ("/guides/comprendre-salaire-brut-net/", "Lire le brut, le net et le net imposable sur une fiche de paie"),
}
