# Photos des fiches stockées (18/12/2026)

Pour chaque fiche de ta liste (chemins relatifs à /home/user/coco-explore) :
1. Lis le titre, le type de lieu (balade en forêt, sentier de garrigue, bord de mer, lac, plan d'eau, château, jardin, parc canin…) et la région.
2. Cherche sur Unsplash (`mcp__Unsplash__search_photos`, à charger avec ToolSearch "select:mcp__Unsplash__search_photos", orientation landscape) une photo NEUTRE du bon type : sentier, forêt, garrigue, lac, étang, jardin, château générique, chien en promenade… JAMAIS un lieu reconnaissable faux (monument célèbre, ville, montagne identifiable, paysage étranger typé : palmiers tropicaux pour la Bourgogne, désert, fjord…). Pour les DOM, une végétation tropicale est juste.
3. Unicité : l'identifiant `photo-XXXXXXXX-xxxx` ne doit pas figurer dans /home/user/coco-explore/propositions/nouvelles-fiches/photos-deja-utilisees.txt. Dès que tu choisis une photo, ajoute son identifiant à la fin de ce fichier (`echo photo-... >> …`) AVANT d'écrire la fiche (un autre agent travaille en même temps).
4. Vérifie que l'image s'affiche : `curl -s -o /dev/null -w '%{http_code}' "<url>"` doit donner 200.
5. Écris dans le frontmatter, à la place des valeurs vides : `heroImage` et `ogImage` = l'URL `https://images.unsplash.com/photo-XXXX?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&w=1080&q=80` (l'identifiant complet, tel que renvoyé par Unsplash, avec sa partie après le tiret) ; ajoute juste après `heroImage` les lignes `photoUsername: "<username>"` et `photoName: "<nom du photographe>"` si elles n'existent pas. Ne touche à rien d'autre.
6. Contrôle final : `node /home/user/coco-explore/propositions/pilote-sur-place/yamlcheck.mjs <fichiers>` ne doit rien afficher.
Pas de git, pas de build, ne touche pas à src/.
RAPPORT FINAL court : nombre de fiches illustrées, fiches sans photo convenable trouvée.
