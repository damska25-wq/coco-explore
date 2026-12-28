# Filtres des pages hébergements (28/12/2026, demande de l'utilisateur)

Branche `claude/filtres-hebergements` (pas encore sur la branche de production).

- `classer.py` : type d'hébergement (hotel, camping, gite, autre) et étoiles écrites clairement, pour les 2 923 fiches d'hébergement → `data/hebFiltres.json` (lu une fois par le filtre `hebFiltre` d'`eleventy.config.js` ; en données globales il faisait déborder la mémoire du build).
- Résultat : 1 630 hôtels, 665 campings, 418 gîtes/chambres d'hôtes/chalets, 210 résidences et villages ; étoiles pour 1 547 fiches (hôtels et campings). Cas non reconnus ou étoiles contradictoires : `DOUTES.txt`.
- `fiche-card.njk` : attributs `data-htype` et `data-stars` sur les vignettes d'hébergement.
- `card-filter.js` : jusqu'à 3 lignes de pastilles combinables (type, étoiles, badges et supplément) ; sur téléphone chaque ligne défile horizontalement (`style.css`).
- Page test : /hebergement-chien-var (92 hébergements). Filtres sur les 211 pages hébergements × département et ville × hébergements ; bouton « Trouver un hébergement avec ton chien » (`.dept-heb-cta`, `departement.njk`) sur les 101 pages département. Mise en ligne seule le 31/12/2026 vers 9 h (accord de l’utilisateur du 28/12).
- À faire avant la mise en ligne : relancer `python3 propositions/filtres-hebergements/classer.py` (nouvelles fiches), relire `DOUTES.txt`.

## Autres catégories (28/12/2026, accord de l'utilisateur)
Filtre `cardFeats` (`eleventy.config.js`) → attribut `data-feat` des vignettes, repris dans la ligne de pastilles de `card-filter.js` :
- hébergements : « Réservable en ligne » (champ `reservation`) ;
- restaurants : « Terrasse » (titre de la fiche) ;
- balades : « Sans laisse (espace dédié) » (mêmes règles que la page parc canin) et « Tracé officiel » (champ `trace`) ;
- gardes : « Pension », « Garderie de jour », « Garde à domicile, pet-sitter » (étiquette et titre).
Plages et lacs (toute l'année, saisonnier, zones, interdits) et vétérinaires (urgences 24h/24) avaient déjà leurs pastilles.
Exemple Var : 37 restaurants avec terrasse sur 101, 30 balades avec tracé sur 64, 14 hôtels réservables sur 92.
- dogwash : « Ouvert 24h/24 », « Ouvert 7j/7 », « Carte bancaire » ; toiletteurs : « À domicile ou salon mobile », « Chats aussi », « Balnéo » (lignes d'info, titre, étiquette ; fiche exclue si le texte nie la caractéristique : « pas de CB », « pas de chats ») — ajoutés le 28/12.
- vétérinaires : « Ouvert le samedi » (lignes Horaires, sauf « samedi fermé »), « NAC, animaux exotiques », « Visites à domicile » (avec exclusion des négations) — ajoutés le 28/12.

## Rangement à la main (28/12/2026)
`corrections.txt` (slug|type|étoiles, « aucun » pour les pages de synthèse) est appliqué par `classer.py` après le classement automatique : 98 fiches relues d'après leur description (chambres d'hôtes, gîtes, maisons et villas en location → « gite » ; hôtels au nom sans le mot hôtel → « hotel » ; étoiles quand la fiche les cite sans contradiction). Résultat : 1 663 hôtels, 667 campings, 457 gîtes et chambres d'hôtes, 131 résidences et villages (les 125 restants de `DOUTES.txt` sont bien des résidences, appart-hôtels ou villages vacances) ; 4 fiches gardées sans étoiles car leurs sources se contredisent (Alivi di a Restonica, Village Montana Val-d'Isère, Relais des Lilas, Version Maquis).
