"""French tax and banking articles published on 9 December 2026."""
DON = "dons-report-cinq-ans-plafond-revenu-imposable"
REJET = "prelevement-rejete-deux-fois-remboursement-frais"
FRAIS = "frais-incidents-bancaires-plafonds"
MEDIATION = "reclamation-banque-saisir-mediateur"
AVIS = "avis-impot-verifier"
SOURCE_DON = "https://bofip.impots.gouv.fr/bofip/5873-PGP.html/identifiant%3DBOI-IR-RICI-250-30-20250715"
SOURCE_REJET = "https://www.service-public.gouv.fr/particuliers/vosdroits/F20752"
SOURCE_FRAIS = "https://www.service-public.gouv.fr/particuliers/vosdroits/F18777"
SOURCE_REDUCTION = "https://www.impots.gouv.fr/particulier/questions/quelle-est-la-difference-entre-une-reduction-et-un-credit-dimpot"
STAMP = "2026-12-09T06:58:00Z"

articles = [
    [DON, "Fiscalité", "Dons aux associations : comment utiliser un report sur cinq ans ?",
     "Suivez les dons qui dépassent le plafond annuel, utilisez les plus anciens en premier et distinguez excédent de dons et réduction inutilisée.",
     SOURCE_DON, "Direction générale des finances publiques — BOFiP", "impot-revenu-france", [
        ("Quel montant inscrire dans votre suivi ?",
         "Pour un don relevant du régime ordinaire à 66 %, comparez le montant versé à 20 % du revenu imposable du foyer. L’excédent de versement peut être utilisé au cours des cinq années suivantes. Dans votre tableau, inscrivez des euros de dons : c’est seulement après avoir déterminé la base retenue pour l’année que vous calculez la réduction. Ce guide traite des dons de particuliers relevant du taux ordinaire. Pour un don bénéficiant d’un taux majoré, identifiez d’abord sa rubrique et son plafond spécifique."),
        ("Suivre le même don sur deux déclarations",
         "Un foyer dispose d’un revenu imposable de 25 000 € et verse 6 200 € à un organisme éligible au taux ordinaire. Sans report antérieur, son plafond de dons est de 5 000 €. Sa réduction calculée atteint 3 300 € et le versement encore disponible est de 1 200 €. Le reçu reste établi pour 6 200 €. Conservez-le avec une note indiquant la part utilisée. Réinscrire les 6 200 € intégralement l’année suivante ferait compter deux fois 5 000 €."),
        ("Dans quel ordre utiliser plusieurs années de dons ?",
         "Imaginez qu’au cours de l’année suivante le revenu imposable tombe à 10 000 € et que le foyer donne encore 1 500 €. La limite de 2 000 € accueille d’abord les 1 200 € reportés. Il reste 800 € de place pour le versement récent. La réduction calculée atteint 1 320 €. Les 700 € encore disponibles proviennent du nouveau don et gardent son année d’origine. En présence de plusieurs reports, classez-les du plus ancien au plus récent avant de répartir le plafond."),
        ("Que se passe-t-il si l’impôt est trop faible ?",
         "Reprenons la première année. Si l’impôt disponible pour imputer la réduction est de 2 500 €, les 3 300 € calculés ne procurent que 2 500 € de baisse dans cet exemple sans autre avantage fiscal. Les 800 € de réduction inutilisée ne viennent pas grossir le report de dons. Le tableau de l’année suivante commence toujours à 1 200 €. Gardez deux colonnes distinctes, l’une pour la base de dons reportable, l’autre pour l’effet sur votre impôt."),
        ("Comment vérifier le millésime avant validation ?",
         "Pour chaque versement, notez la date, l’organisme, le montant du reçu, la base déjà retenue et le reliquat. Un don de 2026 dépassant le plafond peut, selon les règles consultées le 9 décembre 2026, alimenter les années de revenus 2027 à 2031 incluses. Les années de revenus et les dates de dépôt des déclarations sont deux repères différents. Ne décalez pas la première année du tableau à celle de réception de l’avis."),
        ("Un contrôle qui prend deux minutes",
         "Sur la déclaration de l’année, repérez les lignes des dons courants et des reports classés par année. Rapprochez-les de l’avis précédent et de vos reçus. Si votre tableau comporte deux lignes pour un seul virement, vérifiez si l’une est simplement un reçu annuel récapitulatif. Pour un écart persistant, interrogez votre service des impôts avec le millésime, la base retenue et le reliquat que vous obtenez. Transmettez vos pièces par votre espace sécurisé.")
     ]],
    [REJET, "Banques", "Même prélèvement rejeté deux fois : quels frais réclamer à la banque ?",
     "Rapprochez les deux tentatives d’une même échéance, chiffrez les frais de rejet à rembourser et régularisez la facture auprès du créancier.",
     SOURCE_REJET, "Service Public — Prélèvement bancaire", "bank-fee-calculator", [
        ("Comment reconnaître la même échéance ?",
         "Un fournisseur peut représenter un prélèvement après un premier refus pour manque de provision. Si cette même opération est rejetée une deuxième fois, la banque doit rembourser les nouveaux frais de rejet qu’elle aurait facturés. Commencez par rapprocher le nom du créancier, le montant, la facture et les dates des deux tentatives. Une référence de mandat peut couvrir plusieurs mensualités : sa répétition seule ne permet pas de conclure."),
        ("Un exemple avec deux débits de frais différents",
         "La facture d’électricité de novembre s’élève à 42 €. La banque refuse un premier passage et facture 16 €, puis refuse une seconde tentative pour la même facture et facture 12 €. Dans cet exemple, la contestation porte sur les 12 € du second passage. Si la banque les recrédite, le coût bancaire passe de 28 € à 16 €. Les 42 € restent à régler au fournisseur. Sur le relevé, vérifiez séparément le crédit de 12 € et le paiement de la facture."),
        ("Si la première facture est inférieure à 20 €",
         "Dans le cas général, les frais du premier rejet sont limités au plus petit des deux montants : l’ordre rejeté ou 20 €. Pour une facture de 9 € avec deux frais de 15 €, la première ligne dépasse déjà le plafond de 6 €. À cette somme s’ajoutent les 15 € facturés pour la seconde présentation de la même échéance. La demande chiffrée atteint 21 €, sous l’hypothèse qu’aucune restitution n’a déjà eu lieu. Vérifiez aussi les conditions tarifaires de votre compte."),
        ("Deux mensualités identiques, un seul fournisseur",
         "Si le fournisseur présente 42 € pour novembre et 42 € pour décembre, les montants et le mandat peuvent être identiques alors que les dettes sont distinctes. Demandez au service client un relevé des tentatives rattachées à chaque facture, surtout si une relance de novembre est intervenue en décembre. Identifiez la facture encore ouverte avant de la payer. Si vous choisissez un virement, convenez du sort de la prochaine présentation pour éviter un double règlement."),
        ("Un message que la banque peut vérifier",
         "Dans la messagerie bancaire, indiquez par exemple : « L’échéance de 42 € du fournisseur X, facture n° A, a été présentée les 3 et 8. Mon relevé indique des frais de 16 € puis 12 €. Vous trouverez la confirmation du fournisseur qui rattache les deux présentations à la même échéance. Je demande la restitution des 12 € et le détail de votre calcul. » Ajustez les chiffres si une remise partielle apparaît déjà au crédit."),
        ("Clore le dossier avec deux rapprochements",
         "Une mention « dossier traité » peut concerner uniquement la réclamation bancaire. Conservez le justificatif du remboursement des frais avec la réponse de la banque. Du côté fournisseur, conservez la confirmation que le paiement a été affecté à la bonne facture. Si la banque refuse, demandez le motif précis par écrit et utilisez le circuit de réclamation de votre établissement. Une facture régularisée et des frais contestés peuvent avancer à des rythmes différents.")
     ]]
]

