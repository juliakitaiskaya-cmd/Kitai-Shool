# -*- coding: utf-8 -*-
# Картинки к статье «Языковой год по городам Китая»
# Обложка     — звуковая шкала: от «улица подтверждает учебник» до «улица на своём»
# Инфографика — четыре речевых пояса сверху вниз
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from goroda import ZONES, WHOFOR

S = ("/tmp/claude-0/-home-user-Kitai-Shool/a463bfca-82a9-56fd-ae09-42a7257ff999/"
     "scratchpad/")

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,'
         'wght@0,600;0,700;1,600&family=Inter:wght@400;500;600;700&display=swap" '
         'rel="stylesheet">')
VARS = (":root{--brick:#A41E3A;--brick-d:#841630;--brick-soft:#F7E6EB;--ink:#2C2420;"
        "--ink-2:#5A4F45;--taupe:#8B7D6B;--cream:#FAF7F2;--cream-2:#F3EDE3;--hair:#EAE3D8;"
        "--surface:#fff;--grey-soft:#EFEDE8;--grey:#9A9289;--green:#2E7D54;"
        "--green-soft:#F2FAF5;--amber:#B5792A;--amber-soft:#FBF2E3}")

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

# ───────────── обложка: шкала ─────────────
MARKS = [
    (2, "ok", "Харбин, Далянь", "улица подтверждает учебник"),
    (27, "ok", "Циндао, Нанкин", "местное звучание, привыкаешь за месяц"),
    (51, "mid", "Пекин", "норма рядом, но речь быстрее и глуше"),
    (76, "no", "Шанхай, Гуанчжоу, Хайкоу", "рядом с нормой звучит свой язык"),
]
assert len(MARKS) == 4 and sum(m[1] == "ok" for m in MARKS) == 2

marks = ""
for pos, kind, city, note in MARKS:
    marks += ('<div class="mk ' + kind + '" style="left:' + str(pos) + '%">'
              '<div class="dot"></div>'
              '<div class="cy">' + city + "</div>"
              '<div class="nt">' + note + "</div></div>")
assert marks.count('class="mk ') == 4

who = "".join('<div class="wh"><span>' + k + "</span>" + v + "</div>"
              for k, v in WHOFOR)
assert who.count('class="wh"') == 3

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:41px;max-width:52ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:26px;max-width:98ch;line-height:1.3}
.scale{flex:1 1 auto;position:relative;padding-top:34px}
.axis{position:absolute;left:0;right:0;top:46px;height:10px;border-radius:5px;
 background:linear-gradient(90deg,var(--green) 0%,#9FC9B0 28%,var(--amber) 56%,
 var(--brick) 92%)}
.cap{position:absolute;top:8px;font-size:12px;font-weight:700;letter-spacing:.11em;
 text-transform:uppercase}
.cap.l{left:0;color:var(--green)}
.cap.r{right:0;color:var(--brick-d);text-align:right}
.mk{position:absolute;top:34px;width:246px;margin-left:-6px}
.mk .dot{width:26px;height:26px;border-radius:50%;background:#fff;border:5px solid var(--grey);
 position:relative;z-index:2}
.mk.ok .dot{border-color:var(--green)}
.mk.mid .dot{border-color:var(--amber)}
.mk.no .dot{border-color:var(--brick)}
.mk .cy{font-size:20px;font-weight:700;color:var(--ink);margin-top:14px;line-height:1.2}
.mk .nt{font-size:15px;color:var(--ink-2);margin-top:7px;line-height:1.33}
.note{position:absolute;left:0;right:0;bottom:142px;font-size:15.5px;
 color:var(--ink-2);line-height:1.4;border-top:1px solid var(--hair);
 padding-top:14px}
.note b{color:var(--ink)}
.who{position:absolute;left:0;right:0;bottom:0;display:flex;gap:18px}
.wh{flex:1 1 0;background:var(--surface);border:1px solid var(--hair);
 border-radius:13px;padding:16px 18px;font-size:14.5px;color:var(--ink-2);
 line-height:1.33}
