# -*- coding: utf-8 -*-
# Картинки к статье «Курсы английского языка в Китае»
# Обложка     — два билета со штампами «среда включена» и «среда не включена»
# Инфографика — матрица совпадений: четыре признака по двум столбцам
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from angl import MATRIX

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

# ───────────── обложка: два билета ─────────────
TICKETS = [
    ("Китай", "китайский", "Среда включена", "ok",
     "язык страны звучит за воротами кампуса каждый день",
     [("Практика", "весь день, включая магазин и поликлинику"),
      ("Этот формат", "существует только там, куда вы едете"),
      ("В итоге", "язык страны, в которой вы прожили год")]),
    ("Китай", "английский", "Среда не включена", "no",
     "вне аудитории вокруг вас по-прежнему китайский",
     [("Практика", "только часы занятий, остальное — быт на чужом языке"),
      ("Этот формат", "доступен и дома, причём дешевле и удобнее"),
      ("В итоге", "язык, который вы могли учить не уезжая")]),
]
assert len(TICKETS) == 2 and sum(t[3] == "ok" for t in TICKETS) == 1
assert all(len(t[5]) == 3 for t in TICKETS)

tickets = ""
for dest, lang, stamp, kind, note, pairs in TICKETS:
    rows_html = "".join('<div class="row"><span>' + lb + "</span>" + vl + "</div>"
                        for lb, vl in pairs)
    tickets += ('<div class="tk ' + kind + '">'
                '<div class="stub"><span>Рейс</span>' + dest + "</div>"
                '<div class="body">'
                '<div class="lang">' + lang + "</div>"
                '<div class="stamp">' + stamp + "</div>"
                '<div class="note">' + note + "</div>"
                '<div class="rows">' + rows_html + "</div>"
                "</div></div>")
assert tickets.count('class="tk ') == 2 and tickets.count('class="row"') == 6

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:41px;max-width:52ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:18px;max-width:98ch;line-height:1.3}
.row2{flex:1 1 auto;display:flex;gap:26px;align-items:stretch}
.tk{flex:1 1 0;display:flex;background:var(--surface);border:1px solid var(--hair);
 border-radius:16px;overflow:hidden;position:relative}
.tk.ok{border-color:var(--green)}
.tk.no{border-color:var(--brick)}
.stub{flex:0 0 112px;display:flex;flex-direction:column;justify-content:center;
 align-items:center;gap:6px;font-family:'Cormorant Garamond',serif;font-size:30px;
 font-weight:600;color:var(--ink);border-right:2px dashed var(--hair);
 background:var(--grey-soft)}
