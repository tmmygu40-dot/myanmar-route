p="/workspace/myanmar-route/app.js"; s=open(p,encoding="utf-8").read()
helper = """  function foreignerCompaniesHtml(op) {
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

  function renderOption(op, leg, route, alternative) {"""
a="  function renderOption(op, leg, route, alternative) {"
assert s.count(a)==1; s=s.replace(a,helper)
a2="""    if (op.notes && op.notes.length) {
      h += '<ul class="notes">' + op.notes.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("") + "</ul>";"""
assert s.count(a2)==1
s=s.replace(a2, a2+"\n    h += foreignerCompaniesHtml(op);")
a3='    if (op.foreigner_note) lines.push("⚠ 外国人の列車の切符：" + op.foreigner_note.text);'
assert s.count(a3)==1
s=s.replace(a3, a3+"\n    foreignerCompaniesLines(op).forEach(function (x) { lines.push(x); });")
a4="""<summary>よくある困りごと（全体・' + list.length + '件）</summary>"""
assert s.count(a4)==1
s=s.replace(a4,"""<summary>よくある困りごと（全体・' + list.length + '件）<span class="small cp-hint">切符の詐欺・ターミナル案内あり</span></summary>""")
open(p,"w",encoding="utf-8").write(s)
print("patched")
