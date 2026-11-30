#!/usr/bin/env python3
"""Генерация sitemap.xml и robots.txt после сборки книги.

Запускается в CI после mdbook build: пробегает book/<lang>/**/*.html,
собирает sitemap со взаимными hreflang-ссылками между языками.

Использование:
    python3 scripts/generate_sitemap.py book \
        https://alexpozdnyakof.github.io/mastering-ethereum-2
"""

import os
import sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

BASE = sys.argv[1] if len(sys.argv) > 1 else "book"
HOST = (sys.argv[2] if len(sys.argv) > 2
        else "https://alexpozdnyakof.github.io/mastering-ethereum-2").rstrip("/")

NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML = "http://www.w3.org/1999/xhtml"
ET.register_namespace("", NS)
ET.register_namespace("xhtml", XHTML)


def lang_dirs():
    return sorted(d for d in Path(BASE).iterdir()
                  if d.is_dir() and (d / "index.html").exists())


def main():
    langs = lang_dirs()

    # маршрут (относительный путь html) -> {lang: url}
    pages = {}
    for lang in langs:
        for html in lang.rglob("*.html"):
            route = html.relative_to(lang)
            if route.name == "404.html":
                continue
            pages.setdefault(route, {})[lang.name] = f"{HOST}/{lang.name}/{route}"

    urlset = ET.Element(f"{{{NS}}}urlset")
    if not pages:
        # языков ещё нет — только лендинг
        node = ET.SubElement(urlset, f"{{{NS}}}url")
        ET.SubElement(node, f"{{{NS}}}loc").text = f"{HOST}/"
        ET.SubElement(node, f"{{{NS}}}lastmod").text = date.today().isoformat()
    for route in sorted(pages):
        by_lang = pages[route]
        for lang_code, url in sorted(by_lang.items()):
            node = ET.SubElement(urlset, f"{{{NS}}}url")
            ET.SubElement(node, f"{{{NS}}}loc").text = url
            ET.SubElement(node, f"{{{NS}}}lastmod").text = date.today().isoformat()
            for alt_code, alt_url in sorted(by_lang.items()):
                link = ET.SubElement(node, f"{{{XHTML}}}link")
                link.set("rel", "alternate")
                link.set("hreflang", alt_code)
                link.set("href", alt_url)

    ET.ElementTree(urlset).write(
        Path(BASE) / "sitemap.xml", encoding="utf-8", xml_declaration=True)

    (Path(BASE) / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {HOST}/sitemap.xml\n")

    print(f"sitemap: {len(pages) or 1} страниц, языки: "
          f"{', '.join(l.name for l in langs) or '-'}")


if __name__ == "__main__":
    main()
