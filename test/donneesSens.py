"""
Vocabulaire réaliste pour les tests de comparaisonStatistique.py.

THEMES : 5 thèmes du type Thot Cursus. Pour chaque dimension, des paires
         (formulation_A, formulation_B) qui veulent dire la même chose avec
         d'autres mots. Elles servent à simuler deux analyses Qwen d'un MÊME
         contenu : la branche Seshat (A) et la branche Gemini (B) qui
         reformule le même article.

VOIX_GENERIQUE : formulations éditoriales d'un texte générique, informatif,
         orienté solutions (le contraire du questionnement de Thot Cursus).
         Elles servent à simuler une branche B qui ne provient PAS de la
         même source.
"""

THEMES = {
    "education_autonomie": {
        "sujets": [
            ("l'autonomie des élèves", "l'indépendance des apprenants"),
            ("la pédagogie active", "les méthodes d'apprentissage actives"),
            ("le rôle de l'enseignant", "la fonction du professeur"),
        ],
        "domaines": [
            ("éducation", "enseignement"),
            ("pédagogie", "sciences de l'éducation"),
            ("psychologie de l'apprentissage", "psychologie cognitive de l'élève"),
        ],
        "concepts": [
            ("apprendre à apprendre", "métacognition"),
            ("motivation intrinsèque", "envie d'apprendre venant de l'élève"),
            ("évaluation formative", "évaluation au service de l'apprentissage"),
        ],
        "problematique_centrale": (
            "Comment l'école peut-elle rendre les élèves autonomes ?",
            "De quelle façon l'enseignement peut-il développer l'indépendance des apprenants ?",
        ),
        "idees_fondamentales": [
            ("l'élève construit lui-même son savoir", "l'apprenant bâtit ses propres connaissances"),
            ("l'erreur fait partie de l'apprentissage", "se tromper aide à apprendre"),
            ("l'enseignant devient un accompagnateur", "le professeur joue un rôle de guide"),
        ],
        "valeurs": [
            ("autonomie", "indépendance"),
            ("confiance envers l'élève", "foi dans les capacités de l'apprenant"),
            ("curiosité", "soif de découvrir"),
        ],
        "principes": [
            ("partir des intérêts de l'élève", "s'appuyer sur ce qui motive l'apprenant"),
            ("laisser le droit à l'erreur", "accepter que l'élève se trompe"),
            ("apprendre par l'expérience", "apprendre en faisant"),
        ],
        "vision_individu_societe": [
            ("l'école forme des citoyens capables de penser seuls",
             "l'éducation prépare des citoyens qui réfléchissent par eux-mêmes"),
            ("chaque élève a un potentiel à développer", "tout apprenant possède des capacités à faire grandir"),
            ("la société a besoin d'individus responsables", "la collectivité a besoin de personnes autonomes"),
        ],
        "rapport_au_changement": [
            ("remise en question du modèle scolaire traditionnel", "critique de l'école classique"),
            ("ouverture prudente aux nouvelles pédagogies", "accueil réfléchi des méthodes innovantes"),
            ("le changement doit venir des enseignants", "la transformation part du terrain enseignant"),
        ],
        "approche_connaissance": [
            ("le savoir se construit par l'expérience", "la connaissance naît de la pratique"),
            ("valorisation de la recherche en éducation", "appui sur les travaux scientifiques en pédagogie"),
            ("les connaissances sont reliées entre elles", "le savoir forme un réseau de liens"),
        ],
        "approche_argumentative": [
            ("exemples tirés de la classe", "illustrations issues de situations scolaires"),
            ("citation de pédagogues reconnus", "référence à des auteurs importants en éducation"),
            ("opposition entre deux modèles d'école", "comparaison de deux conceptions de l'enseignement"),
        ],
        "posture_intellectuelle": [
            ("questionnement ouvert", "interrogation sans réponse imposée"),
            ("esprit critique envers les habitudes scolaires", "regard critique sur les routines de l'école"),
            ("nuance", "prudence dans les conclusions"),
        ],
        "objectif_editorial": [
            ("faire réfléchir les enseignants sur leur pratique", "amener les professeurs à questionner leur façon d'enseigner"),
            ("ouvrir un débat sur le rôle de l'école", "lancer une discussion sur la mission de l'éducation"),
            ("susciter la pensée critique du lecteur", "stimuler la réflexion personnelle du lecteur"),
        ],
    },

    "ia_ethique": {
        "sujets": [
            ("l'intelligence artificielle générative", "les IA qui produisent du texte et des images"),
            ("la responsabilité des algorithmes", "l'imputabilité des systèmes automatisés"),
            ("les biais des modèles", "les préjugés présents dans les systèmes d'IA"),
        ],
        "domaines": [
            ("éthique du numérique", "morale des technologies informatiques"),
            ("informatique", "sciences informatiques"),
            ("philosophie de la technique", "réflexion philosophique sur la technologie"),
        ],
        "concepts": [
            ("transparence algorithmique", "explicabilité des décisions automatiques"),
            ("biais algorithmique", "discrimination produite par un algorithme"),
            ("autonomie humaine face à la machine", "liberté de décision de l'humain devant l'IA"),
        ],
        "problematique_centrale": (
            "Peut-on confier des décisions morales à une intelligence artificielle ?",
            "Est-il acceptable de laisser une machine prendre des décisions éthiques ?",
        ),
        "idees_fondamentales": [
            ("la technologie n'est jamais neutre", "aucun outil technique n'est dénué de valeurs"),
            ("l'humain doit garder le contrôle", "la décision finale doit rester humaine"),
            ("les données reflètent les inégalités sociales", "les jeux de données reproduisent les injustices de la société"),
        ],
        "valeurs": [
            ("justice", "équité"),
            ("responsabilité", "imputabilité"),
            ("dignité humaine", "respect de la personne"),
        ],
        "principes": [
            ("principe de précaution", "prudence face aux risques inconnus"),
            ("supervision humaine des systèmes", "contrôle des machines par des personnes"),
            ("transparence des décisions", "décisions explicables et vérifiables"),
        ],
        "vision_individu_societe": [
            ("la société doit encadrer collectivement la technologie",
             "la collectivité doit réguler ensemble les outils techniques"),
            ("l'individu risque de perdre son jugement", "la personne peut cesser de penser par elle-même"),
            ("les citoyens doivent comprendre les outils qu'ils utilisent",
             "chacun doit saisir le fonctionnement des technologies qu'il emploie"),
        ],
        "rapport_au_changement": [
            ("méfiance envers l'accélération technologique", "inquiétude devant la vitesse des innovations"),
            ("le progrès technique doit être questionné", "les avancées techniques méritent d'être interrogées"),
            ("adaptation critique plutôt que rejet", "s'adapter avec discernement sans refuser en bloc"),
        ],
        "approche_connaissance": [
            ("croisement de la philosophie et de l'informatique", "dialogue entre philosophie et sciences informatiques"),
            ("analyse de cas concrets de dérives", "étude d'exemples réels de problèmes causés par l'IA"),
            ("les limites de ce que la machine peut savoir", "ce qu'un algorithme ne peut pas comprendre"),
        ],
        "approche_argumentative": [
            ("expériences de pensée", "scénarios hypothétiques pour raisonner"),
            ("présentation d'arguments pour et contre", "exposé des positions favorables et opposées"),
            ("références à des chercheurs en éthique", "citations de spécialistes de l'éthique"),
        ],
        "posture_intellectuelle": [
            ("vigilance critique", "attention critique constante"),
            ("refus des réponses simples", "rejet des solutions faciles"),
            ("ouverture au dialogue", "disposition à la discussion"),
        ],
        "objectif_editorial": [
            ("amener le lecteur à questionner son usage de l'IA", "pousser le lecteur à réfléchir à sa façon d'utiliser l'IA"),
            ("montrer les tensions éthiques sans trancher", "exposer les dilemmes moraux sans imposer de conclusion"),
            ("éveiller la conscience des enjeux", "faire prendre conscience des questions en jeu"),
        ],
    },

    "environnement_sobriete": {
        "sujets": [
            ("la crise climatique", "le réchauffement de la planète"),
            ("la sobriété énergétique", "la réduction de la consommation d'énergie"),
            ("la consommation responsable", "les achats respectueux de l'environnement"),
        ],
        "domaines": [
            ("écologie", "sciences de l'environnement"),
            ("économie", "sciences économiques"),
            ("éthique environnementale", "morale du rapport à la nature"),
        ],
        "concepts": [
            ("décroissance", "réduction volontaire de la production"),
            ("justice climatique", "partage équitable des efforts climatiques"),
            ("limites planétaires", "capacité maximale de la Terre"),
        ],
        "problematique_centrale": (
            "La sobriété est-elle compatible avec le bien-être ?",
            "Peut-on consommer moins tout en vivant bien ?",
        ),
        "idees_fondamentales": [
            ("la croissance infinie est impossible dans un monde fini",
             "on ne peut pas croître sans fin sur une planète limitée"),
            ("les choix individuels ne suffisent pas", "les gestes personnels ne règlent pas le problème à eux seuls"),
            ("moins posséder peut rendre plus libre", "réduire ses biens peut libérer"),
        ],
        "valeurs": [
            ("respect de la nature", "protection du vivant"),
            ("solidarité entre les générations", "responsabilité envers les générations futures"),
            ("simplicité", "modération"),
        ],
        "principes": [
            ("consommer moins mais mieux", "réduire ses achats en privilégiant la qualité"),
            ("le pollueur doit payer", "celui qui pollue assume le coût"),
            ("agir localement", "privilégier les actions de proximité"),
        ],
        "vision_individu_societe": [
            ("l'individu fait partie d'un écosystème", "la personne est liée à son milieu naturel"),
            ("la transition doit être collective", "le changement écologique doit se faire ensemble"),
            ("le bonheur ne dépend pas de la consommation", "le bien-être ne vient pas des achats"),
        ],
        "rapport_au_changement": [
            ("urgence de transformer nos modes de vie", "nécessité pressante de changer notre façon de vivre"),
            ("critique du modèle de croissance actuel", "remise en cause du système économique actuel"),
            ("changement graduel par l'exemple", "transformation progressive par l'exemplarité"),
        ],
        "approche_connaissance": [
            ("appui sur les données scientifiques du climat", "référence aux mesures des climatologues"),
            ("pensée systémique", "approche par les interactions globales"),
            ("savoirs traditionnels sur la nature", "connaissances anciennes du milieu naturel"),
        ],
        "approche_argumentative": [
            ("statistiques sur les émissions", "chiffres sur les gaz à effet de serre"),
            ("comparaison de modes de vie", "mise en parallèle de différentes façons de vivre"),
            ("questions adressées au lecteur", "interpellation directe du lecteur"),
        ],
        "posture_intellectuelle": [
            ("engagement réfléchi", "prise de position nuancée"),
            ("refus du catastrophisme", "rejet du discours apocalyptique"),
            ("interrogation des évidences", "remise en question des idées reçues"),
        ],
        "objectif_editorial": [
            ("faire réfléchir à notre rapport à la consommation", "inviter à interroger nos habitudes de consommation"),
            ("montrer que la sobriété peut être désirable", "présenter la modération comme un choix attirant"),
            ("ouvrir un débat sur la croissance", "lancer une discussion sur le modèle de croissance"),
        ],
    },

    "travail_teletravail": {
        "sujets": [
            ("le télétravail", "le travail à distance"),
            ("l'équilibre travail et vie personnelle", "la conciliation entre emploi et vie privée"),
            ("le sens du travail", "la signification de l'emploi pour les personnes"),
        ],
        "domaines": [
            ("sociologie du travail", "étude sociale de l'emploi"),
            ("gestion des ressources humaines", "management du personnel"),
            ("santé au travail", "bien-être des employés"),
        ],
        "concepts": [
            ("droit à la déconnexion", "possibilité de couper les communications professionnelles"),
            ("épuisement professionnel", "burn-out"),
            ("flexibilité des horaires", "souplesse dans l'organisation du temps de travail"),
        ],
        "problematique_centrale": (
            "Le télétravail libère-t-il ou isole-t-il les travailleurs ?",
            "Travailler à distance rend-il les employés plus libres ou plus seuls ?",
        ),
        "idees_fondamentales": [
            ("la frontière entre travail et maison s'efface", "la limite entre emploi et foyer disparaît"),
            ("le lien social au travail est essentiel", "les relations entre collègues sont indispensables"),
            ("la confiance remplace le contrôle", "faire confiance plutôt que surveiller"),
        ],
        "valeurs": [
            ("liberté", "autonomie au travail"),
            ("bien-être", "qualité de vie"),
            ("solidarité entre collègues", "entraide dans l'équipe"),
        ],
        "principes": [
            ("respecter le temps personnel", "protéger les moments de vie privée"),
            ("juger sur les résultats plutôt que la présence", "évaluer le travail accompli et non les heures"),
            ("maintenir des moments collectifs", "garder des rencontres d'équipe"),
        ],
        "vision_individu_societe": [
            ("le travail ne doit pas définir toute l'identité", "l'emploi ne résume pas la personne"),
            ("les organisations ont une responsabilité sociale", "les entreprises ont des devoirs envers la société"),
            ("l'isolement fragilise l'individu", "la solitude affaiblit la personne"),
        ],
        "rapport_au_changement": [
            ("la pandémie a accéléré une transformation", "la crise sanitaire a précipité un changement"),
            ("adaptation lucide aux nouvelles formes de travail", "ajustement réfléchi aux nouvelles façons de travailler"),
            ("méfiance envers le retour au modèle ancien", "doute face au retour aux anciennes habitudes"),
        ],
        "approche_connaissance": [
            ("témoignages de travailleurs", "récits d'employés"),
            ("études sociologiques", "recherches en sociologie"),
            ("analyse des effets à long terme", "examen des conséquences durables"),
        ],
        "approche_argumentative": [
            ("mise en balance des avantages et des inconvénients", "comparaison des bénéfices et des risques"),
            ("exemples d'entreprises", "cas d'organisations réelles"),
            ("questions ouvertes au lecteur", "interrogations laissées au lecteur"),
        ],
        "posture_intellectuelle": [
            ("nuance", "équilibre dans le jugement"),
            ("regard critique sur les promesses du télétravail", "scepticisme envers les avantages annoncés du travail à distance"),
            ("empathie envers les travailleurs", "attention portée au vécu des employés"),
        ],
        "objectif_editorial": [
            ("faire réfléchir à la place du travail dans la vie", "inviter à questionner l'importance de l'emploi dans l'existence"),
            ("exposer les tensions du télétravail sans conclure", "présenter les contradictions du travail à distance sans trancher"),
            ("encourager une réflexion collective", "susciter une discussion de groupe"),
        ],
    },

    "democratie_participation": {
        "sujets": [
            ("la participation citoyenne", "l'engagement des citoyens"),
            ("la crise de confiance envers les institutions", "la méfiance envers les institutions politiques"),
            ("la démocratie délibérative", "la démocratie fondée sur la discussion publique"),
        ],
        "domaines": [
            ("science politique", "étude des systèmes politiques"),
            ("philosophie politique", "théorie politique"),
            ("éducation civique", "formation à la citoyenneté"),
        ],
        "concepts": [
            ("souveraineté populaire", "pouvoir du peuple"),
            ("débat public", "discussion collective sur les affaires communes"),
            ("bien commun", "intérêt général"),
        ],
        "problematique_centrale": (
            "Comment redonner aux citoyens le goût de participer à la vie démocratique ?",
            "De quelle manière raviver l'engagement des citoyens dans la démocratie ?",
        ),
        "idees_fondamentales": [
            ("voter ne suffit pas pour être citoyen", "la citoyenneté dépasse le simple vote"),
            ("le désaccord est nécessaire à la démocratie", "les divergences d'opinion font vivre la démocratie"),
            ("la confiance se construit par la transparence", "la clarté des décisions crée la confiance"),
        ],
        "valeurs": [
            ("égalité", "égalité des citoyens"),
            ("liberté d'expression", "droit de dire ce qu'on pense"),
            ("participation", "implication"),
        ],
        "principes": [
            ("écouter toutes les voix", "donner la parole à chacun"),
            ("décider ensemble", "prendre les décisions collectivement"),
            ("rendre des comptes", "justifier publiquement ses décisions"),
        ],
        "vision_individu_societe": [
            ("le citoyen est acteur de la société", "chaque personne contribue à la vie collective"),
            ("la démocratie repose sur l'engagement de chacun", "la vie démocratique dépend de l'implication individuelle"),
            ("l'individualisme affaiblit le lien civique", "le repli sur soi fragilise la citoyenneté"),
        ],
        "rapport_au_changement": [
            ("besoin de renouveler les institutions", "nécessité de réformer les structures politiques"),
            ("expérimentation de nouvelles formes de participation", "essai de nouvelles façons de faire participer"),
            ("changement par la base", "transformation venant des citoyens"),
        ],
        "approche_connaissance": [
            ("histoire des idées politiques", "évolution historique de la pensée politique"),
            ("exemples d'assemblées citoyennes", "cas de conventions de citoyens"),
            ("savoir issu de la délibération", "connaissance produite par la discussion"),
        ],
        "approche_argumentative": [
            ("références à des philosophes politiques", "citations de penseurs de la politique"),
            ("comparaison entre pays", "mise en parallèle de différents États"),
            ("dialogue entre positions opposées", "confrontation de points de vue contraires"),
        ],
        "posture_intellectuelle": [
            ("ouverture au pluralisme", "accueil de la diversité des opinions"),
            ("questionnement des certitudes politiques", "remise en cause des convictions politiques établies"),
            ("optimisme prudent", "espoir mesuré"),
        ],
        "objectif_editorial": [
            ("inviter le lecteur à s'engager", "encourager le lecteur à participer"),
            ("faire réfléchir au sens de la citoyenneté", "amener à questionner ce que signifie être citoyen"),
            ("ouvrir un débat sur la démocratie", "lancer une discussion sur le fonctionnement démocratique"),
        ],
    },
}


