// Après chaque déploiement de production réussi, envoie à IndexNow (Bing,
// Yandex, Seznam…) les adresses nouvelles, modifiées ou supprimées, listées
// pendant le build par scripts/build.mjs dans /indexnow-urls.txt.
// La clé est publique par nature : elle est publiée à /e132e1751b42224d1f4bd3a78de809e8.txt.
const KEY = "e132e1751b42224d1f4bd3a78de809e8";
const HOST = "cocoexplore.com";

export default {
  async deploySucceeded(event) {
    if (event.deploy.context !== "production") return;
    const res = await fetch(`https://${HOST}/indexnow-urls.txt`, { cache: "no-store" });
    if (!res.ok) return console.log("IndexNow : pas de liste pour ce déploiement");
    const urlList = (await res.text()).split("\n").map((u) => u.trim()).filter(Boolean);
    if (!urlList.length) return console.log("IndexNow : aucune adresse modifiée");
    const r = await fetch("https://api.indexnow.org/indexnow", {
      method: "POST",
      headers: { "Content-Type": "application/json; charset=utf-8" },
      body: JSON.stringify({ host: HOST, key: KEY, keyLocation: `https://${HOST}/${KEY}.txt`, urlList }),
    });
    console.log(`IndexNow : ${urlList.length} adresse(s) envoyée(s), réponse ${r.status}`);
  },
};
