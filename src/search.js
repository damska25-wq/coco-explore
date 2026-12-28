(function () {
  var lieux = window.COCO_LIEUX || [];
  var pages = window.COCO_PAGES || [];
  var zones = window.COCO_ZONES || [];
  var form = document.getElementById("site-search-form");
  var input = document.getElementById("site-search-input");
  var results = document.getElementById("site-search-results");
  if (!form || !input || !results) return;

  function normalize(str) {
    return (str || "")
      .toString()
      .normalize("NFD")
      .replace(/[̀-ͯ]/g, "")
      .toLowerCase();
  }

  // Mots vides ignorés : on peut taper une phrase (« une plage à Cavalaire »).
  var STOP = ("un une des le la les l a au aux de du d en et ou pour avec sans sur dans pres proche "
    + "autour moi mon ma mes ton ta son sa je cherche trouver ou quel quelle quels quelles "
    + "pet canin canine canins canines animal animale animaux chien chiens toutou toutous accepte acceptes acceptee admis ok friendly dog "
    + "acceptant acceptent accepter autorise autorisee autorises autorisees accueil accueillant accueille bienvenu bienvenue "
    + "meilleur meilleure meilleurs meilleures bon bonne bons bonnes endroit endroits lieu lieux idee idees france vacance vacances "
    + "weekend week end sortie sortir ville departement region the with").split(" ");
  // Mots qui désignent une catégorie (forme sans accent, au singulier).
  var CATS = {
    plage: ["plages", "cote-azur"], crique: ["plages", "cote-azur"],
    pension: ["dogsitters"], garde: ["dogsitters"], gardiennage: ["dogsitters"], garderie: ["dogsitters"],
    dogsitter: ["dogsitters"], petsitter: ["dogsitters"], sitter: ["dogsitters"], chenil: ["dogsitters"],
    veto: ["veterinaires"], veterinaire: ["veterinaires"], clinique: ["veterinaires"], urgence: ["veterinaires"],
    resto: ["restaurants"], restaurant: ["restaurants"], cafe: ["restaurants"], creperie: ["restaurants"],
    hotel: ["hebergements"], camping: ["hebergements"], gite: ["hebergements"], chambre: ["hebergements"],
    hebergement: ["hebergements"], logement: ["hebergements"], location: ["hebergements"], dormir: ["hebergements"],
    toiletteur: ["toiletteurs"], toilettage: ["toiletteurs"],
    dogwash: ["dogwash"], lavage: ["dogwash"], douche: ["dogwash"], laver: ["dogwash"], wash: ["dogwash"],
    laverie: ["dogwash"], selfwash: ["dogwash"], petsitting: ["dogsitters"], sitting: ["dogsitters"],
    vet: ["veterinaires"], auberge: ["hebergements"], residence: ["hebergements"], bar: ["restaurants"],
    brasserie: ["restaurants"], pizzeria: ["restaurants"], randonner: ["balades"], marche: ["balades"],
    balade: ["balades"], rando: ["balades"], randonnee: ["balades"], promenade: ["balades"], sentier: ["balades"],
    lac: ["lacs"], etang: ["lacs"], riviere: ["lacs"], baignade: ["lacs"],
    education: ["education"], educateur: ["education"], dressage: ["education"], club: ["education"],
    activite: ["activites"], caniparc: ["activites"], parc: ["activites", "balades"]
  };

  // Singulier approximatif : « plages » → « plage », « chevaux » reste tel quel.
  function stem(w) {
    return w.length > 3 && /s$/.test(w) ? w.slice(0, -1) : w;
  }

  function parse(query, noZone) {
    var words = normalize(query).replace(/[’'.,;:!?()\-]/g, " ").split(/\s+/).filter(Boolean);
    var cats = [];
    var place = [];
    words.forEach(function (w) {
      if (STOP.indexOf(w) !== -1) return;
      var c = CATS[stem(w)] || CATS[w];
      if (c) { cats = cats.concat(c); return; }
      place.push(w);
    });
    // Région ou département tapé en toutes lettres (« Bretagne », « Côte d'Azur ») :
    // on cherche la plus longue suite de mots qui correspond à une zone connue.
    var zone = null;
    var joined = " " + place.join(" ") + " ";
    zones.forEach(function (z) {
      var n = " " + normalize(z.n).replace(/[’'.,;:!?()\-]/g, " ").split(/\s+/).filter(function (w) { return STOP.indexOf(w) === -1; }).join(" ") + " ";
      if (n.trim() && joined.indexOf(n) !== -1 && (!zone || n.length > zone.key.length)) zone = { key: n, d: z.d, n: z.n };
    });
    if (noZone) zone = null;
    if (zone) place = joined.replace(zone.key, " ").trim().split(/\s+/).filter(Boolean);
    return { cats: cats, place: place.map(stem), zone: zone };
  }

  function search(query, noCat, noZone, noPlace) {
    var p = parse(query, noZone);
    if (noCat) p.cats = [];
    // Mots en trop dans une phrase (« gîte avec spa en Dordogne ») : on les oublie
    // et on garde la zone et la catégorie.
    if (noPlace) p.place = [];
    if (!p.cats.length && !p.place.length && !p.zone) return [];
    function toksOf(l) {
      return (normalize(l.titre) + " " + normalize(l.lieu) + " " + normalize(l.categorie))
        .split(/[^a-z0-9]+/).filter(Boolean).map(stem);
    }
    function placeOk(l) {
      if (!p.place.length) return true;
      var toks = toksOf(l);
      // Mot de 4 lettres ou plus : début de mot suffit (« cavala » → Cavalaire) ;
      // mot court (« var », « nice ») : mot entier, pour ne pas trouver « Varrats ».
      return p.place.every(function (w) {
        return toks.some(function (t) { return w.length >= 4 ? t.indexOf(w) === 0 : t === w; });
      });
    }
    // Pertinence : lieu ou titre qui commence par le mot tapé d'abord
    // (« Paris » avant « Le Touquet-Paris-Plage »).
    function score(l) {
      if (!p.place.length) return 0;
      var lieu = normalize(l.lieu), titre = normalize(l.titre), w = p.place[0];
      return (lieu.indexOf(w) === 0 || titre.indexOf(w) === 0) ? 0 : 1;
    }
    function zoneOk(l) {
      if (!p.zone) return true;
      if (l.departement) return l.departement.some(function (d) { return p.zone.d.indexOf(d) !== -1; });
      return false;
    }
    function catOk(l) {
      return !p.cats.length || (l.catId && p.cats.indexOf(l.catId) !== -1);
    }
    var zoneNames = p.zone ? zones.filter(function (z) {
      return z.d.length === 1 && p.zone.d.indexOf(z.d[0]) !== -1;
    }).map(function (z) { return normalize(z.n); }) : [];
    // Région ou département tapé seul (« Dordogne ») : page du département,
    // puis ses pages par catégorie (hébergements d'abord), puis les fiches.
    var zoneOnly = p.zone && !p.cats.length && !p.place.length;
    var CAT_ORDER = ["hebergements", "restaurants", "balades", "plages", "lacs", "veterinaires", "dogsitters", "dogwash", "toiletteurs", "activites", "education"];
    var pagesHit = pages.filter(function (l) {
      // Pages ville et guides sans catégorie : seulement si on n'a pas demandé de catégorie.
      if (p.cats.length && !l.catId) return false;
      if (!p.cats.length && l.catId && !(zoneOnly && l.categorie === "Département")) return false;
      if (p.zone) {
        // Région ou département : pages département de la zone (ou pages ville de la zone sans catégorie).
        var inZone = zoneNames.indexOf(normalize(l.lieu)) !== -1;
        if (!inZone) return false;
        if (p.cats.length && l.categorie !== "Département") return false;
      }
      return placeOk(l) && catOk(l);
    });
    // Sans lieu tapé, on propose la page nationale de la catégorie.
    if (!p.place.length && !p.zone) pagesHit = pagesHit.filter(function (l) { return l.categorie === "Catégorie"; });
    // Page ville d'abord, puis département, puis page nationale.
    var rank = { "Page ville": 0, "Département": 1, "Catégorie": 2, "Guide": 3 };
    pagesHit.sort(function (a, b) { return (score(a) - score(b)) || ((rank[a.categorie] || 0) - (rank[b.categorie] || 0)); });
    if (zoneOnly) {
      // Page du département d'abord, puis catégories dans l'ordre du site, puis pages ville.
      var w = function (l) {
        if (l.categorie === "Département" && !l.catId) return -1;
        if (l.catId) { var i = CAT_ORDER.indexOf(l.catId); return i === -1 ? 50 : i; }
        return 100;
      };
      pagesHit.sort(function (a, b) { return w(a) - w(b); });
    }
    var top = pagesHit.slice(0, zoneOnly ? 6 : 3);
    var fiches = (p.place.length || p.zone) ? lieux.filter(function (l) { return placeOk(l) && zoneOk(l) && catOk(l); }) : [];
    fiches.sort(function (a, b) { return score(a) - score(b); });
    var out = top.concat(fiches.slice(0, 8 - top.length));
    // Rien avec la catégorie demandée à cet endroit : on montre au moins ce qu'il y a sur place.
    // Nom de commune qui contient un nom de département (« Saint-Laurent-du-Var ») : on réessaie sans la zone.
    if (!out.length && p.zone && !noZone) out = search(query, noCat, true, noPlace);
    if (!out.length && p.zone && p.place.length && !noPlace) out = search(query, noCat, noZone, true);
    if (!out.length && p.cats.length && !noCat) return search(query, true, noZone, noPlace);
    return out;
  }

  // « Vouliez-vous dire… ? » : quand rien ne correspond, on cherche les noms
  // qui s'en rapprochent le plus (fautes de frappe, dictée vocale mal comprise).
  // Comparaison phonétique simplifiée du français, puis distance d'édition
  // entre les mots tapés et un morceau du titre ou de la commune.
  function phon(w) {
    w = w.replace(/eau/g, "o").replace(/au/g, "o").replace(/ph/g, "f").replace(/[cs]h/g, "x")
      .replace(/qu/g, "k").replace(/ck/g, "k").replace(/c(?=[eiy])/g, "s").replace(/c/g, "k")
      .replace(/g(?=[eiy])/g, "j").replace(/[aeé]i/g, "e").replace(/y/g, "i").replace(/h/g, "")
      .replace(/w/g, "v").replace(/z/g, "s").replace(/(.)\1+/g, "$1");
    var t = w.replace(/[esdtx]+$/, "");
    return t.length >= 2 ? t : w;
  }
  function compact(str) {
    return normalize(str).replace(/[^a-z0-9]+/g, " ").split(" ").filter(function (w) {
      return w && STOP.indexOf(w) === -1;
    }).map(phon).join("");
  }
  // Distance entre q et le meilleur morceau de t (début et fin de t libres).
  function partialDist(q, t) {
    var prev = [], cur = [], i, j, best;
    for (i = 0; i <= q.length; i++) prev[i] = i;
    best = prev[q.length];
    for (j = 1; j <= t.length; j++) {
      cur = [0];
      for (i = 1; i <= q.length; i++) {
        cur[i] = Math.min(prev[i] + 1, cur[i - 1] + 1, prev[i - 1] + (q[i - 1] === t[j - 1] ? 0 : 1));
      }
      if (cur[q.length] < best) best = cur[q.length];
      prev = cur;
    }
    return best;
  }
  var suggestPool = null;
  function suggest(query, noCat) {
    // Mot de catégorie tapé (« toiletteur marseile ») : on corrige seulement
    // le lieu et on garde la catégorie demandée.
    var p = parse(query, true);
    var cats = noCat ? [] : p.cats;
    var q = cats.length ? p.place.map(phon).join("") : compact(query);
    if (q.length < 4) return cats.length ? suggest(query, true) : [];
    if (!suggestPool) {
      suggestPool = pages.concat(lieux).map(function (l) {
        return { l: l, t: compact(l.titre), p: compact(l.lieu) };
      });
    }
    var maxDist = q.length >= 8 ? 2 : 1;
    var found = [];
    suggestPool.forEach(function (c) {
      if (cats.length && !(c.l.catId && cats.indexOf(c.l.catId) !== -1)) return;
      if (Math.abs(c.t.length - q.length) > q.length * 3 && Math.abs(c.p.length - q.length) > q.length * 3) return;
      var d = Math.min(partialDist(q, c.t), partialDist(q, c.p));
      if (d <= maxDist) found.push({ l: c.l, d: d });
    });
    found.sort(function (a, b) { return (a.d - b.d) || (a.l.titre.length - b.l.titre.length); });
    if (!found.length && cats.length) return suggest(query, true);
    return found.slice(0, 4).map(function (f) { return f.l; });
  }

  function render(matches, query) {
    results.innerHTML = "";
    if (!query.trim()) {
      results.hidden = true;
      return;
    }
    if (!matches.length) {
      matches = suggest(query);
      var empty = document.createElement("div");
      empty.className = "sr-empty";
      empty.textContent = matches.length ? "Aucun résultat exact pour « " + query + " ». Vouliez-vous dire :" : "Aucun résultat pour « " + query + " ».";
      results.appendChild(empty);
      results.hidden = false;
      if (!matches.length) return;
    }
    matches.forEach(function (l) {
      var a = document.createElement("a");
      a.href = "/" + l.slug;
      var title = document.createElement("span");
      title.className = "sr-title";
      title.textContent = l.titre;
      var meta = document.createElement("span");
      meta.className = "sr-meta";
      meta.textContent = l.categorie + " · " + l.lieu;
      a.appendChild(title);
      a.appendChild(meta);
      results.appendChild(a);
    });
    results.hidden = false;
  }

  input.addEventListener("input", function () {
    render(search(input.value), input.value);
  });

  input.addEventListener("focus", function () {
    if (input.value.trim()) render(search(input.value), input.value);
  });

  document.addEventListener("click", function (e) {
    if (!form.contains(e.target) && !results.contains(e.target)) {
      results.hidden = true;
    }
  });

  input.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      results.hidden = true;
      input.blur();
    }
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var matches = search(input.value);
    if (!matches.length) matches = suggest(input.value);
    if (matches.length) {
      window.location.href = matches[0].slug;
    }
  });

  var copyBtn = document.getElementById("copy-link-btn");
  var copyStatus = document.getElementById("copy-link-status");
  if (copyBtn && copyStatus) {
    copyBtn.addEventListener("click", function () {
      var url = "https://cocoexplore.com/";
      function showCopied() {
        copyStatus.textContent = "Lien copié !";
        setTimeout(function () { copyStatus.textContent = ""; }, 2500);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(showCopied, function () {
          copyStatus.textContent = url;
        });
      } else {
        copyStatus.textContent = url;
      }
    });
  }
})();
