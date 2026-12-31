"""January 1 — Livret A and LEP rates expected on 1 February 2027."""
DATE="2026-12-31T21:45:00Z"
SP="https://www.service-public.gouv.fr/particuliers/vosdroits/F2365"
SIM="https://www.simulons.fr/blog/taux-livret-a-prevision/"
LAB="https://labanque.org/actualites/livret-a-hausse-taux-attendue"
MT="https://placement.meilleurtaux.com/livret-epargne/actualites/2026-novembre/livret-a-vers-quel-taux-au-1er-fevrier-2027.html"
RIV="https://rivaria-capital.com/articles/plafond-livret-a"
POSTS=[
["livret-a-lep-taux-1er-fevrier-2027-prevision-plafond","Finances personnelles","Livret A 2027 : quel taux au 1er février ?",
"Le Livret A rapporte 1,7 % jusqu’au 31 janvier 2027. Taux attendu en février, LEP, plafond annoncé et calendrier : ce qui est sûr et ce qui ne l’est pas.",
SP,"Service-Public — Livret A","budget-planner",[
["Ce qui est sûr aujourd’hui","Au 1er janvier 2027, le Livret A reste à 1,7 % et le LEP à 2,5 %. Le plafond du Livret A est toujours de 22 950 € pour un particulier. Le nouveau taux du 1er février 2027 n’est pas encore fixé."],
["Le taux attendu au 1er février","Les estimations publiées fin 2026 placent le futur taux du Livret A entre 2,5 % et 2,7 %. La formule fait la moyenne de l’inflation hors tabac et du taux monétaire €STR de juillet à décembre 2026. Le chiffre de décembre manque encore, et le gouvernement peut s’écarter du calcul. Ce sont donc des prévisions, pas un taux officiel."],
["Et pour le LEP ?","Le LEP doit rapporter au moins 0,5 point de plus que le Livret A. S’il montait à 2,5 % ou davantage, le LEP serait attendu autour de 3 % ou plus. Il reste réservé aux foyers sous un plafond de revenu fiscal et les versements y sont limités à 10 000 €. Si vous y avez droit, vérifiez votre éligibilité auprès de votre banque."],
["Ce que cela représente sur votre épargne","Exemple fictif : 10 000 € placés toute une année rapportent 170 € à 1,7 % et 250 € à 2,5 %, soit 80 € d’écart. En 2027, le nouveau taux ne commencerait qu’au 1er février : avec 1,7 % en janvier puis 2,5 % ensuite, on obtiendrait environ 243 €, si le taux ne changeait pas à nouveau en août."],
["Le plafond : annoncé mais pas encore fixé","Le 3 novembre 2026, le Premier ministre a annoncé un plafond porté entre 25 000 et 30 000 € en février 2027. Le montant exact doit être fixé par décret, qui n’était pas paru lors de la dernière mise à jour consultée, début décembre. L’annonce ne concerne ni le LDDS ni le LEP. Ne préparez pas un virement sur la base d’un chiffre non publié."],
["Le calendrier à surveiller","L’Insee doit publier début janvier sa première estimation de l’inflation de décembre, puis le chiffre définitif vers le milieu du mois. La Banque de France fait ensuite sa recommandation et le ministre de l’Économie annonce le taux, qui s’applique au 1er février."],
["Faut-il déplacer son argent maintenant ?","Inutile de vider le Livret A avant février : les intérêts sont calculés par quinzaine et le nouveau taux s’appliquera à l’argent déjà placé. Évitez surtout un retrait suivi d’un nouveau dépôt à cheval sur une quinzaine. Gardez sur un livret votre épargne de précaution, et comparez les autres placements selon votre horizon et le risque accepté. Cet article donne des repères généraux, pas un conseil personnalisé."],
["À propos de l’image","Illustration générée par intelligence artificielle. Les personnes représentées sont fictives."]
]]
]
VISUALS={POSTS[0][0]:("livret-a-fevrier-2027-photo","Illustration générée par IA : un couple consulte son épargne à la maison.")}
RELATED={POSTS[0][0]:["livret-a-interets-quinzaine-verifier-releve","ldds-livret-a-repartir-epargne-projets"]}
def register(blog):
    import floy_blog_images as images
    existing={q[0] for q in blog.POSTS}
    assert not any(p[0] in existing for p in POSTS)
    blog.POSTS[:0]=POSTS
    for slug,(visual,alt) in VISUALS.items():
        blog.PUBLISHED[slug]=DATE;blog.SOURCE_CONSULTED[slug]=DATE[:10]
        blog.ART[slug]=(visual,"doc");images.PHOTOS[visual]=alt;images.NEWS_PHOTOS[slug]=visual
        images._KEEP_LOCAL[slug]=("/images/journal/"+visual+".webp",alt)
        blog.RELATED_POSTS[slug]=RELATED[slug]
        blog.EXTRA_SOURCES[slug]=[("Simulons — prévision et formule",SIM),("LaBanque.org — calendrier et plafond",LAB),("Meilleurtaux Placement — estimation",MT),("Rivaria Capital — ce qui est acté sur le plafond",RIV)]
        for backlink in RELATED[slug]:
            assert backlink in existing,backlink
        backlink=RELATED[slug][0]
        blog.RELATED_POSTS[backlink]=[slug,*[x for x in blog.RELATED_POSTS.get(backlink,[]) if x!=slug]]