# Voix éditoriale générique (texte informatif, orienté solutions).
# Indépendante du thème : c'est ce qui la distingue de Thot Cursus.
VOIX_GENERIQUE = {
    "idees_fondamentales": [
        "il existe des solutions concrètes",
        "les outils modernes facilitent la tâche",
        "il faut suivre les bonnes pratiques",
        "les experts recommandent une approche structurée",
    ],
    "valeurs": [
        "efficacité",
        "performance",
        "innovation",
        "productivité",
    ],
    "principes": [
        "suivre les étapes recommandées",
        "optimiser les résultats",
        "mesurer les performances",
        "adopter les nouvelles technologies",
    ],
    "vision_individu_societe": [
        "chacun peut améliorer sa situation avec les bons outils",
        "la société progresse grâce à l'innovation",
        "les individus doivent s'adapter au marché",
        "le succès dépend des efforts personnels",
    ],
    "rapport_au_changement": [
        "le changement est une opportunité",
        "l'innovation est toujours positive",
        "il faut s'adapter rapidement",
        "la transformation numérique est inévitable",
    ],
    "approche_connaissance": [
        "informations factuelles",
        "liste de conseils pratiques",
        "synthèse de données générales",
        "présentation neutre des faits",
    ],
    "approche_argumentative": [
        "liste à puces",
        "étapes numérotées",
        "résumé des avantages",
        "conclusion claire et définitive",
    ],
    "posture_intellectuelle": [
        "ton neutre et informatif",
        "assurance",
        "posture d'expert",
        "discours positif",
    ],
    "objectif_editorial": [
        "informer le lecteur de façon factuelle",
        "donner des conseils pratiques",
        "fournir une réponse claire",
        "résumer l'essentiel rapidement",
    ],
}
