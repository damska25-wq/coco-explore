# Brief : fiches nouvelles « Sur place » au maximum (demande de l'utilisateur, 18/12/2026)

Chaque nouvelle fiche (balade, parc, espace canin, lac) doit être aussi complète que les fiches du chantier « Sur place » : le propriétaire de chien doit savoir, avant de partir, tout ce qui l'attend. **Seulement ce qu'une source officielle publie** (office de tourisme, Département, Ville, parc, ONF, préfecture, gestionnaire), jamais d'annuaire, d'avis, de blog ni de Google Maps.

## À chercher pour CHAQUE fiche (relire la fiche officielle de l'itinéraire, la page du site, la page « avec son chien » de l'office, le topo du Département)
- **Parcours** : distance, durée, dénivelé, boucle ou aller-retour, difficulté, balisage (couleur), tracé GPX téléchargeable.
- **Départ et parking** : nom et emplacement du parking, gratuit ou payant (tarif), capacité si publiée ; accès en bus/train.
- **WC / toilettes** : au parking, au départ, au village, sur le parcours.
- **Eau** : fontaine potable, source, ruisseau, rivière ou lac où le chien peut boire ou se rafraîchir ; baignade du chien autorisée ou non ; sinon « prévoir de l'eau » si la source le conseille.
- **Ombre / exposition** : forêt, pinède, sous-bois, crête exposée, chaleur l'été, meilleure saison ou heures conseillées.
- **Terrain** : sentier, piste, goudron, cailloux, passages rocheux, échelles, marches, passages vertigineux, gués ; poussettes ; adapté ou non aux chiens âgés ou petits.
- **Équipements** : tables de pique-nique, bancs, aires de jeux, poubelles, distributeurs de sacs à déjections, canisite, aire canine, point de vue, table d'orientation.
- **Règles et vigilance** : laisse (obligatoire ou conseillée, périodes), troupeaux et patous, zones interdites (cœur de parc, réserve, plage, aire de jeux), chasse, nidification, chenilles processionnaires, accès aux massifs l'été (arrêté préfectoral), horaires d'ouverture et fermetures (parcs urbains, vent, travaux), catégories 1 et 2.

## Écriture
1. `infoItems` : une ligne `icon: "i-parking"`, `label: "Sur place"` qui regroupe parking, WC, eau, ombre, terrain, équipements ; garder les lignes Départ / Distance / Statut chien existantes, sans doublon. Ne jamais écrire « non précisé » ou « non publié » dans cette ligne : n'y mettre que ce qui est trouvé. Si une info importante manque (eau, ombre), une seule phrase dans l'aside : « À vérifier : … ».
2. `bodyHtml` : une section `<h2>Sur place</h2>` (ou `<h2>Infos pratiques</h2>`) de 2 à 4 phrases au tutoiement, concrètes (où se garer, où sont les toilettes, où ton chien peut boire, à quelle heure partir l'été).
3. Aside « À savoir » : les points de vigilance chiens (laisse, troupeaux, chaleur, zones interdites).
4. Carte « Sources » : chaque nouvelle page lue « (lue le JJ/MM/AAAA) » ou « (copie du JJ/MM/AAAA) ».
5. Ne pas changer le titre ni la règle chiens, sauf si une source officielle relue la contredit : alors corrige la fiche et signale-le dans le rapport.
6. Tutoiement, pas de « je/nous » hors « Le conseil de Coco », pas de jargon. Contrôle : `node propositions/pilote-sur-place/yamlcheck.mjs <fichiers>` silencieux.