def register(blog):
    if any(p[0] == DON for p in blog.POSTS):
        return
    blog.POSTS[:0] = articles
    for slug in (DON, REJET):
        blog.PUBLISHED[slug] = STAMP
        blog.SOURCE_CONSULTED[slug] = STAMP[:10]
    blog.ART[DON] = ("Calendrier des années de report d’un don", "calendar")
    blog.ART[REJET] = ("Banque et suivi de deux présentations d’une facture", "bank")
    blog.EXTRA_SOURCES[DON] = [("DGFiP — Réduction et crédit d’impôt", SOURCE_REDUCTION)]
    blog.EXTRA_SOURCES[REJET] = [("Service Public — Frais d’incidents", SOURCE_FRAIS)]
    blog.RELATED_POSTS[DON] = [AVIS, "avance-credit-impot-janvier-2027-modifier-10-decembre"]
    blog.RELATED_POSTS[REJET] = [FRAIS, MEDIATION, "prelevement-sepa-autorise-remboursement-facture"]
    changes = {
        FRAIS: ("Rapprocher un remboursement reçu le mois suivant",
                "Un relevé de décembre peut montrer 18 € puis 12 € de frais, alors que le remboursement de 12 € arrive début janvier. Pour reconstituer votre coût, associez le crédit de janvier aux frais de décembre en conservant les dates réelles des écritures. Le montant net de cet ensemble est alors 18 €. Pour contrôler votre solde au 31 décembre, gardez en revanche la sortie de 30 € : la restitution n’était pas encore créditée."),
        MEDIATION: ("Quand une remise commerciale couvre une partie de la demande",
                "Vous avez réclamé 21 € et reçu 8 € accompagnés de la mention « geste commercial ». Joignez la ligne au dossier, précisez que le montant restant en discussion est de 13 €, et reprenez la formulation exacte de la réponse. Si le courrier évoque une transaction ou un règlement définitif, relisez les conditions avant de répondre. Un dossier chiffré distingue le remboursement déjà perçu, la demande en cours et les frais futurs simplement anticipés."),
        AVIS: ("Comparer le reçu de don avec la base retenue sur l’avis",
               "Un reçu de 6 200 € peut coexister avec une base annuelle de 5 000 € et une réduction calculée de 3 300 € au taux ordinaire. Avant de signaler une erreur de saisie, vérifiez si le plafond a laissé un excédent de versement de 1 200 €. Reportez dans votre suivi le montant du don restant, son année et les déclarations déjà utilisées. Gardez à part l’impôt effectivement économisé.")
    }
    for p in blog.POSTS:
        if p[0] in changes:
            p[-1].append(changes[p[0]])
            blog.REVISED[p[0]] = STAMP
            target = DON if p[0] == AVIS else REJET
            blog.RELATED_POSTS[p[0]] = [*blog.RELATED_POSTS.get(p[0], []), target]
    blog.EXTRA_SOURCES.setdefault(AVIS, []).append(("BOFiP — Suivi du report des dons", SOURCE_DON))
