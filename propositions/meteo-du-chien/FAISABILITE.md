# Météo du chien : vérification des données (31/12/2026)

Maquette Hyères : https://claude.ai/artifact/U2NJoMc3BW661su7CqYUdg (données fictives).
Vérification faite par recherche (les hôtes ci-dessous ne sont pas autorisés dans l'environnement de travail : à ajouter en mai, au moment de coder).

| Brique | Source officielle | Faisabilité | Remarque |
|---|---|---|---|
| Accès aux massifs | risque-prevention-incendie.fr/var (préfecture du Var + Météo-France), même plateforme pour 13, 06, 84, 04 | Bonne, à confirmer en juin | Carte Leaflet chargée par script (« Chargement des données en cours ») : il y a un fichier de données derrière, lisible quand la carte est active (8 juin-30 sept. en 2026 ; « pas de données » hors saison). Un PDF du jour est aussi proposé. Publiée avant 19 h pour le lendemain, 9 massifs dans le Var, 25 dans les Bouches-du-Rhône. Contours des massifs en données ouvertes (data.gouv, 13). |
| Chaleur heure par heure | API Météo-France (portail-api.meteofrance.fr, gratuite avec un compte, 100 appels/min) | Bonne | Compte gratuit à créer par l'utilisateur ; un appel par commune et par jour suffit (récupéré la veille au soir lors du calcul de la page). |
| Algues toxiques (lacs) | baignades.sante.gouv.fr (statut du jour) ; data.gouv : résultats cyanobactéries (mise à jour en cours de saison, pas quotidienne) | Moyenne | Pas de flux quotidien ouvert : afficher « dernier contrôle connu » avec sa date et un lien vers le statut du jour du ministère. |
| Chenilles | Calendrier officiel (pin : novembre-mars ; chêne : mai-juillet ; préfecture 13, ARS PACA) + plateforme de signalement AtlaSanté | Bonne | Saisonnier, pas besoin de données du jour : bandeau selon la date + lien vers la carte de signalement. |
| Plages ouvertes | Nos fiches (`regleChien`, arrêtés lus) | Déjà disponible | Calcul selon la date du jour (saisonnier/hors saison). |
| Vétérinaire proche | Nos fiches (filtre `nearestFiche`, badge 24h/24 vérifié) | Déjà disponible | |

## Comment ça tournerait
Une petite fonction Netlify programmée chaque soir vers 19 h (après la publication de la préfecture) : lit la carte des massifs et la météo du lendemain, écrit un petit fichier de données ; la page « Aujourd'hui avec ton chien » le lit. Si une source ne répond pas : « information indisponible, voir la carte officielle » (jamais une ancienne valeur présentée comme celle du jour). Pas de mise en ligne du site chaque jour (donc pas de crédits Netlify consommés par les déploiements).

## À faire au printemps (si l'utilisateur confirme en avril)
1. Mai : ajouter les hôtes à l'environnement, créer le compte Météo-France (utilisateur), coder la fonction et la page sur une branche.
2. Dès l'ouverture de la carte (vers le 8 juin) : vérifier le fichier de données des massifs, tester une semaine sans publier.
3. Mise en ligne pour le Var seulement, mesurer jusqu'à fin septembre.
