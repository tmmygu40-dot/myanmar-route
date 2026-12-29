/* ミャンマー路線 v1 */
(function () {
  "use strict";

  var DATA = null;
  var currentFeedback = null;
  var placesById = {};
  var originId = "yangon";
  var selectedId = null;
  var map, markers = {}, originMarker = null, lineLayer = null;

  var $ = function (id) { return document.getElementById(id); };

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function P(id) { return placesById[id]; }
  function nameOf(id) { var p = P(id); return p ? p.ja : id; }

  /* ---------- グラフ（路線をつなぐ） ---------- */
  var edges = {}; // edges[a][b] = [{route, reversed}]
  function addEdge(a, b, route, reversed) {
    edges[a] = edges[a] || {};
    edges[a][b] = edges[a][b] || [];
    edges[a][b].push({ route: route, reversed: reversed });
  }
  function buildGraph() {
    edges = {};
    DATA.routes.forEach(function (r) {
      addEdge(r.from, r.to, r, false);
      if (r.both) {
        var rev = r.options.filter(function (op) { return !op.forward_only; });
        if (rev.length === r.options.length) addEdge(r.to, r.from, r, true);
        else if (rev.length) {
          var rr = {};
          for (var k in r) rr[k] = r[k];
          rr.options = rev;
          addEdge(r.to, r.from, rr, true);
        }
      }
    });
  }
  function neighbors(a) { return edges[a] ? Object.keys(edges[a]) : []; }

  function edgeDanger(a, b) {
    return edges[a][b].every(function (e) {
      return e.route.options.every(function (op) { return op.verification_status === "運休/危険"; });
    });
  }
  // 出発地から目的地までの行き方を探す（直接 → 乗り換え1回 → 2回）
  // 乗り換え回数が同じなら、運休・危険の少ない行き方を選ぶ
  function findPaths(o, d) {
    if (edges[o] && edges[o][d]) return { legs: [[o, d]], kind: "direct" };
    var n1 = neighbors(o), i, j, k, best = null, bestScore = 99;
    function score(legs) {
      var v = 0;
      legs.forEach(function (l) { if (edgeDanger(l[0], l[1])) v++; });
      return v;
    }
    for (i = 0; i < n1.length; i++) {
      var h = n1[i];
      if (h !== d && edges[h] && edges[h][d]) {
        var l1 = [[o, h], [h, d]], sc1 = score(l1);
        if (sc1 < bestScore) { best = l1; bestScore = sc1; }
        if (bestScore === 0) return { legs: best, kind: "transfer" };
      }
    }
    if (best) return { legs: best, kind: "transfer" };
    for (j = 0; j < n1.length; j++) {
      var h1 = n1[j];
      var n2 = neighbors(h1);
      for (k = 0; k < n2.length; k++) {
        var h2 = n2[k];
        if (h2 === o || h2 === d || h1 === d) continue;
        if (edges[h2] && edges[h2][d]) {
          var l2 = [[o, h1], [h1, h2], [h2, d]], sc2 = score(l2);
          if (sc2 < bestScore) { best = l2; bestScore = sc2; }
          if (bestScore === 0) return { legs: best, kind: "transfer" };
        }
      }
    }
    return best ? { legs: best, kind: "transfer" } : null;
  }

  function reverseOption(op) {
    var steps = op.steps.slice().reverse().map(function (s) {
      return { from: s.to, to: s.from, mode: s.mode, fare: s.fare, time: s.time, note: s.note };
    });
    var c = {};
    for (var k in op) c[k] = op[k];
    c.steps = steps;
    c.departure = null;
    c.reversedNote = true;
    return c;
  }


  /* ---------- チケットの買い方 ---------- */
  // ticket の形：{ where_to_buy, how, advance_needed, notes:[], source:[{name,url}] }
  function renderTicket(tk) {
    var unk = '<span class="badge unknown">情報未確認</span>';
    var h = '<div class="ticket"><h4>チケットの買い方</h4><dl class="summary small-sum">';
    var has = tk && (tk.where_to_buy || tk.how || tk.advance_needed || (tk.notes && tk.notes.length));
    h += "<dt>買う場所</dt><dd>" + (tk && tk.where_to_buy ? esc(tk.where_to_buy) : unk) + "</dd>";
    h += "<dt>買い方</dt><dd>" + (tk && tk.how ? esc(tk.how) : unk) + "</dd>";
    h += "<dt>事前購入</dt><dd>" + (tk && tk.advance_needed ? esc(tk.advance_needed) : unk) + "</dd>";
    h += "</dl>";
    if (tk && tk.notes && tk.notes.length) h += '<ul class="notes">' + tk.notes.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("") + "</ul>";
    if (has && tk.source && tk.source.length) {
      h += '<div class="sources">出典：' + tk.source.map(function (x) {
        return typeof x === "string" ? esc(x) : '<a href="' + esc(x.url) + '" target="_blank" rel="noopener">' + esc(x.name) + "</a>";
      }).join("、") + "</div>";
    }
    h += "</div>";
    return h;
  }

  /* ---------- 乗り場 ---------- */
  var stopsById = {};
  var stopMarkers = [];
  function hasCoords(st) {
    return st && typeof st.lat === "number" && typeof st.lng === "number";
  }
  function recordedStops(op) {
    // 反対向きのときは、反対向きの出発乗り場がわかっている場合だけ出す
    var ids = op.reversedNote ? (op.reverse_stops || []) : (op.stops || []);
    return ids.map(function (id) { return stopsById[id]; }).filter(Boolean);
  }
  function optionStops(op) {
    return recordedStops(op).filter(hasCoords);
  }
  function gmapsDir(fromLat, fromLng, st) {
    var u = "https://www.google.com/maps/dir/?api=1&destination=" + st.lat + "," + st.lng + "&travelmode=driving";
    if (fromLat != null) u += "&origin=" + fromLat + "," + fromLng;
    return u;
  }
  function renderStops(op) {
    var list = recordedStops(op);
    if (!list.length) return "";
    return '<div class="stops"><div class="meta">乗り場の地図</div>' + list.map(function (st) {
      if (!hasCoords(st)) return '<div class="stop-row"><span>🚏 ' + esc(st.name) + '</span> <span class="small">地図の位置は情報未確認</span></div>';
      return '<div class="stop-row"><span>🚏 ' + esc(st.name) + '</span> <a href="' + esc(gmapsDir(null, null, st)) + '" target="_blank" rel="noopener">Googleマップで見る</a></div>';
    }).join("") + "</div>";
  }
  function routeStops(id) {
    var path = findPaths(originId, id);
    var out = [];
    if (!path) return out;
    path.legs.forEach(function (l) {
      edges[l[0]][l[1]].forEach(function (e) {
        e.route.options.forEach(function (op) {
          var o2 = e.reversed ? reverseOption(op) : op;
          optionStops(o2).forEach(function (st) {
            if (!out.some(function (x) { return x.stop.id === st.id; })) out.push({ stop: st, leg: l, title: op.title });
          });
        });
      });
    });
    return out;
  }
  function clearStopMarkers() {
    stopMarkers.forEach(function (m) { map.removeLayer(m); });
    stopMarkers = [];
  }
  function drawStops(id) {
    clearStopMarkers();
    routeStops(id).forEach(function (x) {
      var st = x.stop;
      var m = L.marker([st.lat, st.lng], {
        title: st.name,
        icon: L.divIcon({ className: "", html: '<div class="stop-pin stop-' + esc(st.kind || "bus") + '">' + (st.kind === "train" ? "🚉" : st.kind === "boat" ? "⛴️" : "🚌") + "</div>", iconSize: [36, 36], iconAnchor: [18, 18] })
      }).addTo(map);
      m.bindPopup("<b>" + esc(st.name) + "</b><br>" + esc(nameOf(x.leg[0])) + " → " + esc(nameOf(x.leg[1])) + "（" + esc(x.title) + "）<br><a href=\"" + esc(gmapsDir(null, null, st)) + "\" target=\"_blank\" rel=\"noopener\">Googleマップで見る</a>");
      stopMarkers.push(m);
    });
  }

  function distKm(a, b, c, d) {
    var R = 6371, rad = Math.PI / 180;
    var dLat = (c - a) * rad, dLng = (d - b) * rad;
    var x = Math.sin(dLat / 2) * Math.sin(dLat / 2) + Math.cos(a * rad) * Math.cos(c * rad) * Math.sin(dLng / 2) * Math.sin(dLng / 2);
    return 2 * R * Math.asin(Math.sqrt(x));
  }
  function fmtKm(k) { return k < 1 ? Math.round(k * 1000) + " m" : k.toFixed(1) + " km"; }

  function nearestHtml(id) {
    var list = routeStops(id);
    if (!list.length) return "";
    return '<div class="nearest"><button type="button" class="btn" id="nearBtn" data-dest="' + esc(id) + '">📍 今いる場所から近い乗り場</button><p class="small">押すと、スマホが現在地を使ってよいか聞いてきます。「許可」すると今いる場所から近い順に乗り場を出します。許可しない場合や使えない場合は、出発地（' + esc(nameOf(originId)) + '）から近い順に出します。現在地はこの画面の中で距離を計算するだけで、どこにも送りません。</p><div id="nearOut"></div></div>';
  }
  function showNearest(dest, lat, lng, label, fromLatLng) {
    var list = routeStops(dest).map(function (x) {
      return { x: x, d: distKm(lat, lng, x.stop.lat, x.stop.lng) };
    }).sort(function (a, b) { return a.d - b.d; });
    var h = '<p class="meta">' + esc(label) + "からの距離（直線距離の目安）</p><ol class=\"near-list\">";
    list.forEach(function (r) {
      var st = r.x.stop;
      h += "<li><b>" + esc(st.name) + "</b>（" + esc(nameOf(r.x.leg[0])) + " → " + esc(nameOf(r.x.leg[1])) + "：" + esc(r.x.title) + "）<br>約 " + fmtKm(r.d) +
        '　<a class="btn secondary small-btn" target="_blank" rel="noopener" href="' + esc(gmapsDir(fromLatLng ? lat : null, fromLatLng ? lng : null, st)) + '">Googleマップで道順を見る</a></li>';
    });
    h += "</ol>";
    var out = $("nearOut");
    if (out) out.innerHTML = h;
    if (list.length) map.setView([list[0].x.stop.lat, list[0].x.stop.lng], 13);
  }
  function onNearClick(btn) {
    var dest = btn.getAttribute("data-dest");
    var o = P(originId);
    var out = $("nearOut");
    function fallback(msg) { showNearest(dest, o.lat, o.lng, msg + esc(o.ja) + "（出発地）", false); }
    if (!navigator.geolocation) { fallback("この端末では現在地が使えないため、"); return; }
    if (out) out.innerHTML = '<p class="meta">現在地を調べています…</p>';
    navigator.geolocation.getCurrentPosition(function (pos) {
      showNearest(dest, pos.coords.latitude, pos.coords.longitude, "今いる場所", true);
    }, function () {
      fallback("現在地が使えなかったため、");
    }, { enableHighAccuracy: true, timeout: 10000, maximumAge: 60000 });
  }


  function overviewHtml(path) {
    var rows = [];
    path.legs.forEach(function (l) {
      edges[l[0]][l[1]].forEach(function (e) {
        e.route.options.forEach(function (op) {
          rows.push({ leg: l, op: op });
        });
      });
    });
    if (rows.length < 1) return "";
    var h = '<div class="overview"><div class="meta">行き方の一覧（くわしくは下にあります）</div><table><thead><tr><th>行き方</th><th>料金（目安）</th><th>時間（目安）</th></tr></thead><tbody>';
    rows.forEach(function (r) {
      var label = (path.legs.length > 1 ? esc(nameOf(r.leg[0])) + "→" + esc(nameOf(r.leg[1])) + "：" : "") + esc(r.op.title);
      h += '<tr class="' + (r.op.verification_status === "運休/危険" ? "row-danger" : "") + '"><td>' + label + "<div>" + statusBadge(r.op) + "</div></td><td>" + (r.op.fare ? esc(r.op.fare) : "情報未確認") + "</td><td>" + (r.op.time ? esc(r.op.time) : "情報未確認") + "</td></tr>";
    });
    h += "</tbody></table></div>";
    return h;
  }

  /* ---------- 表示 ---------- */
  function kindLabel(k) {
    return { city: "町（都市）", town: "町", village: "村", beach: "ビーチ", sight: "観光地" }[k] || "";
  }

  function renderSteps(steps) {
    return '<ol class="steps">' + steps.map(function (s) {
      var det = [];
      det.push(esc(s.mode));
      det.push("料金：" + (s.fare ? esc(s.fare) + "（目安）" : "情報未確認"));
      det.push("時間：" + (s.time ? esc(s.time) + "（目安）" : "情報未確認"));
      var h = '<li><div class="leg">' + esc(s.from) + " → " + esc(s.to) + "</div>";
      h += '<div class="detail">' + det.join("　") + "</div>";
      if (s.depart) h += '<div class="note">乗り場：' + esc(s.depart) + "</div>";
      if (s.note) h += '<div class="note">' + esc(s.note) + "</div>";
      h += "</li>";
      return h;
    }).join("") + "</ol>";
  }

  /* ---------- 運行の確認状況 ---------- */
  function safeUrl(u) {
    return /^https?:\/\//i.test(String(u || "")) ? String(u) : "#";
  }
  function statusBadge(op) {
    var st = op.verification_status || "不明";
    var cls = { "運行確認": "v-ok", "古い情報": "v-old", "運休/危険": "v-danger", "不明": "v-unknown" }[st] || "v-unknown";
    return '<span class="vbadge ' + cls + '">' + (st === "運休/危険" ? "⚠ " : "") + esc(st) + "</span>";
  }
  function evidenceLinks(list) {
    list = (list || []).filter(function (x) { return x && x.url; });
    if (!list.length) return "";
    return '<ul class="evidence">' + list.map(function (x, i) {
      return '<li><a href="' + esc(safeUrl(x.url)) + '" target="_blank" rel="noopener">根拠' + (i + 1) + "：" + esc(x.name || x.url) + "</a></li>";
    }).join("") + "</ul>";
  }
  function renderVerification(op) {
    var st = op.verification_status || "不明";
    var danger = st === "運休/危険";
    var cls = danger ? " verification-danger" : st === "古い情報" ? " verification-old" : st === "運行確認" ? " verification-ok" : "";
    var h = '<div class="verification' + cls + '"><div>' + statusBadge(op);
    var desc = {
      "運行確認": "運行しているという資料があります（最新の運行は出発前に確認してください）。",
      "古い情報": "古い情報です。今は変わっている可能性があります。",
      "運休/危険": "運休している、または危険な地域を通るとの情報があります。",
      "不明": "今も運行しているかは確認できていません。"
    }[st] || "";
    h += '<span class="vdesc">' + esc(desc) + "</span></div>";
    var shown = [];
    if (danger) {
      var reasons = (op.warning_reasons && op.warning_reasons.length) ? op.warning_reasons : [op.caution || desc];
      h += '<ul class="vreasons">' + reasons.map(function (x) { shown.push(x); return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>";
    }
    (op.corrections || []).forEach(function (c) {
      if (shown.indexOf(c.text) < 0) {
        h += '<p class="vcorr"><b>訂正・補足：</b>' + esc(c.text) + "</p>";
        shown.push(c.text);
      }
    });
    if (op.foreigner_note) h += '<p class="vcorr">外国人の列車の切符：' + esc(op.foreigner_note.text) + "</p>";
    var ev = evidenceLinks(op.verification_evidence && op.verification_evidence.length ? op.verification_evidence : op.sources);
    if (ev) h += "<details class=\"vdetails\"" + (danger ? " open" : "") + "><summary>確認の根拠（" + (op.verification_evidence && op.verification_evidence.length ? op.verification_evidence.length : (op.sources || []).length) + "件）</summary>" + ev + '<div class="small">確認日：' + esc(op.checked || DATA.meta.checked) + "</div></details>";
    h += "</div>";
    return h;
  }

  function renderOption(op) {
    var h = '<div class="option' + (op.verification_status === "運休/危険" ? " option-danger" : "") + '">';
    h += "<h3>" + esc(op.title) + ' <span class="badge">' + esc(op.status || "目安") + "</span></h3>";
    h += renderVerification(op);
    h += '<dl class="summary">';
    h += "<dt>料金</dt><dd>" + (op.fare ? esc(op.fare) + "（目安）" : '<span class="badge unknown">情報未確認</span>') + "</dd>";
    h += "<dt>所要時間</dt><dd>" + (op.time ? esc(op.time) + "（目安）" : '<span class="badge unknown">情報未確認</span>') + "</dd>";
    if (op.departure) h += "<dt>乗り場</dt><dd>" + esc(op.departure) + "</dd>";
    h += "</dl>";
    if (op.steps && op.steps.length) {
      h += '<div class="meta">道のり（順番に）</div>' + renderSteps(op.steps);
    }
    if (op.reversedNote) h += '<p class="note">※ 反対向きの情報をもとに表示しています。乗り場は反対向きと違う場合があります。</p>';
    h += renderStops(op);
    h += renderTicket(op.ticket);
    if (op.caution && !(op.verification_status === "運休/危険" && (op.warning_reasons || []).indexOf(op.caution) >= 0)) h += '<div class="caution">⚠ ' + esc(op.caution) + "</div>";
    if (op.notes && op.notes.length) {
      h += '<ul class="notes">' + op.notes.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("") + "</ul>";
    }
    if (op.sources && op.sources.length) {
      h += '<div class="sources">出典：' + op.sources.map(function (s) {
        return '<a href="' + esc(s.url) + '" target="_blank" rel="noopener">' + esc(s.name) + "</a>";
      }).join("、") + "<br>確認日：" + esc(op.checked || DATA.meta.checked) + "</div>";
    }
    h += "</div>";
    return h;
  }

  function tipSource(t) {
    var src = t.source || {};
    var link = src.url ? '<a href="' + esc(safeUrl(src.url)) + '" target="_blank" rel="noopener">' + esc(src.name || src.url) + "</a>" : esc(src.name || "");
    return '<div class="sources">出典：' + link + (t.date && String(src.name || "").indexOf(t.date) < 0 ? "（" + esc(t.date) + "）" : "") + (t.checked ? "　確認日：" + esc(t.checked) : "") + "</div>";
  }

  function renderTips(route) {
    var tips = (route && route.tips) || [];
    if (!tips.length) return "";
    var h = '<details class="tips" open><summary>よくある困りごと・ヒント（' + tips.length + '件）</summary><ul class="tip-list">';
    tips.forEach(function (t) {
      h += "<li>" + esc(t.text_ja) + tipSource(t) + "</li>";
    });
    return h + "</ul></details>";
  }

  function commonProblemsHtml() {
    var list = DATA.common_problems || [];
    if (!list.length) return "";
    var h = '<details class="tips common-problems"><summary>よくある困りごと（全体・' + list.length + '件）</summary>';
    list.forEach(function (t) {
      h += '<div class="tip-item"><b>' + esc(t.title_ja || "") + "</b><p>" + esc(t.text_ja) + "</p>";
      if (t.applies_to) h += '<div class="small">関係する行き方：' + esc(t.applies_to) + "</div>";
      h += tipSource(t) + "</div>";
    });
    return h + "</details>";
  }

  function renderLeg(a, b, idx, total) {
    var list = edges[a][b];
    var h = "";
    if (total > 1) h += '<h3 class="leghead">区間' + (idx + 1) + "：" + esc(nameOf(a)) + " → " + esc(nameOf(b)) + "</h3>";
    var seenRoutes = [];
    list.forEach(function (e) {
      e.route.options.forEach(function (op) {
        h += renderOption(e.reversed ? reverseOption(op) : op);
      });
      if (seenRoutes.indexOf(e.route) < 0) {
        seenRoutes.push(e.route);
        h += renderTips(e.route);
      }
    });
    return h;
  }

  function chips(ids) {
    return '<div class="chips">' + ids.map(function (id) {
      var p = P(id);
      return '<button type="button" class="chip' + (p.kind === "beach" ? " beach" : "") + '" data-id="' + esc(id) + '">' + esc(p.ja) + "</button>";
    }).join("") + "</div>";
  }

  function reachableFrom(o) {
    var direct = [], via = [];
    DATA.places.forEach(function (p) {
      if (p.id === o) return;
      var r = findPaths(o, p.id);
      if (!r) return;
      (r.kind === "direct" ? direct : via).push(p.id);
    });
    return { direct: direct, via: via };
  }

  function showHome() {
    selectedId = null;
    var o = P(originId);
    var rc = reachableFrom(originId);
    var h = "<h2>" + esc(o.ja) + "から、どこへ行きますか？</h2>";
    h += '<p class="meta">地図の丸い印を押すか、上の検索で地名を入れてください。</p>';
    h += '<p class="checked-line">📅 情報の確認日：' + esc(DATA.meta.checked) + "（料金・時間は目安です）</p>";
    var feat = ["ngwe_saung", "chaung_tha", "pathein", "bago", "kyaiktiyo", "hpa_an", "mawlamyine", "nyaung_shwe", "kalaw", "bagan", "mandalay", "pyay"].filter(function (id) {
      return id !== originId && findPaths(originId, id);
    });
    if (feat.length) h += "<h3>よく行く行き先</h3>" + chips(feat);
    h += "<h3>行き方が載っている行き先（" + (rc.direct.length + rc.via.length) + "か所）</h3>" + chips(rc.direct.concat(rc.via));
    h += commonProblemsHtml();
    h += '<div class="caution warn">⚠ ' + esc(DATA.meta.disclaimer) + "</div>";
    h += '<p class="small">' + esc(DATA.meta.safety) + "</p>";
    h += '<p class="report-actions"><button type="button" class="btn report-open">不具合・まちがいを報告</button></p>';
    $("panelBody").innerHTML = h;
    $("panel").classList.remove("expanded");
    updateMarkers();
    clearStopMarkers();
    if (lineLayer) { map.removeLayer(lineLayer); lineLayer = null; }
  }

  function showPlace(id) {
    var p = P(id);
    if (!p) return;
    selectedId = id;
    var h = '<div class="place-title"><h2>' + esc(p.ja) + '</h2><span class="my">' + esc(p.my) + '</span><span class="en">' + esc(p.en) + "</span></div>";
    h += '<div class="meta">' + esc(p.region) + "　" + esc(kindLabel(p.kind)) + "</div>";
    if (p.caution) h += '<div class="caution">⚠ ' + esc(p.caution) + "</div>";

    if (id === originId) {
      h += '<div class="unknown-box">ここは出発地です。行き先を地図で押してください。</div>';
    } else {
      var path = findPaths(originId, id);
      h += '<p class="route-head"><b>' + esc(nameOf(originId)) + "</b> から <b>" + esc(p.ja) + "</b> への行き方</p>";
      h += '<p class="checked-line">📅 情報の確認日：' + esc(DATA.meta.checked) + "（料金・時間は目安です）</p>";
      if (!path) {
        h += '<div class="unknown-box"><span class="badge unknown">情報未確認</span><br>' + esc(DATA.meta.unknownNote) + "<br>わかっている情報が見つかりしだい追加します。</div>";
      } else {
        if (path.kind === "transfer") {
          var viaNames = path.legs.slice(0, -1).map(function (l) { return nameOf(l[1]); });
          h += '<p class="meta">乗り換え：' + esc([nameOf(originId)].concat(viaNames).concat([p.ja]).join(" → ")) + "</p>";
        }
        var dangers = [];
        path.legs.forEach(function (l) {
          edges[l[0]][l[1]].forEach(function (e) {
            e.route.options.forEach(function (op) {
              if (op.verification_status === "運休/危険") {
                var reason = (op.warning_reasons || [])[0] || op.caution || "";
                dangers.push(nameOf(l[0]) + " → " + nameOf(l[1]) + "（" + op.title + "）：" + reason);
              }
            });
          });
        });
        if (dangers.length) {
          h += '<div class="caution top-warning" role="alert"><b>⚠ 運休・危険な行き方があります</b><ul>' +
            dangers.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>出かける前に、最新の運行状況と安全情報を必ず確認してください。</div>";
        }
        h += overviewHtml(path);
        path.legs.forEach(function (l, i) { h += renderLeg(l[0], l[1], i, path.legs.length); });
        if (path.kind === "transfer") h += '<p class="small">※ 乗り換えの待ち時間は含みません。区間ごとの目安です。</p>';
      }
      h += '<div class="caution warn">⚠ ' + esc(DATA.meta.disclaimer) + "</div>";
    }
    var fb = DATA.meta.feedbackUrl + "?title=" + encodeURIComponent("情報の修正：" + nameOf(originId) + " → " + p.ja) +
      "&body=" + encodeURIComponent("場所：" + p.ja + "\n出発地：" + nameOf(originId) + "\n違っているところ：\n正しい情報：\n");
    h += '<p class="report-actions"><button type="button" class="btn report-open">不具合・まちがいを報告</button> <button type="button" class="btn secondary" id="backBtn">一覧にもどる</button></p>';
    currentFeedback = fb;
    if (id !== originId) h += nearestHtml(id);
    $("panelBody").innerHTML = h;
    $("panel").classList.add("expanded");
    drawStops(id);
    $("panelBody").scrollTop = 0;
    updateMarkers();
    drawLine(id);
    if (window.innerWidth < 820) map.panTo([p.lat, p.lng]);
  }

  function drawLine(id) {
    if (lineLayer) { map.removeLayer(lineLayer); lineLayer = null; }
    if (id === originId) return;
    var path = findPaths(originId, id);
    var pts = [originId];
    if (path) path.legs.forEach(function (l) { pts.push(l[1]); }); else pts.push(id);
    var latlngs = pts.map(function (x) { return [P(x).lat, P(x).lng]; });
    lineLayer = L.polyline(latlngs, { color: path ? "#0b6b4f" : "#9ca3af", weight: 3, dashArray: "6 6" }).addTo(map);
  }

  /* ---------- 地図 ---------- */
  function colorFor(id) {
    if (id === originId) return "#1d4ed8";
    var r = findPaths(originId, id);
    if (!r) return "#9ca3af";
    return r.kind === "direct" ? "#0b6b4f" : "#d97706";
  }
  function updateMarkers() {
    Object.keys(markers).forEach(function (id) {
      var m = markers[id];
      var c = colorFor(id);
      var size = id === selectedId ? 20 : (P(id).kind === "city" ? 15 : 12);
      m.setIcon(L.divIcon({
        className: "",
        html: '<div class="pin" style="width:' + size + "px;height:" + size + "px;background:" + c + (id === selectedId ? ";outline:3px solid #facc15" : "") + '"></div>',
        iconSize: [size, size], iconAnchor: [size / 2, size / 2]
      }));
      m.setZIndexOffset(id === selectedId || id === originId ? 1000 : 0);
    });
  }

  function initMap() {
    map = L.map("map", { zoomControl: true, minZoom: 5 }).setView([19.6, 96.1], 6);
    L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
      maxZoom: 18,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);
    DATA.places.forEach(function (p) {
      var m = L.marker([p.lat, p.lng], { title: p.ja, alt: p.ja }).addTo(map);
      m.bindTooltip(p.ja, { permanent: true, direction: "right", offset: [6, 0], className: "lbl" });
      m.on("click", function () { showPlace(p.id); });
      markers[p.id] = m;
    });
    map.on("zoomend", toggleLabels);
    toggleLabels();
    // 地図の何もない所を押したら、近くの場所を選ぶ
    map.on("click", function (e) {
      var best = null, bestD = 30;
      DATA.places.forEach(function (p) {
        var pt = map.latLngToContainerPoint([p.lat, p.lng]);
        var d = pt.distanceTo(e.containerPoint);
        if (d < bestD) { bestD = d; best = p.id; }
      });
      if (best) showPlace(best);
    });
  }
  function toggleLabels() {
    var show = map.getZoom() >= 7;
    Object.keys(markers).forEach(function (id) {
      var t = markers[id].getTooltip();
      if (!t) return;
      if (show || P(id).kind === "city" || id === originId) markers[id].openTooltip(); else markers[id].closeTooltip();
    });
  }

  /* ---------- 検索 ---------- */
  function norm(s) {
    return String(s || "").toLowerCase()
      .replace(/[ァ-ヶ]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 0x60); })
      .replace(/[\s　・（）()\-]/g, "");
  }
  function searchPlaces(q) {
    q = norm(q);
    if (!q) return [];
    return DATA.places.filter(function (p) {
      var keys = [p.ja, p.my, p.en, p.region].concat(p.aliases || []);
      return keys.some(function (k) { return norm(k).indexOf(q) >= 0; });
    }).slice(0, 12);
  }
  function setupSearch() {
    var inp = $("search"), ul = $("results");
    function update() {
      var res = searchPlaces(inp.value);
      if (!inp.value.trim()) { ul.hidden = true; return; }
      ul.innerHTML = res.length ? res.map(function (p) {
        return '<li data-id="' + esc(p.id) + '">' + esc(p.ja) + "<small>" + esc(p.en) + "　" + esc(p.region) + "</small></li>";
      }).join("") : '<li>見つかりませんでした。<br><small>ひらがな・カタカナ・英語でも探せます（例：ぐえさうん、Ngwe Saung）。下の一覧から選ぶこともできます。</small></li>';
      ul.hidden = false;
    }
    inp.addEventListener("input", update);
    inp.addEventListener("focus", update);
    inp.addEventListener("keydown", function (e) {
      if (e.key === "Enter") {
        var res = searchPlaces(inp.value);
        if (res.length) { pick(res[0].id); }
      }
    });
    ul.addEventListener("click", function (e) {
      var li = e.target.closest("li[data-id]");
      if (li) pick(li.getAttribute("data-id"));
    });
    document.addEventListener("click", function (e) {
      if (!e.target.closest(".search")) ul.hidden = true;
    });
    function pick(id) {
      ul.hidden = true;
      inp.value = "";
      inp.blur();
      var p = P(id);
      map.setView([p.lat, p.lng], Math.max(map.getZoom(), 8));
      showPlace(id);
    }
  }

  /* ---------- 出発地 ---------- */
  function setupOrigin() {
    var sel = $("origin");
    var ids = DATA.origins.slice();
    DATA.places.forEach(function (p) { if (ids.indexOf(p.id) < 0 && neighbors(p.id).length) ids.push(p.id); });
    sel.innerHTML = ids.map(function (id) { return '<option value="' + esc(id) + '">' + esc(nameOf(id)) + "</option>"; }).join("");
    sel.value = originId;
    sel.addEventListener("change", function () {
      originId = sel.value;
      if (selectedId && selectedId !== originId) showPlace(selectedId); else showHome();
      updateMarkers();
      toggleLabels();
    });
  }

  function setupAbout() {
    $("aboutDisclaimer").textContent = DATA.meta.disclaimer;
    $("aboutSafety").textContent = DATA.meta.safety;
    $("aboutSafetyLink").href = DATA.meta.safetySource.url;
    $("feedbackLink").href = DATA.meta.feedbackUrl;
    $("aboutChecked").textContent = DATA.meta.checked;
    $("aboutBtn").addEventListener("click", function () { $("about").showModal(); });
    $("panelHandle").addEventListener("click", function () { $("panel").classList.toggle("expanded"); });
    $("panelBody").addEventListener("click", function (e) {
      var c = e.target.closest(".chip[data-id]");
      if (c) { showPlace(c.getAttribute("data-id")); return; }
      if (e.target.id === "backBtn") showHome();
      var nb = e.target.closest("#nearBtn");
      if (nb) onNearClick(nb);
    });
  }

  /* ---------- 不具合・まちがいの報告（ログイン不要：メール） ---------- */
  var recentErrors = [];
  function rememberError(msg) {
    var t = String(msg || "不明なエラー").slice(0, 300);
    recentErrors.push(t);
    if (recentErrors.length > 3) recentErrors.shift();
  }
  function showRecovery() {
    if ($("recovery")) return;
    var box = document.createElement("div");
    box.id = "recovery";
    box.setAttribute("role", "alert");
    box.innerHTML = '<span>画面で問題が起きました。</span> <button type="button" class="btn small-btn" id="recoverReload">再読み込み</button> <button type="button" class="btn secondary small-btn report-open">不具合・まちがいを報告</button>';
    document.body.appendChild(box);
    $("recoverReload").addEventListener("click", function () { location.reload(); });
  }
  window.addEventListener("error", function (e) {
    if (e && e.message) { rememberError(e.message); showRecovery(); }
  });
  window.addEventListener("unhandledrejection", function (e) {
    rememberError(e && e.reason && e.reason.message ? e.reason.message : e && e.reason);
    showRecovery();
  });

  function reportContext() {
    var page = location.origin + location.pathname;
    if (selectedId) page += "#" + originId + "/" + selectedId;
    var lines = [];
    lines.push("アプリ：ミャンマー路線 v" + (DATA && DATA.meta && DATA.meta.version ? DATA.meta.version : "不明"));
    lines.push("ページ：" + page);
    lines.push("画面：" + (selectedId ? "行き先の詳細" : "行き先の一覧"));
    lines.push("出発地：" + (DATA ? nameOf(originId) : originId));
    if (DATA && selectedId) {
      lines.push("行き先：" + nameOf(selectedId));
      var path = selectedId !== originId ? findPaths(originId, selectedId) : null;
      if (path) {
        var ids = [path.legs[0][0]];
        path.legs.forEach(function (l) { ids.push(l[1]); });
        lines.push("経路：" + ids.map(nameOf).join(" → "));
        var opts = [];
        path.legs.forEach(function (l) {
          edges[l[0]][l[1]].forEach(function (e) {
            e.route.options.forEach(function (op) { opts.push(op.title); });
          });
        });
        lines.push("表示された行き方：" + opts.slice(0, 8).join("、"));
      } else if (selectedId !== originId) {
        lines.push("経路：情報なし");
      }
    }
    var ua = navigator.userAgent || "";
    var os = /iPhone|iPad|iPod/.test(ua) ? "iPhone/iPad" : /Android/.test(ua) ? "Android" : /Windows/.test(ua) ? "Windows" : /Mac/.test(ua) ? "Mac" : (navigator.platform || "不明");
    lines.push("端末：" + os + "（画面 " + window.innerWidth + "×" + window.innerHeight + "）");
    lines.push("ブラウザー：" + ua.slice(0, 220));
    if (recentErrors.length) lines.push("エラー：" + recentErrors.join(" / "));
    return lines.join("\n");
  }
  function reportText() {
    var kind = $("reportKind").value;
    var body = $("reportText").value.trim();
    return "種類：" + kind + "\n\n内容：\n" + (body || "（ここに書いてください）") + "\n\n--- 自動で付く情報 ---\n" + reportContext();
  }
  function updateReport() {
    var email = DATA && DATA.meta && DATA.meta.reportEmail;
    email = email || "info@nekopoke.jp";
    var subject = "【ミャンマー路線】" + $("reportKind").value;
    if (DATA && selectedId) subject += "：" + nameOf(originId) + " → " + nameOf(selectedId);
    $("reportMail").href = "mailto:" + email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(reportText());
    $("reportDiagnostics").textContent = reportContext();
    $("reportAddress").textContent = email;
    var gh = DATA && DATA.meta ? DATA.meta.feedbackUrl : "https://github.com/tmmygu40-dot/myanmar-route/issues/new";
    $("reportGithub").href = gh + "?title=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(reportText());
  }
  function setupReport() {
    document.addEventListener("click", function (e) {
      var b = e.target.closest(".report-open");
      if (!b) return;
      if ($("about").open) $("about").close();
      updateReport();
      $("reportCopyMsg").textContent = "";
      if (!$("reportDialog").open) $("reportDialog").showModal();
    });
    $("reportKind").addEventListener("change", updateReport);
    $("reportText").addEventListener("input", updateReport);
    $("reportMail").addEventListener("click", updateReport);
    $("reportGithub").addEventListener("click", updateReport);
    $("reportCopy").addEventListener("click", function () {
      var text = $("reportKind").value + "\n" + reportText();
      function done() { $("reportCopyMsg").textContent = "コピーしました。"; }
      function fallback() {
        var ta = document.createElement("textarea");
        ta.value = text;
        $("reportDialog").appendChild(ta);
        ta.select();
        var ok = false;
        try { ok = document.execCommand("copy"); } catch (err) {}
        ta.remove();
        $("reportCopyMsg").textContent = ok ? "コピーしました。" : "コピーできませんでした。表示されている宛先へメールしてください。";
      }
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, fallback);
      else fallback();
    });
  }
  setupReport();

  function start() {
    fetch("data/routes.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (d) {
      DATA = d;
      d.places.forEach(function (p) { placesById[p.id] = p; });
      (d.stops || []).forEach(function (st) { stopsById[st.id] = st; });
      buildGraph();
      initMap();
      setupOrigin();
      setupSearch();
      setupAbout();
      var hash = decodeURIComponent(location.hash.replace(/^#/, ""));
      var m = hash.match(/^(?:([a-z_]+)\/)?([a-z_]+)$/);
      if (m && m[1] && placesById[m[1]]) { originId = m[1]; $("origin").value = originId; }
      if (m && placesById[m[2]]) showPlace(m[2]); else showHome();
      window.MR = { showPlace: showPlace, findPaths: findPaths, data: DATA };
    }).catch(function (err) {
      $("panelBody").innerHTML = "<p>データを読み込めませんでした。通信を確かめて、ページを開き直してください。</p>";
      console.error(err);
    });
    if ("serviceWorker" in navigator && location.protocol.indexOf("http") === 0) {
      window.addEventListener("load", function () { navigator.serviceWorker.register("sw.js").catch(function () {}); });
    }
  }
  start();
})();
