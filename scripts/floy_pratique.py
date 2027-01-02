"""Interactive worksheets and editorial additions for the French site."""
from html import escape
import floy_blog as blog
import floy_dec09
import floy_dec10
import floy_dec11
import floy_dec12
import floy_dec13
import floy_dec14
import floy_dec15
import floy_dec16
import floy_dec17
import floy_dec18
import floy_dec18b
import floy_dec19
import floy_dec20
import floy_dec21
import floy_dec21pm
import floy_dec21late
import floy_dec22
import floy_dec24
import floy_dec24b
import floy_dec25
import floy_dec26
import floy_dec28
import floy_dec28b
import floy_comparatifs
import floy_dec30
import floy_dec31
import floy_jan01
import floy_jan01b
import floy_jan02
import floy_jan02b
import floy_jan02c
import floy_jan02d
import floy_jan02e
import floy_jan02f
import floy_jan02g
import floy_jan02h
import floy_jan02i
import floy_jan02j
import floy_jan02k

NOEL = "budget-noel-cadeaux-repas-sans-decouvert"
KWH = "calcul-consommation-electrique-appareil-kwh-euros"
JARDIN = "credit-impot-jardinage-plafond-facture"
EAU = "degat-des-eaux-locataire-declaration-assurance"
AVIS = "avis-impot-verifier"
REPAS = "titres-restaurant-frais-reels-repas-salarie"
LOYER = "preavis-location-demenagement-double-loyer-calcul"
STAMP = "2026-12-07T20:14:00Z"

