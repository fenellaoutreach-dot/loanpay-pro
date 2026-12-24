"""December 24 — SMIC and the December payslip."""
DATE="2026-12-24T06:49:00Z"
SP="https://www.service-public.gouv.fr/particuliers/vosdroits/F2300"
POSTS=[
["smic-decembre-2026-verifier-fiche-de-paie","Finances personnelles","SMIC décembre 2026 : vérifier sa fiche de paie",
"Le SMIC est passé à 12,51 € brut de l’heure le 1er décembre 2026. Montants, temps partiel, primes et points à contrôler sur votre bulletin.",
SP,"Service-Public — Smic","budget-planner",[
["Les montants à connaître","Depuis le 1er décembre 2026, le SMIC est de 12,51 € brut de l’heure, contre 12,31 € auparavant. Pour 35 heures par semaine, il atteint 1 897,35 € brut par mois, soit 30,33 € de plus, et environ 1 501,94 € net. Le net varie selon l’entreprise et les cotisations liées au secteur. Ces montants concernent la métropole et les départements d’outre-mer hors Mayotte, où le taux horaire brut est de 9,71 € en décembre."],
["Qu’est-ce qui change au 1er janvier 2027 ?","Le compte rendu du Conseil des ministres du 17 décembre 2026 maintient le SMIC hors Mayotte à 12,51 € brut de l’heure et ne prévoit pas de nouveau montant au 1er janvier. Il annonce en revanche une hausse pour Mayotte à cette date, à 10,03 € brut de l’heure. Une revalorisation ultérieure reste possible selon les règles d’indexation."],
["Contrôler le taux et les heures","Sur votre bulletin de décembre, repérez le taux horaire de base et le nombre d’heures payées. Pour un temps plein, la mensualisation correspond à environ 151,67 heures. À temps partiel, un contrat de 24 heures par semaine représente 104 heures par mois, soit 1 301,04 € brut au SMIC, avant heures complémentaires et éventuelles absences. Si votre employeur paie certains éléments avec un mois de décalage, vérifiez à quelle période se rapporte chaque ligne."],
["Les sommes qui ne comptent pas toujours","Le salaire de base, les avantages en nature et les primes liées à la productivité entrent dans la comparaison avec le SMIC. Les remboursements de frais, les majorations pour heures supplémentaires, l’intéressement, la participation et les primes d’ancienneté, d’assiduité ou liées à des conditions de travail dangereuses n’y entrent pas. Une prime de fin d’année n’est prise en compte que si elle est versée par mensualités. Un net élevé grâce à ces ajouts ne prouve donc pas que le minimum est respecté."],
["Cas particuliers","Un salarié de moins de 18 ans ayant moins de six mois de pratique dans la branche peut relever d’un taux réduit : 11,26 € à 17 ans et 10,01 € à 16 ans ou moins. Les contrats d’apprentissage et de professionnalisation suivent leurs propres barèmes. Une convention collective peut aussi prévoir un minimum plus élevé que le SMIC : contrôlez son nom sur le bulletin et la grille correspondant à votre classification."],
["Si un écart apparaît","Comparez le bulletin avec votre contrat et votre relevé d’heures. Demandez ensuite par écrit une explication et, si nécessaire, une régularisation, en indiquant le mois, les heures, le taux appliqué et le taux attendu. Conservez les bulletins et les plannings. Si la réponse ne règle pas la situation, adressez-vous aux représentants du personnel, à l’inspection du travail ou à un conseil juridique. Cet article donne des repères généraux et ne remplace pas l’examen de votre situation."],
["À propos de l’image","Illustration générée par intelligence artificielle. La personne et le document représentés sont fictifs."]
]]
]
VISUALS={POSTS[0][0]:("smic-fiche-paie-cafe","Illustration générée par IA : une employée de café lit sa fiche de paie à une table.")}
RELATED={POSTS[0][0]:["prime-activite-montant-net-social-declaration-trimestre","budget-mensuel-positif-decouvert-avant-paie"]}
def register(blog):
    import floy_blog_images as images
    existing={q[0] for q in blog.POSTS}
    assert not any(p[0] in existing for p in POSTS)
    blog.POSTS[:0]=POSTS
    for slug,(visual,alt) in VISUALS.items():
        blog.PUBLISHED[slug]=DATE;blog.SOURCE_CONSULTED[slug]=DATE[:10]
        blog.ART[slug]=(visual,"doc");images.PHOTOS[visual]=alt;images.NEWS_PHOTOS[slug]=visual
        blog.RELATED_POSTS[slug]=RELATED[slug]
        blog.EXTRA_SOURCES[slug]=[("Service-Public — Smic au 1er décembre 2026","https://www.service-public.gouv.fr/particuliers/actualites/A17008"),("Gouvernement — Conseil des ministres du 17 décembre 2026","https://www.info.gouv.fr/conseil-des-ministres/compte-rendu-du-conseil-des-ministres-du-17-12-2026")]
        for backlink in RELATED[slug]:
            assert backlink in existing,backlink
        backlink=RELATED[slug][0]
        blog.RELATED_POSTS[backlink]=[slug,*[x for x in blog.RELATED_POSTS.get(backlink,[]) if x!=slug]]
        blog.PHOTO_TOP.add(slug)
