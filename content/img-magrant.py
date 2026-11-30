# -*- coding: utf-8 -*-
# Картинки к статье «Грант на магистратуру в Китае»
# Обложка     — две заявки рядом: бакалаврская и магистерская
# Инфографика — бланк из пяти требований, пятая строка пустая
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from magrant import REQS, DIFFS

S = ("/tmp/claude-0/-home-user-Kitai-Shool/a463bfca-82a9-56fd-ae09-42a7257ff999/"
     "scratchpad/")

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,'
         'wght@0,600;0,700;1,600&family=Inter:wght@400;500;600;700&display=swap" '
         'rel="stylesheet">')
VARS = (":root{--brick:#A41E3A;--brick-d:#841630;--brick-soft:#F7E6EB;--ink:#2C2420;"
        "--ink-2:#5A4F45;--taupe:#8B7D6B;--cream:#FAF7F2;--cream-2:#F3EDE3;--hair:#EAE3D8;"
        "--surface:#fff;--grey-soft:#EFEDE8;--grey:#9A9289}")

BASE = """
*{margin:0;box-sizing:border-box}
.card{position:relative;overflow:hidden;font-family:'Inter',sans-serif;
 background:radial-gradient(1040px 700px at 6% 2%, #fff 0%, var(--cream) 56%, var(--cream-2) 100%);
 display:flex;flex-direction:column}
.card:before{content:"";position:absolute;left:0;top:0;bottom:0;width:12px;background:var(--brick)}
.eyebrow{color:var(--brick);font-weight:700;font-size:17px;letter-spacing:.19em;
 text-transform:uppercase;margin-bottom:7px}
h1{font-family:'Cormorant Garamond',serif;font-weight:600;line-height:1.06;
 color:var(--ink);letter-spacing:-.3px}
h1 i{font-style:italic;color:var(--brick)}
.foot{display:flex;align-items:center;gap:14px;margin-top:auto;border-top:1px solid var(--hair);
 padding-top:12px}
.foot .lb{font-size:12px;font-weight:700;letter-spacing:.11em;text-transform:uppercase;
 color:var(--taupe);flex:0 0 auto}
.foot .vl{font-size:14px;color:var(--ink-2)}
.foot .vl b{color:var(--ink)}
"""

# ───────────── обложка: две заявки рядом ─────────────
rows = ""
for label, bach, mast in DIFFS:
    key = " key" if label == "Научный руководитель" else ""
    rows += ('<div class="rw' + key + '">'
             '<div class="lb">' + label + "</div>"
             '<div class="ba">' + bach + "</div>"
             '<div class="ma">' + mast + "</div></div>")
assert rows.count('class="rw') == 5 and rows.count(" key") == 1

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:39px;max-width:54ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:16px;max-width:98ch;line-height:1.3}
.cols{display:flex;gap:18px;font-size:12px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--taupe);padding-bottom:7px;
 border-bottom:1px solid var(--hair)}
.cols .c1{flex:0 0 232px}
.cols .c2{flex:1 1 0}
.cols .c3{flex:1 1 0;color:var(--brick)}
.rw{display:flex;gap:18px;align-items:stretch;padding:21px 0;
 border-bottom:1px solid var(--hair)}
.rw.key{background:linear-gradient(90deg,rgba(164,30,58,.05),rgba(164,30,58,0))}
.lb{flex:0 0 232px;font-size:15px;font-weight:700;color:var(--ink);line-height:1.25}
.ba{flex:1 1 0;font-size:16px;color:var(--ink-2);line-height:1.3}
.ma{flex:1 1 0;font-size:16px;color:var(--ink);font-weight:600;line-height:1.3;
 padding-left:16px;border-left:3px solid var(--brick-soft)}
