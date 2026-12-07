# -*- coding: utf-8 -*-
"""Один взгляд на статью перед переделкой: python3 smotr.py <слаг>

Печатает всё, что нужно решить глазами:
  — вёрстка (proverka.py): классы вне CSS, состав и порядок блоков;
  — заголовки h2 и подписи картинок;
  — авторская кухня: разделы-отказы и обороты, с контекстом;
  — порядок конца статьи.

Ссылки и повторы остаются за check-links.py и povtor.py.
"""
import os
import re
import sys

import proverka

BLOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blog")

KUHNYA = (
    r"говорю (?:об этом )?прям|скажу (?:об этом )?(?:честно|прямо)"
    r"|не наш[лё]а?|не смогла|не проверяла|утверждать не"
    r"|не ста(?:ну|ла)\b|я не буду|намеренно|не привед|не привож"
    r"|не называ|не повторя|не пересказыва|признаём|честно говоря"
    r"|оговорк|ради чего|было бы (?:лишним|нечестно)|повторяться"
    r"|перечня (?:я )?не (?:привож|привед|дам|буд)"
    r"|списка (?:я )?не (?:привож|привед|дам|буд)|здесь нет"
    r"|в (?:этой )?стать[еи][^.]{0,24}нет|мы не публику|не публикуем"
    r"|(?:сказать|ответить|судить)[^.]{0,30}не могу|я не могу"
    r"|где я останавливаюсь|обманывал[аои] бы"
)


def smotr(name):
    path = os.path.join(BLOG, name + ".html")
    s = open(path, encoding="utf-8").read()
    art = proverka.telo(s)
    print("=" * 70)
    print(name)
    print("=" * 70)

    lishnie = proverka.proverit_klassy(s)
    beda = proverka.proverit_blocki(s, strogo=True)
    print("ВЁРСТКА:", "чисто" if not (lishnie or beda) else "")
    if lishnie:
        print("  классы вне CSS:", " ".join(lishnie))
    for b in beda:
        print("  ", b)

    print("\nЗАГОЛОВКИ:")
    for i, m in enumerate(re.finditer(r"<h2>(.*?)</h2>", art, re.S), 1):
        print("  %d. %s" % (i, re.sub(r"<[^>]+>", "", m.group(1)).strip()))

    print("\nКАРТИНКИ:")
    for m in re.finditer(r'<img[^>]*alt="([^"]*)"', art):
        print("  —", m.group(1)[:110])
    for m in re.finditer(r"<figcaption>(.*?)</figcaption>", art, re.S):
        print("  подпись:", re.sub(r"<[^>]+>", "", m.group(1)).strip()[:110])

    tekst = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", art))
    naydeno = list(re.finditer(KUHNYA, tekst, re.I))
    print("\nКУХНЯ: %d мест" % len(naydeno))
    for m in naydeno:
        print("  … %s …" % tekst[max(0, m.start() - 110):m.end() + 110].strip())

    print("\nЗНАКОВ: файл %d · текст %d" % (len(s), len(re.sub(r"<[^>]+>", "", art))))


if __name__ == "__main__":
    for n in sys.argv[1:]:
        smotr(n.replace(".html", ""))
