# -*- coding: utf-8 -*-
# Картинки к статье «Магистратура в Китае: как устроена учёба»
# Обложка     — две схемы подчинения: пирамида против одного узла
# Инфографика — лента из трёх лет с контрольными точками
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from magistr import YEARS, POINTS

S = ("/tmp/claude-0/-home-user-Kitai-Shool/a463bfca-82a9-56fd-ae09-42a7257ff999/"
     "scratchpad/")

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,'
         'wght@0,600;0,700;1,600&family=Inter:wght@400;500;600;700&display=swap" '
         'rel="stylesheet">')
VARS = (":root{--brick:#A41E3A;--brick-d:#841630;--brick-soft:#F7E6EB;--ink:#2C2420;"
        "--ink-2:#5A4F45;--taupe:#8B7D6B;--cream:#FAF7F2;--cream-2:#F3EDE3;--hair:#EAE3D8;"
        "--surface:#fff;--grey-soft:#EFEDE8;--grey:#9A9289;--green:#2E7D54;"
        "--green-soft:#F2FAF5}")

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

# ───────────── обложка: две схемы ─────────────
LEFT = ('<div class="tree">'
        '<div class="node top">Факультет</div>'
        '<div class="line"></div>'
        '<div class="node mid">Кафедра</div>'
        '<div class="line"></div>'
        '<div class="node mid">Учебный план</div>'
        '<div class="line"></div>'
        '<div class="node you">Вы</div>'
        "</div>")
RIGHT = ('<div class="pair">'
         '<div class="node boss">Научный руководитель</div>'
         '<div class="link"></div>'
         '<div class="node you">Вы</div>'
         '<div class="halo">его научная группа</div>'
         "</div>")

PANES = [
    ("old", "Как привыкли", LEFT, "четыре уровня между вами и решением",
     "Вопросы решаются по правилам, а руководитель появляется ближе к диплому"),
    ("new", "Как в Китае", RIGHT, "один уровень — и он же ваша среда",
     "Тему, ритм и допуск к каждому этапу определяет один человек"),
]
assert len(PANES) == 2

panes = ""
for kind, title, art, cap, note in PANES:
    panes += ('<div class="pane ' + kind + '">'
              '<div class="pt">' + title + "</div>"
              + art
              + '<div class="cap2">' + cap + "</div>"
              + '<div class="pn">' + note + "</div></div>")
assert panes.count('class="pane ') == 2

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:41px;max-width:52ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:16px;max-width:98ch;line-height:1.3}
.row{flex:1 1 auto;display:flex;gap:26px;align-items:stretch}
.pane{flex:1 1 0;background:var(--surface);border:1px solid var(--hair);border-radius:16px;
 padding:15px 24px 16px;display:flex;flex-direction:column;align-items:center}
