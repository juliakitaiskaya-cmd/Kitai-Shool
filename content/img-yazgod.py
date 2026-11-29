# -*- coding: utf-8 -*-
# Картинки к переработке «Грант на языковой год в Китае»
# Обложка     — лестница порогов: пять направлений по возрастанию требований
# Инфографика — четыре полосы форматов, у первой ячейка выплат пустая
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from yazgod import LEVELS, FORMATS, MASTER_PAY, DOC_PAY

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

# ───────────── обложка: лестница порогов ─────────────
# ступени по возрастанию требований; высота столбика растёт слева направа
STEPS = [
    ("Четыре недели", "язык и культура", "порог ставит вуз", 100),
    ("Семестр", "языковое образование", "3-й уровень от 180", 140),
    ("Языковой год", "языковая стажировка", "3-й уровень от 210", 180),
    ("Языковой год", "языковое образование", "3-й уровень от 270", 222),
    ("Языковой год", "филология", "4-й уровень от 180", 256),
]
assert len(STEPS) == len(LEVELS) == 5
assert [s[3] for s in STEPS] == sorted(s[3] for s in STEPS), "лестница растёт"
PICK = 2  # самое доступное направление на языковой год

bars = ""
for i, (fmt, dirn, req, h) in enumerate(STEPS):
    cl = " pick" if i == PICK else ""
    bars += ('<div class="st' + cl + '">'
             '<div class="rq">' + req + "</div>"
             '<div class="bar" style="height:' + str(h) + 'px"></div>'
             '<div class="cap"><div class="fm">' + fmt + "</div>"
             '<div class="dr">' + dirn + "</div>"
             + ('<div class="pk">сюда подают, если не собираются '
                'преподавать</div>' if i == PICK else "")
             + "</div></div>")
assert bars.count('class="st') == 5 and bars.count("pick") == 1

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:38px;max-width:56ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:10px;max-width:98ch;line-height:1.3}
.row{flex:1 1 auto;display:flex;align-items:flex-end;gap:18px;padding-bottom:4px}
.st{flex:1 1 0;display:flex;flex-direction:column;align-items:flex-start;
 justify-content:flex-end;position:relative}
.rq{font-size:14.5px;font-weight:700;color:var(--ink);margin-bottom:6px;line-height:1.2}
.st.pick .rq{color:var(--brick-d)}
.bar{width:100%;border-radius:10px 10px 0 0;background:var(--grey-soft);
 border:1px solid var(--hair);border-bottom:none}
.st.pick .bar{background:var(--brick-soft);border-color:var(--brick);
 box-shadow:inset 0 3px 0 var(--brick)}
