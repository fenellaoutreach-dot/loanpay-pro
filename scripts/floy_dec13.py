"""Floy SEO day 06/30 | 2026-12-13."""
NEWS = "nasdaq-100-cinq-entrees-recomposition-decembre-2026"
TAX = "ehpad-reduction-impot-facture-apa-reste-charge"
RET = "retraite-comparer-deux-pensions-budget-mensuel"
ETF = "etf-comprendre-dic-risques"
PEA = "transfert-pea-anciennete-frais-lignes"
HOME = "emploi-domicile-avance-immediate-credit-impot-tresorerie"
AVIS = "avis-impot-verifier"
PROG = "retraite-progressive-salarie-temps-partiel-budget"
BUD = "budget-mensuel-positif-decouvert-avant-paie"
STAMP = "2026-12-13T07:00:00Z"

TOOL = ("Deux pensions face au même budget mensuel",
        [("Dépenses mensuelles, charges annuelles comprises (€)", 2050),
         ("Autres ressources mensuelles disponibles (€)", 100),
         ("Pension mensuelle disponible, scénario A (€)", 1750),
         ("Pension mensuelle disponible, scénario B (€)", 1920)],
        """const marginA=b+c-a,marginB=b+d-a;
        const label=n=>n<0?'manque '+eur(-n):n===0?'équilibre':'excédent '+eur(n);
        return 'A : '+label(marginA)+' · B : '+label(marginB)+' · Écart annuel B moins A : '+eur(12*(d-c));""",
        "Montants après impôt pour un même ménage, exprimés en euros de même pouvoir d’achat. Un écart annuel correspond à douze mois complets de pension.")

