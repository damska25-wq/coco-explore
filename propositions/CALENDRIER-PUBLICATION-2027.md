# Calendrier de publication du stock (préparé le 29/12/2026)

Décision de l'utilisateur (29/12/2026) : ne pas tout publier d'un coup (sanction Google depuis le 30/10, risque de « contenu en série ») ; publication **par semaine**, les fiches les plus solides d'abord.

**Stock au 29/12/2026** : environ 880 fiches françaises hors `a-revoir/` et `a-publier-plus-tard/`, 12 guides, 917 fiches anglaises.

## Règles de chaque mise en ligne

Une mise en ligne par semaine, **le lundi vers 9 h** (tâche programmée), plus les lots anglais, le mardi.

Avant la mise en ligne :
1. Relire les sources de chaque fiche : dates, tarifs, saison 2027 (une copie en cache ne compte pas comme une lecture du jour).
2. Pages Camping and Co : bouton seulement si la part de locations avec animaux est affichée ; sinon, fiche publiée sans bouton.
3. Contrôles :
   - photo de tête unique et `order` libre ;
   - YAML (`node propositions/pilote-sur-place/yamlcheck.mjs`) ;
   - build et `node scripts/check-site.mjs` ;
   - sitemaps comparés avant et après (aucune page perdue) ;
   - redirections `/dogwash-chien-<dépt>` à retirer quand une nouvelle page catégorie × département apparaît.

Une fiche douteuse est remise à la semaine suivante plutôt que publiée.

Si Google ou Bing réagit mal (chute des impressions après une mise en ligne), on met le calendrier en pause et on en parle.

Lot A = lot principal (environ 30 fiches). Lot B = dogwash (10 au plus par semaine), puis gardes et clubs.

| Semaine (lundi) | Lot A | Lot B | Anglais / guides |
|---|---|---|---|
| 04/01 | — (déjà programmé : dates du Nouvel An) | Wash.ME semaine 3 (10, déjà programmé) | 05/01 : lot EN Méditerranée (122, déjà programmé) |
| 11/01 | `test-stables-2026-12` (17) + espaces canins `caniparcs-villes-2026-12`, `-2-`, `-3-` (11 ; doublon de Reims écarté le 30/12) | Wash.ME semaine 4 (10, `SEMAINE-4.txt`) | Mi-janvier : bilan Expedia avant tout lot 7 |
| 18/01 | `hebergements-grand-est-2026-12/a` (15) + `restos-dog-friendly-2027-01` (16) | Wash.ME (10 suivants de la réserve) | |
| 25/01 | `hebergements-grand-est-2026-12/b` et `/c` (25) + `annecy-2026-12` (7) | Wash.ME (10) | |
| 01/02 | Campings Camping and Co (30 : Var, Provence, Méditerranée) | Wash.ME (10) | |
| 08/02 | Campings (30 : Corse, Roussillon, Pays basque, Landes, Sud-Ouest) | Wash.ME (2) + `dogwash-france-carte-2026-12` (8) | |
| 15/02 | Campings (30 : Gironde, Charente-Maritime, Centre-Ouest, Loire-Atlantique) | `dogwash-france-carte` (5) + `dogwash-independants-2027-01` (4) | Mardi 16/02 : lot EN Atlantique (326), si le lot Méditerranée a bien été reçu |
| 22/02 | Campings (30 : Bretagne, Normandie, Ouest, Littoral) | Gardes et clubs (15) | |
| 01/03 | Campings (30 : Alpes, Centre-Rhône, Est) | Gardes (15) | Guides Var et Bretagne (rappel du 01/03 déjà programmé) |
| 08/03 | Campings (30 : Grand Est, Île-de-France, Nord, Centre) | Gardes (15) | Guides Côte d'Azur et Atlantique |
| 15/03 | Campings (15, derniers) + `pistes-gites-2026-12` (8) | Gardes (15) | Guides Alpes et Pyrénées ; mardi 16/03 : lot EN Intérieur, 1re moitié (220) |
| 22/03 | Balades du Sud `balades-sud-2026-12` (30 : 83, 06) | Gardes (15) | Guides Corse et Normandie |
| 29/03 | Balades du Sud (30 : 13, 84) | Gardes (15) | Guides Camping et Tiques-leishmaniose |
| 05/04 | Balades du Sud (30 : 04, 05, 13) | Gardes (15) | Guide Lacs |
| 12/04 | Balades du Sud (22, dernières) + `pistes-dog-friendly-4-2026-12` (11, activités nautiques et piscines, réouverture au printemps) | Gardes (15) | Mardi 13/04 : lot EN Intérieur, 2e moitié (221) |
| 19/04 | Chantier national `france-2026-12` (30) | Gardes (15) | |
| 26/04 | `france-2026-12` (30) | Gardes (15) | |
| 03/05 | `france-2026-12` (30) | Gardes (11, derniers) | Guide Chaleur et canicule (avant l'été) |
| 10/05 | `france-2026-12` (30) | — | |
| 17/05 | `france-2026-12` (14, derniers) + `activites-vacances-2027-01` (18) | — | |
| 24/05 | `activites-vacances-2027-01` (18) + `lacs-manquants-2026-12` (9) | — | |
| 31/05 | `lacs-activites-2026-12` (36 : lacs et activités, saison d'été) | — | |

**Hors calendrier :**
- Les 12 gîtes de `hebergements-dog-friendly-2027-01` sont publiés un par un, dès que le gîte a répondu (photos, précisions).
- Les fiches des `a-revoir/` et `a-publier-plus-tard/` sont relues en mars-avril (campings fermés jusqu'au printemps).
- Les dogwash à confirmer par téléphone (`dogwash/`, `dogwash-depts/`, `dogwash-reseaux-sociaux-2026-12/`) ne partent qu'après confirmation.

Fin prévue du stock : fin mai 2027, avec environ 40 fiches par semaine.

## Suivi

Pour chaque semaine publiée, on note ici :
- la date de mise en ligne ;
- le nombre de fiches publiées, et celles reportées (avec la raison) ;
- les nouvelles pages catégorie × département.

| Semaine | Mis en ligne le | Publiées | Reportées | Nouvelles pages |
|---|---|---|---|---|
