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
  function langName(p) { if (!p) return ""; var L = window.MRLang || "ja"; if (L === "en" && p.en) return p.en; if (L === "my" && p.my) return p.my; return p.ja; }
  function dispName(id) { var p = P(id); return p ? langName(p) : id; }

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
      if (r.options.some(function (op) { return op.reverse_only; })) {
        var fw = r.options.filter(function (op) { return !op.reverse_only; });
        if (fw.length) {
          var fr = {};
          for (var fk in r) fr[fk] = r[fk];
          fr.options = fw;
          addEdge(r.from, r.to, fr, false);
        }
      } else {
        addEdge(r.from, r.to, r, false);
      }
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
    if (op.reverse_only && op.original_direction) return op.original_direction;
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
  function renderPhones(list, agent) {
    if (!list || !list.length) return "";
    var groups = [];
    list.forEach(function (p) {
      var key = p.operator + "|" + (p.source && p.source.url);
      var g = groups.filter(function (x) { return x.key === key; })[0];
      if (!g) { g = { key: key, operator: p.operator, items: [] }; groups.push(g); }
      g.items.push(p);
    });
    var h = '<div class="ticket operator-phones' + (agent ? " agent-phones" : "") + '"><h4>' + (agent ? "販売所の番号（FB投稿・目安）" : "電話（目安・出典）") + "</h4>";
    groups.forEach(function (g) {
      var first = g.items[0];
      h += '<div class="phone-group"><b>' + esc(g.operator) + "</b><ul>";
      g.items.forEach(function (p) {
        var tel = String(p.tel || "").replace(/[^0-9+]/g, "");
        h += "<li>" + (p.label ? esc(p.label) + "：" : "");
        h += tel ? '<a href="tel:' + esc(tel) + '">' + esc(p.phone) + "</a>" : esc(p.phone);
        h += "</li>";
      });
      h += "</ul>";
      if (first.note) h += '<div class="small">' + esc(first.note) + "</div>";
      h += '<div class="sources">' + (first.source ? '出典：<a href="' + esc(safeUrl(first.source.url)) + '" target="_blank" rel="noopener">' + esc(first.source.name) + "</a>" : "");
      if (first.route_source) h += "、路線：<a href=\"" + esc(safeUrl(first.route_source.url)) + "\" target=\"_blank\" rel=\"noopener\">" + esc(first.route_source.name) + "</a>";
      if (agent) h += "　投稿日：" + esc(first.post_date || "不明");
      h += "　私たちが調べた日：" + esc(first.checked || "") + "</div></div>";
    });
    return h + "</div>";
  }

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
      m.bindPopup("<b>" + esc(st.name) + "</b><br>" + esc(dispName(x.leg[0])) + " → " + esc(dispName(x.leg[1])) + "（" + esc(x.title) + "）<br><a href=\"" + esc(gmapsDir(null, null, st)) + "\" target=\"_blank\" rel=\"noopener\">Googleマップで見る</a>");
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
    return '<div class="nearest"><button type="button" class="btn" id="nearBtn" data-dest="' + esc(id) + '">📍 今いる場所から近い乗り場</button><p class="small near-help">押すと、スマホが現在地を使ってよいか聞いてきます。「許可」すると今いる場所から近い順に乗り場を出します。許可しない場合や使えない場合は、出発地（' + esc(dispName(originId)) + '）から近い順に出します。現在地はこの画面の中で距離を計算するだけで、どこにも送りません。</p><div id="nearOut"></div></div>';
  }
  function showNearest(dest, lat, lng, label, fromLatLng) {
    var list = routeStops(dest).map(function (x) {
      return { x: x, d: distKm(lat, lng, x.stop.lat, x.stop.lng) };
    }).sort(function (a, b) { return a.d - b.d; });
    var h = '<p class="meta">' + esc(label) + "からの距離（直線距離の目安）</p><ol class=\"near-list\">";
    list.forEach(function (r) {
      var st = r.x.stop;
      h += "<li><b>" + esc(st.name) + "</b>（" + esc(dispName(r.x.leg[0])) + " → " + esc(dispName(r.x.leg[1])) + "：" + esc(r.x.title) + "）<br>約 " + fmtKm(r.d) +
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
    function fallback(msg) { showNearest(dest, o.lat, o.lng, msg + esc(langName(o)) + "（出発地）", false); }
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
      var label = (path.legs.length > 1 ? esc(dispName(r.leg[0])) + "→" + esc(dispName(r.leg[1])) + "：" : "") + esc(r.op.title);
      var ks = warningKinds(r.op);
      var rowClass = ks.length ? (ks.length === 1 && ks[0] === "suspended" ? "row-suspended" : "row-danger") : "";
      var sy = oldSourceText(r.op);
      h += '<tr class="' + rowClass + '"><td>' + label + "<div>" + statusBadge(r.op) + "</div>" + (sy ? '<div class="source-year">' + esc(sy) + "</div>" : "") + "</td><td>" + (r.op.fare ? esc(r.op.fare) : "情報未確認") + "</td><td>" + (r.op.time ? esc(r.op.time) : "情報未確認") + "</td></tr>";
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

  /* ---------- v5：資料の年・運休と危険・別の行き方・運転手カード・コピー ---------- */
  function myLabel(word) { return ' <span class="my-label" lang="my">' + word + "</span>"; }
  function burmeseName(obj) {
    if (!obj) return "";
    var vals = [obj.name_my, obj.my];
    for (var i = 0; i < vals.length; i++) {
      if (typeof vals[i] === "string" && /[\u1000-\u109f\uaa60-\uaa7f\ua9e0-\ua9ff]/.test(vals[i])) return vals[i].trim();
    }
    return "";
  }
  function checkedLine() {
    return '<p class="checked-line">📅 私たちが調べた日：' + esc(DATA.meta.checked) + "。資料自体は数年前のことがあります（料金・時間は目安です）</p>";
  }

  var datePattern = "(?:19|20)[0-9]{2}(?:年(?:[0-9]{1,2}月(?:[0-9]{1,2}日)?)?|[-/][0-9]{1,2}(?:[-/][0-9]{1,2})?)";
  function originalDateText(x) {
    if (!x) return "";
    if (typeof x === "string") x = { name: x };
    var explicit = x.source_date || x.published || x.published_at || x.date;
    var n = explicit ? String(explicit) : String(x.name || "");
    n = n.replace(new RegExp(datePattern + "\\s*(?:に)?(?:確認|開通|開業)", "g"), "");
    n = n.replace(/([0-9]{4})年(?:[0-9]{1,2}月(?:[0-9]{1,2}日)?)?の注意書きあり/g, "");
    return n;
  }
  function ownSourceYears(x) {
    var n = originalDateText(x);
    var re = new RegExp("(?:^|[^0-9])(" + datePattern + ")", "g");
    var m, years = [];
    while ((m = re.exec(n))) {
      var end = re.lastIndex;
      if (/[0-9]/.test(n.charAt(end))) continue;
      var y = m[1].slice(0, 4);
      if (years.indexOf(y) < 0) years.push(y);
    }
    return years.sort();
  }
  var knownSourceYears = null;
  function sourceYears(x) {
    var own = ownSourceYears(x);
    if (own.length || !x || typeof x !== "object" || !x.url) return own;
    if (!knownSourceYears) {
      knownSourceYears = {};
      DATA.routes.forEach(function (r) {
        r.options.forEach(function (op) {
          (op.sources || []).concat(op.verification_evidence || []).forEach(function (s) {
            if (!s || typeof s !== "object" || !s.url) return;
            var ys = ownSourceYears(s);
            if (ys.length) {
              var prev = knownSourceYears[s.url] || [];
              ys.forEach(function (y) { if (prev.indexOf(y) < 0) prev.push(y); });
              knownSourceYears[s.url] = prev.sort();
            }
          });
        });
      });
    }
    return knownSourceYears[x.url] || [];
  }
  function oldSourceText(op) {
    if ((op.verification_status || "不明") !== "古い情報") return "";
    var years = [], unknown = false;
    var list = (op.sources && op.sources.length) ? op.sources : (op.verification_evidence || []);
    list.forEach(function (s) {
      var ys = sourceYears(s);
      if (!ys.length) unknown = true;
      ys.forEach(function (y) { if (years.indexOf(y) < 0) years.push(y); });
    });
    years.sort();
    if (!years.length) return "元資料の日付不明";
    return "元資料の年：" + years.map(function (y) { return y + "年"; }).join("・") + (unknown ? "（日付不明の資料も含む）" : "");
  }

  /* 以前「運行確認」とした行き方も、90日以内の独立した日付つき資料が2つなければ「不明」と表示する */
  function evidenceDay(x) {
    if (!x || typeof x !== "object") return null;
    var n = originalDateText(x);
    var re = /(20[0-9]{2})(?:-|年|\/)([0-9]{1,2})(?:-|月|\/)([0-9]{1,2})/g;
    var m, days = [];
    while ((m = re.exec(n))) {
      var t = Date.UTC(+m[1], +m[2] - 1, +m[3]);
      var dt = new Date(t);
      if (dt.getUTCFullYear() === +m[1] && dt.getUTCMonth() === +m[2] - 1 && dt.getUTCDate() === +m[3]) days.push(t);
    }
    if (!days.length) return null;
    // 記事中の出来事の日付ではなく、通常は末尾にある資料の日付を使う
    return days[days.length - 1];
  }
  function publisherOf(x) {
    var name = String(x.name || "").toLowerCase();
    var host = "", account = "";
    try {
      var u = new URL(x.url);
      host = u.hostname.toLowerCase().replace(/^www\./, "");
      account = (u.pathname.split("/")[1] || "").toLowerCase();
    } catch (e) {}
    if (/eleven/.test(host + " " + account) || /eleven media/.test(name)) return "eleven";
    if (/myanmaritv/.test(account) || /myanmar itv/.test(name)) return "myanmaritv";
    if (host === "x.com" || host === "twitter.com" || host === "facebook.com" || host === "m.facebook.com") return account || host;
    if (/^12go\./.test(host)) return "12go";
    if (host) {
      var parts = host.split(".");
      var take = /\.(gov|com|org|net|edu|co)\.mm$/.test(host) ? 3 : 2;
      return parts.slice(-take).join(".");
    }
    return name;
  }
  function applyVerificationRule() {
    var now = new Date();
    var today = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate());
    var base = Date.parse((DATA.meta.checked || "") + "T00:00:00Z");
    if (!isNaN(base) && today < base) today = base;
    DATA.routes.forEach(function (r) {
      r.options.forEach(function (op) {
        if (op.verification_status !== "運行確認") return;
        var publishers = [], urls = [];
        var ev = op.verification_evidence && op.verification_evidence.length ? op.verification_evidence : (op.sources || []);
        ev.forEach(function (x) {
          var day = evidenceDay(x);
          if (day == null) return;
          var age = (today - day) / 86400000;
          if (age < 0 || age > 90) return;
          var url = String(x.url || "").replace(/[#?].*$/, "").replace(/\/$/, "");
          var pub = publisherOf(x);
          if (!pub || publishers.indexOf(pub) >= 0 || (url && urls.indexOf(url) >= 0)) return;
          publishers.push(pub);
          if (url) urls.push(url);
        });
        if (publishers.length < 2) {
          op.previous_verification_status = "運行確認";
          op.verification_status = "不明";
          op.rule_note = "以前は運行の資料がありましたが、今の基準（直近90日以内に、日付のある別々の資料が2つ以上）を満たさないため「不明」にしています。";
        }
      });
    });
  }

  var warningInfoMeta = {
    suspended: { label: "運休", cls: "v-suspended", desc: "運休している、または運行していないとの情報があります。" },
    dangerous: { label: "危険地域", cls: "v-danger", desc: "危険な地域、または危険な地域を通るとの情報があります。" },
    unknown: { label: "運休/危険", cls: "v-danger", desc: "運休している、または危険な地域を通るとの情報があります。" }
  };
  function isSuspendedText(s) {
    return /運休|運行休止|運行していません|運行していない|走っていない|走っていません|temporarily\s+clos(?:e|ed|ing)|service[s]?\s+(?:routes\s+are\s+)?(?:temporarily\s+)?closed|suspended/i.test(s);
  }
  function isDangerText(s) {
    return /レベル\s*[23]|戦闘|危険|渡航は止めて|立ち入るべきで|制圧|戒厳令/.test(s);
  }
  function warningInfo(op) {
    var out = { suspended: [], dangerous: [], unknown: [], other: [] };
    if (op.verification_status !== "運休/危険") return out;
    function add(k, text) {
      if (text && out[k].indexOf(text) < 0) out[k].push(text);
    }
    function classify(text, onlySuspended) {
      var parts = String(text || "").match(/[^。]+。?/g) || [];
      // 運休と危険が混ざっている文だけ分ける
      var mixed = parts.some(function (p) { return isSuspendedText(p); }) &&
                  parts.some(function (p) { return isDangerText(p) || /外国人/.test(p); });
      if (!mixed) parts = [String(text || "")];
      parts.forEach(function (p) {
        p = p.trim();
        if (!p) return;
        var su = isSuspendedText(p), da = isDangerText(p);
        if (onlySuspended) { if (su) add("suspended", p); return; }
        if (su) add("suspended", p);
        if (da) add("dangerous", p);
        if (!su && !da) add("other", p);
      });
    }
    var reasons = (op.warning_reasons && op.warning_reasons.length) ? op.warning_reasons : (op.caution ? [op.caution] : []);
    reasons.forEach(function (r) { classify(r, false); });
    if (!out.suspended.length) {
      (op.notes || []).forEach(function (n) { classify(n, true); });
    }
    if (!out.suspended.length && /現在運休/.test(op.title || "")) add("suspended", op.title);
    if (!out.suspended.length && !out.dangerous.length) {
      out.unknown = out.other.slice();
      out.other = [];
      if (!out.unknown.length) out.unknown.push(warningInfoMeta.unknown.desc);
    }
    return out;
  }
  function warningKinds(op) {
    var w = warningInfo(op);
    return ["suspended", "dangerous", "unknown"].filter(function (k) { return w[k].length; });
  }
  function statusText(op) {
    var st = op.verification_status || "不明";
    if (st !== "運休/危険") return st;
    return warningKinds(op).map(function (k) { return warningInfoMeta[k].label; }).join("・");
  }

  function usableOptions(a, b) {
    var out = [];
    ((edges[a] && edges[a][b]) || []).forEach(function (e) {
      e.route.options.forEach(function (op) {
        if (op.verification_status !== "運休/危険") {
          out.push({ op: e.reversed ? reverseOption(op) : op, route: e.route });
        }
      });
    });
    return out;
  }
  function alternativePaths(o, d) {
    var found = [];
    function ok(a, b) { return usableOptions(a, b).length > 0; }
    neighbors(o).forEach(function (h) {
      if (h !== o && h !== d && ok(o, h) && ok(h, d)) found.push([[o, h], [h, d]]);
    });
    if (!found.length) {
      neighbors(o).forEach(function (h) {
        if (h === o || h === d || !ok(o, h)) return;
        neighbors(h).forEach(function (h2) {
          if (h2 === o || h2 === d || h2 === h || !ok(h, h2)) return;
          if (ok(h2, d)) found.push([[o, h], [h, h2], [h2, d]]);
        });
      });
    }
    function rank(legs) {
      var score = legs.length * 10;
      legs.forEach(function (l) {
        var opts = usableOptions(l[0], l[1]);
        score += opts.some(function (x) { return x.op.verification_status === "運行確認"; }) ? 0 : 1;
        if (P(l[1]) && P(l[1]).caution) score += 5;
      });
      return score;
    }
    return found.map(function (legs, i) { return { legs: legs, i: i, score: rank(legs) }; })
      .sort(function (a, b) { return a.score - b.score || a.i - b.i; })
      .slice(0, 3).map(function (x) { return x.legs; });
  }

  var viewItems = [];
  function alternativesHtml(id, path) {
    if (!path || path.kind !== "direct") return "";
    var o = originId;
    var all = [];
    ((edges[o] && edges[o][id]) || []).forEach(function (e) { all = all.concat(e.route.options); });
    if (!all.some(function (op) { return op.verification_status === "運休/危険"; })) return "";
    var other = usableOptions(o, id);
    var alts = alternativePaths(o, id);
    var h = '<div class="alternatives"><h3>ほかの行き方</h3>';
    if (!other.length && !alts.length) {
      return h + '<p class="small">このアプリには、ほかの行き方のデータがまだありません。実際に別の行き方がないという意味ではありません。</p></div>';
    }
    h += '<p class="small">データに載っている別の行き方です。安全や運行を保証するものではありません。出発前に最新情報を確認してください。</p>';
    if (P(id) && P(id).caution) h += '<p class="caution">⚠ 行き先についての注意：' + esc(P(id).caution) + "</p>";
    all = [];
    viewItems.forEach(function (item, i) {
      if (item.op.verification_status !== "運休/危険") {
        all.push('<li><button type="button" class="jump-option chip" data-jump="' + i + '">' + esc(item.op.title) + "</button> " + statusBadge(item.op) +
          '<div class="small">料金：' + esc(item.op.fare || "情報未確認") + (item.op.fare ? "（目安）" : "") + "　時間：" + esc(item.op.time || "情報未確認") + (item.op.time ? "（目安）" : "") + "</div></li>");
      }
    });
    if (all.length) h += '<div class="meta">同じ出発地からのほかの行き方</div><ul class="alt-list">' + all.join("") + "</ul>";
    alts.forEach(function (legs) {
      var names = [o].concat(legs.map(function (l) { return l[1]; }));
      h += '<details class="alt-route"><summary>' + esc(names.map(nameOf).join(" → ")) + "</summary>";
      legs.forEach(function (l, i) {
        h += '<h4>区間' + (i + 1) + "：" + esc(dispName(l[0])) + " → " + esc(dispName(l[1])) + "</h4>";
        if (l[1] !== id && P(l[1]) && P(l[1]).caution) h += '<p class="caution">⚠ ' + esc(P(l[1]).caution) + "</p>";
        usableOptions(l[0], l[1]).forEach(function (x) { h += renderOption(x.op, l, x.route, true); });
      });
      h += '<p class="small">※ 乗り換えの待ち時間は含みません。区間ごとの目安です。</p></details>';
    });
    return h + "</div>";
  }

  function driverCardData(destId, op) {
    var p = P(destId);
    if (!p) return null;
    var destMy = burmeseName(p);
    var stops = op ? recordedStops(op) : [];
    var burStops = stops.filter(function (s) { return burmeseName(s); });
    if (!destMy) return null;
    return { place: p, destMy: destMy, stops: burStops, otherStops: stops.filter(function (s) { return !burmeseName(s); }), op: op || null };
  }
  function driverButton(card, label) {
    var i = driverItems.length;
    driverItems.push(card);
    return '<button type="button" class="btn secondary driver-open" data-driver="' + i + '">🗣 ' + esc(label || "運転手に見せる") + myLabel("ယာဉ်မောင်း") + "</button>";
  }
  var driverItems = [], copyItems = [];
  function fallbackName(obj) {
    if (!obj) return "";
    var a = obj.ja || obj.name || "";
    var b = obj.en || obj.name_en || "";
    return [a, b].filter(Boolean).join(" / ");
  }
  function openDriverCard(card) {
    var p = card.place, h = "";
    if (card.destMy) {
      h += '<div class="driver-dest"><div class="driver-caption">行き先</div><div class="driver-big" lang="my">' + esc(card.destMy) + '</div><div class="driver-sub">' + esc(fallbackName(p)) + "</div></div>";
    } else {
      h += '<div class="driver-dest"><div class="driver-caption">行き先（ミャンマー文字の情報なし）</div><div class="driver-sub">' + esc(fallbackName(p)) + "</div></div>";
    }
    (card.otherStops || []).forEach(function (s) {
      h += '<p class="driver-sub small">乗り場：' + esc(fallbackName(s)) + '（ミャンマー文字の情報は未確認）</p>';
    });
    card.stops.forEach(function (s) {
      var my = burmeseName(s);
      h += '<div class="driver-stop"><div class="driver-caption">乗り場</div>';
      if (my) h += '<div class="driver-stop-big" lang="my">' + esc(my) + "</div>";
      h += '<div class="driver-sub">' + esc(fallbackName(s)) + "</div>";
      if (!my) h += '<div class="small">この乗り場のミャンマー文字は情報未確認です。</div>';
      h += "</div>";
    });
    if (card.op && !card.stops.length && !(card.otherStops || []).length && card.op.departure) {
      h += '<div class="driver-stop"><div class="driver-caption">乗り場</div><div class="driver-sub">' + esc(card.op.departure) + '</div><div class="small">この乗り場のミャンマー文字は情報未確認です。</div></div>';
    }
    if (card.op) {
      var warn = warningInfo(card.op);
      warningKinds(card.op).forEach(function (k) {
        h += '<div class="caution' + (k === "suspended" ? " suspended-box" : "") + '"><b>⚠ ' + warningInfoMeta[k].label + "</b><br>" + warn[k].map(esc).join("<br>") + "</div>";
      });
      if (card.op.caution && card.op.verification_status !== "運休/危険") h += '<div class="caution">⚠ ' + esc(card.op.caution) + "</div>";
    }
    if (p.caution) h += '<div class="caution">⚠ ' + esc(p.caution) + "</div>";
    if (card.op && card.op.reversedNote) h += '<p class="small">反対向きの情報をもとに表示しています。</p>';
    $("driverContent").innerHTML = h;
    $("driverDialog").showModal();
  }

  function optionText(item) {
    var op = item.op, l = item.leg, p = P(selectedId), lines = [];
    function srcName(s) { return typeof s === "string" ? s : (s.name || "") + (s.url ? " " + s.url : ""); }
    lines.push("【ミャンマー路線】" + nameOf(l[0]) + " → " + nameOf(l[1]));
    [l[0], l[1]].filter(function (v, i, a) { return a.indexOf(v) === i && isApprox(P(v)); }).forEach(function (pid) {
      lines.push(nameOf(pid) + "：地図上の位置はおおよそです。");
    });
    if (l[0] !== originId || l[1] !== selectedId) lines.push("最終的な行き先：" + nameOf(originId) + " → " + nameOf(selectedId));
    lines.push("行き方：" + op.title);
    lines.push("運行状況：" + statusText(op));
    var w = warningInfo(op);
    warningKinds(op).forEach(function (k) {
      lines.push("⚠ " + warningInfoMeta[k].label + "：" + w[k].join(" "));
    });
    w.other.forEach(function (x) { lines.push("注意：" + x); });
    if (op.rule_note) lines.push(op.rule_note);
    if (op.verification_status === "古い情報") lines.push("⚠ 数年前の資料です。現在の料金・時刻とは異なる可能性があります。" );
    else if (op.verification_status === "不明" || !op.verification_status) lines.push("⚠ 確認できた資料が少ないため、今も同じように運行しているかは分かりません。料金・時間は目安です。行く前に現地で確認してください。");
    if (op.caution && (op.verification_status !== "運休/危険" || (op.warning_reasons || []).indexOf(op.caution) < 0)) lines.push("⚠ " + op.caution);
    [l[0], l[1], selectedId].filter(function (v, i, a) { return a.indexOf(v) === i; }).forEach(function (pid) {
      if (pid !== l[0] && P(pid) && P(pid).caution) lines.push("⚠ " + nameOf(pid) + "：" + P(pid).caution);
    });
    (op.corrections || []).forEach(function (c) {
      if ((op.warning_reasons || []).indexOf(c.text) < 0) lines.push("訂正・補足：" + c.text);
    });
    if (op.foreigner_note) lines.push("⚠ 外国人の列車の切符：" + op.foreigner_note.text);
    foreignerCompaniesLines(op).forEach(function (x) { lines.push(x); });
    lines.push("料金：" + (op.fare ? op.fare + "（目安）" : "情報未確認"));
    lines.push("所要時間：" + (op.time ? op.time + "（目安）" : "情報未確認"));
    if (op.departure) lines.push("乗り場：" + op.departure);
    recordedStops(op).forEach(function (s) {
      lines.push("乗り場：" + s.name + (burmeseName(s) ? "（" + burmeseName(s) + "）" : "") + (hasCoords(s) ? " " + gmapsDir(null, null, s) : ""));
    });
    (op.steps || []).forEach(function (s, i) {
      lines.push((i + 1) + ". " + s.from + " → " + s.to + "／" + s.mode +
        "／料金：" + (s.fare ? s.fare + "（目安）" : "情報未確認") +
        "／時間：" + (s.time ? s.time + "（目安）" : "情報未確認"));
      if (s.depart) lines.push("   乗り場：" + s.depart);
      if (s.note) lines.push("   " + s.note);
    });
    if (op.reversedNote) lines.push("※ 反対向きの情報をもとに表示しています。乗り場は反対向きと違う場合があります。");
    var tk = op.ticket || {};
    lines.push("チケットを買う場所：" + (tk.where_to_buy || "情報未確認"));
    lines.push("買い方：" + (tk.how || "情報未確認"));
    lines.push("事前購入：" + (tk.advance_needed || "情報未確認"));
    (tk.notes || []).forEach(function (n) { lines.push("チケットの注意：" + n); });
    (op.notes || []).forEach(function (n) { lines.push("メモ：" + n); });
    if (item.route && item.route.tips && item.route.tips.length) {
      lines.push("よくある困りごと・ヒント：");
      item.route.tips.forEach(function (t) { lines.push("・" + t.text_ja + (t.source ? "（出典：" + srcName(t.source) + (t.date ? "、" + t.date : "") + "）" : "")); });
    }
    if (p && burmeseName(p)) lines.push("行き先（ミャンマー文字）：" + burmeseName(p));
    if (oldSourceText(op)) lines.push(oldSourceText(op));
    lines.push("私たちが調べた日：" + (op.checked || DATA.meta.checked) + "（資料自体の日付ではありません）");
    var seen = [];
    (op.sources || []).concat(op.verification_evidence || []).forEach(function (s) {
      var t = "出典：" + srcName(s);
      if (seen.indexOf(t) < 0) { seen.push(t); lines.push(t); }
    });
    lines.push("⚠ " + DATA.meta.disclaimer);
    lines.push("⚠ " + DATA.meta.safety);
    lines.push("地図の点線は町と町をつないだおおよその線です。実際の道路ではありません。");
    lines.push(location.origin + location.pathname + "#" + originId + "/" + selectedId);
    return lines.join("\n");
  }

  function copyRoute(btn) {
    var item = copyItems[+btn.getAttribute("data-copy")];
    if (!item) return;
    var text = optionText(item);
    var wrap = btn.closest(".copy-wrap");
    var msg = wrap.querySelector(".copy-msg");
    function done() { msg.textContent = "コピーしました。"; btn.focus({ preventScroll: true }); }
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      var ok = false;
      try { ok = document.execCommand("copy"); } catch (err) {}
      ta.remove();
      if (ok) { done(); return; }
      msg.textContent = "自動でコピーできませんでした。下の文章を選んでコピーしてください。";
      var old = wrap.querySelector(".copy-manual");
      if (old) old.remove();
      var manual = document.createElement("textarea");
      manual.className = "copy-manual";
      manual.readOnly = true;
      manual.value = text;
      manual.setAttribute("aria-label", "コピーする行き方");
      wrap.appendChild(manual);
      manual.focus();
      manual.select();
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, fallback);
    else fallback();
  }

  /* ---------- 運行の確認状況 ---------- */
  function safeUrl(u) {
    return /^https?:\/\//i.test(String(u || "")) ? String(u) : "#";
  }
  function statusBadge(op) {
    var st = op.verification_status || "不明";
    if (st === "運休/危険") {
      return warningKinds(op).map(function (k) {
        var m = warningInfoMeta[k];
        return '<span class="vbadge ' + m.cls + '">⚠ ' + m.label + "</span>";
      }).join(" ");
    }
    var cls = { "運行確認": "v-ok", "古い情報": "v-old", "不明": "v-unknown" }[st] || "v-unknown";
    return '<span class="vbadge ' + cls + '">' + esc(st) + "</span>";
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
    var w = warningInfo(op);
    var kinds = warningKinds(op);
    var onlySuspended = danger && kinds.length === 1 && kinds[0] === "suspended";
    var cls = danger ? (onlySuspended ? " verification-suspended" : " verification-danger") : st === "古い情報" ? " verification-old" : st === "運行確認" ? " verification-ok" : "";
    var h = '<div class="verification' + cls + '"><div>' + statusBadge(op);
    var desc = {
      "運行確認": "運行しているという資料があります（最新の運行は出発前に確認してください）。",
      "古い情報": "数年前の資料です。現在の料金・時刻とは異なる可能性があります。",
      "不明": "確認できた資料が少ないため、今も同じように運行しているかは分かりません。料金・時間は目安です。行く前に現地で確認してください。"
    }[st] || "";
    if (op.official_listed && st === "不明") desc = "IWT公式には運航しているフェリーとして載っています。出発前に確認してください。";
    if (desc) h += '<span class="vdesc">' + esc(desc) + "</span>";
    h += "</div>";
    if (oldSourceText(op)) h += '<div class="source-year">' + esc(oldSourceText(op)) + "</div>";
    if (op.rule_note) h += '<p class="vcorr">' + esc(op.rule_note) + "</p>";
    var shown = [];
    if (danger) {
      kinds.forEach(function (k) {
        h += '<div class="reason-group reason-' + k + '"><b>' + warningInfoMeta[k].label + 'の理由</b><ul class="vreasons">' +
          w[k].map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul></div>";
      });
      if (w.other.length) h += '<ul class="vreasons">' + w.other.map(function (x) { return "<li>補足：" + esc(x) + "</li>"; }).join("") + "</ul>";
      shown = (op.warning_reasons && op.warning_reasons.length) ? op.warning_reasons.slice() : (op.caution ? [op.caution] : []);
    }
    (op.corrections || []).forEach(function (c) {
      if (shown.indexOf(c.text) < 0) {
        h += '<p class="vcorr"><b>訂正・補足：</b>' + esc(c.text) + "</p>";
        shown.push(c.text);
      }
    });
    if (op.foreigner_note) h += '<p class="vcorr">外国人の列車の切符：' + esc(op.foreigner_note.text) + "</p>";
    var ev = evidenceLinks(op.verification_evidence && op.verification_evidence.length ? op.verification_evidence : op.sources);
    if (ev) h += "<details class=\"vdetails\"" + (danger ? " open" : "") + "><summary>確認の根拠（" + (op.verification_evidence && op.verification_evidence.length ? op.verification_evidence.length : (op.sources || []).length) + "件）</summary>" + ev + '<div class="small">私たちが調べた日：' + esc(op.checked || DATA.meta.checked) + "</div></details>";
    h += "</div>";
    return h;
  }

  function foreignerCompaniesHtml(op) {
    var list = op.foreigner_companies || [];
    if (!list.length) return "";
    return '<div class="foreigner-companies"><b>会社ごとの外国人の扱い</b><ul>' + list.map(function (x) {
      var src = (x.sources || []).map(function (s) {
        var name = esc(s.name || "");
        var link = s.url ? '<a href="' + esc(safeUrl(s.url)) + '" target="_blank" rel="noopener">' + name + "</a>" : name;
        var dt = [];
        if (s.date) dt.push("資料の日付 " + s.date);
        if (s.checked) dt.push("調べた日 " + s.checked);
        return link + (dt.length ? "（" + esc(dt.join("、")) + "）" : "");
      }).join("、");
      return "<li><b>" + esc(x.company) + "</b>：" + esc(x.text) + (src ? '<div class="small">出典：' + src + "</div>" : "") + "</li>";
    }).join("") + "</ul></div>";
  }
  function foreignerCompaniesLines(op) {
    var list = op.foreigner_companies || [];
    if (!list.length) return [];
    var out = ["会社ごとの外国人の扱い："];
    list.forEach(function (x) {
      out.push("・" + x.company + "：" + x.text);
      (x.sources || []).forEach(function (s) {
        out.push("   出典：" + (s.name || "") + (s.url ? " " + s.url : "") + (s.date ? "（資料の日付 " + s.date + "）" : "") + (s.checked ? "（調べた日 " + s.checked + "）" : ""));
      });
    });
    return out;
  }

  function renderOption(op, leg, route, alternative) {
    var item = { op: op, leg: leg || [originId, selectedId], route: route };
    var idx;
    if (alternative) {
      idx = null;
    } else {
      idx = viewItems.length;
      viewItems.push(item);
    }
    var kinds = warningKinds(op);
    var border = kinds.length ? (kinds.length === 1 && kinds[0] === "suspended" ? " option-suspended" : " option-danger") : "";
    var h = '<div class="option' + border + '"' + (idx == null ? "" : ' id="option-' + idx + '"') + '>';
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
    h += renderPhones(op.operator_phones);
    h += renderPhones(op.agent_phones, true);
    if (op.caution && !(op.verification_status === "運休/危険" && (op.warning_reasons || []).indexOf(op.caution) >= 0)) h += '<div class="caution">⚠ ' + esc(op.caution) + "</div>";
    if (op.notes && op.notes.length) {
      h += '<ul class="notes">' + op.notes.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("") + "</ul>";
    h += foreignerCompaniesHtml(op);
    }
    h += optionActions(item);
    if (op.sources && op.sources.length) {
      h += '<div class="sources">出典：' + op.sources.map(function (s) {
        if (!s.url) return "<span>" + esc(s.name) + "</span>";
        return '<a href="' + esc(s.url) + '" target="_blank" rel="noopener">' + esc(s.name) + "</a>";
      }).join("、") + "<br>私たちが調べた日：" + esc(op.checked || DATA.meta.checked) + "</div>";
    }
    h += "</div>";
    return h;
  }

  function optionActions(item) {
    var i = copyItems.length;
    copyItems.push(item);
    var card = driverCardData(item.leg[1], item.op);
    return '<div class="option-actions">' + (card ? driverButton(card) : "") +
      '<div class="copy-wrap"><button type="button" class="btn secondary copy-route" data-copy="' + i + '">この行き方をコピー' + myLabel("ကော်ပီ") + '</button><span class="small copy-msg" role="status"></span></div></div>';
  }

  function tipSource(t) {
    var src = t.source || {};
    var link = src.url ? '<a href="' + esc(safeUrl(src.url)) + '" target="_blank" rel="noopener">' + esc(src.name || src.url) + "</a>" : esc(src.name || "");
    return '<div class="sources">出典：' + link + (t.date && String(src.name || "").indexOf(t.date) < 0 ? "（" + esc(t.date) + "）" : "") + (t.checked ? "　私たちが調べた日：" + esc(t.checked) : "") + "</div>";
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
    var h = '<details class="tips common-problems"><summary>よくある困りごと（全体・' + list.length + '件）<span class="small cp-hint">切符の詐欺・ターミナル案内あり</span></summary>';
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
    if (total > 1) h += '<h3 class="leghead">区間' + (idx + 1) + "：" + esc(dispName(a)) + " → " + esc(dispName(b)) + "</h3>";
    var seenRoutes = [];
    list.forEach(function (e) {
      e.route.options.forEach(function (op) {
        h += renderOption(e.reversed ? reverseOption(op) : op, [a, b], e.route, false);
      });
      if (seenRoutes.indexOf(e.route) < 0) {
        seenRoutes.push(e.route);
        h += renderPhones(e.route.operator_phones);
        h += renderTips(e.route);
      }
    });
    return h;
  }

  function chips(ids) {
    return '<div class="chips">' + ids.map(function (id) {
      var p = P(id);
      return '<button type="button" class="chip' + (p.kind === "beach" ? " beach" : "") + '" data-id="' + esc(id) + '">' + esc(langName(p)) + "</button>";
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
    var h = "<h2>" + esc(langName(o)) + "から、どこへ行きますか？</h2>";
    h += '<p class="meta">地図の丸い印を押すか、上の検索で地名を入れてください。</p>';
    h += checkedLine();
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
    if ($("lineNote")) $("lineNote").hidden = true;
    if (lineLayer) { map.removeLayer(lineLayer); lineLayer = null; }
  }

  function isApprox(p) { return !!(p && (p.coord_approx || p.coord_note)); }
  function approxNote(p) {
    return isApprox(p) ? '<span class="approx-note">位置はおおよそ</span>' : "";
  }
  function deltaNoticeHtml(p) {
    var n = DATA.delta_notice;
    if (!n || !p) return "";
    var o = P(originId);
    function relevant(x) {
      return x && (x.region === "エーヤワディ地域" || ["dalah", "twante", "khanaungto"].indexOf(x.id) >= 0);
    }
    if (!relevant(p) && !relevant(o)) return "";
    var h = '<details class="tips delta-notice"><summary>' + esc(n.title) + "（旅客航路は運休）</summary>";
    h += "<p>" + esc(n.text) + "</p><ul>";
    (n.ferries || []).forEach(function (f) {
      h += "<li>" + esc(f.name) + "：料金 " + esc(f.fare) + "（目安）</li>";
    });
    h += "</ul><p class=\"small\">ランティット〜カナウントーは、英語ページでは一時運休と表示されています。出発前に確認してください。</p>";
    h += evidenceLinks(n.sources) + '<div class="small">私たちが調べた日：' + esc(n.checked) + "</div></details>";
    return h;
  }

  function showPlace(id) {
    var p = P(id);
    if (!p) return;
    selectedId = id;
    viewItems = [];
    copyItems = [];
    driverItems = [];
    var h = '<div class="place-title"><h2>' + esc(langName(p)) + '</h2><span class="my">' + esc(p.my) + '</span><span class="en">' + esc(p.en) + "</span></div>";
    h += '<div class="meta">' + esc(p.region) + "　" + esc(kindLabel(p.kind)) + approxNote(p) + "</div>";
    if (P(originId) && originId !== id && isApprox(P(originId))) {
      h += '<div class="small approx-note">出発地（' + esc(dispName(originId)) + '）：位置はおおよそです。</div>';
    }
    if (p.caution) h += '<div class="caution">⚠ ' + esc(p.caution) + "</div>";
    h += deltaNoticeHtml(p);
    if (id !== originId && DATA.direction_cautions) {
      DATA.direction_cautions.forEach(function (c) {
        if (c.from === originId && c.to === id) {
          h += '<div class="caution">⚠ ' + esc(c.text);
          if (c.source) h += '（出典：' + (c.source.url ? '<a href="' + esc(safeUrl(c.source.url)) + '" target="_blank" rel="noopener">' + esc(c.source.name) + '</a>' : esc(c.source.name)) + '）';
          h += '</div>';
        }
      });
    }

    if (id === originId) {
      h += '<div class="unknown-box">ここは出発地です。行き先を地図で押してください。</div>';
    } else {
      var path = findPaths(originId, id);
      h += '<p class="route-head"><b>' + esc(dispName(originId)) + "</b> から <b>" + esc(langName(p)) + "</b> への行き方</p>";
      h += '<p class="report-actions route-report-top"><button type="button" class="btn secondary report-open route-report">この路線の間違いを報告</button></p>';
      h += checkedLine();
      if (!path) {
        h += '<div class="unknown-box"><span class="badge unknown">情報未確認</span><br>' + esc(DATA.meta.unknownNote) + "<br>わかっている情報が見つかりしだい追加します。</div>";
      } else {
        if (path.kind === "transfer") {
          var viaNames = path.legs.slice(0, -1).map(function (l) { return dispName(l[1]); });
          h += '<p class="meta">乗り換え：' + esc([dispName(originId)].concat(viaNames).concat([langName(p)]).join(" → ")) + "</p>";
        }
        var warnings = { suspended: [], dangerous: [], unknown: [] };
        path.legs.forEach(function (l) {
          edges[l[0]][l[1]].forEach(function (e) {
            e.route.options.forEach(function (op) {
              var w = warningInfo(op);
              warningKinds(op).forEach(function (k) {
                warnings[k].push(dispName(l[0]) + " → " + dispName(l[1]) + "（" + op.title + "）：" + w[k][0]);
              });
            });
          });
        });
        ["dangerous", "suspended", "unknown"].forEach(function (k) {
          if (!warnings[k].length) return;
          h += '<div class="caution top-warning warning-' + k + (k === "suspended" ? " suspended-box" : "") + '" role="alert"><b>⚠ ' +
            ({ dangerous: "危険地域の情報があります", suspended: "運休している行き方があります", unknown: "運休・危険な行き方があります" })[k] +
            "</b><ul>" + warnings[k].map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") +
            "</ul>" + (k === "suspended" ? "ほかの行き方を確認し、出発前に最新の運行状況を確認してください。" : "出かける前に、最新の運行状況と安全情報を必ず確認してください。") + "</div>";
        });
        h += nearestHtml(id);
        var topCard = P(id) && burmeseName(P(id)) ? driverCardData(id, null) : null;
        if (topCard) h += '<div class="destination-actions">' + driverButton(topCard, "運転手に見せる（行き先）") + "</div>";
        var detailsHtml = "";
        path.legs.forEach(function (l, i) { detailsHtml += renderLeg(l[0], l[1], i, path.legs.length); });
        h += alternativesHtml(id, path);
        h += overviewHtml(path);
        h += '<p class="small line-note-panel">地図の点線は町と町をつないだおおよその線です。実際の道路ではありません。</p>';
        h += detailsHtml;
        if (path.kind === "transfer") h += '<p class="small">※ 乗り換えの待ち時間は含みません。区間ごとの目安です。</p>';
      }
      h += '<div class="caution warn">⚠ ' + esc(DATA.meta.disclaimer) + "</div>";
    }
    var fb = DATA.meta.feedbackUrl + "?title=" + encodeURIComponent("情報の修正：" + nameOf(originId) + " → " + p.ja) +
      "&body=" + encodeURIComponent("場所：" + p.ja + "\n出発地：" + nameOf(originId) + "\n違っているところ：\n正しい情報：\n");
    h += '<p class="report-actions"><button type="button" class="btn report-open' + (id !== originId ? ' route-report">この路線の間違いを報告' : '">不具合・まちがいを報告') + '</button> <button type="button" class="btn secondary" id="backBtn">一覧にもどる' + myLabel("ပြန်ရန်") + '</button></p>';
    currentFeedback = fb;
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
    var note = $("lineNote");
    if (note) note.hidden = true;
    if (id === originId) return;
    var path = findPaths(originId, id);
    var pts = [originId];
    if (path) path.legs.forEach(function (l) { pts.push(l[1]); }); else pts.push(id);
    var latlngs = pts.map(function (x) { return [P(x).lat, P(x).lng]; });
    lineLayer = L.polyline(latlngs, { color: path ? "#0b6b4f" : "#9ca3af", weight: 3, dashArray: "6 6" }).addTo(map);
      if (note) note.hidden = false;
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
      m.bindTooltip(esc(langName(p)) + approxNote(p), { permanent: true, direction: "right", offset: [6, 0], className: "lbl" });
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
        return '<li data-id="' + esc(p.id) + '">' + esc(langName(p)) + "<small>" + esc(p.en) + "　" + esc(p.region) + "</small>" + approxNote(p) + "</li>";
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
  function setupOriginLabels() {
    var sel = $("origin");
    var ids = DATA.origins.slice();
    DATA.places.forEach(function (p) { if (ids.indexOf(p.id) < 0 && neighbors(p.id).length) ids.push(p.id); });
    sel.innerHTML = ids.map(function (id) { return '<option value="' + esc(id) + '">' + esc(dispName(id)) + "</option>"; }).join("");
    sel.value = originId;
  }

  function setupOrigin() {
    var sel = $("origin");
    var ids = DATA.origins.slice();
    DATA.places.forEach(function (p) { if (ids.indexOf(p.id) < 0 && neighbors(p.id).length) ids.push(p.id); });
    setupOriginLabels();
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
      if (e.target.closest("#backBtn")) showHome();
      var nb = e.target.closest("#nearBtn");
      if (nb) onNearClick(nb);
      var db = e.target.closest("[data-driver]");
      if (db) openDriverCard(driverItems[+db.getAttribute("data-driver")]);
      var cb = e.target.closest("[data-copy]");
      if (cb) copyRoute(cb);
      var jb = e.target.closest("[data-jump]");
      if (jb) {
        var target = $("option-" + jb.getAttribute("data-jump"));
        if (target) {
          target.scrollIntoView({ behavior: "smooth", block: "start" });
          target.setAttribute("tabindex", "-1");
          target.focus({ preventScroll: true });
        }
      }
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
  var autoReportText = "";
  function setupReport() {
    document.addEventListener("click", function (e) {
      var b = e.target.closest(".report-open");
      if (!b) return;
      if ($("about").open) $("about").close();
      var box = $("reportText");
      if (box.value === autoReportText) box.value = "";
      autoReportText = "";
      if (b.classList.contains("route-report") && DATA && selectedId) {
        $("reportKind").selectedIndex = 0;
        if (!box.value.trim()) {
          var prefix = "路線：" + nameOf(originId) + " → " + nameOf(selectedId);
          var path = findPaths(originId, selectedId);
          if (path && path.kind === "transfer") {
            prefix += "（" + [nameOf(originId)].concat(path.legs.map(function (l) { return nameOf(l[1]); })).join(" → ") + "）";
          }
          autoReportText = prefix + "\n";
          box.value = autoReportText;
        }
      }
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
      applyVerificationRule();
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
      window.MR = { showPlace: showPlace, findPaths: findPaths, data: DATA, refreshLang: function () {
        setupOriginLabels();
        Object.keys(markers).forEach(function (id) { var t = markers[id].getTooltip(); if (t) t.setContent(esc(langName(P(id))) + approxNote(P(id))); });
        if (selectedId) showPlace(selectedId); else showHome();
      } };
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
