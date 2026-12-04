# -*- coding: utf-8 -*-
"""Починка разметки под настоящий шаблон: python3 pochinka.py <слаг> [...]

Я писала разметку под имена классов, которых в CSS статьи нет:
.lead вместо .passport, .ks-tab вместо обёртки .table-wrap, .ks-list
вместо обычного <ul>, .ksfaq вместо .ksfaq__list, .ks-end вместо .sign,
.ks-src вместо карточки .sources. Оформление к ним молча не применялось.

Скрипт делает механическую часть:
  — переименовывает классы на те, что есть в CSS;
  — снимает классы-пустышки, под которые нет ни одного правила;
  — оборачивает таблицы в .table-wrap и правит селекторы своего <style>;
  — собирает «Источники» в карточку .sources с нумерованным списком;
  — ставит подпись-концовку перед «Источниками».

Чего он не делает: не придумывает отсутствующие блоки «Коротко» и
призыв записаться. Их пишу руками — proverka.py покажет, где их нет.
"""
import os
import re
import sys

import proverka

BLOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blog")


def pochinit(s):
    sdelano = []

    def zamena(a, b, chto):
        nonlocal s
        if a in s:
            sdelano.append("%s (%d)" % (chto, s.count(a)))
            s = s.replace(a, b)

    zamena('<p class="lead">', '<p class="passport">', "lead → passport")
    zamena('<div class="ksfaq">', '<div class="ksfaq__list">',
           "ksfaq → ksfaq__list")
    zamena('<details class="ksfaq-i">', '<details class="ksfaq-item">',
           "ksfaq-i → ksfaq-item")
    zamena('<p class="ks-end">', '<p class="sign">', "ks-end → sign")

    # «Источники»: заголовок плюс список → карточка .sources с <ol>
    m = re.search(r'<h2>Источники</h2>\s*<(ul|ol)[^>]*class="[^"]*ks-src[^"]*"[^>]*>'
                  r"(.*?)</\1>", s, re.S)
    if m:
        punkty = re.findall(r"<li>(.*?)</li>", m.group(2), re.S)
        assert punkty, "в «Источниках» нет пунктов"
        karta = ('<div class="sources">\n<h2>Источники</h2>\n<ol>\n'
                 + "\n".join("  <li>%s</li>" % p.strip() for p in punkty)
                 + "\n</ol>\n</div>")
        s = s[:m.start()] + karta + s[m.end():]
        sdelano.append("«Источники» → карточка .sources (%d пунктов)"
                       % len(punkty))

    # свои селекторы, которые ссылаются на имена из прежнего набора:
    # переименовываем ДО снятия классов, иначе класс останется сиротой
    zamena("#ks-art .ks-tab td", "#ks-art .table-wrap td", "селектор .ks-tab")
    zamena("#ks-art .ks-end{", "#ks-art .sign{", "селектор .ks-end")

    # списки и таблицы: снимаем имена, под которые нет правил
    est = proverka.css_klassy(s)
    def chistka_klassov(m):
        teg, klassy = m.group(1), m.group(2).split()
        ostalis = [k for k in klassy
                   if k in est or not k.startswith(("ks-", "ksfaq"))]
        if ostalis == klassy:
            return m.group(0)
        if ostalis:
            return '<%s class="%s"%s>' % (teg, " ".join(ostalis), m.group(3))
        return "<%s%s>" % (teg, m.group(3))
    n_do = len(s)
    s = re.sub(r'<(ul|ol|table|div|p)\s+class="([^"]+)"([^>]*)>',
               chistka_klassov, s)
    if len(s) != n_do:
        sdelano.append("сняты классы без правил в CSS")

    # обёртка таблиц
    n = 0
    out, i = [], 0
    for m in re.finditer(r"<table[^>]*>", s):
        pered = s[max(0, m.start() - 160):m.start()]
        if '<div class="table-wrap">' in pered:
            continue
        konec = s.index("</table>", m.end()) + len("</table>")
        out.append(s[i:m.start()])
        out.append('<div class="table-wrap">\n' + s[m.start():konec]
                   + "\n</div>")
        i = konec
        n += 1
    if n:
        out.append(s[i:])
        s = "".join(out)
        sdelano.append("таблиц обёрнуто в .table-wrap: %d" % n)

    # подпись-концовка перед «Источниками»
    src = re.search(r'\n<div class="sources">.*?\n</div>\n', s, re.S)
    sign = re.search(r'\n<p class="sign">.*?</p>\n', s, re.S)
    if src and sign and src.start() < sign.start():
        a, b = src.span()
        c, d = sign.span()
        s = (s[:a] + s[b:c] + sign.group(0)
             + src.group(0).lstrip("\n") + s[d:])
        sdelano.append("подпись переставлена перед «Источниками»")

    return s, sdelano


if __name__ == "__main__":
    for n in sys.argv[1:]:
        n = n.replace(".html", "")
        p = os.path.join(BLOG, n + ".html")
        s = open(p, encoding="utf-8").read()
        novyj, sdelano = pochinit(s)
        if novyj != s:
            open(p, "w", encoding="utf-8").write(novyj)
        print("=== %s" % n)
        for d in sdelano:
            print("   ", d)
        beda = (proverka.proverit_klassy(novyj)
                + proverka.proverit_blocki(novyj, strogo=True))
        print("    осталось вручную:", "; ".join(beda) if beda else "ничего")
