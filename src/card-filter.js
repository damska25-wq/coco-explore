// Filtres rapides des pages catégorie × département et ville × catégorie.
// Ligne 1 (hébergements) : type d'hébergement (data-htype) ; ligne 2 : étoiles
// (data-stars, hôtels et campings) ; ligne 3 : badges (Toute l'année, Saisonnier,
// Urgences 24h/24…) et supplément chien (data-supp). Les lignes se combinent ;
// une pastille n'apparaît que si elle trie vraiment (28/12/2026). data-feat : pastilles
// propres à une catégorie (réservable en ligne, terrasse, sans laisse, tracé, type de garde).
(function () {
  var TYPES = [["hotel", "Hôtels"], ["camping", "Campings"], ["gite", "Gîtes, chambres d'hôtes"], ["autre", "Résidences, villages"]];
  var STARS = [["12", "1-2 ★", function (s) { return s === 1 || s === 2; }], ["3", "3 ★", function (s) { return s === 3; }], ["45", "4-5 ★", function (s) { return s >= 4; }]];
  var ORDER = ["Réservable en ligne", "Sans supplément", "Supplément ≤ 10 €/nuit", "Terrasse", "Sans laisse (espace dédié)", "Tracé officiel", "Pension", "Garderie de jour", "Garde à domicile, pet-sitter", "Ouvert 24h/24", "Ouvert 7j/7", "Carte bancaire", "À domicile ou salon mobile", "Chats aussi", "Balnéo", "Toute l'année", "Saisonnier", "Zones limitées", "Restrictions", "Interdits", "Urgences 24h/24", "Ouvert le samedi", "NAC, animaux exotiques", "Visites à domicile", "Règle à vérifier"];
  document.querySelectorAll(".fiche-grid[data-filterable]").forEach(function (grid) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".fiche-card"));
    if (cards.length < 4) return;
    var groups = [];
    function badges(c) { return [c.getAttribute("data-badge"), c.getAttribute("data-supp")].concat((c.getAttribute("data-feat") || "").split("|")).filter(Boolean); }
    function stars(c) { return parseInt(c.getAttribute("data-stars") || "0", 10); }
    // Ligne « type »
    var tCount = {};
    cards.forEach(function (c) { var t = c.getAttribute("data-htype"); if (t) tCount[t] = (tCount[t] || 0) + 1; });
    var tOpts = TYPES.filter(function (t) { return tCount[t[0]] && tCount[t[0]] < cards.length; })
      .map(function (t) { return { value: t[0], label: t[1], n: tCount[t[0]], test: function (c) { return c.getAttribute("data-htype") === t[0]; } }; });
    if (tOpts.length) groups.push({ aria: "Type d'hébergement", opts: tOpts });
    // Ligne « étoiles »
    var sOpts = STARS.map(function (s) { var n = cards.filter(function (c) { return s[2](stars(c)); }).length; return { value: s[0], label: s[1], n: n, test: function (c) { return s[2](stars(c)); } }; })
      .filter(function (o) { return o.n >= 2; });
    if (sOpts.length >= 2) groups.push({ aria: "Nombre d'étoiles", opts: sOpts });
    // Ligne « badges et supplément »
    var bCount = {};
    cards.forEach(function (c) { badges(c).forEach(function (b) { bCount[b] = (bCount[b] || 0) + 1; }); });
    var rank = function (l) { var i = ORDER.indexOf(l); return i < 0 ? 50 : i; };
    var bOpts = Object.keys(bCount).filter(function (b) { return bCount[b] < cards.length; })
      .sort(function (a, b) { return rank(a) - rank(b) || a.localeCompare(b); })
      .map(function (l) { return { value: l, label: l, n: bCount[l], test: function (c) { return badges(c).indexOf(l) >= 0; } }; });
    if (bOpts.length) groups.push({ aria: "Filtrer les adresses", opts: bOpts });
    if (!groups.length) return;
    function apply() {
      cards.forEach(function (c) { c.hidden = groups.some(function (g) { return g.active && !g.active.test(c); }); });
    }
    groups.forEach(function (g, gi) {
      var row = document.createElement("div");
      row.className = "dept-filter-row card-filter-row";
      row.setAttribute("role", "group");
      row.setAttribute("aria-label", g.aria);
      function btn(label, n, idx) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "dept-filter-btn" + (idx < 0 ? " active" : "");
        b.setAttribute("aria-pressed", idx < 0 ? "true" : "false");
        b.dataset.idx = idx;
        b.innerHTML = label + (n !== null ? ' <span class="dept-filter-count">' + n + "</span>" : "");
        return b;
      }
      row.appendChild(btn(gi === 0 ? "Toutes" : (g.aria === "Nombre d'étoiles" ? "Étoiles : toutes" : "Tout"), gi === 0 ? cards.length : null, -1));
      g.opts.forEach(function (o, i) { row.appendChild(btn(o.label, o.n, i)); });
      row.addEventListener("click", function (e) {
        var b = e.target.closest("button");
        if (!b) return;
        row.querySelectorAll("button").forEach(function (x) { var on = x === b; x.classList.toggle("active", on); x.setAttribute("aria-pressed", on ? "true" : "false"); });
        var i = parseInt(b.dataset.idx, 10);
        g.active = i < 0 ? null : g.opts[i];
        apply();
      });
      grid.parentNode.insertBefore(row, grid);
    });
  });
})();
