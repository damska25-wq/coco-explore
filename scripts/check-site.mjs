// Contrôle de sécurité exécuté après chaque build (npm run build) : s'il
// échoue, le build échoue et Netlify garde la version précédente du site en
// ligne au lieu de publier une version cassée. Ajouté après l'incident du
// 22/10/2026 (noindex posé par erreur sur 9221 pages, passé en production).
//
// Pour lancer à la main après un build : node scripts/check-site.mjs
import { readFileSync, readdirSync, openSync, readSync, closeSync, existsSync } from "node:fs";
import { join } from "node:path";

const SITE = "_site";
const MAX_NOINDEX = 20; // pages volontairement en noindex (ex. /admin-avis)
const MIN_SITEMAP_RATIO = 0.95; // part minimale des fiches présentes dans le sitemap
const CONFIANCE = /[Cc]onfiance (?:très |assez )?(faible|moyenne|haute|élevée|bonne|basse|forte)|(bonne|haute|basse|faible) confiance/;
const PLACEHOLDER = /\{(enNom|villes|total|nbDeps|n)\}/;

const errors = [];

function head(path, bytes) {
  const fd = openSync(path, "r");
  const buf = Buffer.alloc(bytes);
  const n = readSync(fd, buf, 0, bytes, 0);
  closeSync(fd);
  return buf.toString("utf8", 0, n);
}

// Parcours récursif à la main (readdirSync recursive n'existe pas sur les
// vieilles versions de Node qu'un build Netlify pourrait utiliser).
function htmlFiles(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) return htmlFiles(path);
    return entry.name.endsWith(".html") ? [path] : [];
  });
}

function ficheSources() {
  return ["src/fiches", "src/en/fiches"].flatMap((dir) =>
    readdirSync(dir)
      .filter((f) => f.endsWith(".njk"))
      .map((f) => join(dir, f))
  );
}

// 1. Pages en noindex : le <head> suffit, inutile de lire toute la page.
const html = htmlFiles(SITE);
const noindex = html.filter((f) => /<meta name="robots" content="[^"]*noindex/.test(head(f, 6000)));
if (noindex.length > MAX_NOINDEX) {
  errors.push(
    `${noindex.length} pages en noindex (maximum toléré : ${MAX_NOINDEX}). Exemples : ${noindex.slice(0, 5).join(", ")}`
  );
}

// 2. Sitemap : il doit contenir (presque) toutes les fiches.
const sources = ficheSources();
// sitemap.xml est un index qui pointe vers un sitemap par catégorie : on additionne les URL de chacun.
const sitemapIndex = readFileSync(join(SITE, "sitemap.xml"), "utf8");
const childSitemaps = [...sitemapIndex.matchAll(/<loc>https:\/\/cocoexplore\.com\/([^<]+)<\/loc>/g)].map((m) => m[1]);
let sitemapUrls = 0;
for (const child of childSitemaps) {
  if (!existsSync(join(SITE, child))) {
    errors.push(`sitemap.xml pointe vers ${child}, qui n'existe pas.`);
    continue;
  }
  sitemapUrls += (readFileSync(join(SITE, child), "utf8").match(/<loc>/g) || []).length;
}
if (sitemapUrls < sources.length * MIN_SITEMAP_RATIO) {
  errors.push(`sitemap.xml ne contient que ${sitemapUrls} URL pour ${sources.length} fiches.`);
}

// 3. Mentions de travail "confiance X" dans les champs publics des fiches,
// et 4. photos Unsplash utilisées par deux fiches françaises.
const photos = new Map();
for (const file of sources) {
  const text = readFileSync(file, "utf8");
  for (const field of ["title", "description", "cardTeaser"]) {
    const m = text.match(new RegExp(`^${field}: (.*)$`, "m"));
    if (m && CONFIANCE.test(m[1])) errors.push(`${file} : « confiance X » dans le champ ${field}.`);
    // Un guillemet droit (\") coupe la balise <meta> ou <title> qui reprend ce champ.
    if (m && m[1].includes('\\"')) errors.push(`${file} : guillemet droit dans le champ ${field} (utiliser « »).`);
  }
  // Adresse de photo Unsplash incomplète (identifiant sans sa fin) : la photo
  // ne s'affiche pas (erreur 404 chez Unsplash). 276 fiches touchées avant le 18/12/2026.
  const heroUrl = text.match(/^heroImage: "?(https:\/\/images\.unsplash\.com\/[^?"\s]+)/m);
  if (heroUrl && !/^https:\/\/images\.unsplash\.com\/(flagged\/)?photo-\d+-[0-9a-f]{12}$/.test(heroUrl[1])) {
    errors.push(`${file} : adresse de photo Unsplash incomplète (${heroUrl[1]}).`);
  }
  if (file.startsWith("src/fiches")) {
    const hero = text.match(/^heroImage: .*?(photo-[0-9a-f-]+)/m);
    if (hero) {
      if (photos.has(hero[1])) errors.push(`Photo ${hero[1]} utilisée par ${photos.get(hero[1])} et ${file}.`);
      else photos.set(hero[1], file);
    }
  }
}

