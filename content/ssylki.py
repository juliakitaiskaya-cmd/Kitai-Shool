# -*- coding: utf-8 -*-
"""Замена рабочих слагов на реальные адреса сайта.

В тексте статей я ставила ссылки на свои рабочие имена файлов
(`privet-po-kitayski`), а на сайте у страницы другой адрес
(`privet-po-kitajski`). На живом сайте такие ссылки — 404.

karta-adresov.json сопоставляет присланный заказчиком список
опубликованных адресов с файлами репозитория; здесь карта читается
в обратную сторону: файл → реальный адрес.

    python3 ssylki.py <слаг> [...]
    python3 ssylki.py --spisok        — только показать, что заменится
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BLOG = os.path.join(HERE, "blog")


def karta():
    k = json.load(open(os.path.join(HERE, "karta-adresov.json"),
                       encoding="utf-8"))
    real = {f: a for a, f in k.items() if f}
    # адрес, который уже настоящий, менять не на что
    return {f: a for f, a in real.items() if f != a}


def adresa_sayta():
    out = set()
    for l in open(os.path.join(HERE, "adresa-sayta.tsv"), encoding="utf-8"):
        p = l.rstrip("\n").split("\t")
        if len(p) >= 2:
            out.add(p[1].strip("/"))
    return out


def pochinit(name, k, est, pokazat=False):
    path = os.path.join(BLOG, name + ".html")
    s = open(path, encoding="utf-8").read()
    svoy = k.get(name)          # собственный адрес статьи
    zameny = {}
    for m in re.finditer(r"kitai-school\.ru/article/([a-z0-9-]+)", s):
        slug = m.group(1)
        if slug in est:
            continue            # такой адрес на сайте есть
        if slug in k:
            zameny[slug] = k[slug]
    for a, b in zameny.items():
        s = s.replace("kitai-school.ru/article/" + a + '"',
                      "kitai-school.ru/article/" + b + '"')
    if svoy:
        # собственный адрес статьи в канонической ссылке и в JSON-LD
        s = s.replace("kitai-school.ru/article/" + name + '"',
                      "kitai-school.ru/article/" + svoy + '"')
    if not pokazat and (zameny or svoy):
        open(path, "w", encoding="utf-8").write(s)
    return zameny, svoy


if __name__ == "__main__":
    pokazat = "--spisok" in sys.argv
    args = [a.replace(".html", "") for a in sys.argv[1:]
            if not a.startswith("--")]
    k, est = karta(), adresa_sayta()
    if not args:
        args = sorted(f[:-5] for f in os.listdir(BLOG)
                      if f.endswith(".html") and "TILDA" not in f
                      and not f.startswith("_"))
    vsego = 0
    for n in args:
        z, svoy = pochinit(n, k, est, pokazat)
        vsego += len(z)
        if z or svoy:
            print("%-50s ссылок: %d%s" % (n, len(z),
                  "" if not svoy else "  · свой адрес → " + svoy))
            for a, b in sorted(z.items()):
                print("      %s → %s" % (a, b))
    print("\nстатей: %d · адресов заменено: %d" % (len(args), vsego))
