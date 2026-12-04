# -*- coding: utf-8 -*-
"""Приведение разметки статьи к опубликованному шаблону Kitai School.

В CSS статей (он один и тот же, наследуется из опубликованных) есть
классы .passport, .tldr, .table-wrap, .ksfaq__list, .ksfaq-item,
.cta, .sign, .sources. Я же писала разметку под собственные имена
(.lead, .ks-tab, .ks-list, .ksfaq, .ks-end, .ks-src), которых в CSS нет,
и половина оформления не применялась.

Эта функция переводит разметку на настоящие классы и ставит блоки
в том порядке, в каком они стоят в опубликованных статьях:
подпись-концовка, затем «Источники» отдельной карточкой со списком.
"""
import re


def k_shablonu(body):
    """Переписывает BODY статьи под настоящие классы шаблона."""
    out = body

    # лид
    out = out.replace('<p class="lead">', '<p class="passport">')

    # списки без собственного класса
    out = out.replace('<ul class="ks-list ks-src">', '<ul class="ks-src-tmp">')
    out = out.replace('<ul class="ks-list">', "<ul>")

    # таблицы: убираем ks-tab и оборачиваем в table-wrap
    out = re.sub(r'<table class="ks-tab ([^"]+)">', r'<table class="\1">', out)
    out = out.replace('<table class="ks-tab">', "<table>")
    out = re.sub(r"(?<!<div class=\"table-wrap\">)\n?<table",
                 '\n<div class="table-wrap">\n<table', out)
    out = out.replace("</table>", "</table>\n</div>")

    # FAQ
    out = out.replace('<div class="ksfaq">', '<div class="ksfaq__list">')
    out = out.replace('<details class="ksfaq-i">', '<details class="ksfaq-item">')

    # заголовок FAQ как в опубликованных
    out = out.replace('<h2>Частые вопросы <span class="italic">(FAQ)</span></h2>',
                      '<h2>Частые <span class="italic">вопросы</span> (FAQ)</h2>')

    # концовка
    out = out.replace('<p class="ks-end">', '<p class="sign">')

    # источники: вынимаем блок и собираем заново нумерованным списком в карточке
    m = re.search(r"<h2>Источники</h2>\s*<ul class=\"ks-src-tmp\">(.*?)</ul>",
                  out, re.S)
    assert m, "не нашла блок «Источники»"
    items = re.findall(r"<li>(.*?)</li>", m.group(1), re.S)
    assert items, "в «Источниках» нет пунктов"
    src = ('<div class="sources">\n<h2>Источники</h2>\n<ol>\n'
           + "\n".join("  <li>%s</li>" % i.strip() for i in items)
           + "\n</ol>\n</div>")
    out = out.replace(m.group(0), "__SOURCES__")

    # подпись-концовка должна стоять перед источниками
    s = re.search(r'<p class="sign">.*?</p>', out, re.S)
    assert s, "не нашла подпись-концовку"
    sign = s.group(0)
    out = out.replace(sign, "")
    out = out.replace("__SOURCES__", sign + "\n\n" + src)

    # служебные остатки
    out = out.replace('<ul class="ks-src-tmp">', "<ul>")
    assert "ks-tab" not in out and "ks-list" not in out and "ks-end" not in out
    assert 'class="ksfaq"' not in out and "ksfaq-i\"" not in out
    assert out.count('<div class="table-wrap">') == out.count("<table")
    return out


def tablstyle(pairs):
    """Собирает <style> для подсветки строк таблиц без класса ks-tab."""
    css = "\n<style>\n"
    for sel, rule in pairs:
        css += "#ks-art %s{%s}\n" % (sel, rule)
    css += "#ks-art .table-wrap td{line-height:1.55}\n"
    css += "</style>\n"
    return css
