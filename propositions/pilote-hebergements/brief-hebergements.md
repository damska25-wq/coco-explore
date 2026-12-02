# Pilote « Conditions chiens » des hébergements (02/12/2026)

But : préciser, dans chaque fiche d'hébergement, les conditions d'accueil du chien **publiées par l'établissement lui-même** (son site, ses conditions générales de vente, son règlement intérieur, sa page de réservation officielle). L'office de tourisme sert seulement de complément ; jamais d'annuaire, d'avis, de Booking/Airbnb/Tripadvisor ni de blog.

## Infos recherchées
- **Taille / poids / races** : petits chiens seulement, poids maximum, catégories 1 et 2 refusées…
- **Nombre** : nombre maximum de chiens par chambre, emplacement ou logement.
- **Supplément** : montant net avec unité (par nuit, par séjour) ; caution éventuelle.
- **Chien seul** : peut-il rester seul dans la chambre / le logement ?
- **Où il ne va pas** : restaurant, piscine, plage privée, spa, salle du petit-déjeuner…
- **Règles** : laisse obligatoire dans l'établissement, carnet de vaccination, déclaration à la réservation, chambres réservées aux animaux.
- **Services** : gamelle, couverture, sacs, espace de promenade, kit d'accueil.

## Écriture dans la fiche (outil Edit seulement)
1. Compléter la ligne `infoItems` existante `label: "Chiens"` avec les nouvelles conditions, sans répéter ce qui y est déjà, ou ajouter juste après elle une ligne :
   ```yaml
     - icon: "i-leash"
       label: "Conditions chiens"
       value: "1 chien par chambre, 10 kg maximum ; 15 €/nuit ; ne peut pas rester seul dans la chambre ; interdit au restaurant et à la piscine"
   ```
   Seulement les infos trouvées. N'écris JAMAIS ce qui manque (« non publié », « non précisé »…).
2. Corps (`bodyHtml`) : une ou deux phrases dans la section la plus logique, tutoiement, sans répéter tout l'encadré.
3. Carte « Sources » : ajouter la page lue avec « lue le JJ/MM/AAAA » (date du jour via `date +%d/%m/%Y`).
4. **Titre** : si un supplément net par nuit est publié par l'établissement et absent du titre, l'ajouter au format « …, <Commune> : chien accepté, supplément N €/nuit ». Si l'établissement **n'accepte plus** les chiens selon sa propre source : ne rien modifier, le signaler en tête du rapport. Si la source officielle ne parle plus des animaux : le signaler, ne rien changer.
5. Saison passée : jamais de tarif ou de date de 2026 écrit comme s'il était à venir (« en 2026 : … »).
6. YAML : élément complet (`  - icon:` / `    label:` / `    value:`), jamais inséré entre le `label` et le `value` d'un autre élément ; vérifier chaque fichier avec `node propositions/pilote-hebergements/../pilote-sur-place/yamlcheck.mjs FICHIER`.
7. Version anglaise `src/en/fiches/<slug>-en.njk` si elle existe : mêmes faits, ligne `label: "Dog conditions"`, source « read on JJ/MM/AAAA ».
8. Pas de « je/nous », pas de jargon de travail, pas de déduction écrite comme un fait.

## Rapport (réponse finale, en français, très court)
Une ligne par fiche : `slug | ajouté (taille, nombre, supplément, seul, interdits…) | source URL | doute`. En tête : établissements qui n'acceptent plus les chiens ou ne publient plus rien. Puis le total.
