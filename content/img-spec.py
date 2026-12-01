# -*- coding: utf-8 -*-
# Картинки к статье «Гранты по специальностям в Китае»
# Обложка     — шесть запросов слева и один общий ответ справа
# Инфографика — четыре шкалы: что направление меняет, а что нет
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from spec import FIELDS, FACTORS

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

# ───────────── обложка: шесть запросов и один ответ ─────────────
ASKS = ["грант на стоматологию", "грант на дизайн",
        "грант на экономику", "грант на спорт",
        "грант на традиционную медицину", "грант на энергетические материалы"]
assert len(ASKS) == len(FIELDS) == 6

chips = "".join('<div class="ask">«%s»</div>' % a for a in ASKS)
assert chips.count('class="ask"') == 6

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:39px;max-width:52ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:18px;max-width:98ch;line-height:1.3}
.row{flex:1 1 auto;display:flex;align-items:stretch;gap:30px}
.left{flex:1 1 0;display:flex;flex-direction:column;justify-content:space-between}
.cap{font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
 color:var(--taupe);margin-bottom:2px}
.ask{background:var(--surface);border:1px solid var(--hair);border-radius:11px;
 padding:11px 15px;font-size:16px;color:var(--ink-2);line-height:1.2}
.arrow{flex:0 0 46px;align-self:center;text-align:center;font-size:38px;
 color:var(--brick);font-weight:700}
.right{flex:0 0 408px;display:flex;flex-direction:column;justify-content:center;
 background:var(--brick-soft);border:1px solid var(--brick);border-radius:16px;
 padding:24px 26px}
.right .cap{color:var(--brick)}
.ans{font-family:'Cormorant Garamond',serif;font-size:32px;font-weight:600;
 line-height:1.14;color:var(--brick-d)}
.ans b{display:block;font-family:'Inter',sans-serif;font-size:15px;font-weight:600;
 color:var(--ink-2);margin-top:14px;line-height:1.35}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">Гранты и специальность</div>'
        + '<h1>Шесть разных запросов, <i>один и тот же ответ</i></h1>'
        + '<div class="sub">У стипендии другая единица измерения: не направление, '
          'а ступень обучения и вуз, который участвует в программе</div>'
        + '<div class="row">'
        + '<div class="left"><div class="cap">Так спрашивают</div>' + chips + "</div>"
        + '<div class="arrow">&rarr;</div>'
        + '<div class="right"><div class="cap">Как устроено</div>'
          '<div class="ans">Грант дают на ступень в конкретном вузе'
          '<b>Специальность — строка внутри набора. Она меняет язык программы, '
          'список вузов и конкурс, но не то, кому дают деньги</b></div></div>'
        + "</div>"
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">правила набора вузов и условия стипендий</span>'
        + '<span class="lb">Чего здесь нет</span>'
        + '<span class="vl">перечней институтов и рейтингов</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: четыре шкалы ─────────────
# насколько специальность влияет: доля заполнения и подпись
SCALE = [
    (FACTORS[1][0], 92, "сильно"),
    (FACTORS[0][0], 78, "сильно"),
    (FACTORS[2][0], 46, "заметно"),
    ("Кому и на какую ступень дают грант", 0, "не меняет"),
]
assert len(SCALE) == 4 and SCALE[-1][1] == 0

bars = ""
for name, pct, note in SCALE:
    cls = " zero" if pct == 0 else ""
    bars += ('<div class="sc' + cls + '">'
             '<div class="nm">' + name + "</div>"
             '<div class="track"><div class="fill" style="width:' + str(pct)
             + '%"></div></div>'
             '<div class="nt">' + note + "</div></div>")
assert bars.count('class="sc') == 4 and bars.count(" zero") == 1

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:16px}
h1{font-size:29px;max-width:46ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 310px}
.tip b{color:var(--ink)}
.sc{display:flex;align-items:center;gap:20px;padding:24px 0;
 border-bottom:1px solid var(--hair)}
.sc:first-of-type{border-top:1px solid var(--hair)}
.nm{flex:0 0 360px;font-size:17px;font-weight:700;color:var(--ink);line-height:1.22}
.sc.zero .nm{color:var(--ink-2)}
.track{flex:1 1 auto;height:22px;border-radius:6px;background:var(--grey-soft);
 border:1px solid var(--hair);overflow:hidden}
.fill{height:100%;background:var(--brick-soft);border-right:3px solid var(--brick)}
.sc.zero .fill{border-right:none}
.nt{flex:0 0 118px;text-align:right;font-size:14.5px;font-weight:700;
 color:var(--brick-d);text-transform:uppercase;letter-spacing:.05em}
.sc.zero .nt{color:var(--grey)}
.tail{font-size:15.5px;color:var(--ink-2);margin-top:auto;padding-top:10px;line-height:1.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Четыре шкалы</div>'
       + '<h1>Что направление меняет, <i>а что не меняет вовсе</i></h1></div>'
       + '<div class="tip"><b>Нижняя шкала пустая.</b> Деньги зависят от ступени '
         'и вуза, а не от того, что написано в графе «специальность»</div></div>'
       + bars
       + '<div class="tail"><b>Проверять стоит сверху вниз:</b> язык программы '
         'и перечень вузов выясняются за вечер, а решают больше всего</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">правила набора и практика сопровождения</span>'
       + '<span class="lb">Важно</span>'
       + '<span class="vl">условия пересматривают — проверяйте в год подачи</span>'
       + "</div></div></body></html>")

open(S + "spc-hero.html", "w", encoding="utf-8").write(hero)
open(S + "spc-info.html", "w", encoding="utf-8").write(fig)
print("готово: spc-hero.html, spc-info.html")