.pane.old{border-color:var(--hair)}
.pane.new{border-color:var(--brick);background:#FFFBF7}
.pt{align-self:flex-start;font-size:12px;font-weight:700;letter-spacing:.13em;
 text-transform:uppercase;color:var(--taupe);margin-bottom:10px}
.pane.new .pt{color:var(--brick)}
.tree{display:flex;flex-direction:column;align-items:center}
.node{border-radius:9px;padding:9px 20px;font-size:17px;font-weight:600;
 background:var(--grey-soft);border:1px solid var(--hair);color:var(--ink-2)}
.node.you{background:#fff;border-color:var(--ink-2);color:var(--ink);font-weight:700}
.line{width:2px;height:22px;background:var(--hair)}
.pair{display:flex;flex-direction:column;align-items:center;position:relative;
 padding-top:12px}
.node.boss{background:var(--brick);border-color:var(--brick);color:#fff;font-size:18px;
 padding:11px 24px}
.link{width:3px;height:46px;background:var(--brick)}
.pane.new .node.you{border-color:var(--brick);color:var(--brick-d)}
.halo{margin-top:16px;border:2px dashed #E0B9C5;border-radius:999px;padding:9px 26px;
 font-size:14px;color:var(--brick-d)}
.cap2{margin-top:12px;font-size:14px;color:var(--taupe);text-align:center}
.pn{margin-top:auto;padding-top:12px;border-top:1px solid var(--hair);width:100%;
 font-size:15.5px;color:var(--ink-2);line-height:1.35}
.pane.new .pn{border-top-color:#E7C6D1}
.band{margin-top:16px;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:13px 18px;
 font-size:16px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">Магистратура в Китае</div>'
        + '<h1>Между вами и учёбой <i>не кафедра, а человек</i></h1>'
        + '<div class="sub">Про поступление написано много, про саму учёбу '
          'почти ничего. А различие начинается после зачисления</div>'
        + '<div class="row">' + panes + "</div>"
        + '<div class="band"><b>На большинство вопросов в деканате ответят, '
          'что это решает ваш руководитель.</b> Это не отговорка, а точное '
          'описание устройства</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">устройство программ и опыт учёбы в китайском '
          'вузе</span>'
        + '<span class="lb">Чего здесь нет</span>'
        + '<span class="vl">поступления, грантов и названий вузов</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: лента из трёх лет ─────────────
CLOSERS = ["утверждение темы впереди", "утверждение темы и отчёт",
           "проверка текста и защита"]
assert len(CLOSERS) == len(YEARS) == 3

years = ""
for i, ((name, what, check), closer) in enumerate(zip(YEARS, CLOSERS)):
    cls = " key" if i == 1 else ""
    years += ('<div class="yr' + cls + '">'
              '<div class="ynum">' + str(i + 1) + "</div>"
              '<div class="yname">' + name + "</div>"
              '<div class="ywhat">' + what + "</div>"
              '<div class="ycheck"><span>Чем закрывается</span>' + check
              + "</div></div>")
    if i < len(YEARS) - 1:
        years += '<div class="arrow"></div>'
assert years.count('class="yr') == 3 and years.count('class="arrow"') == 2

pts = "".join('<div class="pt2"><span></span>' + a + "</div>" for a, _ in POINTS)
assert pts.count('class="pt2"') == 4

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:14px}
h1{font-size:29px;max-width:44ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 300px}
.tip b{color:var(--ink)}
.tape{flex:0 0 auto;display:flex;align-items:stretch;gap:0}
.yr{flex:1 1 0;background:var(--surface);border:1px solid var(--hair);
 border-radius:14px;padding:18px 20px 19px;display:flex;flex-direction:column;
 min-height:238px}
.yr.key{border-color:var(--brick);background:var(--brick-soft)}
.ynum{font-family:'Cormorant Garamond',serif;font-size:32px;font-weight:600;
 color:var(--brick);line-height:1}
.yname{font-size:18px;font-weight:700;color:var(--ink);margin-top:3px}
.ywhat{font-size:14.5px;color:var(--ink-2);margin-top:10px;line-height:1.33}
.ycheck{font-size:14px;color:var(--ink);margin-top:auto;padding-top:11px;
 border-top:1px solid var(--hair);line-height:1.3}
.yr.key .ycheck{border-top-color:#E7C6D1}
.ycheck span{display:block;font-size:10px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--taupe);margin-bottom:3px}
.arrow{flex:0 0 34px;align-self:center;height:3px;background:var(--taupe);
 position:relative}
.arrow:after{content:"";position:absolute;right:0;top:-4px;border:5px solid transparent;
 border-left-color:var(--taupe)}
.pts{display:flex;gap:12px;margin-top:16px}
.pt2{flex:1 1 0;display:flex;align-items:center;gap:9px;background:var(--surface);
 border:1px solid var(--hair);border-radius:11px;padding:15px 14px;font-size:13.5px;
 color:var(--ink);line-height:1.28}
.pt2 span{width:11px;height:11px;border-radius:50%;background:var(--brick);
 flex:0 0 auto}
.lbl{font-size:11.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;
 color:var(--taupe);margin-top:14px}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Три года</div>'
       + '<h1>Чем занят каждый год <i>и чем он закрывается</i></h1></div>'
       + '<div class="tip"><b>Срок обычно два-три года.</b> У двухлетних '
         'программ второй и третий этапы сжимаются в один</div></div>'
       + '<div class="tape">' + years + "</div>"
       + '<div class="lbl">Четыре точки, которые нельзя пропустить</div>'
       + '<div class="pts">' + pts + "</div>"
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">устройство программ и опыт учёбы в китайском вузе</span>'
       + '<span class="lb">Чего здесь нет</span>'
       + '<span class="vl">университетской лексики — она в отдельной статье</span>'
       + "</div></div></body></html>")

open(S + "mg-hero.html", "w", encoding="utf-8").write(hero)
open(S + "mg-info.html", "w", encoding="utf-8").write(fig)
print("готово: mg-hero.html, mg-info.html")
