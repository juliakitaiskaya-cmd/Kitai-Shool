# -*- coding: utf-8 -*-
# Картинки к статье «Языковой год после 9 класса»
# Обложка     — два шлагбаума: аттестат поднят, возраст опущен
# Инфографика — линейка возрастов от пятнадцати до восемнадцати
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from devyat import AGES, BARRIERS

S = ("/tmp/claude-0/-home-user-Kitai-Shool/a463bfca-82a9-56fd-ae09-42a7257ff999/"
     "scratchpad/")

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,'
         'wght@0,600;0,700;1,600&family=Inter:wght@400;500;600;700&display=swap" '
         'rel="stylesheet">')
VARS = (":root{--brick:#A41E3A;--brick-d:#841630;--brick-soft:#F7E6EB;--ink:#2C2420;"
        "--ink-2:#5A4F45;--taupe:#8B7D6B;--cream:#FAF7F2;--cream-2:#F3EDE3;--hair:#EAE3D8;"
        "--surface:#fff;--grey-soft:#EFEDE8;--grey:#9A9289;--green:#2E7D54}")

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

# ───────────── обложка: два шлагбаума ─────────────
GATES = [
    ("Аттестат о полном среднем", "поднят", "для языковой программы не нужен",
     "вместо него просят документ об основном общем образовании и справку из школы"),
    ("Возраст: шестнадцать лет", "опущен", "нижняя граница приёма",
     "и считают его на дату — у каждого вуза свою: день подачи или начало занятий"),
]
assert len(GATES) == len(BARRIERS) == 2

gates = ""
for i, (name, state, lead, note) in enumerate(GATES):
    up = state == "поднят"
    cls = " up" if up else " down"
    gates += ('<div class="gate' + cls + '">'
              '<div class="gatebox"><div class="post"></div>'
              '<div class="bar"></div></div>'
              '<div class="gt">' + name + "</div>"
              '<div class="gs">' + lead + "</div>"
              '<div class="gr"><span>Где работает</span>' + BARRIERS[i][2] + "</div>"
              '<div class="gn">' + note + "</div></div>")
assert gates.count('class="gate ') == 2 and gates.count(" up") == 1

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:39px;max-width:54ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:18px;max-width:98ch;line-height:1.3}
.row{flex:1 1 auto;display:flex;gap:26px;align-items:stretch}
.gate{flex:1 1 0;background:var(--surface);border:1px solid var(--hair);border-radius:16px;
 padding:20px 24px 22px;display:flex;flex-direction:column;position:relative;overflow:hidden}
.gate.up{border-color:var(--green)}
.gate.down{border-color:var(--brick)}
.gatebox{position:relative;height:86px;margin-bottom:6px}
.post{position:absolute;left:0;bottom:0;width:14px;height:74px;border-radius:4px;
 background:var(--grey-soft);border:1px solid var(--hair)}
.bar{position:absolute;left:10px;height:15px;border-radius:4px;transform-origin:left center}
.gate.up .bar{bottom:46px;width:215px;background:repeating-linear-gradient(90deg,
 var(--green),var(--green) 20px,#fff 20px,#fff 40px);border:1px solid var(--green);
 transform:rotate(-58deg)}
.gate.down .bar{bottom:18px;width:calc(100% - 10px);background:repeating-linear-gradient(90deg,
 var(--brick),var(--brick) 20px,#fff 20px,#fff 40px);border:1px solid var(--brick)}
.gt{font-size:23px;font-weight:700;color:var(--ink);line-height:1.18;margin-top:4px}
.gr{font-size:14.5px;color:var(--ink);margin-top:14px;line-height:1.3}
.gr span{display:block;font-size:11px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--taupe);margin-bottom:2px}
.gs{font-size:17px;font-weight:700;margin-top:10px}
.gate.up .gs{color:var(--green)}
.gate.down .gs{color:var(--brick-d)}
.gn{font-size:15px;color:var(--ink-2);margin-top:auto;line-height:1.35}
.band{margin-top:16px;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:13px 18px;
 font-size:16px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">После девятого класса</div>'
        + '<h1>Один шлагбаум поднят, <i>другой опущен</i></h1>'
        + '<div class="sub">Про аттестат волнуются зря: на языковую программу '
          'его не спрашивают. Дорогу закрывает возраст</div>'
        + '<div class="row">' + gates + "</div>"
        + '<div class="band"><b>Между выпуском и правом подать заявку</b> лежит '
          'от нескольких месяцев до года — смотря когда у вас день рождения</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">требования вузов к поступающим на языковые программы</span>'
        + '<span class="lb">Чего здесь нет</span>'
        + '<span class="vl">перечней вузов и сроков подачи</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: линейка возрастов ─────────────
steps = ""
for i, (age, open_, todo) in enumerate(AGES):
    closed = "ничего" in open_
    cls = " shut" if closed else (" key" if age.startswith("Шестнадцать") else "")
    num = age.split()[0]
    steps += ('<div class="ag' + cls + '">'
              '<div class="dot"></div>'
              '<div class="yr">' + num + "</div>"
              '<div class="op">' + open_ + "</div>"
              '<div class="td">' + todo + "</div></div>")
assert steps.count('class="ag') == 4 and steps.count(" shut") == 1

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:18px}
h1{font-size:29px;max-width:46ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 300px}
.tip b{color:var(--ink)}
.line{flex:1 1 auto;display:flex;gap:0;align-items:stretch;position:relative;
 padding-top:10px}
.line:before{content:"";position:absolute;left:4%;right:4%;top:26px;height:3px;
 background:var(--hair)}
.ag{flex:1 1 0;display:flex;flex-direction:column;align-items:center;text-align:center;
 padding:0 10px;position:relative}
.dot{width:20px;height:20px;border-radius:50%;background:var(--surface);
 border:3px solid var(--grey);margin-top:6px;position:relative;z-index:1}
.ag.key .dot{border-color:var(--brick);background:var(--brick-soft)}
.ag.shut .dot{border-color:var(--grey);background:var(--grey-soft)}
.yr{font-family:'Cormorant Garamond',serif;font-size:37px;font-weight:600;
 color:var(--ink);margin-top:30px;line-height:1}
.ag.key .yr{color:var(--brick-d)}
.ag.shut .yr{color:var(--grey)}
.op{font-size:16.5px;font-weight:700;color:var(--ink);margin-top:24px;line-height:1.32}
.ag.key .op{color:var(--brick-d)}
.ag.shut .op{color:var(--grey)}
.td{font-size:14.5px;color:var(--ink-2);margin-top:20px;line-height:1.4}
.tail{font-size:15.5px;color:var(--ink-2);margin-top:auto;padding-top:12px;line-height:1.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Линейка возрастов</div>'
       + '<h1>Что открывается в каждом году, <i>а что ещё закрыто</i></h1></div>'
       + '<div class="tip"><b>Возраст считают на дату.</b> У одних вузов это день '
         'начала занятий, у других — день подачи заявки</div></div>'
       + '<div class="line">' + steps + "</div>"
       + '<div class="tail"><b>Пауза между девятым классом и шестнадцатью годами</b> — '
         'единственное место, где язык дома обходится дешевле всего</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">требования вузов и практика сопровождения</span>'
       + '<span class="lb">Важно</span>'
       + '<span class="vl">берут не все вузы — проверяйте поимённо</span>'
       + "</div></div></body></html>")

open(S + "d9-hero.html", "w", encoding="utf-8").write(hero)
open(S + "d9-info.html", "w", encoding="utf-8").write(fig)
print("готово: d9-hero.html, d9-info.html")