.rw.key .ma{color:var(--brick-d);border-left-color:var(--brick)}
.band{margin-top:auto;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:13px 18px;
 font-size:16px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">Заявка на грант</div>'
        + '<h1>Бакалаврская заявка про прошлое, <i>магистерская про будущее</i></h1>'
        + '<div class="sub">Одни и те же строки на двух ступенях заполняются '
          'по-разному, и читают их с разных сторон</div>'
        + '<div class="cols"><span class="c1">Строка заявки</span>'
          '<span class="c2">Бакалавриат</span>'
          '<span class="c3">Магистратура</span></div>'
        + rows
        + '<div class="band"><b>Нижняя строка — главная.</b> В бакалаврской '
          'заявке научного руководителя нет вовсе, а в магистерской '
          'он решает почти всё</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">положения программ и наша практика сопровождения</span>'
        + '<span class="lb">Чего здесь нет</span>'
        + '<span class="vl">названий вузов, выплат и сроков</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: бланк из пяти требований ─────────────
lines = ""
for i, (name, proof, where) in enumerate(REQS):
    own = name.startswith("План")
    cls = " own" if own else ""
    mark = "вы" if own else "✓"
    fill = ('<div class="blank">этот текст вы пишете сами</div>' if own
            else '<div class="filled">' + proof + "</div>")
    lines += ('<div class="ln' + cls + '">'
              '<div class="no">' + str(i + 1) + "</div>"
              '<div class="nm">' + name + '<span>' + where + "</span></div>"
              + fill +
              '<div class="mk">' + mark + "</div></div>")
assert lines.count('class="ln') == 5 and lines.count(" own") == 1

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:12px}
h1{font-size:29px;max-width:48ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 300px}
.tip b{color:var(--ink)}
.ln{display:flex;align-items:center;gap:16px;padding:11px 0;
 border-bottom:1px solid var(--hair)}
.ln:first-of-type{border-top:1px solid var(--hair)}
.no{flex:0 0 30px;height:30px;border-radius:50%;background:var(--grey-soft);
 color:var(--ink-2);font-size:14px;font-weight:700;display:flex;
 align-items:center;justify-content:center}
.ln.own .no{background:var(--brick-soft);color:var(--brick-d)}
.nm{flex:0 0 290px;font-size:16.5px;font-weight:700;color:var(--ink);line-height:1.2}
.nm span{display:block;font-size:11.5px;font-weight:600;letter-spacing:.07em;
 text-transform:uppercase;color:var(--taupe);margin-top:3px}
.ln.own .nm{color:var(--brick-d)}
.filled{flex:1 1 auto;font-size:15px;color:var(--ink-2);line-height:1.3}
.blank{flex:1 1 auto;border:2px dashed var(--brick);border-radius:9px;
 padding:9px 14px;font-size:15px;color:var(--brick);font-weight:600;
 background:rgba(164,30,58,.04)}
.mk{flex:0 0 54px;text-align:center;font-size:15px;font-weight:700;color:var(--grey)}
.ln.own .mk{color:var(--brick-d);font-size:14px}
.tail{font-size:15.5px;color:var(--ink-2);margin-top:auto;line-height:1.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Пять требований</div>'
       + '<h1>Четыре закрываются документом, <i>пятое пишете вы</i></h1></div>'
       + '<div class="tip"><b>Под каждым требованием — где искать точную '
         'формулировку.</b> '
         'У каждой программы она своя, и её пересматривают</div></div>'
       + lines
       + '<div class="tail"><b>Сравнивают кандидатов по последней строке.</b> '
         'Первые четыре у всех либо есть, либо нет</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">положения программ магистратуры и условия стипендий</span>'
       + '<span class="lb">Важно</span>'
       + '<span class="vl">условия пересматривают — проверяйте в год подачи</span>'
       + "</div></div></body></html>")

open(S + "mgr-hero.html", "w", encoding="utf-8").write(hero)
open(S + "mgr-info.html", "w", encoding="utf-8").write(fig)
print("готово: mgr-hero.html, mgr-info.html")
