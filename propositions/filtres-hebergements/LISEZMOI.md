# Filtres des pages hébergements (28/12/2026, demande de l'utilisateur)

Branche `claude/filtres-hebergements` (pas encore sur la branche de production).

- `classer.py` : type d'hébergement (hotel, camping, gite, autre) et étoiles écrites clairement, pour les 2 923 fiches d'hébergement → `data/hebFiltres.json` (lu une fois par le filtre `hebFiltre` d'`eleventy.config.js` ; en données globales il faisait déborder la mémoire du build).
- Résultat : 1 630 hôtels, 665 campings, 418 gîtes/chambres d'hôtes/chalets, 210 résidences et villages ; étoiles pour 1 547 fiches (hôtels et campings). Cas non reconnus ou étoiles contradictoires : `DOUTES.txt`.
- `fiche-card.njk` : attributs `data-htype` et `data-stars` sur les vignettes d'hébergement.
- `card-filter.js` : jusqu'à 3 lignes de pastilles combinables (type, étoiles, badges et supplément) ; sur téléphone chaque ligne défile horizontalement (`style.css`).
- Page test : /hebergement-chien-var (92 hébergements). Filtres sur les 211 pages hébergements × département et ville × hébergements ; bouton « Trouver un hébergement avec ton chien » (`.dept-heb-cta`, `departement.njk`) sur les 101 pages département. Mise en ligne seule le 31/12/2026 vers 9 h (accord de l’utilisateur du 28/12).
- À faire avant la mise en ligne : relancer `python3 propositions/filtres-hebergements/classer.py` (nouvelles fiches), relire `DOUTES.txt`.