NEW = [
[NOEL,"Budget","Budget de Noël : combien dépenser en cadeaux sans finir à découvert ?",
"Calculez le montant disponible jusqu’à la prochaine paie, puis répartissez-le entre cadeaux, repas et trajet. Tableau Excel gratuit à compléter.",
"https://www.mesquestionsdargent.fr/budget/pilote-budget-pilote-depenses","Mes questions d’argent — Banque de France","budget-planner",[
("Quel montant pouvez-vous consacrer aux fêtes ?","Le bon point de départ est le solde qui restera juste avant votre prochain revenu. Prenez le solde disponible aujourd’hui, retirez les paiements déjà engagés qui ne sont pas encore débités, puis les dépenses indispensables à venir et la marge que vous voulez préserver. Ce qui reste finance toutes les fêtes, transport et repas compris. Si le résultat est négatif, réduisez les engagements avant de prévoir de nouveaux achats."),
("Un exemple du 8 décembre au 3 janvier","Camille voit 1 120 € sur son compte. Une carte à débit différé prélèvera encore 170 €. D’ici au prochain salaire, elle prévoit 510 € de prélèvements, 120 € de courses ordinaires et 40 € de transport quotidien. Elle garde 100 € pour un imprévu. Il reste 180 € pour Noël. Les billets de train à 62 €, le repas partagé à 48 € et les frais de livraison à 10 € laissent 60 € pour les cadeaux, soit 15 € par personne pour quatre proches."),
("Comment éviter de compter deux fois un achat","Une commande de 32 € passée hier peut déjà réduire le solde disponible affiché par la banque. Comparez le détail de la carte au montant disponible. Si la banque a réservé les 32 €, laissez-les hors des opérations en attente dans le calcul. Si vous utilisez le solde comptable avant réservation, déduisez-les une seule fois. Conservez la même convention pour tout le tableau."),
("Quand un remboursement familial arrive en janvier","Camille avance finalement les 90 € du repas et deux proches lui rendront 42 € le 5 janvier. Le repas lui coûtera bien 48 € à terme, mais il immobilise 90 € avant le salaire. Son enveloppe cadeaux immédiate tombe à 18 €. Un virement avant les courses ou une répartition des achats entre convives change le calendrier sans augmenter le budget total."),
("Tester une réduction sans toucher aux dépenses essentielles","Il manque 30 € pour respecter votre plafond ? Écrivez deux choix chiffrés. Un échange de cadeaux à deux bénéficiaires au lieu de quatre économise 30 € avec le plafond de départ. Un retrait en magasin économise seulement 10 € de livraison si le trajet ne coûte rien. Cette comparaison évite de réduire au hasard une dépense nécessaire pour conserver un achat facultatif."),
("Le contrôle à faire avant le dernier achat","Ouvrez le tableau et remplacez les prévisions par les montants réellement débités. Vérifiez aussi le calendrier des paiements fractionnés : un premier débit de 20 € pour un achat de 80 € laisse 60 € à financer plus tard. Notez ces échéances dans le budget suivant. Un retour de marchandise en cours ne reconstitue votre trésorerie que lorsque le remboursement arrive."),
("Préparer le prochain Noël","Gardez le coût final par catégorie. Pour un total de 240 €, mettre de côté 20 € pendant douze mois permet de reconstituer la même enveloppe si votre budget le permet. Si vous commencez en avril pour acheter début décembre, huit versements de 30 € donnent le même total. Revenez sur cette estimation dès que vous connaissez le coût du trajet.")]],
[KWH,"Budget","Calcul de consommation électrique : des watts aux kWh et aux euros",
"Estimez le coût d’un appareil avec sa puissance, sa durée de marche et votre prix du kWh. Comparez heures creuses et heures pleines sur un exemple.",
"https://www.energie-info.fr/fiche_pratique/prix-de-lelectricite-et-du-gaz-que-payons-nous/","Médiateur national de l’énergie — Énergie-Info","budget-planner",[
("Comment calculer les kWh d’un appareil ?","Multipliez la puissance moyenne en watts par le nombre d’heures de fonctionnement, puis divisez par 1 000. Multipliez les kWh obtenus par le prix TTC du kWh de votre contrat. Un radiateur de 1 500 W fonctionnant réellement à pleine puissance deux heures par jour pendant 30 jours consomme 90 kWh. À un tarif fictif de 0,22 €/kWh, cela représente 19,80 € hors abonnement."),
("Quel prix prendre sur la facture ?","Cherchez la ligne de consommation correspondant à la période, à l’option tarifaire et au contrat concernés. Utilisez un prix toutes taxes comprises par kWh si disponible. Diviser la facture totale par les kWh incorpore aussi la part fixe. Cela surestime généralement l’économie obtenue en utilisant moins un appareil lorsque l’abonnement reste identique. Pour une période avec changement de tarif, calculez les deux intervalles séparément."),
("Deux heures branché ou deux heures de chauffe ?","Un thermostat coupe la chauffe quand la température souhaitée est atteinte. Si le radiateur de l’exemple chauffe 15 minutes par heure pendant huit heures, cela équivaut à deux heures à pleine puissance. En saisissant huit heures, vous obtiendriez 360 kWh sur le mois, quatre fois plus. Si le taux de marche est inconnu, testez plusieurs hypothèses et conservez une fourchette."),
("Lire une étiquette exprimée en cycles","Un lave-linge indique par exemple 48 kWh pour 100 cycles sur le programme de référence. Pour 18 cycles comparables, comptez 48 × 18 ÷ 100 = 8,64 kWh, soit 1,90 € à 0,22 €/kWh. Le programme et la charge peuvent modifier ce résultat. Pour un réfrigérateur étiqueté à 210 kWh par an, la moyenne mensuelle indicative est de 17,5 kWh. Évitez de multiplier encore ce chiffre par 24."),
("Heures creuses : combien rapporte le décalage ?","Avec des prix fictifs de 0,25 € en heures pleines et 0,17 € en heures creuses, déplacer 30 kWh d’une plage à l’autre économise 2,40 €. Pour un appareil utilisant 60 kWh en heures pleines et 30 en heures creuses, le coût total est de 15 € + 5,10 € = 20,10 €. Lancez le calcul deux fois, une fois par plage. Pour changer de contrat, comparez aussi le coût annuel de l’abonnement et les autres usages du foyer."),
("Confronter l’estimation à la consommation du logement","Notez les index du compteur au début et à la fin d’une semaine, aux mêmes heures. La différence inclut tous les appareils du logement. Une hausse de 12 kWh alors que votre estimation en prévoit 20 peut aussi traduire une baisse du chauffage ou une absence. Comparez des semaines de température et d’occupation similaires avant d’attribuer la variation à un seul équipement."),
("Remplacer ou conserver l’appareil ?","Supposons qu’un appareil neuf économise 80 kWh par an. À 0,22 €, le gain annuel atteint 17,60 €. Un surcoût de 110 € entre deux modèles neufs s’amortit en environ 6,25 ans à prix constant. Pour remplacer un appareil encore fonctionnel, reprenez le coût complet du remplacement et tenez compte des frais éventuels de réparation. Le calcul énergétique seul ne tranche pas cette décision.")]]
]

