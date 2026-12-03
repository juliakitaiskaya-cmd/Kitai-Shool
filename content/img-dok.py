# -*- coding: utf-8 -*-
# Картинки к статье «Документы на языковой год в Китае»
# Обложка     — две стопки бумаг: высокая «на ступень», низкая «на языковой год»
# Инфографика — чек-лист: четыре строки зачёркнуты, две отмечены
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from dok import PACK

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

# ───────────── обложка: две стопки ─────────────
PILES = [
    ("tall", "На ступень", 6, "шесть позиций",
     "аттестат с оценками, подтверждение языка, мотивационное письмо, "
     "рекомендации, заверение, план обучения",
     "Что это", "всё, чем доказывают подготовку кандидата"),
    ("short", "На языковой год", 2, "две позиции",
     "документ об образовании и заверение по требованиям вуза — всё остальное "
     "из левой колонки не спрашивают",
     "Что это", "всё, что доказывает подготовку, отпадает"),
]
assert len(PILES) == 2 and PILES[0][2] - PILES[1][2] == 4

piles = ""
for kind, title, n, count, note, lb, vl in PILES:
    sheets = "".join('<span class="sh s%d"></span>' % i for i in range(n))
    piles += ('<div class="pile ' + kind + '">'
              '<div class="stack">' + sheets + "</div>"
              '<div class="pt">' + title + "</div>"
              '<div class="pc">' + count + "</div>"
              '<div class="pn">' + note + "</div>"
              '<div class="pr"><span>' + lb + "</span>" + vl + "</div>"
              "</div>")
assert piles.count('class="pile ') == 2 and piles.count('class="sh ') == 8

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:41px;max-width:52ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:16px;max-width:98ch;line-height:1.3}
.row{flex:1 1 auto;display:flex;gap:26px;align-items:stretch}
.pile{flex:1 1 0;background:var(--surface);border:1px solid var(--hair);border-radius:16px;
 padding:16px 24px 17px;display:flex;flex-direction:column}
.pile.tall{border-color:var(--brick)}
.pile.short{border-color:var(--green);background:var(--green-soft)}
.stack{height:164px;display:flex;flex-direction:column-reverse;justify-content:flex-start;
 gap:5px;align-items:flex-start}
.sh{display:block;height:22px;border-radius:3px;border:1px solid var(--hair);
 background:#fff;box-shadow:0 1px 0 rgba(44,36,32,.06);position:relative}
.sh:after{content:"";position:absolute;left:12px;right:16px;top:9px;height:3px;
 border-radius:2px;background:var(--hair)}
.pile.tall .sh{border-color:#E0B9C5}
.pile.tall .sh:after{background:#E7C6D1}
.pile.short .sh{border-color:#A8CFBA}
.pile.short .sh:after{background:#BFDCCB}
.sh.s0{width:252px;margin-left:0}
.sh.s1{width:240px;margin-left:7px}
.sh.s2{width:256px;margin-left:2px}
.sh.s3{width:244px;margin-left:9px}
.sh.s4{width:258px;margin-left:4px}
.sh.s5{width:238px;margin-left:11px}
.pt{font-size:25px;font-weight:700;color:var(--ink);line-height:1.1;margin-top:6px}
.pc{font-family:'Cormorant Garamond',serif;font-size:30px;font-weight:600;margin-top:4px;
 line-height:1}
.pile.tall .pc{color:var(--brick-d)}
.pile.short .pc{color:var(--green)}
.pn{font-size:15px;color:var(--ink-2);margin-top:11px;line-height:1.35}
.pr{margin-top:auto;padding-top:11px;border-top:1px solid var(--hair);
 font-size:14.5px;color:var(--ink);line-height:1.3}
.pile.short .pr{border-top-color:#BFDCCB}
.pile.tall .pr{border-top-color:#E7C6D1}
.pr span{display:block;font-size:11px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--taupe);margin-bottom:3px}
.band{margin-top:16px;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:13px 18px;
 font-size:16px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">Документы на языковой год</div>'
        + '<h1>Две стопки на одну поездку, <i>и вторая вдвое тоньше</i></h1>'
        + '<div class="sub">Большинство списков в сети написаны про поступление '
          'на ступень. С таким списком половина работы делается зря</div>'
        + '<div class="row">' + piles + "</div>"
        + '<div class="band"><b>Отпадает ровно то,</b> чем доказывают подготовку '
          'кандидата: на языковую программу конкурса подготовки нет</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">условия приёма вузов и практика сопровождения</span>'
        + '<span class="lb">Проверяйте</span>'
        + '<span class="vl">на странице приёма своей программы</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: чек-лист ─────────────
rows = ""
for name, step, lang in PACK:
    off = ("не требу" in lang) or ("не просят" in lang)
    cls = "off" if off else "keep"
    rows += ('<div class="cl ' + cls + '">'
             '<span class="box"></span>'
             '<span class="nm">' + name + "</span>"
             '<span class="vl">' + lang + "</span></div>")
assert rows.count('class="cl ') == 6 and rows.count("cl off") == 4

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
.list{flex:0 0 auto;background:var(--surface);border:1px solid var(--hair);
 border-radius:14px;overflow:hidden}
.cl{display:flex;align-items:center;gap:15px;padding:17px 20px;
 border-top:1px solid var(--hair)}
.cl:first-child{border-top:none}
.cl.keep{background:var(--green-soft)}
.box{width:21px;height:21px;border-radius:6px;flex:0 0 auto;position:relative;
 border:2.5px solid var(--grey)}
.cl.keep .box{border-color:var(--green);background:var(--green)}
.cl.keep .box:after{content:"";position:absolute;left:5px;top:2px;width:6px;height:11px;
 border:solid #fff;border-width:0 2.5px 2.5px 0;transform:rotate(42deg)}
.cl.off .box{border-color:var(--brick);background:var(--brick-soft)}
.cl.off .box:after{content:"";position:absolute;left:2px;top:7px;width:12px;height:3px;
 background:var(--brick);border-radius:2px}
.nm{flex:0 0 330px;font-size:17px;font-weight:700;color:var(--ink);position:relative}
.cl.off .nm{color:var(--grey);text-decoration:line-through;
 text-decoration-color:var(--brick);text-decoration-thickness:2.5px}
.vl{font-size:15.5px;color:var(--ink-2)}
.cl.keep .vl{color:var(--ink)}
.tail{font-size:15px;color:var(--ink-2);margin-top:14px;line-height:1.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Чек-лист</div>'
       + '<h1>Шесть позиций списка, <i>и четыре из них вычеркнуты</i></h1></div>'
       + '<div class="tip"><b>Правая колонка — про обычную программу.</b> '
         'Если в анкете вашего вуза стоит лишняя графа, права анкета</div></div>'
       + '<div class="list">' + rows + "</div>"
       + '<div class="tail"><b>Вычеркнуто ровно то, по чему выбирают между '
         'кандидатами.</b> Осталось то, что касается не вашей подготовки, '
         'а вашего пребывания в стране</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">условия приёма вузов и практика Kitai School</span>'
       + '<span class="lb">Чего здесь нет</span>'
       + '<span class="vl">разбора медицинской формы и заверения</span>'
       + "</div></div></body></html>")

open(S + "dk-hero.html", "w", encoding="utf-8").write(hero)
open(S + "dk-info.html", "w", encoding="utf-8").write(fig)
print("готово: dk-hero.html, dk-info.html")
