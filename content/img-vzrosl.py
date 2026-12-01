# -*- coding: utf-8 -*-
# Картинки к статье «Языковой год в Китае для взрослых»
# Обложка     — открытая дверь и турникет с ограничителем
# Инфографика — четыре десятилетия в ряд и неизменная полоса «допуск»
import sys
sys.path.insert(0, "/home/user/Kitai-Shool/content")
from vzrosl import DECADES, LIMITS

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

# ───────────── обложка: дверь и турникет ─────────────
PAID, GRANT = LIMITS[0], LIMITS[1]

DOOR = ('<div class="art">'
        '<div class="jamb"></div>'
        '<div class="leaf"></div>'
        '<div class="thr"></div>'
        "</div>")
TURN = ('<div class="art">'
        '<div class="tpost"></div>'
        '<div class="hub"></div>'
        '<div class="arm a1"></div>'
        '<div class="arm a2"></div>'
        '<div class="arm a3"></div>'
        '<div class="thr"></div>'
        "</div>")

HERO_CSS = BASE + """
html,body{width:1200px;height:630px}
.card{width:1200px;height:630px;padding:26px 48px 18px 64px}
h1{font-size:41px;max-width:52ch;margin-bottom:5px}
.sub{font-size:15.5px;color:var(--ink-2);margin-bottom:18px;max-width:98ch;line-height:1.3}
.row{flex:1 1 auto;display:flex;gap:26px;align-items:stretch}
.pane{flex:1 1 0;background:var(--surface);border:1px solid var(--hair);border-radius:16px;
 padding:18px 24px 20px;display:flex;flex-direction:column;position:relative;overflow:hidden}
.pane.open{border-color:var(--green);background:var(--green-soft)}
.pane.shut{border-color:var(--brick)}
.art{position:relative;height:148px;width:100%;margin-bottom:6px}
.thr{position:absolute;left:0;right:0;bottom:0;height:3px;background:var(--hair)}
.jamb{position:absolute;left:18px;bottom:3px;width:120px;height:128px;
 border:4px solid var(--green);border-bottom:none;border-radius:4px 4px 0 0;
 background:repeating-linear-gradient(135deg,#fff,#fff 9px,var(--green-soft) 9px,
 var(--green-soft) 18px)}
.leaf{position:absolute;left:138px;bottom:3px;width:82px;height:120px;
 background:var(--green);opacity:.9;border-radius:3px;
 transform:perspective(340px) rotateY(-40deg);transform-origin:left bottom;
 box-shadow:2px 0 0 var(--green)}
.tpost{position:absolute;left:66px;bottom:3px;width:18px;height:68px;border-radius:4px;
 background:var(--grey-soft);border:1px solid var(--hair)}
.hub{position:absolute;left:61px;bottom:56px;width:28px;height:28px;border-radius:50%;
 background:var(--brick-soft);border:3px solid var(--brick);z-index:2}
.arm{position:absolute;left:75px;height:13px;border-radius:3px;background:var(--brick);
 transform-origin:left center;z-index:1}
.arm.a1{bottom:64px;width:78px;transform:rotate(-12deg)}
.arm.a2{bottom:64px;width:56px;transform:rotate(108deg)}
.arm.a3{bottom:64px;width:56px;transform:rotate(-132deg)}
.pt{font-size:24px;font-weight:700;color:var(--ink);line-height:1.18;margin-top:6px}
.ps{font-size:18px;font-weight:700;margin-top:8px;line-height:1.25}
.pane.open .ps{color:var(--green)}
.pane.shut .ps{color:var(--brick-d)}
.pn{font-size:14.5px;color:var(--ink-2);margin-top:9px;line-height:1.35}
.chip{margin-top:auto;border-top:1px solid var(--hair);padding-top:11px;
 font-size:15px;color:var(--ink);line-height:1.3}
.chip span{display:block;font-size:11px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--taupe);margin-bottom:3px}
.band{margin-top:16px;background:var(--surface);border:1px solid var(--hair);
 border-left:4px solid var(--brick);border-radius:13px;padding:13px 18px;
 font-size:16px;color:var(--ink-2);line-height:1.4}
.band b{color:var(--ink)}
"""

panes = ('<div class="pane open">' + DOOR
         + '<div class="pt">' + PAID[0] + "</div>"
         + '<div class="ps">' + PAID[1] + "</div>"
         + '<div class="pn">Смотрят на документ об образовании и финансовую '
           'состоятельность, а не на год рождения</div>'
         + '<div class="chip"><span>Один вопрос письмом</span>'
           'Есть ли у вас верхняя возрастная граница на этой программе?</div></div>'
         + '<div class="pane shut">' + TURN
         + '<div class="pt">' + GRANT[0] + "</div>"
         + '<div class="ps">' + GRANT[1] + "</div>"
         + '<div class="pn">Верхний предел прописан в условиях стипендии, '
           'и после тридцати пяти большинство окон закрывается</div>'
         + '<div class="chip"><span>Смотреть в условиях</span>'
           'До какого возраста программа принимает заявки</div></div>')
assert panes.count('class="pane ') == 2

