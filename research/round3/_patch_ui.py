import re
base='/workspace/myanmar-route/'
p=base+'app.js'
s=open(p).read()
helper = '''  function tipSource(t) {
    var src = t.source || {};
    var link = src.url ? '<a href="' + esc(safeUrl(src.url)) + '" target="_blank" rel="noopener">' + esc(src.name || src.url) + "</a>" : esc(src.name || "");
    return '<div class="sources">出典：' + link + (t.date ? "（" + esc(t.date) + "）" : "") + (t.checked ? "　確認日：" + esc(t.checked) : "") + "</div>";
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

  function renderLeg(a, b, idx, total) {'''
assert s.count('  function renderLeg(a, b, idx, total) {')==1
s=s.replace('  function renderLeg(a, b, idx, total) {', helper, 1)
old='''    list.forEach(function (e) {
      e.route.options.forEach(function (op) {
        h += renderOption(e.reversed ? reverseOption(op) : op);
      });
    });
    return h;'''
assert s.count(old)==1
new='''    var seenRoutes = [];
    list.forEach(function (e) {
      e.route.options.forEach(function (op) {
        h += renderOption(e.reversed ? reverseOption(op) : op);
      });
      if (seenRoutes.indexOf(e.route) < 0) {
        seenRoutes.push(e.route);
        h += renderTips(e.route);
      }
    });
    return h;'''
s=s.replace(old,new,1)
old2='''    h += '<div class="caution warn">⚠ ' + esc(DATA.meta.disclaimer) + "</div>";'''
assert s.count(old2)==2
s=s.replace(old2, '    h += commonProblemsHtml();\n'+old2, 1)
open(p,'w').write(s)

c=base+'style.css'
css=open(c).read()
css+='''
.tips{background:#fff8e6;border:1px solid #e6c878;border-radius:10px;padding:8px 10px;margin:10px 0}
.tips summary{font-weight:bold;cursor:pointer;min-height:32px;line-height:32px}
.tip-list{margin:6px 0 0;padding-left:20px}
.tip-list li{margin:6px 0}
.tip-item{border-top:1px solid #ecd9a0;padding:6px 0}
.tip-item p{margin:4px 0}
'''
open(c,'w').write(css)
print('ui patched')
