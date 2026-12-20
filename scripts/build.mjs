// Build complet (Eleventy puis contrôle du site), lancé par `npm run build`
// sur Netlify. Si l'une des deux étapes échoue, le build échoue (Netlify garde
// la version précédente en ligne) et, sur le build de production, une
// notification est envoyée sur le canal ntfy de l'utilisateur (NTFY_TOPIC,
// le même que pour les avis) pour qu'il sache que la mise en ligne est bloquée.
import { spawnSync } from "node:child_process";

function run(label, cmd, args) {
  const result = spawnSync(cmd, args, { stdio: ["inherit", "inherit", "pipe"], encoding: "utf8" });
  if (result.stderr) process.stderr.write(result.stderr);
  return { label, ok: result.status === 0, stderr: result.stderr || "" };
}

async function notifyFailure(step) {
  const topic = process.env.NTFY_TOPIC;
  if (!topic || process.env.CONTEXT !== "production") return;
  // Les dernières lignes d'erreur suffisent à comprendre (ntfy limite la taille).
  const details = step.stderr.trim().split("\n").slice(-12).join("\n").slice(0, 1500);
  const commit = (process.env.COMMIT_REF || "").slice(0, 7);
  try {
    await fetch("https://ntfy.sh/" + encodeURIComponent(topic), {
      method: "POST",
      headers: {
        // ntfy lit les en-têtes en latin-1 : titre sans caractère accentué.
        Title: "Mise en ligne bloquee - Coco Explore",
        Tags: "warning",
        Priority: "high",
        Click: "https://app.netlify.com/projects/cocoexplore/deploys",
      },
      body:
        `Étape en échec : ${step.label}${commit ? ` (commit ${commit})` : ""}.\n` +
        `Le site reste en ligne dans sa version précédente.\n\n${details}`,
    });
  } catch (e) {
    console.error("Notification ntfy impossible :", e.message);
  }
}

const steps = [
  ["build Eleventy", "npx", ["@11ty/eleventy"]],
  ["contrôle du site", "node", ["scripts/check-site.mjs"]],
];
for (const [label, cmd, args] of steps) {
  const step = run(label, cmd, args);
  if (!step.ok) {
    await notifyFailure(step);
    process.exit(1);
  }
}

// IndexNow (Bing, Yandex, Seznam…) : liste des adresses nouvelles, modifiées ou
// supprimées depuis la version en ligne, calculée en comparant les sitemaps
// (adresse + lastmod) de la version en ligne et du nouveau build. La liste est
// écrite dans _site/indexnow-urls.txt ; la fonction netlify/functions/indexnow.mjs
// l'envoie à IndexNow une fois le déploiement réussi. Production seulement ;
// en cas d'erreur, aucune liste n'est écrite (le build n'échoue jamais pour ça).
async function writeIndexNowList() {
  if (process.env.CONTEXT !== "production") return;
  const { readFileSync, writeFileSync, readdirSync } = await import("node:fs");
  const parse = (xml) => {
    const m = new Map();
    for (const u of xml.matchAll(/<url>([\s\S]*?)<\/url>/g)) {
      const loc = (u[1].match(/<loc>([^<]+)<\/loc>/) || [])[1];
      const lastmod = (u[1].match(/<lastmod>([^<]+)<\/lastmod>/) || [])[1] || "";
      if (loc) m.set(loc, lastmod);
    }
    return m;
  };
  try {
    const files = readdirSync("_site").filter((f) => /^sitemap-.+\.xml$/.test(f));
    const next = new Map();
    const live = new Map();
    const dated = new Set(); // adresses dont le lastmod suit la date git du fichier
    for (const f of files) {
      for (const [k, v] of parse(readFileSync("_site/" + f, "utf8"))) {
        next.set(k, v);
        if (f.startsWith("sitemap-fiches-")) dated.add(k);
      }
      const res = await fetch("https://cocoexplore.com/" + f);
      if (res.ok) for (const [k, v] of parse(await res.text())) live.set(k, v);
    }
    if (live.size < 1000) throw new Error("sitemaps en ligne illisibles (" + live.size + " adresses)");
    const urls = [];
    // Seuls les sitemaps de fiches datent leurs pages d'après git ; les autres
    // (pages, en) prennent la date du build : pour elles, seules les adresses
    // nouvelles ou supprimées comptent.
    for (const [k, v] of next) {
      if (!live.has(k) || (dated.has(k) && live.get(k) !== v)) urls.push(k);
    }
    for (const k of live.keys()) if (!next.has(k)) urls.push(k);
    writeFileSync("_site/indexnow-urls.txt", urls.slice(0, 10000).join("\n"));
    console.log(`IndexNow : ${urls.length} adresse(s) à signaler après le déploiement.`);
  } catch (e) {
    console.error("IndexNow : liste non calculée :", e.message);
  }
}
await writeIndexNowList();
