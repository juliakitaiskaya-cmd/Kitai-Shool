# -*- coding: utf-8 -*-
# Картинки к статье «Грант на учёбу в Китае после 9 класса»
# Обложка     — пять ступеней: у четырёх графа гранта закрыта, у пятой окно
# Инфографика — три карточки: грант, скидка и квота на одни вопросы
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from grant9 import STAGES, WORDS, AGE_LANG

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

# ───────────── обложка: пять ступеней, одно открытое окно ─────────────
SHORT = {"Старшие классы школы": "решает провинция",
         "Среднее профучилище": "для местных учащихся",
         "Колледж": "платит семья",
         "Бакалавриат": "с 18 лет и с аттестатом",
         "Языковая программа": "с %d лет" % AGE_LANG}

rows = ""
for name, payer, grant in STAGES:
    if grant == "нет":
        cls, mark, note = " shut", "✕", "гранта нет"
    elif grant.startswith("да"):
        cls, mark, note = " open", "✓", "открыто с %d лет" % AGE_LANG
    else:
        cls, mark, note = " later", "—", "позже: 18 лет и аттестат"
    rows += ('<div class="st' + cls + '">'
             '<div class="mk">' + mark + "</div>"
             '<div class="nm">' + name + "</div>"
             '<div class="py"><span>Кто платит</span>' + payer + "</div>"
             '<div class="nt">' + note + "</div></div>")
assert rows.count('class="st') == 5
assert rows.count(" shut") == 3 and rows.count(" open") == 1

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:39px;max-width:54ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:16px;max-width:98ch;line-height:1.3}
.row{flex:0 0 auto;display:flex;align-items:stretch;gap:14px;padding-bottom:4px}
.st{flex:1 1 0;height:268px;background:var(--surface);border:1px solid var(--hair);
 border-radius:14px;padding:18px 16px;display:flex;flex-direction:column;align-items:flex-start}
.st.shut{background:var(--grey-soft);border-color:var(--hair)}
.st.open{background:var(--brick-soft);border-color:var(--brick);
 box-shadow:inset 0 4px 0 var(--brick)}
.mk{font-size:26px;line-height:1;font-weight:700;color:var(--grey);margin-bottom:12px}
.st.open .mk{color:var(--brick-d)}
.st.later .mk{color:var(--taupe)}
.nm{font-size:19px;font-weight:700;color:var(--ink);line-height:1.2}
.st.shut .nm{color:var(--ink-2)}
.st.open .nm{color:var(--brick-d)}
.sb{font-size:14px;color:var(--ink-2);margin-top:6px;line-height:1.3}
.py{margin-top:14px;padding-top:12px;border-top:1px solid var(--hair);
 font-size:14px;color:var(--ink);line-height:1.32}
.py span{display:block;font-size:11px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--taupe);margin-bottom:3px}
.st.open .py{border-top-color:#E9C9D3}
.nt{font-size:13.5px;font-weight:700;color:var(--grey);margin-top:auto;
 letter-spacing:.04em;text-transform:uppercase}
.st.open .nt{color:var(--brick)}
.st.later .nt{color:var(--taupe)}
.band{margin-top:auto;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:13px 18px;
 font-size:16px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">После девятого класса</div>'
        + '<h1>Четыре ступени закрыты, <i>открыта одна</i></h1>'
        + '<div class="sub">Гранта на колледж и школу не существует: '
          'государственные деньги для иностранцев идут на высшее образование. '
          'До совершеннолетия открыт только язык</div>'
        + '<div class="row">' + rows + "</div>"
        + '<div class="band"><b>Отказ здесь формальный, а не конкурсный:</b> '
          'заявку не рассматривают вовсе, потому что ступень не подходит '
          'под условия программы</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">условия стипендий и порядок приёма иностранных учащихся</span>'
        + '<span class="lb">Чего здесь нет</span>'
        + '<span class="vl">названий учреждений и сумм</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: три карточки ─────────────
QS = ["Кто даёт", "Что именно даёт", "Кому"]
cards = ""
for i, (name, who, what, whom) in enumerate(WORDS):
    cls = " main" if i == 0 else ""
    vals = [who, what, whom]
    body = "".join('<div class="qa"><div class="q">' + QS[j] + "</div>"
                   '<div class="a">' + vals[j] + "</div></div>"
                   for j in range(3))
    cards += ('<div class="cd' + cls + '"><div class="ttl">' + name + "</div>"
              + body + "</div>")
assert cards.count('class="cd') == 3 and cards.count(" main") == 1

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:14px}
h1{font-size:29px;max-width:48ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 300px}
.tip b{color:var(--ink)}
.row{flex:0 0 auto;display:flex;gap:18px;align-items:stretch}
.cd{flex:1 1 0;height:272px;background:var(--surface);border:1px solid var(--hair);
 border-radius:14px;padding:16px 18px;display:flex;flex-direction:column}
.cd.main{border-color:var(--brick);box-shadow:inset 0 4px 0 var(--brick)}
.ttl{font-size:21px;font-weight:700;color:var(--ink);margin-bottom:12px}
.cd.main .ttl{color:var(--brick-d)}
.qa{padding:8px 0;border-top:1px solid var(--hair)}
.q{font-size:11.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
 color:var(--taupe);margin-bottom:3px}
.a{font-size:14.5px;color:var(--ink);line-height:1.32}
.tail{font-size:15.5px;color:var(--ink-2);margin-top:auto;line-height:1.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Три слова</div>'
       + '<h1>В объявлениях звучат одинаково, <i>а дают разное</i></h1></div>'
       + '<div class="tip"><b>Один вопрос разводит их все:</b> кто выдаёт деньги. '
         'Если то же учреждение, куда вы платите, — это скидка</div></div>'
       + '<div class="row">' + cards + "</div>"
       + '<div class="tail"><b>У гранта деньги приходят со стороны</b>, '
         'и учреждение в нём получатель наравне с вами. При скидке платите '
         'по-прежнему вы, просто меньше</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">практика Kitai School и разбор присланных объявлений</span>'
       + '<span class="lb">Чего здесь нет</span>'
       + '<span class="vl">названий школ и сумм</span>'
       + "</div></div></body></html>")

open(S + "gr9-hero.html", "w", encoding="utf-8").write(hero)
open(S + "gr9-info.html", "w", encoding="utf-8").write(fig)
print("готово: gr9-hero.html, gr9-info.html")
