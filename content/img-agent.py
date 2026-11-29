# -*- coding: utf-8 -*-
# Картинки к статье «Агентства по поступлению в Китай»
# Обложка     — две равные стопки: что передать можно и что остаётся вам
# Инфографика — чек-лист из пяти вопросов с пустым полем для ответа
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from agent import TASKS, CHECKS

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

# ───────────────── обложка: две равные стопки ─────────────────
CAN = [t[0] for t in TASKS if t[1] == "да"]
CANT = [t[0] for t in TASKS if t[1] == "нет"]
assert len(CAN) == len(CANT) == 3, "стопки равны по высоте"


def pile(title, items, note, strong):
    cards = "".join('<div class="pc">' + x + "</div>" for x in items)
    return ('<div class="pl' + (" alt" if strong else "") + '">'
            '<div class="pt">' + title + "</div>" + cards
            + '<div class="pn">' + note + "</div></div>")


piles = (pile("Можно передать", CAN, "это оформление", False)
         + '<div class="mid">поровну</div>'
         + pile("Остаётся вам", CANT, "это решения и отношения", True))
assert piles.count('class="pl') == 2

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:39px;max-width:58ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:18px;max-width:96ch;line-height:1.3}
.row{flex:1 1 auto;display:flex;align-items:flex-start;gap:28px;padding-top:6px}
.pl{flex:1 1 0;display:flex;flex-direction:column;gap:14px}
.pt{font-size:14px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
 color:var(--taupe);margin-bottom:4px}
.pl.alt .pt{color:var(--brick)}
.pc{background:var(--surface);border:1px solid var(--hair);border-radius:12px;
 padding:21px 20px;font-size:18.5px;color:var(--ink);line-height:1.3;
 box-shadow:0 2px 7px rgba(44,36,32,.05)}
.pl.alt .pc{border-left:4px solid var(--brick);font-weight:600}
.pn{font-size:15px;color:var(--ink-2);margin-top:6px}
.pl.alt .pn{color:var(--brick);font-weight:600}
.mid{flex:0 0 96px;align-self:center;font-size:15px;font-weight:700;
 color:var(--taupe);text-align:center;letter-spacing:.05em}
.band{margin-top:16px;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:13px 18px;
 font-size:16px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">Поступление и посредники</div>'
        + '<h1>Оформление передать можно — <i>решения и отношения нет</i></h1>'
        + '<div class="sub">Работа делится почти поровну. Если исполнитель '
          'берётся за правую половину, он обещает то, чего не может</div>'
        + '<div class="row">' + piles + "</div>"
        + '<div class="band"><b>Мы сами работаем в этой области</b>, поэтому '
          'не называем компаний и не составляем рейтингов — только вопросы '
          'для проверки любого исполнителя, включая нас</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">наша практика сопровождения поступающих</span>'
        + '<span class="lb">Чего здесь нет</span>'
        + '<span class="vl">названий, цен и адресов</span></div>'
        + "</div></body></html>")

# ───────────────── инфографика: чек-лист из пяти вопросов ─────────────────
rows = ""
for i, (q, note) in enumerate(CHECKS):
    rows += ('<div class="qr"><div class="qn">' + str(i + 1) + "</div>"
             '<div class="qt"><div class="qq">' + q + "</div>"
             '<div class="qd">' + note + "</div></div>"
             '<div class="qbox"></div></div>')
assert rows.count('class="qr"') == len(CHECKS) == 5

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:12px}
h1{font-size:29px;max-width:52ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 296px}
.tip b{color:var(--ink)}
.qr{display:flex;align-items:center;gap:16px;padding:9px 0;
 border-bottom:1px solid var(--hair)}
.qr:first-child{border-top:1px solid var(--hair)}
.qn{flex:0 0 34px;height:34px;border-radius:50%;background:var(--brick-soft);
 color:var(--brick-d);font-size:16px;font-weight:700;display:flex;
 align-items:center;justify-content:center}
.qt{flex:1 1 auto}
.qq{font-size:18px;font-weight:700;color:var(--ink);line-height:1.25}
.qd{font-size:13.5px;color:var(--ink-2);margin-top:3px;line-height:1.3}
.qbox{flex:0 0 118px;height:36px;border:2px dashed var(--hair);border-radius:8px}
.tail{font-size:15.5px;color:var(--ink-2);margin-top:14px;line-height:1.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">До оплаты</div>'
       + '<h1>Пять вопросов, на которые <i>у честного ответ есть</i></h1></div>'
       + '<div class="tip"><b>Пустое поле — для ответа.</b> Просить их письмом '
         'удобнее: потом проще сверить обещанное с договором</div></div>'
       + rows
       + '<div class="tail"><b>Эти вопросы применимы к любому исполнителю, '
         'включая нас.</b> Если внятного ответа нет — выводы одинаковые</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">наша практика сопровождения</span>'
       + '<span class="lb">Чего здесь нет</span>'
       + '<span class="vl">названий компаний и рейтингов</span></div>'
       + "</div></body></html>")

open(S + "agn-hero.html", "w", encoding="utf-8").write(hero)
open(S + "agn-info.html", "w", encoding="utf-8").write(fig)
print("готово: agn-hero.html, agn-info.html")