POSTS = [
    [RET,"Finances personnelles","Deux dates de départ en retraite : quel budget mensuel dans chaque scénario ?",
     "Comparez deux pensions estimées au même budget après impôt. Le simulateur et le classeur Excel distinguent le manque mensuel de l’écart sur douze mois.",
     "https://www.info-retraite.fr/portail-info/services/mon-estimation-retraite","Union Retraite — Mon estimation retraite","retirement-planner",[
     ("Relever deux estimations comparables","Dans votre compte Info Retraite, ouvrez Mon estimation retraite et choisissez deux dates de départ. Notez pour chacune la date, le montant, sa périodicité et la convention affichée. Le service utilise les éléments de carrière connus des régimes : vérifiez les périodes manquantes avant de comparer des résultats. Le calcul ci-dessous commence là où cette estimation s’arrête : que restera-t-il au ménage après ses dépenses ?"),
     ("Passer de la pension annoncée au montant disponible","Un montant brut ne finance pas directement le loyer. Utilisez pour les deux scénarios une pension après prélèvements sociaux et après impôt, avec une hypothèse fiscale cohérente. Si le futur impôt reste incertain, refaites le calcul avec deux hypothèses et notez-les dans le classeur. Pour un couple, si vous saisissez les charges du foyer entier, ajoutez les ressources disponibles du conjoint une seule fois."),
     ("Une charge annuelle peut inverser le résultat","Un ménage prévoit 1 950 € de dépenses courantes chaque mois et 1 200 € de charges annuelles supplémentaires. Son besoin mensuel moyen est de 2 050 €. Avec 100 € de ressources hors pension et 1 750 € de pension, il manque 200 € par mois. Une pension de 1 920 € réduit le manque à 30 €. L’amélioration de 170 € par mois représente 2 040 € sur une année complète. Aucun des deux scénarios ne couvre encore tout le budget."),
     ("Tester un changement à la fois","Dans le classeur, dupliquez la feuille avant de modifier une hypothèse. Si un crédit de 160 € par mois prend fin avant le second départ, conservez la première comparaison à charges constantes puis calculez séparément le nouveau budget. Dans l’exemple, le manque de 30 € devient un excédent de 130 €. Vous pouvez ainsi distinguer l’effet de la pension de celui de la fin du prêt."),
     ("Lire l’année de transition séparément","Une pension débutant en octobre ne fournit pas douze mensualités pendant cette année civile. Placez sur un calendrier le dernier salaire, le premier versement de chaque régime et les factures annuelles. Le simulateur décrit le budget une fois le rythme mensuel installé. Il ne calcule ni les droits acquis, ni la valeur de salaires ou de pensions auxquels on renoncerait en choisissant une autre date.")]],
    [TAX,"Fiscalité","Facture d’EHPAD : quelle somme déclarer après l’APA ?",
     "De la facture annuelle aux cases 7CD et 7CE, reconstituez les dépenses réellement payées, écartez les soins et vérifiez l’effet du plafond par résident.",
     "https://www.impots.gouv.fr/particulier/questions/je-suis-entree-en-etablissement-pour-personne-dependante-comment-puis-je","DGFiP — Frais d’hébergement en établissement","impot-revenu-france",[
     ("Partir de l’attestation du résident","Demandez à l’établissement le détail annuel par résident et par nature de dépense. Pour ouvrir droit à la réduction, il faut supporter des dépenses de dépendance. Les frais d’hébergement peuvent alors entrer dans le calcul. Un appartement en résidence avec des frais de logement seuls ne suffit pas. Écartez les soins et rapprochez les sommes des paiements effectivement supportés dans l’année."),
     ("Vérifier où figure l’APA","Une allocation personnalisée d’autonomie versée directement à l’établissement peut déjà diminuer la facture. Si l’attestation indique un reste à charge net, retirer une seconde fois l’APA sous-estimerait la déclaration. À l’inverse, si elle présente le coût avant aides, retranchez les aides reçues pour ces mêmes frais, y compris celles versées sur le compte du résident. Gardez la notification et demandez un détail si les deux documents ne couvrent pas la même période."),
     ("Une facture brute de 11 400 €","Prenons 9 600 € d’hébergement et 1 800 € de dépendance, avant aides. Une APA de 1 200 € et une aide au logement de 600 € laissent 9 600 € effectivement supportés. La réduction théorique atteint 25 % de 9 600 €, soit 2 400 €. Si l’impôt disponible pour cette réduction est de 1 900 €, le gain effectif est de 1 900 €. Les 500 € restants ne sont pas remboursés."),
     ("Deux résidents et un plafond individuel","Pour deux membres du foyer ayant chacun des dépenses éligibles, préparez deux lignes distinctes. Avec des restes à charge respectifs de 13 000 € et 4 000 €, les bases plafonnées sont 10 000 € et 4 000 €. La réduction théorique totale atteint 3 500 €. Transférer les 3 000 € excédentaires du premier résident vers le plafond inutilisé du second fausserait le résultat."),
     ("Reporter la dépense sans appliquer soi-même le taux","La DGFiP renvoie aux cases 7CD et 7CE de la déclaration 2042 RICI. Suivez la notice de l’année déclarée et inscrivez par personne les dépenses éligibles payées, nettes des aides. Ne saisissez pas le quart de la dépense. Si le conjoint resté chez lui emploie une aide à domicile, classez ces factures séparément : elles relèvent d’un autre dispositif et ne doivent pas augmenter la facture de l’établissement.")]],
    [NEWS,"Actualités financières","Nasdaq-100 : Anthropic, GM et Hilton parmi les cinq entrées du 21 décembre",
     "Nasdaq a annoncé cinq entrées et cinq sorties après la clôture du 11 décembre. Voici les sociétés concernées et comment lire le changement dans un ETF.",
     "https://www.globenewswire.com/news-release/2026/12/12/3420290/6948/en/nasdaq-announces-annual-reconstitution-of-the-nasdaq-100-index.html","Nasdaq — Communiqué du 11 décembre 2026","investment-return-calculator",[
     ("Une annonce vendredi soir à New York","Nasdaq a publié vendredi 11 décembre à 20 heures, heure de New York, les résultats de sa recomposition annuelle. Il était déjà samedi en France métropolitaine. Le changement doit prendre effet avant l’ouverture du marché américain lundi 21 décembre. Un relevé de portefeuille arrêté le 13 décembre peut donc encore présenter l’ancienne composition."),
     ("Qui entre et qui sort ?","Les cinq nouveaux membres annoncés sont Anthropic, General Motors, Hilton Worldwide, Kimberly-Clark et Medline. Les cinq sortants sont Alnylam Pharmaceuticals, CoreWeave, DexCom, Microchip Technology et Old Dominion Freight Line. L’entrée d’Anthropic avait déjà été annoncée le 3 décembre dans le cadre de la procédure d’admission accélérée. La nouvelle information du vendredi est la composition complète de la révision."),
     ("Pourquoi un constructeur et un hôtelier figurent sur la liste","Le Nasdaq-100 suit de grandes sociétés non financières cotées au Nasdaq. L’automobile et l’hôtellerie peuvent donc y côtoyer l’intelligence artificielle. La sortie d’une société de cet indice ne retire pas en elle-même ses actions de la cote. Pour un épargnant qui détient directement une action sortante, le nombre de titres en portefeuille ne change pas du seul fait de cette annonce."),
     ("Ce que voit le détenteur français d’un ETF","Vérifiez le nom exact de l’indice dans le document d’informations clés du fonds. Un ETF sur le Nasdaq-100 et un ETF sur le Nasdaq Composite ne suivent pas le même panier. Pour un fonds répliquant le premier, la référence changera à la date annoncée. La mise en œuvre dépend du mode de réplication. Consultez ensuite l’inventaire daté du fonds plutôt que de déduire ses positions d’une ancienne fiche commerciale."),
     ("Cinq entrées ne disent rien de leur poids futur","Exemple illustratif : dans une exposition de 8 000 €, une pondération hypothétique de 0,5 % représente 40 €. Il serait incorrect d’attribuer automatiquement 1 % à chacun des cent noms. Le communiqué annonce des changements de membres ; il ne donne ni rendement attendu ni garantie de hausse pour une action entrante. Pour une position évaluée en euros, l’effet du change dépend aussi des caractéristiques du fonds.")]]
]