def register():
    if any(p[0] == NOEL for p in blog.POSTS):
        return
    blog.POSTS[:0] = NEW
    for slug in (NOEL,KWH):
        blog.PUBLISHED[slug] = STAMP
        blog.SOURCE_CONSULTED[slug] = STAMP[:10]
    blog.ART[NOEL] = ("Portefeuille et budget des cadeaux de Noël","wallet")
    blog.ART[KWH] = ("Consommation électrique d’un appareil","energy")
    blog.EXTRA_SOURCES[KWH] = [("ADEME — Consommation des appareils ménagers","https://agirpourlatransition.ademe.fr/particuliers/economiser/energie/consommation-appareils-menagers")]
    blog.RELATED_POSTS[NOEL] = ["budget-depenses-irregulieres","budget-mensuel-positif-decouvert-avant-paie"]
    blog.RELATED_POSTS[KWH] = ["facture-regularisation-electricite-mensualites-budget","budget-50-30-20-depenses-essentielles"]
    for slug in (JARDIN,EAU,AVIS,REPAS,LOYER):
        blog.REVISED[slug] = max(blog.REVISED.get(slug,""),STAMP)
    blog.EXTRA_SOURCES.setdefault(JARDIN,[]).append(("DGFiP — Plafonds des services à la personne, revenus 2026","https://simulateur-ir-ifi.impots.gouv.fr/calcul_impot/2027/aides/reductions_s.htm"))

    floy_dec09.register(blog)
    floy_dec10.register(blog)
    floy_dec11.register(blog)
    floy_dec12.register(blog)
    floy_dec13.register(blog)
    floy_dec14.register(blog)
    floy_dec15.register(blog)
    floy_dec16.register(blog)
    floy_dec17.register(blog)
    floy_dec18.register(blog)
    floy_dec18b.register(blog)
    floy_dec19.register(blog)
    floy_dec20.register(blog)
    floy_dec21.register(blog)
    floy_dec21pm.register(blog)
    floy_dec21late.register(blog)
    floy_dec22.register(blog)
    floy_dec24.register(blog)
    floy_dec24b.register(blog)
    floy_dec25.register(blog)
    floy_dec26.register(blog)
    floy_dec28.register(blog)
    floy_dec28b.register(blog)
    floy_comparatifs.register(blog)
    floy_dec30.register(blog)
    floy_dec31.register(blog)
    floy_jan01.register(blog)
    floy_jan01b.register(blog)
    floy_jan02.register(blog)
    floy_jan02b.register(blog)
    floy_jan02c.register(blog)
    floy_jan02d.register(blog)
    floy_jan02e.register(blog)
    floy_jan02f.register(blog)
    floy_jan02g.register(blog)
    floy_jan02h.register(blog)
    floy_jan02i.register(blog)
    floy_jan02j.register(blog)
    floy_jan02k.register(blog)
    blog.REVISED[AVIS] = max(blog.REVISED[AVIS], "2026-12-09T12:14:00Z")

