# Bloc « À proximité avec ton chien » (25/12/2026, branche `claude/a-proximite`)

Sur les fiches FR de plages, lacs et balades (2 118 fiches) : 3 plages ou lacs (20 km), 3 balades (20 km), 3 hébergements (15 km), 2 restaurants (10 km), à vol d'oiseau, les plus proches d'abord.
Écartés : plages et lacs « interdit », hébergements et restaurants à titre neutre ou refus, fiches de regroupement « Secteur <ville> ».
Code : collection `proxFiches` et filtre `nearbyGroups` (eleventy.config.js, index par carreaux de 0,1°), bloc dans `src/_includes/fiche.njk`, styles `.fiche-prox` (style.css).
Contrôles : build + check-site OK (13 542 pages, aucune page perdue), 16 416 liens ajoutés, 0 cassé, 4 965 fiches reçoivent au moins un lien, mobile OK (193 pages à 375 px). Temps de build ≈ inchangé (1 min 50).
Mise en ligne : fusionner la branche dans `claude/github-connexion-otichf` sur décision de l'utilisateur.
