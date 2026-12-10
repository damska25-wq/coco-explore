# Pilote « Sur place » : infos pratiques des balades (10/12/2026)

But : ajouter à chaque fiche de balade les infos pratiques utiles au propriétaire de chien, **seulement si une source officielle les publie**.

## Infos recherchées
- **Parcours** : distance, durée, dénivelé, boucle ou aller-retour, difficulté (si pas déjà dans la fiche).
- **Départ et parking** : nom du parking de départ, gratuit ou payant (tarif si publié).
- **Ombre** : forêt, pinède, sentier exposé (seulement si la source le dit).
- **Eau** : point d'eau potable, fontaine, ruisseau ou rivière où le chien peut boire ou se baigner ; sinon « prévoir de l'eau » seulement si la source le conseille.
- **Terrain** : sentier rocailleux, chemin large, goudron, passages délicats (échelles, rochers) gênants pour un chien.
- **Règles chiens** : laisse obligatoire, troupeaux et patous, zones interdites (réserve, cœur de parc national, nidification), fermetures des massifs l'été pour risque incendie (arrêté préfectoral du département concerné, par ex. Var, Bouches-du-Rhône, Alpes-Maritimes, Vaucluse, Hérault, Gard, Corse : accès réglementé l'été selon le niveau de risque), chasse.

## Sources acceptées
Office de tourisme (fiche de la balade), commune, Conservatoire du littoral, Parc national de Port-Cros, Département du Var (randonnées, Espaces naturels sensibles), ONF, préfecture du Var, Fédération française de randonnée (topos officiels). **Pas** d'annuaires, d'avis, de blogs, de Visorando/AllTrails (sauf si l'office de tourisme y renvoie lui-même) ni de Google Maps. Si les sources divergent, le dire une seule fois dans l'encadré « À vérifier ».

## Écriture dans la fiche (outil Edit seulement)
1. Dans `infoItems`, ajouter UNE ligne (ou compléter une ligne existante « Parcours » / « Départ » / « Accès » s'il y en a une, sans doublon) :
   ```yaml
     - icon: "i-parking"
       label: "Sur place"
       value: "Boucle de 6 km, 2 h, 250 m de dénivelé ; parking gratuit au départ ; sentier ombragé ; pas de point d'eau, prévoir de l'eau"
   ```
   Seulement les infos trouvées ; ne pas écrire « non précisé ». Si rien n'est publié : ne pas ajouter la ligne. Ne jamais renommer une ligne « Confiance ».
2. Dans le corps (`bodyHtml`), si utile, une ou deux phrases dans la section existante la plus logique, tutoiement, sans répéter tout l'encadré.
3. Carte « Sources » de l'aside : ajouter la source lue avec « lue le JJ/MM/AAAA » (date de la copie réellement lue, jamais celle du jour si l'outil renvoie un cache).
4. Ne rien changer d'autre (titre, description, règle chiens), sauf si une source officielle relue contredit la règle chiens : dans ce cas ne pas modifier, le signaler dans le rapport.
5. Pas de « je/nous », pas de jargon de travail (« lors de cette recherche », « confiance », « non trouvé »). YAML valide.
6. Fiche EN : si `src/en/fiches/<slug>-en.njk` existe, reporter les MÊMES faits (ligne `label: "On site"`, icon "i-parking", traduction fidèle, source « read on JJ/MM/AAAA »).
7. Vérifier chaque fichier modifié : `node propositions/pilote-sur-place/yamlcheck.mjs FICHIER` (silencieux si OK).

## Rapport (réponse finale)
Pour chaque fiche : `slug | trouvé : parcours/parking/ombre/eau/terrain/règles | source(s) URL | doute éventuel`. Puis le total de fiches enrichies.
- Sources : quand l'outil ne donne pas de date de copie, écrire « lu le » + date du jour de la lecture (toujours une mention « lu(e) le JJ/MM/AAAA » dans la carte Sources), en plus de la date de mise à jour de la page si elle est affichée.