TOOLS = {
    floy_dec16.TAX: floy_dec16.TOOL,
    floy_dec13.RET: floy_dec13.TOOL,
    floy_dec10.FUEL: floy_dec10.FUEL_TOOL,
    NOEL: ("Quel budget reste-t-il pour les cadeaux ?",[("Solde disponible (€)",1120),("Débits en attente hors solde (€)",170),("Besoins courants à venir (€)",670),("Marge à préserver (€)",100),("Repas, trajet et livraison (€)",120)],"const r=a-b-c-d-e;return r<0?'Manque à couvrir : '+eur(-r):'Disponible pour les cadeaux : '+eur(r)", "Saisissez les montants restant à payer avant votre prochain revenu. Un remboursement attendu reste exclu tant qu’il n’est pas crédité."),
    KWH: ("Simulateur de consommation électrique",[("Puissance moyenne (W)",1500),("Heures de marche par jour",2),("Nombre de jours",30),("Prix TTC du kWh (€)",0.22)],"if(b>24||!Number.isInteger(c)||c<1)return 'Vérifiez les heures (0 à 24) et les jours entiers (1 ou plus).';const k=a*b*c/1000;return fmt.format(k)+' kWh · '+eur(k*d)+' hors abonnement'", "Tarif fictif à remplacer par le vôtre. Pour 15 minutes, saisissez 0,25 heure. Calcul à puissance constante."),
    JARDIN: ("Simulateur du crédit d’impôt jardinage",[("Entretien éligible payé cette année (€)",5200),("Aides à déduire, hors avance fiscale (€)",400),("Plafond global encore disponible avant jardinage (€)",4400),("Avance fiscale déjà reçue pour ces travaux (€)",0)],"if(b>a)return 'Les aides dépassent la dépense. Vérifiez vos montants.';const base=Math.min(a-b,5000,c);return 'Base : '+eur(base)+' · Crédit estimé : '+eur(base/2)+' · Écart après avance : '+eur(base/2-d)", "Revenus 2026. Cumulez les petits travaux éligibles du foyer. Base limitée à 5 000 € et au plafond de dépenses restant, puis multipliée par 50 %. Exemple hors plafonnement global des avantages fiscaux. Un écart négatif signale une avance à vérifier, sans préjuger du solde fiscal.")
}

TOOLS.update(floy_dec17.TOOLS)
TOOLS.update(floy_dec28b.TOOLS)
TOOLS.update(floy_dec18.TOOLS)
TOOLS.update(floy_dec18b.TOOLS)
TOOLS.update(floy_dec19.TOOLS)
TOOLS.update(floy_dec20.TOOLS)
TOOLS.update(floy_dec21.TOOLS)
TOOLS.update(floy_dec21pm.TOOLS)
TOOLS.update(floy_dec21late.TOOLS)
TOOLS.update(floy_dec22.TOOLS)
TOOLS.update(floy_dec24.TOOLS)
TOOLS.update(floy_comparatifs.TOOLS)
TOOLS.update(floy_dec30.TOOLS)
TOOLS.update(floy_dec31.TOOLS)
TOOLS.update(floy_jan01b.TOOLS)
TOOLS.update(floy_jan02.TOOLS)
TOOLS.update(floy_jan02b.TOOLS)
TOOLS.update(floy_jan02c.TOOLS)
TOOLS.update(floy_jan02d.TOOLS)
TOOLS.update(floy_jan02e.TOOLS)
TOOLS.update(floy_jan02f.TOOLS)
TOOLS.update(floy_jan02g.TOOLS)
TOOLS.update(floy_jan02h.TOOLS)
TOOLS.update(floy_jan02i.TOOLS)
TOOLS.update(floy_jan02j.TOOLS)
TOOLS.update(floy_jan02k.TOOLS)

def calculator(slug):
    title,fields,expr,note = TOOLS[slug]
    inputs = ''.join(f'<label style="display:grid;gap:.3em">{escape(label)}<input style="font:inherit;padding:.65rem;border:1px solid #8394a5;border-radius:.5rem;width:100%;min-width:0;box-sizing:border-box" type="number" inputmode="decimal" min="0" max="1000000000" step="any" required value="{value}"></label>' for label,value in fields)
    return f'''<section class="article" id="calcul-pratique"><h2>{title}</h2><p>{note}</p>
    <form style="display:grid;gap:1rem" onsubmit="return false">{inputs}<output aria-live="polite" style="font-weight:700;overflow-wrap:anywhere"></output><button class="primary-action" type="reset">Rétablir l’exemple</button></form>
    <noscript>Activez JavaScript pour modifier le calcul. La méthode est détaillée dans le texte.</noscript>
    <script>(()=>{{const form=document.currentScript.parentElement.querySelector('form'),out=form.querySelector('output'),fmt=new Intl.NumberFormat('fr-FR',{{maximumFractionDigits:3}}),eur=n=>n.toLocaleString('fr-FR',{{style:'currency',currency:'EUR'}});
    function result([a,b,c,d,e]){{{expr}}}
    function update(){{const fields=[...form.querySelectorAll('input')];out.textContent=fields.every(i=>i.validity.valid)?result(fields.map(i=>i.valueAsNumber)):'Complétez chaque champ avec un nombre positif ou nul dans la plage admise.'}}
    form.addEventListener('input',update);form.addEventListener('reset',()=>setTimeout(update,0));update()}})()</script></section>'''