hero = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
        + "<style>" + VARS + HERO_CSS + "</style></head><body><div class=\"card\">"
        + '<div class="eyebrow">Языковой год для взрослых</div>'
        + '<h1>Дверь открыта, <i>турникет — нет</i></h1>'
        + '<div class="sub">Учиться можно в любом возрасте. Возраст упирается '
          'только там, где появляются чужие деньги</div>'
        + '<div class="row">' + panes + "</div>"
        + '<div class="band"><b>Вопрос «не поздно ли мне»</b> задают про допуск, '
          'а упирается он в деньги: платить за себя можно и в пятьдесят</div>'
        + '<div class="foot"><span class="lb">Источник</span>'
        + '<span class="vl">условия приёма вузов и условия стипендий</span>'
        + '<span class="lb">Проверяйте</span>'
        + '<span class="vl">на странице приёма в год подачи</span>'
        + "</div></div></body></html>")

# ───────────── инфографика: четыре десятилетия ─────────────
cols = ""
for i, (age, what, todo) in enumerate(DECADES):
    cls = " key" if age.startswith("После пятидесяти") else ""
    cols += ('<div class="dc' + cls + '">'
             '<div class="dh">' + age + "</div>"
             '<div class="dw">' + what + "</div>"
             '<div class="dt"><span>Что делать</span>' + todo + "</div></div>")
assert cols.count('class="dc') == 4 and cols.count(" key") == 1

FIG_CSS = BASE + """
html,body{width:1200px;height:520px}
.card{width:1200px;height:520px;padding:22px 48px 14px 64px}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:34px;
 margin-bottom:14px}
h1{font-size:29px;max-width:44ch}
.tip{background:var(--surface);border:1px solid var(--hair);border-left:4px solid var(--brick);
 border-radius:13px;padding:10px 15px;font-size:13px;color:var(--ink-2);line-height:1.33;
 flex:0 0 310px}
.tip b{color:var(--ink)}
.gate{display:flex;align-items:center;gap:14px;background:var(--green-soft);
 border:1px solid var(--green);border-radius:11px;padding:9px 16px;margin-bottom:14px}
.gate .gl{font-size:11.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;
 color:var(--green);flex:0 0 auto}
.gate .gv{font-size:15.5px;color:var(--ink);font-weight:600}
.gate .gb{flex:1 1 auto;height:6px;border-radius:3px;background:var(--green);opacity:.5}
.cols{flex:0 0 auto;display:flex;gap:18px;align-items:stretch}
.gate.warn{background:var(--brick-soft);border-color:var(--brick);margin:14px 0 0}
.gate.warn .gl{color:var(--brick-d)}
.gate.warn .gb{background:var(--brick);opacity:.45}
.dc{flex:1 1 0;background:var(--surface);border:1px solid var(--hair);border-radius:14px;
 padding:16px 17px 17px;display:flex;flex-direction:column;min-height:226px}
.dc.key{border-color:var(--brick);background:var(--brick-soft)}
.dh{font-family:'Cormorant Garamond',serif;font-size:27px;font-weight:600;color:var(--ink);
 line-height:1.05}
.dc.key .dh{color:var(--brick-d)}
.dw{font-size:15.5px;font-weight:600;color:var(--ink);margin-top:12px;line-height:1.34}
.dt{font-size:14px;color:var(--ink-2);margin-top:auto;padding-top:14px;
 border-top:1px solid var(--hair);line-height:1.35}
.dc.key .dt{border-top-color:#E7C6D1}
.dt span{display:block;font-size:10.5px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--taupe);margin-bottom:3px}
.tail{font-size:15px;color:var(--ink-2);margin-top:12px;line-height:1.4}
.tail b{color:var(--ink)}
"""

fig = ('<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">' + FONTS
       + "<style>" + VARS + FIG_CSS + "</style></head><body><div class=\"card\">"
       + '<div class="head"><div>'
       + '<div class="eyebrow">Четыре десятилетия</div>'
       + '<h1>Что меняется с возрастом, <i>а что не меняется нигде</i></h1></div>'
       + '<div class="tip"><b>Строка «допуск» одна на всех.</b> Условия приёма '
         'на платную программу в каждом десятилетии одинаковы</div></div>'
       + '<div class="gate"><span class="gl">Допуск</span>'
         '<span class="gv">верхней границы, как правило, нет</span>'
         '<span class="gb"></span>'
         '<span class="gl">во всех четырёх</span></div>'
       + '<div class="cols">' + cols + "</div>"
       + '<div class="gate warn"><span class="gl">Исключение</span>'
         '<span class="gv">грант: рамка по возрасту есть и она узкая</span>'
         '<span class="gb"></span>'
         '<span class="gl">после тридцати пяти</span></div>'
       + '<div class="tail"><b>Меняется не приём, а обстоятельства:</b> работа, '
         'семья и чужое мнение — ни одно из трёх не прописано в правилах вуза</div>'
       + '<div class="foot"><span class="lb">Источник</span>'
       + '<span class="vl">условия приёма вузов и практика работы со взрослыми</span>'
       + '<span class="lb">Чего здесь нет</span>'
       + '<span class="vl">перечней вузов и календаря подачи</span>'
       + "</div></div></body></html>")

open(S + "vz-hero.html", "w", encoding="utf-8").write(hero)
open(S + "vz-info.html", "w", encoding="utf-8").write(fig)
print("готово: vz-hero.html, vz-info.html")