.tk.ok .stub{background:var(--green-soft);border-right-color:#BFDCCB}
.tk.no .stub{background:var(--brick-soft);border-right-color:#E7C6D1}
.stub span{font-family:'Inter',sans-serif;font-size:10.5px;font-weight:700;
 letter-spacing:.14em;text-transform:uppercase;color:var(--taupe)}
.body{flex:1 1 auto;padding:18px 22px 18px 24px;display:flex;flex-direction:column}
.lang{font-size:27px;font-weight:700;color:var(--ink);line-height:1.1}
.stamp{align-self:flex-start;margin-top:12px;padding:7px 14px;border-radius:7px;
 font-size:16px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;
 transform:rotate(-3deg)}
.tk.ok .stamp{color:var(--green);border:3px solid var(--green);background:var(--green-soft)}
.tk.no .stamp{color:var(--brick-d);border:3px solid var(--brick);background:var(--brick-soft)}
.note{font-size:16.5px;color:var(--ink-2);margin-top:14px;line-height:1.38}
.rows{margin-top:auto}
.row{border-top:1px solid var(--hair);padding-top:10px;margin-top:10px;
 font-size:14.5px;color:var(--ink);line-height:1.3}
.row span{display:block;font-size:11px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--taupe);margin-bottom:3px}
.band{margin-top:16px;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:13px 18px;
 font-size:16px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">Английский в Китае</div>'
        + '<h1>Два билета в одну страну, <i>и среда только в одном</i></h1>'
        + '<div class="sub">Поездка выглядит одинаково: тот же кампус, то же '
          'общежитие. Отличается то, что происходит за воротами</div>'
        + '<div class="row2">' + tickets + "</div>"
        + '<div class="band"><b>Языковых курсов английского для приезжих</b> '
          'в Китае, как правило, нет — а то, что есть, решает другую задачу</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">устройство программ для иностранцев и языковая '
          'обстановка в стране</span>'
        + '<span class="lb">Чего здесь нет</span>'
        + '<span class="vl">названий школ и сумм</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: матрица совпадений ─────────────
MARK = {"да": ("yes", "есть"), "нет": ("no", "нет"),
        "наполовину": ("half", "наполовину")}

rows = ""
for feat, a, b in MATRIX:
    ca, ta = MARK[a]
    cb, tb = MARK[b]
    rows += ('<div class="mr">'
             '<div class="mf">' + feat + "</div>"
             '<div class="mc ' + ca + '"><i></i>' + ta + "</div>"
             '<div class="mc ' + cb + '"><i></i>' + tb + "</div></div>")
assert rows.count('class="mr"') == 4 and rows.count('class="mc half"') == 1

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
.mx{flex:0 0 auto;background:var(--surface);border:1px solid var(--hair);
 border-radius:14px;overflow:hidden}
.mh,.mr{display:flex;align-items:stretch}
.mh{background:var(--cream-2);border-bottom:1px solid var(--hair)}
.mh div{padding:11px 18px;font-size:13px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--taupe)}
.mh .h1c{flex:1 1 auto}
.mh .h2c,.mh .h3c{flex:0 0 232px;text-align:center}
.mh .h2c{color:var(--green)}
.mh .h3c{color:var(--brick-d)}
.mr{border-top:1px solid var(--hair)}
.mr:first-child{border-top:none}
.mf{flex:1 1 auto;padding:15px 18px;font-size:17.5px;color:var(--ink);font-weight:600;
 display:flex;align-items:center}
.mc{flex:0 0 232px;padding:15px 10px;font-size:16.5px;font-weight:700;
 display:flex;align-items:center;justify-content:center;gap:9px;
 border-left:1px solid var(--hair)}
.mc i{width:20px;height:20px;border-radius:50%;flex:0 0 auto;display:block;
 position:relative}
.mc.yes{color:var(--green);background:var(--green-soft)}
.mc.yes i{background:var(--green)}
.mc.yes i:after{content:"";position:absolute;left:6px;top:4px;width:6px;height:10px;
 border:solid #fff;border-width:0 2.5px 2.5px 0;transform:rotate(42deg)}
.mc.no{color:var(--brick-d);background:var(--brick-soft)}
.mc.no i{background:var(--brick)}
.mc.no i:after{content:"";position:absolute;left:4px;top:8.5px;width:12px;height:3px;
 background:#fff;border-radius:2px}
.mc.half{color:var(--amber);background:var(--amber-soft)}
.mc.half i{background:linear-gradient(90deg,var(--amber) 0 50%,#fff 50% 100%);
 box-shadow:inset 0 0 0 2px var(--amber)}
.tail{font-size:15px;color:var(--ink-2);margin-top:14px;line-height:1.4}
.gate{display:flex;align-items:center;gap:14px;background:var(--brick-soft);
 border:1px solid var(--brick);border-radius:11px;padding:11px 16px;margin-top:14px}
.gate .gl{font-size:11.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;
 color:var(--brick-d);flex:0 0 auto}
.gate .gv{font-size:15.5px;color:var(--ink);font-weight:600}
.gate .gb{flex:1 1 auto;height:6px;border-radius:3px;background:var(--brick);opacity:.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Матрица совпадений</div>'
       + '<h1>Четыре признака поездки за языком, <i>и чего нет</i></h1></div>'
       + '<div class="tip"><b>Строки — не про качество занятий.</b> Преподают '
         'в Китае хорошо; вопрос в том, что начинается после занятия</div></div>'
       + '<div class="mx"><div class="mh"><div class="h1c">Признак</div>'
         '<div class="h2c">Китайский в Китае</div>'
         '<div class="h3c">Английский в Китае</div></div>' + rows + "</div>"
       + '<div class="tail"><b>Из четырёх признаков китайскому достаются все,</b> '
         'а английскому — один, да и тот наполовину: преподаватель есть, '
         'но такой же есть и дома</div>'
       + '<div class="gate"><span class="gl">Что это значит</span>'
         '<span class="gv">язык набирают там, где он звучит за окном</span>'
         '<span class="gb"></span>'
         '<span class="gl">а не только в аудитории</span></div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">языковая обстановка в стране и практика Kitai School</span>'
       + '<span class="lb">Чего здесь нет</span>'
       + '<span class="vl">названий школ, программ и сумм</span>'
       + "</div></div></body></html>")

open(S + "an-hero.html", "w", encoding="utf-8").write(hero)
open(S + "an-info.html", "w", encoding="utf-8").write(fig)
print("готово: an-hero.html, an-info.html")