def enrich(out):
    import shutil
    from pathlib import Path
    shutil.copytree(Path(__file__).parent / "floy_documents", out / "documents", dirs_exist_ok=True)
    additions = {k:calculator(k) for k in TOOLS}
    additions[floy_dec16.TAX] += '<p><a download href="/documents/comparatif-quotient-quatre.xlsx">Télécharger la feuille de comparaison du quotient (Excel)</a></p>'
    additions[floy_dec13.RET] += '<p><a download href="/documents/deux-budgets-retraite.xlsx">Télécharger le comparatif de deux budgets de retraite (Excel)</a></p>'
    additions[floy_dec10.FUEL] += '<p><a download href="/documents/comparatif-trajets.xlsx">Télécharger le comparatif de trajets avec carburant, péages et parking (Excel)</a></p>'
    additions[NOEL] += '<p><a download href="/documents/budget-fetes.xlsx">Télécharger le tableau Excel avec formules (XLSX)</a></p>'
    additions[EAU] = """<h2>Déclarer maintenant, compléter le dossier ensuite</h2><p>Ne retardez pas le premier signalement pour attendre tous les devis. Dans le modèle, indiquez « origine à confirmer » si la cause est inconnue. Exemple de suivi : le 8, envoi de trois photos et du descriptif. Le 9, ajout de la facture d’intervention au même dossier. Le 12, envoi du devis avec le numéro de sinistre. Conservez une copie datée de chaque envoi.</p><p><a download href="/documents/declaration-degat-des-eaux.txt">Modèle de déclaration à compléter (TXT)</a> · <a download href="/documents/inventaire-sinistre.pdf">Inventaire des dommages à imprimer (PDF)</a></p>"""
    additions[AVIS] = """<h2>Vérifier un avis d’imposition avec Verif Avis</h2><p><a href="https://www.impots.gouv.fr/verifavis2-api/front">Vérifier sur impots.gouv.fr</a></p><p>Préparez le <strong>numéro fiscal</strong> et la <strong>référence de l’avis</strong> qui figurent sur le même document. Saisissez-les dans le service officiel, puis comparez les informations affichées avec celles de l’avis présenté.</p><dl><dt><strong>Un bailleur vous demande le dernier avis</strong></dt><dd>Le service signale si l’administration connaît un avis plus récent. Demandez alors la version à jour au titulaire du document.</dd><dt><strong>Un avis rectificatif est arrivé</strong></dt><dd>Comparez les dates d’émission pour la même année de revenus. Un avis initial peut avoir été remplacé. Demandez la version à jour avant de conclure à une anomalie.</dd><dt><strong>Le document est à jour mais le solde surprend</strong></dt><dd>Reprenez les retenues à la source et les avances séparément. Une vérification documentaire ne valide pas vos calculs.</dd></dl><p><a href="https://www.impots.gouv.fr/precisions-sur-le-service-de-verification-en-ligne">Consulter les précisions de la DGFiP</a> · <a download href="/documents/controle-avis.pdf">Imprimer la fiche de contrôle (PDF)</a></p>"""
    additions[REPAS] = """<h2>Deux prix de repas dans la même semaine</h2><p>Pour trois déjeuners à 12 € et deux à 8 €, lancez une simulation pour chaque groupe avec la part employeur correspondante. Additionnez les deux résultats. Une moyenne de 10,40 € peut donner un autre résultat si un groupe passe sous le seuil déductible. Écartez les journées sans repas professionnel et gardez les justificatifs par période.</p>"""
    additions[LOYER] = """<h2>Qui paie quoi pendant le chevauchement ?</h2><p>Si votre ancien bail couvre 12 jours sur un mois de 30 jours à 900 € charges incluses, la part correspondante est de 360 €. Ajoutez le premier paiement réellement dû pour le nouveau logement, par exemple 780 €. La sortie de trésorerie des deux loyers atteint 1 140 €. Notez le dépôt de garantie à part, sans anticiper la restitution de l’ancien.</p><p><a href="/prorata-loyer-preavis/">Recalculer le dernier loyer selon les dates du bail</a></p>"""
    for slug,block in additions.items():
        f=out/'blog'/slug/'index.html'
        s=f.read_text(encoding='utf-8')
        marker='<article class="article fb-prose">'
        assert s.count(marker)==1,slug
        if slug in (EAU,AVIS,JARDIN):
            s=s.replace(marker,marker+block,1)
        else:
            pos=s.index('</p>',s.index(marker))+4
            s=s[:pos]+block+s[pos:]
        f.write_text(s,encoding='utf-8')
    links = {
      floy_dec11.TAX: ["guides/comprendre-salaire-brut-net"],
      floy_dec10.RENT: ["blog/" + floy_dec10.VISA],
      floy_dec09.DON: ["guides/dons-associations-reduction-impot"],
      floy_dec09.REJET: ["blog/prelevement-sepa-autorise-remboursement-facture"],
      NOEL:['guides/reste-a-vivre-budget-mensuel','blog/budget-depenses-irregulieres','blog/budget-mensuel-positif-decouvert-avant-paie'],
      KWH:['blog/facture-regularisation-electricite-mensualites-budget','blog/cheque-energie-2026-demande-decembre','blog/budget-50-30-20-depenses-essentielles'],
      EAU:['guides/assurance-habitation-budget-franchise','blog/assurance-habitation-demenagement-deux-logements','blog/assurance-habitation-cambriolage-indemnisation-inventaire','blog/depot-garantie-restitution-retenues-retard','blog/achat-copropriete-budget-travaux'],
      AVIS:['guides/comprendre-impot-revenu','blog/lep-revenu-fiscal-plafond-versement-retrait','blog/impots-difficultes-paiement-demander-echeancier','blog/baisse-revenus-ajuster-prelevement-source','blog/avance-credit-impot-janvier-2027-modifier-10-decembre'],
      JARDIN:['blog/emploi-domicile-avance-immediate-credit-impot-tresorerie','blog/avance-credit-impot-janvier-2027-modifier-10-decembre','blog/credit-impot-garde-enfant-creche-assistante-maternelle','blog/calendrier-fiscal-decembre-2026','guides/comprendre-impot-revenu'],
      REPAS:['blog/remboursement-transport-employeur-abonnement-fiche-paie','guides/abonnement-transport-employeur','guides/heures-supplementaires-fiche-paie','guides/comprendre-impot-revenu','blog/avis-impot-verifier'],
      LOYER:['guides/preavis-location-dernier-loyer','blog/assurance-habitation-demenagement-deux-logements','blog/quittance-loyer-gratuite-paiement-partiel','prorata-loyer-preavis','guides/depot-garantie-budget-entree']}
    titles={p[0]:p[2] for p in blog.POSTS}
    by_page={}
    for slug,paths in links.items():
        for path in paths:
            by_page.setdefault(path,[]).append(slug)
    for path,targets in by_page.items():
        f=out/path/'index.html'
        s=f.read_text(encoding='utf-8')
        items=''.join(f'<li><a href="/blog/{slug}/">{escape(titles[slug])}</a></li>' for slug in targets if f'href="/blog/{slug}/"' not in s)
        if items:
            section=f'<section class="article"><h2>Pour votre prochaine démarche</h2><ul>{items}</ul></section>'
            mark='</article>' if 'class="article fb-prose"' in s else '</main>'
            f.write_text(s.replace(mark,section+mark,1),encoding='utf-8')

