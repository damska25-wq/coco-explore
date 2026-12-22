// Guides à proposer selon la catégorie : encadré « À lire aussi » des fiches
// (fiche.njk) et bloc « Guides utiles » des pages catégorie.
const plages = [["guide-regles-plages-chien", "Chiens sur la plage : qui décide, quelles règles, quelle amende"]];
const rando = ["guide-randonnee-regles-chien", "Randonner avec son chien : où et quand a-t-on le droit ?"];
export default {
  plages,
  "cote-azur": plages,
  lacs: [rando, ["guide-chenilles-processionnaires-chien", "Chenilles processionnaires : risques et bons gestes"]],
  balades: [rando, ["guide-parcs-nationaux-chien", "Parcs nationaux : où les chiens sont interdits ou tolérés"], ["guide-stations-ski-chien", "Stations de ski avec son chien : navettes, remontées et pistes"], ["guide-collations-randonnee-chien", "Préparer des collations maison pour la randonnée"]],
  veterinaires: [["guide-urgence-veterinaire-chien", "Urgence vétérinaire en vacances : trouver un vétérinaire de garde"]],
  hebergements: [["guide-voiture-chien", "Voyager en voiture avec son chien : règles, installation, chaleur"], ["guide-camping-location-repas-chien", "Camping ou location : garder les repas de son chien au frais"], ["guide-repas-route-chien", "Gérer les repas de son chien sur la route"], ["guide-location-saisonniere-chien", "Location saisonnière avec son chien : quoi demander, quoi vérifier"], ["guide-weekends-sans-voiture-chien", "Week-ends sans voiture avec son chien : 10 idées en France"]],
  dogsitters: [["guide-garde-chien-vacances", "Faire garder son chien pendant les fêtes et les vacances"]],
  restaurants: [["guide-aliments-terroir-chien", "Spécialités du terroir : les aliments à éviter pour son chien"], ["guide-fetes-repas-chien", "Repas de fêtes : les aliments interdits au chien"]],
  activites: [["guide-visites-chateaux-musees-chien", "Visiter châteaux, musées et jardins avec son chien"], rando, ["guide-chien-sportif-rations", "Canicross et longues randonnées : adapter les rations de son chien"]],
};
