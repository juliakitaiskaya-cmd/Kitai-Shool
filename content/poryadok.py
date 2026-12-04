# -*- coding: utf-8 -*-
"""Эталонный порядок конца статьи: подпись, затем «Источники».

В статьях до октября «Источники» стояли перед подписью-концовкой,
с октября — после. Эталон — опубликованная «Огонь на китайском».
Скрипт переставляет два блока местами, ничего в них не меняя.

    python3 poryadok.py <слаг> [...]
"""
import os
import re
import sys

BLOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blog")


def perestavit(path):
    s = open(path, encoding="utf-8").read()
    src = re.search(r'\n<div class="sources">.*?\n</div>\n', s, re.S)
    sign = re.search(r'\n<p class="sign">.*?</p>\n', s, re.S)
    if not src or not sign:
        return "нет блока sources или sign"
    if sign.start() < src.start():
        return "уже в эталонном порядке"
    # вырезаем и вставляем по границам совпадений, а не по тексту:
    # одинаковый кусок мог бы найтись ещё где-то в файле
    a, b = src.span()
    c, d = sign.span()
    assert b <= c, "блоки перекрываются"
    novyj = s[:a] + s[b:c] + sign.group(0) + src.group(0).lstrip("\n") + s[d:]
    assert sorted(novyj.split()) == sorted(s.split()), \
        "при перестановке изменился текст"
    open(path, "w", encoding="utf-8").write(novyj)
    return "переставлено"


if __name__ == "__main__":
    for n in sys.argv[1:]:
        n = n.replace(".html", "")
        print("%-50s %s" % (n, perestavit(os.path.join(BLOG, n + ".html"))))
