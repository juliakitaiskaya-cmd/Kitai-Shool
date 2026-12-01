# -*- coding: utf-8 -*-
# Картинки к статье «Бесплатный языковой год в Китае»
# Обложка     — две строки поиска: неверный запрос перечёркнут, верный отмечен
# Инфографика — лестница из четырёх ступеней поиска
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from besplat import SEARCH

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

# ───────────── обложка: две строки поиска ─────────────
QUERIES = [
    ("no", "какие вузы дают бесплатный языковой год",
     "Так ищут почти все",
     "список устаревает за один набор, а решение о деньгах принимает "
     "не сам вуз",
     "Чем кончается", "месяц работы и ни одной поданной заявки"),
    ("ok", "кто может подать заявку за меня",
     "Так находят",
     "перечень программ у рекомендующей организации короткий, зато "
     "действующий прямо сейчас",
     "Чем кончается", "один разговор и понятный список того, что вам доступно"),
]
assert len(QUERIES) == 2 and sum(q[0] == "ok" for q in QUERIES) == 1

queries = ""
for kind, text, tag, note, lb, vl in QUERIES:
    queries += ('<div class="q ' + kind + '">'
                '<div class="qtag">' + tag + "</div>"
                '<div class="bar"><span class="ic"></span>'
                '<span class="txt">' + text + "</span></div>"
                '<div class="qn">' + note + "</div>"
                '<div class="qr"><span>' + lb + "</span>" + vl + "</div>"
                "</div>")
assert queries.count('class="q ') == 2

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:41px;max-width:52ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:18px;max-width:98ch;line-height:1.3}
.col{flex:1 1 auto;display:flex;flex-direction:column;gap:18px}
.q{flex:1 1 0;background:var(--surface);border:1px solid var(--hair);border-radius:16px;
 padding:16px 24px 17px;display:flex;flex-direction:column;position:relative}
.q.ok{border-color:var(--green);background:var(--green-soft)}
.q.no{border-color:var(--brick)}
.qtag{font-size:11.5px;font-weight:700;letter-spacing:.13em;text-transform:uppercase;
 margin-bottom:9px}
.q.no .qtag{color:var(--brick-d)}
.q.ok .qtag{color:var(--green)}
.bar{display:flex;align-items:center;gap:13px;background:var(--grey-soft);
 border:1px solid var(--hair);border-radius:999px;padding:11px 20px}
.q.ok .bar{background:#fff;border-color:#BFDCCB}
.q.no .bar{background:#fff;border-color:#E7C6D1}
.ic{width:19px;height:19px;border-radius:50%;flex:0 0 auto;position:relative;
 border:3px solid var(--taupe)}
.ic:after{content:"";position:absolute;right:-6px;bottom:-5px;width:10px;height:3px;
 background:var(--taupe);border-radius:2px;transform:rotate(45deg)}
.txt{font-size:22px;font-weight:600;color:var(--ink);position:relative}
.q.no .txt:after{content:"";position:absolute;left:-4px;right:-4px;top:52%;height:3px;
 background:var(--brick);border-radius:2px}
.q.no .txt{color:var(--grey)}
.qn{font-size:15.5px;color:var(--ink-2);margin-top:12px;line-height:1.35;max-width:88ch}
.qr{margin-top:auto;padding-top:11px;border-top:1px solid var(--hair);
 font-size:15px;color:var(--ink);line-height:1.3}
.q.ok .qr{border-top-color:#BFDCCB}
.q.no .qr{border-top-color:#E7C6D1}
.qr span{font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
 color:var(--taupe);margin-right:10px}
.band{margin-top:16px;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:13px 18px;
 font-size:16px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">Бесплатный языковой год</div>'
        + '<h1>Два запроса, <i>и работает только второй</i></h1>'
        + '<div class="sub">Программа может быть оплачена не вами. Вопрос '
          'только в том, с чего начинать поиск</div>'
        + '<div class="col">' + queries + "</div>"
        + '<div class="band"><b>Деньги идут не от вуза,</b> поэтому список '
          'университетов — не точка входа, а побочный результат</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">устройство приёма на финансируемые программы '
          'и практика сопровождения</span>'
        + '<span class="lb">Чего здесь нет</span>'
        + '<span class="vl">перечней вузов, городов и сумм</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: лестница из четырёх шагов ─────────────
steps = ""
for i, (name, where, what) in enumerate(SEARCH):
    cls = " key" if i == 0 else ""
    drop = (len(SEARCH) - 1 - i) * 24
    steps += ('<div class="st' + cls + '" style="height:calc(100% - '
              + str(drop) + 'px)">'
              '<div class="num">' + str(i + 1) + "</div>"
              '<div class="sn">' + name + "</div>"
              '<div class="sw"><span>Где смотреть</span>' + where + "</div>"
              '<div class="sx"><span>Что искать</span>' + what + "</div></div>")
assert steps.count('class="st') == 4 and steps.count(" key") == 1

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:16px}
h1{font-size:29px;max-width:44ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 300px}
.tip b{color:var(--ink)}
.stairs{flex:1 1 auto;display:flex;align-items:flex-end;gap:13px;min-height:0}
.st{flex:1 1 0;background:var(--surface);border:1px solid var(--hair);
 border-radius:13px 13px 0 0;border-bottom:none;padding:12px 15px 10px;
 display:flex;flex-direction:column;overflow:hidden}
.st.key{border-color:var(--green);background:var(--green-soft)}
.num{font-family:'Cormorant Garamond',serif;font-size:30px;font-weight:600;
 color:var(--brick);line-height:1}
.st.key .num{color:var(--green)}
.sn{font-size:16.5px;font-weight:700;color:var(--ink);margin-top:5px;line-height:1.24}
.sw,.sx{font-size:13.5px;color:var(--ink-2);margin-top:auto;line-height:1.32}
.sw span,.sx span{display:block;font-size:10.5px;font-weight:700;letter-spacing:.09em;
 text-transform:uppercase;color:var(--taupe);margin-bottom:2px}
.sx{padding-top:8px;border-top:1px solid var(--hair)}
.st.key .sx{border-top-color:#BFDCCB}
.base{height:5px;background:var(--brick);border-radius:3px;margin-bottom:12px}
.tail{font-size:15px;color:var(--ink-2);margin-top:12px;line-height:1.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Порядок поиска</div>'
       + '<h1>Четыре шага снизу вверх, <i>и первый не про вуз</i></h1></div>'
       + '<div class="tip"><b>Порядок важнее полноты.</b> Третий шаг без первого '
         'обычно уже не нужен: подавать всё равно не через вас</div></div>'
       + '<div class="stairs">' + steps + "</div>"
       + '<div class="base"></div>'
       + '<div class="tail"><b>Перечень программ у того, кто вас выдвигает,</b> '
         'короче любой подборки из сети — и при этом действует прямо сейчас</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">устройство приёма и практика Kitai School</span>'
       + '<span class="lb">Чего здесь нет</span>'
       + '<span class="vl">перечней вузов, городов и сумм</span>'
       + "</div></div></body></html>")

open(S + "bs-hero.html", "w", encoding="utf-8").write(hero)
open(S + "bs-info.html", "w", encoding="utf-8").write(fig)
print("готово: bs-hero.html, bs-info.html")
