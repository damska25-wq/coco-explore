# Pilote « Sur place » : infos pratiques des plages (30/11/2026)

But : ajouter à chaque fiche de plage les infos pratiques utiles au propriétaire de chien, **seulement si une source officielle les publie**.

## Infos recherchées
- **Parking** : existe-t-il, gratuit ou payant (tarif si publié), distance ou nom du parking.
- **Ombre** : arbres, pinède, aucune ombre (seulement si la source le dit).
- **Eau** : douche, point d'eau potable, fontaine, distributeur de sacs à crottes.
- **Sanitaires** : toilettes publiques.
- **Accès** : accès direct, escaliers, sentier (durée ou longueur), accès PMR.
- **Type de plage** : sable, galets, rochers (si publié et pas déjà dans la fiche).

## Sources acceptées
Site de la mairie, office de tourisme (fiche de la plage), Conservatoire du littoral, Parc national, département, ONF, arrêté municipal. **Pas** d'annuaires, d'avis, de blogs ni de Google Maps. Si les sources divergent, le dire une seule fois dans l'encadré « À vérifier ».

## Écriture dans la fiche (outil Edit seulement)
1. Dans `infoItems`, ajouter UNE ligne (avant la dernière ligne, ou fusionner avec une ligne existante « Équipements » / « Accès » / « Parking » s'il y en a une, sans doublon) :
   ```yaml
     - icon: "i-parking"
       label: "Sur place"
       value: "Parking payant à 200 m (office de tourisme) ; douche et toilettes en saison ; pas d'ombre ; accès par un escalier"
   ```
   Seulement les infos trouvées ; ne pas écrire « non précisé » pour chaque point manquant. Si rien n'est publié : ne pas ajouter la ligne.
2. Dans le corps (`bodyHtml`), si c'est utile, une ou deux phrases dans la section existante la plus logique (« Ce qu'il faut savoir avant d'y aller » ou équivalent), tutoiement, sans répéter tout l'encadré.
3. Carte « Sources » de l'aside : ajouter la source lue avec « lue le 30/11/2026 ».
4. Ne rien changer d'autre (titre, description, règle chiens, `regleChien`), sauf si une source officielle relue contredit la règle chiens : dans ce cas ne pas modifier, le signaler dans le rapport.
5. Règles de texte : pas de « je/nous », pas de jargon de travail (« lors de cette recherche », « confiance », « non trouvé »). YAML valide (guillemets doubles échappés, apostrophes droites ou typographiques sans casser la chaîne).

## Rapport (réponse finale)
Pour chaque fiche : `slug | trouvé : parking/ombre/eau/sanitaires/accès (liste) | source(s) URL | doute éventuel`. Puis le total : combien de fiches ont reçu une ligne « Sur place ».

## Versions anglaises (à partir du lot 3)
Si `src/en/fiches/<slug>-en.njk` existe, reporte les MÊMES faits dans la fiche EN : ligne `label: "On site"` (icon "i-parking"), traduction fidèle (dates au format « 15 June »), phrase du corps traduite si tu en as ajouté une, source « read on JJ/MM/AAAA ». Vérifie le YAML de chaque fichier modifié : `python3 -c "import yaml,sys;yaml.safe_load(open(sys.argv[1]).read().split('---')[1])" FICHIER`.
## Lacs et points d'eau
Mêmes infos (parking, ombre, eau potable, toilettes, accès, baignade surveillée), sources : commune, office de tourisme, base de loisirs, syndicat du lac, EDF (barrages), département.

## Rappel important
N'écris JAMAIS dans la fiche ce qui manque (« non publié », « non précisé », « non décrit », « non trouvé par les sources ») : omets simplement l'information absente. Une ligne « Sur place » ne contient que des faits trouvés.