.cap{height:82px;padding-top:9px}
.fm{font-size:15px;font-weight:700;color:var(--ink);line-height:1.2}
.st.pick .fm{color:var(--brick-d)}
.dr{font-size:13px;color:var(--ink-2);margin-top:2px;line-height:1.25}
.pk{font-size:12.5px;color:var(--brick);font-weight:600;margin-top:5px;line-height:1.25}
.band{margin-top:10px;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:12px 18px;
 font-size:15.5px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">Гранты на язык</div>'
        + '<h1>Порог зависит от направления, <i>а не от длины программы</i></h1>'
        + '<div class="sub">Одна и та же стипендия: на языковую стажировку '
          'хватает третьего уровня от 210 баллов, будущим преподавателям '
          'нужно от 270</div>'
        + '<div class="row">' + bars + "</div>"
        + '<div class="band"><b>Гранты на языковой год есть</b> — их ищут '
          'в правительственной стипендии, а она даёт деньги на степень, '
          'а не на год занятий языком</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">методички приёмных комиссий на текущий учебный год</span>'
        + '<span class="lb">Важно</span>'
        + '<span class="vl">условия пересматривают — проверяйте в год подачи</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: четыре полосы форматов ─────────────
WIDTH = {"Четыре недели": 108, "Один семестр": 272, "Языковой год": 520,
         "Степень": 700}
rows = ""
for name, term, cover, pay in FORMATS:
    if name == "Степень":
        paytxt = ("%s и %s" % (format(MASTER_PAY, ",d").replace(",", "&nbsp;"),
                               format(DOC_PAY, ",d").replace(",", "&nbsp;")))
        cls = " ok"
    elif pay == 0:
        paytxt = "не платят"
        cls = " none"
    else:
        paytxt = format(pay, ",d").replace(",", "&nbsp;")
        cls = " ok"
    rows += ('<div class="fr">'
             '<div class="fl"><div class="fn">' + name + "</div>"
             '<div class="ft">' + term + "</div></div>"
             '<div class="fbwrap"><div class="fb' + cls + '" '
             'style="width:' + str(WIDTH[name]) + 'px"></div></div>'
             '<div class="fp' + cls + '">' + paytxt + "</div></div>")
assert rows.count('class="fr"') == 4
assert rows.count('class="fp none"') == 1 and rows.count('class="fp ok"') == 3

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:14px}
h1{font-size:29px;max-width:50ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 300px}
.tip b{color:var(--ink)}
.cols{display:flex;align-items:flex-end;gap:16px;font-size:12px;font-weight:700;
 letter-spacing:.1em;text-transform:uppercase;color:var(--taupe);
 padding-bottom:6px;border-bottom:1px solid var(--hair)}
.cols .c1{flex:0 0 196px}
.cols .c2{flex:1 1 auto}
.cols .c3{flex:0 0 200px;text-align:right}
.fr{display:flex;align-items:center;gap:16px;padding:15px 0;
 border-bottom:1px solid var(--hair)}
.fl{flex:0 0 196px}
.fn{font-size:17.5px;font-weight:700;color:var(--ink);line-height:1.2}
.ft{font-size:13px;color:var(--ink-2);margin-top:2px}
.fbwrap{flex:1 1 auto}
.fb{height:22px;max-width:100%;border-radius:5px;background:var(--grey-soft);border:1px solid var(--hair)}
.fb.ok{background:var(--brick-soft);border-color:var(--brick)}
.fb.none{background:repeating-linear-gradient(45deg,#fff,#fff 6px,var(--grey-soft) 6px,
 var(--grey-soft) 12px);border-color:var(--grey)}
.fp{flex:0 0 200px;text-align:right;font-size:17px;font-weight:700;color:var(--ink)}
.fp.ok{color:var(--brick-d)}
.fp.none{color:var(--grey);font-weight:600;font-size:15.5px;
 border:2px dashed var(--hair);border-radius:8px;padding:4px 0}
.tail{font-size:15.5px;color:var(--ink-2);margin-top:18px;line-height:1.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Четыре формата</div>'
       + '<h1>Деньги на жизнь платят всем, <i>кроме коротких программ</i></h1></div>'
       + '<div class="tip"><b>Длина полосы — срок программы.</b> Обучение, жильё '
         'и страховку покрывают на всех четырёх</div></div>'
       + '<div class="cols"><span class="c1">Формат и срок</span>'
         '<span class="c2">Длительность</span>'
         '<span class="c3">Юаней в месяц</span></div>'
       + rows
       + '<div class="tail"><b>Пунктирная ячейка у первой полосы</b> — это и есть '
         'разница между «бесплатно» и «частично оплачено»: еду и транспорт '
         'там оплачиваете вы</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">методички приёмных комиссий на текущий год</span>'
       + '<span class="lb">Важно</span>'
       + '<span class="vl">суммы пересматривают — проверяйте в год подачи</span>'
       + "</div></div></body></html>")

open(S + "yzg-hero.html", "w", encoding="utf-8").write(hero)
open(S + "yzg-info.html", "w", encoding="utf-8").write(fig)
print("готово: yzg-hero.html, yzg-info.html")