// 5. Gabarits de texte non remplacés sur les pages catégorie.
for (const file of html.filter((f) => /-chien(-[a-z0-9-]+)?\.html$/.test(f))) {
  if (PLACEHOLDER.test(readFileSync(file, "utf8"))) errors.push(`${file} : gabarit {…} non remplacé.`);
}

// 6. Mot de travail « confiance » dans le bandeau d'infos des fiches (filtre
// publicInfoItems) : il ne doit jamais être affiché.
for (const file of html.filter((f) => /\/fiche-[^/]*\.html$/.test(f))) {
  const strip = readFileSync(file, "utf8").match(/<section class="info-strip">[\s\S]*?<\/section>/);
  if (strip && /confiance|confidence/i.test(strip[0].replace(/<[^>]+>/g, " "))) {
    errors.push(`${file} : « confiance » affiché dans le bandeau d'infos.`);
  }
}

// 7. Avertissement (non bloquant) : dates « jusqu'au … » déjà passées, présentées
// comme actuelles (fins de saison, fermetures pour travaux…). À reformuler sur la
// source (« saison terminée le … ; dates suivantes à confirmer »).
const MOIS = { janvier: 1, février: 2, fevrier: 2, mars: 3, avril: 4, mai: 5, juin: 6, juillet: 7, août: 8, aout: 8, septembre: 9, octobre: 10, novembre: 11, décembre: 12 };
const DATE_RE = /jusqu['’]au\s+(\d{1,2})(?:er)?\s+(janvier|février|fevrier|mars|avril|mai|juin|juillet|août|aout|septembre|octobre|novembre|décembre)\s+(20\d\d)|jusqu['’]au\s+(\d{1,2})\/(\d{1,2})\/(20\d\d)/gi;
const DEJA_DATE = /pass[ée]e|termin[ée]e|dépass[ée]e|annonçait|affichait|a été|n'a été|était|saison 20\d\d|à confirmer|à vérifier|à reconfirmer|daté|derniers horaires|ensuite|reconduction|dernier|dernière|valables? jusqu|signalait/i;
const today = new Date();
const expired = [];
for (const file of sources) {
  const text = readFileSync(file, "utf8");
  for (const m of text.matchAll(DATE_RE)) {
    const d = m[1] ? new Date(+m[3], MOIS[m[2].toLowerCase()] - 1, +m[1]) : new Date(+m[6], +m[5] - 1, +m[4]);
    if (!(d < today)) continue;
    const around = text.slice(Math.max(0, m.index - 120), m.index + m[0].length + 80);
    if (DEJA_DATE.test(around)) continue;
    expired.push(`${file} : « ${m[0]} »`);
  }
}
if (expired.length) {
  console.warn(`\n⚠ ${expired.length} date(s) « jusqu'au … » déjà passée(s), à reformuler (non bloquant) :`);
  for (const e of expired.slice(0, 20)) console.warn("  - " + e);
  if (expired.length > 20) console.warn(`  … et ${expired.length - 20} autres.`);
}

// Redirections : une page qui existe ne doit pas être redirigée ailleurs
// (règle forcée « 301! » qui la masque), et aucune boucle de redirection.
if (existsSync("_site/_redirects")) {
  const rules = new Map();
  for (const line of readFileSync("_site/_redirects", "utf8").split("\n")) {
    const p = line.trim().split(/\s+/);
    if (p.length < 2 || !p[0].startsWith("/")) continue;
    if (!rules.has(p[0])) rules.set(p[0], p[1]);
  }
  const bare = (u) => u.split("#")[0].split("?")[0].replace(/\.html$/, "");
  for (const [src, dst] of rules) {
    if (!/^\//.test(dst)) continue;
    const page = bare(src);
    if (page !== "/" && page !== "/index" && existsSync(`_site${page}.html`) && bare(dst) !== page)
      errors.push(`Redirection ${src} → ${dst} : la page ${page} existe et serait masquée.`);
    // « /x.html → /x » n'est qu'un retrait du suffixe : on suit la règle de /x.
    const seen = new Set([bare(src)]);
    let prev = bare(src), cur = dst;
    for (let i = 0; i < 10 && cur && /^\//.test(cur); i++) {
      const b = bare(cur);
      if (b === prev) { cur = cur.includes(".html") ? undefined : rules.get(b); prev = b; if (cur && bare(cur) === b) break; continue; }
      if (seen.has(b)) { errors.push(`Boucle de redirection depuis ${src}.`); break; }
      seen.add(b); prev = b;
      cur = rules.get(b) || rules.get(b + ".html");
    }
  }
}

if (errors.length) {
  console.error(`\n✖ Contrôle du site : ${errors.length} problème(s), mise en ligne bloquée.\n`);
  for (const e of errors.slice(0, 50)) console.error("  - " + e);
  if (errors.length > 50) console.error(`  … et ${errors.length - 50} autres.`);
  process.exit(1);
}
console.log(
  `✔ Contrôle du site OK : ${html.length} pages, ${noindex.length} en noindex, ${sitemapUrls} URL dans les ${childSitemaps.length} sitemaps, ${photos.size} photos uniques.`
);
