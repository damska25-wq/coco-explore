# Petites corrections (10/12/2026)

Chaque ligne du lot décrit un point à vérifier sur une fiche existante de /home/user/coco-explore (fiches dans src/fiches/*.njk, versions EN dans src/en/fiches/*-en.njk si `altLangUrl`). Pour trouver la fiche : `grep -li` sur le nom du lieu dans src/fiches.

Pour chaque point :
1. Lire les sources officielles actuelles (mairie, arrêté, office de tourisme, préfecture, site de l'établissement). Pas d'annuaires, avis, blogs, presse comme seule preuve.
2. Si une source officielle récente tranche : corriger la fiche (règle, `regleChien`, titre si la règle change, ligne Chiens, texte, encadré « À vérifier », carte Sources « lue le JJ/MM/AAAA » = date de la copie lue). Titres de plage/lac : « <Lieu> (<commune>) avec chien : <règle> ».
3. Si les sources divergent toujours : dire la divergence une seule fois dans l'encadré « À vérifier », garder la règle la plus stricte, ne pas changer le titre.
4. Position GPS à recaler (point demandé) : seulement si une source officielle donne les coordonnées ; mettre à jour `lat`/`lng` (ou champs équivalents de la fiche) et le signaler.
5. Établissement possiblement fermé : ne rien supprimer ; signaler dans le rapport avec la preuve.
6. Règles de texte : pas de « je/nous », pas de jargon de travail (« confiance », « lors de cette recherche », « non trouvé »), tutoiement, ne jamais renommer une ligne infoItems « Confiance ». Resynchroniser la fiche EN si elle existe.
7. Vérifier chaque fichier modifié : `node propositions/pilote-sur-place/yamlcheck.mjs FICHIER` (silencieux si OK). Outil Edit seulement ; pas de build ni de git.

Outils de recherche : ToolSearch « select:mcp__Parallel_Search__web_search,mcp__Parallel_Search__web_fetch » ; session_id c0c0e7a1b2c34d5e6f7081920a1b2c3d, model_name claude-opus-5-5.

Rapport final : une ligne par point (point | fiche | résolu / divergence maintenue / appel nécessaire | changement fait | source).
