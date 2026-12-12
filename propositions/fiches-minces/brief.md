# Brief : étoffer les fiches minces (vétérinaires, gardes, toiletteurs) — 12/12/2026

But : fiches de moins de 250 mots de texte, à rendre utiles et complètes, en mode SIRENE (rigueur maximale). Nous sommes le 12/12/2026.

## Méthode
1. Lire la fiche entière (frontmatter + bodyHtml).
2. Chercher la source de l'établissement lui-même (site officiel, page Google Business seulement pour vérifier qu'il existe, pages officielles : ordre des vétérinaires, mairie, Pages Jaunes en dernier recours et jamais seule pour un fait important).
3. Vérifier que l'établissement est toujours ouvert. Fermeture prouvée (site, annuaire officiel des entreprises, avis de liquidation) : ne rien supprimer, le signaler dans le rapport (« FERMÉ : preuve »). Doute : le dire une fois dans l'encadré « À vérifier ».
4. Étoffer le texte (objectif 300-450 mots), seulement avec des faits lus :
   - Vétérinaires : horaires (jours, plages), que faire la nuit et le week-end selon la clinique (numéro de garde, clinique de renvoi, service d'appels), spécialités et équipements publiés (imagerie, chirurgie, NAC, chevaux), parking, accès, prise de rendez-vous en ligne. Badge 24h/24 seulement si la clinique annonce un service assuré par elle-même (sinon libellé « Urgences (selon l'établissement) »). Titre : « Nom, Commune : horaires, téléphone[, urgences 24h/24] ».
   - Gardes (pension, pet-sitter) : type de garde, capacité, conditions (vaccins, sociabilité, visite préalable), tarifs publiés, horaires d'arrivée et de départ, certificat de capacité ou agrément s'il est publié. Titre : « Pension canine / Garde de chien / Pet-sitter <commune> : <nom> », sans prix.
   - Toiletteurs : prestations (bain, tonte, épilation, coupe aux ciseaux, griffes), races ou gabarits, tarifs publiés, sur rendez-vous ou non, produits, toilettage à domicile ou camion, horaires. Titre : « Toiletteur <commune> : <nom> ».
5. Garder le format de la fiche : infoItems (lignes d'info), callout « Le conseil de Coco » (voix de Coco à la 1re personne autorisée), aside « À vérifier avant de venir » et carte « Sources » (« lu(e) le 12/12/2026 », ou la date de la copie lue si l'outil renvoie un cache).
6. Vie privée : jamais de nom de famille, de portable personnel ni d'adresse de domicile d'un particulier (pet-sitter, toiletteur à domicile) ; point au centre de la commune dans ce cas. Numéros publiés par un établissement lui-même : gardés. Jamais de numéro surtaxé.
7. Interdits : jargon de travail (« confiance », « je/nous avons », « lors de cette recherche », « ancienne fiche ») ; renommer la ligne infoItems « Confiance » ; inventer ; ajouter une photo.
8. Version anglaise (src/en/fiches/<slug>-en.njk) : si elle existe, y reporter les mêmes faits.

## Rapport
Une ligne par fiche : slug | étoffée / inchangée / FERMÉ | source principale | doute éventuel. Puis le total.
