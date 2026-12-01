# -*- coding: utf-8 -*-
# Картинки к статье «Языковой год в Китае»
# Обложка     — развилка: стена против маршрута через экзамен и подачу
# Инфографика — четыре пары «старт — финиш» за один год
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from yazgod2 import LEVELS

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

# ───────────── обложка: развилка ─────────────
WAY_BAD = ["Отучиться год", "Ждать перевода", "Упереться в стену"]
WAY_OK = ["Узнать порог программы до отъезда",
          "Сдать экзамен к середине года",
          "Подать заявку в тот же набор",
          "Поступить на бакалавриат"]
assert len(WAY_BAD) == 3 and len(WAY_OK) == 4

bad = "".join('<div class="st">' + x + "</div>" for x in WAY_BAD)
ok = "".join('<div class="st ok">' + x + "</div>" for x in WAY_OK)

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:38px;max-width:56ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:16px;max-width:98ch;line-height:1.3}
.row{flex:1 1 auto;display:flex;gap:26px;align-items:stretch}
.col{flex:1 1 0;display:flex;flex-direction:column}
.cap{font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
 color:var(--taupe);margin-bottom:10px}
.col.good .cap{color:var(--brick)}
.st{background:var(--surface);border:1px solid var(--hair);border-radius:11px;
 padding:25px 16px;font-size:16px;color:var(--ink-2);line-height:1.2;margin-bottom:17px;
 position:relative}
.st:after{content:"";position:absolute;left:28px;bottom:-17px;width:2px;height:17px;
 background:var(--hair)}
.st:last-child:after{display:none}
.col.good .st{border-color:var(--brick);color:var(--ink);font-weight:600}
.col.good .st:after{background:var(--brick)}
.col.good .st:last-child{background:var(--brick-soft);color:var(--brick-d)}
.wall{margin-top:0;border:2px dashed var(--grey);border-radius:11px;padding:13px 15px;
 font-size:15.5px;color:var(--grey);font-weight:600;line-height:1.25;
 background:repeating-linear-gradient(45deg,transparent,transparent 7px,
 rgba(154,146,137,.09) 7px,rgba(154,146,137,.09) 14px)}
.band{margin-top:14px;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:12px 18px;
 font-size:15.5px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">После языкового года</div>'
        + '<h1>Год не переводит на бакалавриат, <i>переводит заявка</i></h1>'
        + '<div class="sub">Языковая программа и бакалавриат — два разных набора. '
          'Разница между двумя дорогами в том, когда вы об этом узнали</div>'
        + '<div class="row">'
        + '<div class="col"><div class="cap">Как думают</div>' + bad
        + '<div class="wall">Перевода нет: курсы к приёмной комиссии '
          'отношения не имеют</div></div>'
        + '<div class="col good"><div class="cap">Как работает</div>' + ok + "</div>"
        + "</div>"
        + '<div class="band"><b>Порог программы выясняют до отъезда</b>, а экзамен '
          'сдают к середине года — тогда документы уходят в тот же набор</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">условия приёма и наша практика сопровождения</span>'
        + '<span class="lb">Чего здесь нет</span>'
        + '<span class="vl">перечней вузов и сроков подачи</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: старт → финиш ─────────────
rows = ""
for i, (start, finish, note) in enumerate(LEVELS):
    cls = " zero" if start == "С нуля" else ""
    rows += ('<div class="pr' + cls + '">'
             '<div class="from">' + start + "</div>"
             '<div class="arr">&rarr;</div>'
             '<div class="to">' + finish + "</div>"
             '<div class="nt">' + note + "</div></div>")
assert rows.count('class="pr') == 4 and rows.count(" zero") == 1

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:14px}
h1{font-size:29px;max-width:46ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 300px}
.tip b{color:var(--ink)}
.pr{display:flex;align-items:center;gap:18px;padding:19px 0;
 border-bottom:1px solid var(--hair)}
.pr:first-of-type{border-top:1px solid var(--hair)}
.from{flex:0 0 190px;font-size:17px;font-weight:700;color:var(--ink-2)}
.arr{flex:0 0 34px;text-align:center;font-size:22px;color:var(--brick)}
.to{flex:0 0 310px;font-size:18px;font-weight:700;color:var(--brick-d);line-height:1.2}
.nt{flex:1 1 auto;font-size:14.5px;color:var(--ink-2);line-height:1.3}
.pr.zero{background:linear-gradient(90deg,rgba(164,30,58,.05),rgba(164,30,58,0))}
.tail{font-size:15.5px;color:var(--ink-2);margin-top:auto;padding-top:10px;line-height:1.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Один год, разные итоги</div>'
       + '<h1>Результат решает старт, <i>а не страна</i></h1></div>'
       + '<div class="tip"><b>Это типичная картина, а не обещание.</b> Многое решают '
         'нагрузка и то, говорите ли вы вне аудитории</div></div>'
       + rows
       + '<div class="tail"><b>До порога бакалавриата с нуля за год не доходят:</b> '
         'отсюда остаётся ещё одна ступень</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">наши разборы сроков обучения и практика школы</span>'
       + '<span class="lb">Важно</span>'
       + '<span class="vl">ориентиры зависят от нагрузки и регулярности</span>'
       + "</div></div></body></html>")

open(S + "yg2-hero.html", "w", encoding="utf-8").write(hero)
open(S + "yg2-info.html", "w", encoding="utf-8").write(fig)
print("готово: yg2-hero.html, yg2-info.html")