def register(blog):
    if any(post[0] == RET for post in blog.POSTS):
        return
    blog.POSTS[:0] = POSTS
    for slug, kind in [(NEWS,"chart"),(RET,"wallet"),(TAX,"doc")]:
        blog.PUBLISHED[slug] = STAMP
        blog.SOURCE_CONSULTED[slug] = STAMP[:10]
        blog.ART[slug] = (slug,kind)
    blog.EXTRA_SOURCES[NEWS] = [("Barron’s — Entrées et sorties, 12 décembre","https://www.barrons.com/articles/anthropic-nasdaq-100-stock-additions-7a4e0f00")]
    blog.EXTRA_SOURCES[TAX] = [("CNSA — Aides fiscales en établissement","https://www.pour-les-personnes-agees.gouv.fr/vivre-dans-un-ehpad/aides-financieres-en-ehpad/les-aides-fiscales-en-etablissement")]
    blog.EXTRA_SOURCES[RET] = [("Union Retraite — Estimer le montant de sa pension","https://conseiller.info-retraite.fr/question/quel-sera-le-montant-de-ma-retraite")]
    blog.RELATED_POSTS.update({RET:[PROG,BUD,TAX],TAX:[HOME,AVIS],NEWS:[ETF,PEA]})
    changes = {
        ETF:(NEWS,"Identifier la version de l’indice suivie","Sur deux fiches datées, relevez le nom de l’indice, la date de composition et la politique de distribution. Une société présente sur la première et absente sur la seconde peut simplement être sortie de l’indice entre les deux dates. Pour mesurer l’écart de suivi, comparez le fonds et sa référence sur la même période, dans la même devise et avec le même traitement des dividendes."),
        HOME:(TAX,"Un conjoint reste à domicile pendant que l’autre entre en EHPAD","Tenez deux relevés : heures d’aide et aides reçues au domicile d’un côté, frais d’hébergement et de dépendance nets des aides de l’établissement de l’autre. Pour 600 € de services au domicile dont 150 € financés par une aide, la dépense restant à examiner au titre de l’emploi à domicile est de 450 €. Ne la reportez pas sur l’attestation annuelle de l’établissement."),
        PROG:(RET,"Préparer le passage du temps partiel à la pension complète","Un salaire disponible de 1 050 € et une fraction de pension de 640 € donnent 1 690 € par mois pendant la transition. Pour tester le départ définitif, remplacez ces deux lignes par l’estimation de pension complète. Ajouter cette estimation à la fraction déjà comptée surestimerait le revenu. Repérez aussi le mois du dernier salaire : le budget de transition peut différer du premier mois complet.")
    }
    for post in blog.POSTS:
        if post[0] in changes:
            target, heading, paragraph = changes[post[0]]
            post[-1].append((heading, paragraph))
            blog.REVISED[post[0]] = STAMP
            blog.RELATED_POSTS[post[0]] = [target,*blog.RELATED_POSTS.get(post[0],[])]