.wh span{display:block;font-size:11px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--brick);margin-bottom:4px}
.band{margin-top:14px;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:13px 18px;
 font-size:16px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">Языковой год по городам</div>'
        + '<h1>Одна шкала вместо рейтинга, <i>и она про слух</i></h1>'
        + '<div class="sub">Программы в языковых группах устроены похоже. '
          'Различается то, что начинается за воротами кампуса</div>'
        + '<div class="scale">'
        + '<div class="cap l">Улица помогает</div>'
        + '<div class="cap r">Улица на своём</div>'
        + '<div class="axis"></div>' + marks
        + '<div class="note"><b>Шкала — про фоновую речь,</b> ту, что звучит вокруг весь год. Лично с вами почти везде заговорят на норме</div>'
        + '<div class="who">' + who + "</div></div>"
        + '<div class="band"><b>Язык набирается вокруг занятия,</b> а не на нём — '
          'поэтому город решает больше, чем выбор между двумя вузами в нём</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">распределение речевых групп и практика '
          'Kitai School</span>'
        + '<span class="lb">Чего здесь нет</span>'
        + '<span class="vl">названий вузов и сумм</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: четыре пояса ─────────────
TONE = ["ok", "mid", "warm", "no"]
belts = ""
for i, (where, cities, street, meaning) in enumerate(ZONES):
    belts += ('<div class="bl ' + TONE[i] + '">'
              '<div class="bw">' + where + "</div>"
              '<div class="bc">' + cities + "</div>"
              '<div class="bs">' + street + "</div>"
              '<div class="bm">' + meaning + "</div></div>")
assert belts.count('class="bl ') == 4

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:12px}
h1{font-size:29px;max-width:44ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 296px}
.tip b{color:var(--ink)}
.belts{flex:0 0 auto;display:flex;flex-direction:column;gap:7px}
.bl{display:flex;align-items:center;gap:16px;border-radius:12px;padding:10px 18px;
 border:1px solid var(--hair);background:var(--surface)}
.bl.ok{background:var(--green-soft);border-color:#BFDCCB}
.bl.mid{background:#FBF7EF;border-color:#E6D9C2}
.bl.warm{background:var(--amber-soft);border-color:#E8CFA4}
.bl.no{background:var(--brick-soft);border-color:#E7C6D1}
.bw{flex:0 0 170px;font-size:16px;font-weight:700;color:var(--ink)}
.bl.ok .bw{color:var(--green)}
.bl.no .bw{color:var(--brick-d)}
.bc{flex:0 0 220px;font-family:'Cormorant Garamond',serif;font-size:22px;
 font-weight:600;color:var(--ink);line-height:1.15}
.bs{flex:1 1 auto;font-size:14.5px;color:var(--ink-2);line-height:1.33}
.bm{flex:0 0 250px;font-size:14.5px;font-weight:600;color:var(--ink);line-height:1.33;
 border-left:1px solid var(--hair);padding-left:16px}
.bl.no .bm{color:var(--brick-d)}
.tail{font-size:15px;color:var(--ink-2);margin-top:11px;line-height:1.38}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Четыре пояса</div>'
       + '<h1>Что звучит на улице <i>и чем это обернётся</i></h1></div>'
       + '<div class="tip"><b>Деление грубое.</b> Внутри каждого пояса картина '
         'пёстрая, но для выбора города этого хватает</div></div>'
       + '<div class="belts">' + belts + "</div>"
       + '<div class="tail"><b>С вами лично почти везде заговорят на норме.</b> '
         'Разница в фоновой речи — той, что звучит вокруг и которую вы слушаете '
         'краем уха весь год</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">распределение речевых групп по стране</span>'
       + '<span class="lb">Чего здесь нет</span>'
       + '<span class="vl">названий вузов, программ и сумм</span>'
       + "</div></div></body></html>")

open(S + "gr-hero.html", "w", encoding="utf-8").write(hero)
open(S + "gr-info.html", "w", encoding="utf-8").write(fig)
print("готово: gr-hero.html, gr-info.html")
