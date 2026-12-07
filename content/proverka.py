# -*- coding: utf-8 -*-
"""Проверка вёрстки статьи: классы и обязательные блоки шаблона.

Зачем. Три месяца я считала знаки, доли, повторы и ссылки — всё, что
измеряется числом, — и ни разу не проверила, применяется ли оформление.
CSS я копировала из предыдущей статьи, а классы в разметке придумывала
по смыслу: .lead вместо .passport, .ks-tab вместо обёртки .table-wrap,
.ksfaq вместо .ksfaq__list. В CSS таких классов нет, и половина
оформления не работала.

Здесь две проверки, которые ловят это механически:

  1) каждый класс из разметки существует в CSS той же статьи;
  2) обязательные блоки шаблона на месте и в правильном порядке:
     .passport → .tldr → … → .cta → FAQ → .sign → .sources.

Подключение в сборку (жёсткий ассерт, статья не соберётся без него):

    from proverka import proverit
    proverit(open(OUT, encoding="utf-8").read())

Запуск отдельно:
    python3 proverka.py <слаг> [...]   — проверить статьи
    python3 proverka.py --vse          — пройти по всему блогу
"""
import os
import re
import sys

BLOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blog")

# классы, которые ставит не моя разметка, а сторонний код: Tilda, шрифты,
# служебные обёртки. Их отсутствие в CSS статьи — не ошибка.
CHUZHIE = {
    "t-rec", "t-container", "t-col", "t-redactor__text", "t396",
    "t396__artboard", "t396__elem", "tn-atom", "js-feed-post",
}

# обязательные блоки статьи: (класс, человеческое имя).
NUZHNY = [
    ("passport", "паспорт темы в начале"),
    ("tldr", "блок «Коротко»"),
    ("story", "блок «Из личного опыта»"),
    ("cta", "призыв записаться"),
    ("ksfaq__list", "список вопросов FAQ"),
    ("sign", "подпись-концовка"),
    ("sources", "карточка «Источники»"),
]

# порядок, который проверяется всегда. CTA стоит то перед FAQ, то после —
# это живая вариативность, её не трогаем. А вот подпись и «Источники»
# обязаны идти после FAQ, в самом конце.
PORYADOK = ["passport", "tldr", "story", "ksfaq__list"]
V_KONCE = ["sign", "sources"]


def css_klassy(s):
    """Все имена классов, встречающиеся в <style> статьи."""
    style = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", s, re.S))
    return set(re.findall(r"\.([a-zA-Z][\w-]*)", style))


def telo(s):
    """Разметка самой статьи — то, что внутри <article>."""
    m = re.search(r"<article.*?</article>", s, re.S)
    return m.group(0) if m else None


def razmetka_klassy(art):
    out = set()
    for c in re.findall(r'class="([^"]+)"', art):
        out.update(c.split())
    return out


def proverit_klassy(s):
    """Возвращает список классов разметки, которых нет в CSS статьи."""
    art = telo(s)
    assert art, "в файле нет <article>"
    lishnie = razmetka_klassy(art) - css_klassy(s) - CHUZHIE
    return sorted(lishnie)


def proverit_blocki(s, strogo=False):
    """Возвращает список претензий к составу и порядку блоков.

    strogo=True добавляет эталонный порядок конца статьи
    (подпись, затем «Источники») — для новых сборок.
    """
    art = telo(s)
    assert art, "в файле нет <article>"
    beda = []
    gde = {}
    imena = dict(NUZHNY)
    for klass, imya in NUZHNY:
        # класс целиком, а не часть другого: ks-sign не считается за sign
        m = re.search(r'class="(?:[^"]*\s)?%s(?:\s[^"]*)?"' % re.escape(klass), art)
        if not m:
            beda.append("нет блока: %s (.%s)" % (imya, klass))
        else:
            gde[klass] = m.start()

    est = [k for k in PORYADOK if k in gde]
    for i in range(1, len(est)):
        if gde[est[i]] < gde[est[i - 1]]:
            beda.append("порядок: «%s» стоит раньше, чем «%s»"
                        % (imena[est[i]], imena[est[i - 1]]))
    for k in V_KONCE:
        if k in gde and "ksfaq__list" in gde and gde[k] < gde["ksfaq__list"]:
            beda.append("«%s» стоит до FAQ, а должен в самом конце" % imena[k])
    if strogo and "sign" in gde and "sources" in gde:
        if gde["sources"] < gde["sign"]:
            beda.append("«Источники» стоят перед подписью: в эталоне наоборот")

    # боковая карточка должна стоять ПОСЛЕ </main>, иначе она уезжает
    # внутрь колонки статьи и на странице её не видно
    ai = s.find('<aside id="ks-side">')
    mi = s.find('</main>')
    if ai > 0 and mi > 0 and ai < mi:
        beda.append("боковая карточка стоит внутри статьи, а должна после </main>")

    # таблица без обёртки .table-wrap — оформление к ней не применяется
    nt = len(re.findall(r"<table", art))
    nw = len(re.findall(r'<div class="table-wrap">', art))
    if nt != nw:
        beda.append("таблиц %d, обёрток .table-wrap %d" % (nt, nw))
    return beda


def proverit(s, imya="", strogo=True):
    """Жёсткий ассерт для сборки: падает, если вёрстка разошлась с шаблоном."""
    lishnie = proverit_klassy(s)
    assert not lishnie, ("%sклассы разметки, которых нет в CSS: %s"
                         % (imya + ": " if imya else "", ", ".join(lishnie)))
    beda = proverit_blocki(s, strogo=strogo)
    assert not beda, ("%sшаблон нарушен:\n  - %s"
                      % (imya + ": " if imya else "", "\n  - ".join(beda)))
    return True


def main(argv):
    vse = "--vse" in argv
    argv = [a for a in argv if not a.startswith("--")]
    if vse:
        files = sorted(f for f in os.listdir(BLOG)
                       if f.endswith(".html") and "TILDA" not in f
                       and not f.startswith("_"))
    else:
        files = [a.replace(".html", "") + ".html" for a in argv]
    plohih = 0
    for f in files:
        s = open(os.path.join(BLOG, f), encoding="utf-8").read()
        if not telo(s):
            continue
        lishnie = proverit_klassy(s)
        beda = proverit_blocki(s)
        if not lishnie and not beda:
            if not vse:
                print("%-52s чисто" % f)
            continue
        plohih += 1
        print("%-52s %s" % (f, "; ".join(
            ([] if not lishnie else ["классы вне CSS: " + " ".join(lishnie)])
            + beda)))
    if vse:
        print("\nпроверено: %d · с нарушениями: %d" % (len(files), plohih))
    return 1 if plohih else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
