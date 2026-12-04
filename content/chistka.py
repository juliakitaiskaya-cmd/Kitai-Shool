# -*- coding: utf-8 -*-
"""Удаление авторской кухни из текста статей.

Решение заказчика от 4 декабря 2026: читателю не нужен отчёт о том,
что автор искал, чего не нашёл и почему о чём-то не пишет.

Скрипт убирает:
  1) разделы целиком — «Чего в статье нет намеренно», «Чего я не
     подтвердила», «Что мы здесь не пересказываем» и их варианты;
  2) пункты «Источников», которые перечисляют не основания статьи,
     а отказы автора;
  3) отдельные обороты внутри абзацев.

Запуск:  python3 chistka.py <слаг> [...]   — правит blog/<слаг>.html
         python3 chistka.py --vse          — проходит по всему блогу
         python3 chistka.py --spisok       — только показывает, что найдёт
"""
import os
import re
import sys

BLOG = "/home/user/Kitai-Shool/content/blog"

# заголовки разделов, которые удаляются целиком
RAZDEL = re.compile(
    r"не подтвердила"
    r"|чего (?:в статье |я |тут |здесь )?не(?:т| )"
    r"|что мы здесь не пересказываем"
    r"|что здесь есть и чего здесь нет"
    r"|чего здесь нет"
    r"|что мы не разбираем",
    re.I)

# пункты «Источников», которые перечисляют отказы
OTKAZ_PUNKT = re.compile(
    r"не привож|не называ|не разбира|не повторя|не пересказыва"
    r"|не стану|не буду|намеренно не|здесь нет|в статье нет"
    r"|не нашла|не смогла|не проверяла|утверждать не",
    re.I)

# обороты внутри абзацев: (что ищем, чем заменяем)
OBOROTY = [
    (r"\s*Говорю об этом прямо, потому что[^.]*\.", ""),
    (r"\s*Скажу (?:об этом )?(?:честно|прямо)[,:][^.]*\.", ""),
    (r"\s*И скажу прямо[,:][^.]*\.", ""),
    (r"\s*,?\s*и причина не в скрытности", ""),
    (r"Перечня я не приведу[^.]*\.\s*", ""),
    (r"Перечня (?:вузов|школ|центров)[^.]*не привед[уё][^.]*\.\s*", ""),
    (r"Названий я не привед[уё][^.]*\.\s*", ""),
    (r"Названий (?:вузов|школ|центров)[^.]*не привож[уy][^.]*\.\s*", ""),
    (r"\s*Повторять (?:этот разбор )?здесь я не ста(?:ну|ла)\.", ""),
    (r"\s*,? и повторять (?:его|их|это) (?:здесь )?я не буду", ""),
    (r"\s*Здесь я намеренно обхожусь без[^.]*\.", ""),
    (r"\s*Это отдельная тема, и разбирают её[^.]*\.", ""),
]


def ubrat_razdely(art):
    """Удаляет разделы-отказы: <h2>…</h2> и всё до следующего <h2> или конца."""
    ubrano = []
    while True:
        m = re.search(r"<h2>(.*?)</h2>", art, re.S)
        found = None
        for m in re.finditer(r"<h2>(.*?)</h2>", art, re.S):
            zag = re.sub(r"<[^>]+>", "", m.group(1)).strip()
            if RAZDEL.search(zag):
                found = (m, zag)
                break
        if not found:
            break
        m, zag = found
        nxt = re.search(r"<h2>", art[m.end():])
        end = m.end() + nxt.start() if nxt else len(art)
        art = art[:m.start()] + art[end:]
        ubrano.append(zag)
    return art, ubrano


def pochistit_istochniki(art):
    """Выбрасывает из «Источников» пункты, которые перечисляют отказы."""
    ubrano = 0
    m = re.search(r"(<div class=\"sources\">.*?</div>"
                  r"|<h2>Источники</h2>\s*<ul[^>]*>.*?</ul>)", art, re.S)
    if not m:
        return art, 0
    blok = m.group(0)
    novyj = blok
    for li in re.findall(r"<li>.*?</li>", blok, re.S):
        tekst = re.sub(r"<[^>]+>", " ", li)
        if OTKAZ_PUNKT.search(tekst):
            novyj = novyj.replace(li, "")
            ubrano += 1
    novyj = re.sub(r"\n\s*\n+", "\n", novyj)
    return art.replace(blok, novyj), ubrano


def pochistit_oboroty(art):
    ubrano = 0
    for pat, zamena in OBOROTY:
        art, n = re.subn(pat, zamena, art)
        ubrano += n
    return art, ubrano


def obrabotat(path, tolko_pokazat=False):
    s = open(path, encoding="utf-8").read()
    m = re.search(r"<article.*?</article>", s, re.S)
    if not m:
        return None
    art = m.group(0)
    art, razdely = ubrat_razdely(art)
    art, n_src = pochistit_istochniki(art)
    art, n_ob = pochistit_oboroty(art)
    art = re.sub(r"\n{3,}", "\n\n", art)
    if not (razdely or n_src or n_ob):
        return None
    if not tolko_pokazat:
        open(path, "w", encoding="utf-8").write(s.replace(m.group(0), art))
    return razdely, n_src, n_ob


def main(argv):
    pokaz = "--spisok" in argv
    argv = [a for a in argv if not a.startswith("--")]
    if "--vse" in sys.argv or pokaz:
        files = sorted(f for f in os.listdir(BLOG)
                       if f.endswith(".html") and "TILDA" not in f)
    else:
        files = [a + ".html" for a in argv]
    itogo = [0, 0, 0, 0]
    for f in files:
        r = obrabotat(os.path.join(BLOG, f), pokaz)
        if not r:
            continue
        razdely, n_src, n_ob = r
        itogo[0] += 1
        itogo[1] += len(razdely)
        itogo[2] += n_src
        itogo[3] += n_ob
        print("%-50s разделов:%d источники:%d обороты:%d  %s"
              % (f, len(razdely), n_src, n_ob, "; ".join(razdely)))
    print("\nстатей: %d · разделов: %d · пунктов в источниках: %d · оборотов: %d"
          % tuple(itogo))


if __name__ == "__main__":
    main(sys.argv[1:])
