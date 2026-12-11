#!/usr/bin/env python3
"""Пост-обработка HTML после mdbook build: SEO-теги, содержание и футер PR.

Для каждой book/<lang>/**/*.html:
- локализованный <title> и <meta name="description"> (без дублей от mdBook)
- Open Graph (og:title/description/url/type/site_name) + twitter:card
- <link rel="canonical"> и взаимные <link rel="alternate" hreflang="...">
  (+ x-default на английскую версию)
- noindex для print.html и пропуск 404.html
- на index.html — JSON-LD Book (связь translationOfWork с мультиязычным
  изданием) и блок «О книге» + содержание глав на языке страницы
- локализованный футер «нашли ошибку — создайте pull request» перед </main>
  (только для переведённых языков; английская версия — без футера)

Использование:
    python3 scripts/seo_inject.py book \
        https://alexpozdnyakof.github.io/mastering-ethereum-2
"""

import html
import json
import re
import sys
from pathlib import Path

BASE = sys.argv[1] if len(sys.argv) > 1 else "book"
HOST = (sys.argv[2] if len(sys.argv) > 2
        else "https://alexpozdnyakof.github.io/mastering-ethereum-2").rstrip("/")

LANGS = {
    "en": "Mastering Ethereum, 2nd Edition",
    "ru": "Осваиваем Ethereum, 2-е изд.",
    "es": "Dominando Ethereum, 2.ª ed.",
    "pt": "Dominando Ethereum, 2ª ed.",
    "vi": "Làm chủ Ethereum, ấn bản 2",
    "tr": "Mastering Ethereum, 2. baskı",
    "ja": "『マスタリング イーサリアム』第2版",
    "ko": "『마스터링 이더리움』 2판",
    "id": "Menguasai Ethereum, edisi ke-2",
    "th": "Mastering Ethereum ฉบับที่ 2",
    "zh": "《精通以太坊》第2版",
}
DEFAULT = "Mastering Ethereum, 2nd Edition"

AUTHORS = [
    {"@type": "Person", "name": "Andreas M. Antonopoulos"},
    {"@type": "Person", "name": "Gavin Wood"},
    {"@type": "Person", "name": "Carlo Parisi"},
    {"@type": "Person", "name": "Alessandro Mazza"},
    {"@type": "Person", "name": "Niccolò Pozzolini"},
]

UI = {
    "en": ("About this edition",
           "Free online edition of Mastering Ethereum, 2nd Edition, with a "
           "narrated audiobook where code examples are explained aloud. Built "
           "with [BookBabel](https://github.com/alexpozdnyakof/bookbabel).",
           "Contents", "All languages"),
    "ru": ("Об этом издании",
           "Бесплатная онлайн-версия книги «Mastering Ethereum», 2-е издание. "
           "Перевод выполнен с помощью [BookBabel](https://github.com/alexpozdnyakof/bookbabel) "
           "с терминологическим глоссарием.",
           "Содержание", "Все языки"),
    "es": ("Sobre esta edición",
           "Edición en línea gratuita de Mastering Ethereum, 2.ª edición. "
           "Traducida con [BookBabel](https://github.com/alexpozdnyakof/bookbabel) "
           "y un glosario de términos.",
           "Contenido", "Todos los idiomas"),
    "pt": ("Sobre esta edição",
           "Edição online gratuita de Mastering Ethereum, 2ª edição. "
           "Traduzida com [BookBabel](https://github.com/alexpozdnyakof/bookbabel) "
           "e um glossário de termos.",
           "Sumário", "Todos os idiomas"),
    "vi": ("Về ấn bản này",
           "Ấn bản trực tuyến miễn phí của Mastering Ethereum, ấn bản 2. "
           "Bản dịch được thực hiện bằng [BookBabel](https://github.com/alexpozdnyakof/bookbabel) "
           "với bảng thuật ngữ chuyên biệt.",
           "Mục lục", "Tất cả các ngôn ngữ"),
    "tr": ("Bu baskı hakkında",
           "Mastering Ethereum, 2. baskının ücretsiz çevrimiçi sürümü. "
           "Terim sözlüğüyle birlikte [BookBabel](https://github.com/alexpozdnyakof/bookbabel) "
           "kullanılarak çevrilmiştir.",
           "İçindekiler", "Tüm diller"),
    "ja": ("この版について",
           "『マスタリング イーサリアム』第2版の無料オンライン版です。"
           "用語集を備えた [BookBabel](https://github.com/alexpozdnyakof/bookbabel) "
           "によって翻訳されています。",
           "目次", "すべての言語"),
    "ko": ("이 판본에 대하여",
           "『마스터링 이더리움』 2판의 묣료 온라인판입니다. 용어집을 갖춘 "
           "[BookBabel](https://github.com/alexpozdnyakof/bookbabel)로 번역되었습니다.",
           "목차", "모든 언어"),
    "id": ("Tentang edisi ini",
           "Edisi online gratis Mastering Ethereum, edisi ke-2. Diterjemahkan "
           "dengan [BookBabel](https://github.com/alexpozdnyakof/bookbabel) "
           "beserta glosarium istilah.",
           "Daftar isi", "Semua bahasa"),
    "th": ("เกี่ยวกับฉบับนี้",
           "ฉบับออนไลน์ฟรีของ Mastering Ethereum ฉบับที่ 2 แปลด้วย "
           "[BookBabel](https://github.com/alexpozdnyakof/bookbabel) "
           "พร้อมอภิธานศัพท์เฉพาะทาง",
           "สารบัญ", "ทุกภาษา"),
    "zh": ("关于本版本",
           "《精通以太坊》第2版免费在线版，使用带术语表的 "
           "[BookBabel](https://github.com/alexpozdnyakof/bookbabel) 翻译。",
           "目录", "所有语言"),
}

PULLS_URL = "https://github.com/alexpozdnyakof/mastering-ethereum-2/pulls"

FOOTER_TEXT = {
    "ru": "Нашли ошибку или хотите предложить улучшение перевода? Создайте {link}.",
    "es": "¿Encontraste un error o quieres proponer una mejora de la traducción? Crea un {link}.",
    "pt": "Encontrou um erro ou quer sugerir uma melhoria na tradução? Crie um {link}.",
    "vi": "Phát hiện lỗi hoặc muốn đề xuất cải thiện bản dịch? Hãy tạo {link}.",
    "tr": "Hata buldunuz veya çeviride iyileştirme önermek mi istiyorsunuz? Bir {link} oluşturun.",
    "ja": "誤りや翻訳の改善提案がありますか? {link} を作成してください。",
    "ko": "오류를 발견했거나 번역 개선을 제안하고 싶으신가요? {link}를 만들어 주세요.",
    "id": "Menemukan kesalahan atau ingin mengusulkan perbaikan terjemahan? Buat {link}.",
    "th": "พบข้อผิดพลาดหรืออยากเสนอแนะการแปล? สร้าง {link}",
    "zh": "发现错误或想改进翻译？请创建 {link}。",
}

FOOTER = """<div style="margin:3rem 0 0;color:#8b949e">
{text}
</div>"""


def first_paragraph(text):
    m = re.search(r"<main[^>]*>.*?<p[^>]*>(.*?)</p>", text, re.DOTALL)
    if not m:
        return ""
    p = re.sub(r"<[^>]+>", "", m.group(1))
    return re.sub(r"\s+", " ", html.unescape(p)).strip()


BOOK_SUFFIXES = tuple(dict.fromkeys(f" - {name}" for name in [*LANGS.values(), DEFAULT]))


def page_title(text):
    m = re.search(r"<title>(.*?)</title>", text, re.DOTALL)
    if not m:
        return ""
    title = html.unescape(m.group(1)).strip()
    for suffix in BOOK_SUFFIXES:
        if title.endswith(suffix):
            return title[:-len(suffix)].strip()
    return re.sub(r"\s+-\s+Mastering Ethereum$", "", title)


def summary_routes():
    summary = Path("src/SUMMARY.md")
    if not summary.exists():
        return []
    routes = []
    for m in re.finditer(r"\]\(\./([^)]+\.md)\)", summary.read_text(encoding="utf-8")):
        md = m.group(1)
        if md != "intro.md":
            routes.append(md[:-3] + ".html")
    return routes


def md_links(text):
    return re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', text)


def about_and_toc(lang, titles, routes):
    about_title, about_text, toc_title, all_langs = UI.get(lang, UI["en"])
    items = []
    for route in routes:
        if route in titles:
            items.append(
                f'<li><a href="{html.escape(route, quote=True)}">'
                f'{html.escape(titles[route])}</a></li>'
            )
    toc = f"<ol>\n{''.join(items)}\n</ol>" if items else ""
    fund_cta = {
        "ru": "Поддержите озвучку этой книги на русском →",
        "es": "Apoya el audiolibro en español →",
        "pt": "Apoie o audiolivro em português →",
        "vi": "Ủng hộ sách nói tiếng Việt →",
        "tr": "Türkçe sesli kitabı destekle →",
        "ja": "日本語版オーディオブックを支援する →",
        "ko": "한국어 오디오북 후원하기 →",
        "id": "Dukung buku audio Bahasa Indonesia →",
        "th": "สนับสนุนหนังสือเสียงภาษาไทย →",
        "zh": "支持中文版有声书 →",
    }.get(lang)
    cta = f'<p><a href="../donate.html#{lang}">{fund_cta}</a></p>\n' if fund_cta else ""
    return (
        f'<section id="about-edition">\n<h2>{about_title}</h2>\n'
        f"<p>{md_links(about_text)}</p>\n{cta}</section>\n"
        f'<nav id="toc">\n<h2>{toc_title}</h2>\n{toc}\n'
        f'<p><a href="../">{all_langs} →</a></p>\n</nav>\n'
    )


def iso_duration(seconds):
    s = max(0, int(round(seconds)))
    h, rem = divmod(s, 3600)
    m, sec = divmod(rem, 60)
    return f"PT{h}H{m}M{sec}S"


def process(path, lang, lang_root, langs_present, titles, routes, audio_entries):
    rel = path.relative_to(lang_root).as_posix()
    if rel == "404.html":
        return
    text = path.read_text(encoding="utf-8")

    if rel == "print.html":
        if 'name="robots"' not in text:
            text = text.replace("</head>", '<meta name="robots" content="noindex,follow">\n</head>', 1)
        path.write_text(text, encoding="utf-8")
        return

    text = re.sub(r'\s*<link\s+rel="alternate"\s+hreflang="[^"]*"[^>]*>', "", text)
    text = re.sub(r'\s*<link\s+rel="canonical"[^>]*>', "", text)
    text = re.sub(r'\s*<meta\s+name="google-site-verification"[^>]*>', "", text)
    text = re.sub(r'\s*<meta\s+property="og:[^"]*"[^>]*>', "", text)
    text = re.sub(r'\s*<meta\s+name="twitter:card"[^>]*>', "", text)
    text = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', "", text, flags=re.DOTALL)
    text = re.sub(r'\s*<section id="about-edition">.*?</nav>\n?', "", text, flags=re.DOTALL)
    text = re.sub(r'\s*<div style="margin:3rem 0 0;color:#8b949e">.*?</div>', "", text, flags=re.DOTALL)

    book = LANGS.get(lang, DEFAULT)
    chapter = page_title(text)
    has_audio = rel[:-5] in audio_entries if rel.endswith(".html") else False
    if lang == "en" and rel == "index.html" and audio_entries:
        new_title = f"{book} (with free audiobook)"
    else:
        new_title = f"{chapter} - {book}" if chapter else book
    url = f"{HOST}/{lang}/{rel}"

    desc_text = first_paragraph(text)[:(245 if has_audio else 300)]
    desc = f"{book} — {chapter}. {desc_text}".strip()
    if has_audio:
        desc = f"{desc[:345]} Free online edition with narrated audiobook."
    desc = desc[:400]
    desc_attr = html.escape(desc, quote=True)
    title_attr = html.escape(new_title, quote=True)

    text = re.sub(r"<title>.*?</title>", lambda _: f"<title>{html.escape(new_title)}</title>",
                  text, count=1, flags=re.DOTALL)
    text = re.sub(r'\s*<meta\s+name="description"[^>]*>', "", text, flags=re.IGNORECASE)

    alternates = [
        f'<link rel="alternate" hreflang="{alt}" href="{HOST}/{alt}/{html.escape(rel, quote=True)}">'
        for alt in langs_present
        if (Path(BASE) / alt / rel).exists()
    ]
    if (Path(BASE) / "en" / rel).exists():
        alternates.append(
            f'<link rel="alternate" hreflang="x-default" href="{HOST}/en/{html.escape(rel, quote=True)}">'
        )

    metas = (
        '<meta name="google-site-verification" '
        'content="2b5gGfVd9xo33rcFbaEgGnUjmkFU8dQ4H68LVMuQmGs">\n'
        f'<meta name="description" content="{desc_attr}">\n'
        f'<link rel="canonical" href="{html.escape(url, quote=True)}">\n'
        + "\n".join(alternates) + ("\n" if alternates else "")
        + f'<meta property="og:type" content="website">\n'
        f'<meta property="og:site_name" content="{html.escape(book, quote=True)}">\n'
        f'<meta property="og:title" content="{title_attr}">\n'
        f'<meta property="og:description" content="{desc_attr}">\n'
        f'<meta property="og:url" content="{html.escape(url, quote=True)}">\n'
        f'<meta name="twitter:card" content="summary">\n'
    )
    if rel == "index.html":
        ld = {
            "@context": "https://schema.org",
            "@type": "Book",
            "@id": f"{HOST}/{lang}/#book",
            "name": book,
            "inLanguage": lang,
            "bookFormat": "https://schema.org/EBook",
            "translationOfWork": {"@id": f"{HOST}/#book"},
            "author": AUTHORS,
            "license": "https://creativecommons.org/licenses/by-sa/4.0/",
            "isAccessibleForFree": True,
            "url": f"{HOST}/{lang}/",
            "about": {"@type": "Thing", "name": "Ethereum"},
        }
        if audio_entries:
            parts = [
                {
                    "@type": "AudioObject",
                    "name": entry.get("title", slug),
                    "url": f"{HOST}/{lang}/{slug}.html",
                    "duration": iso_duration(entry.get("duration_s", 0)),
                    "encodingFormat": "audio/mpeg",
                    "isAccessibleForFree": True,
                }
                for slug, entry in audio_entries.items()
            ]
            ld = {
                "@context": "https://schema.org",
                "@graph": [
                    ld,
                    {
                        "@type": "Audiobook",
                        "@id": f"{HOST}/{lang}/#audiobook",
                        "name": f"{book} (Audiobook)",
                        "inLanguage": lang,
                        "bookFormat": "https://schema.org/Audiobook",
                        "translationOfWork": {"@id": f"{HOST}/#book"},
                        "author": AUTHORS,
                        "isAccessibleForFree": True,
                        "url": f"{HOST}/{lang}/",
                        "duration": iso_duration(
                            sum(e.get("duration_s", 0) for e in audio_entries.values())
                        ),
                        "hasPart": parts,
                    },
                ],
            }
        metas += ('<script type="application/ld+json">\n'
                  + json.dumps(ld, ensure_ascii=False, indent=2)
                  + "\n</script>\n")

    text = text.replace("</head>", metas + "</head>", 1)

    if "</main>" in text:
        if rel == "index.html":
            block = about_and_toc(lang, titles, routes)
            main_m = re.search(r"(<main[^>]*>.*?<ul>.*?</ul>)(.*?)(</main>)", text, re.DOTALL)
            if main_m:
                text = text[:main_m.start()] + main_m.group(1) + "\n" + block + main_m.group(2) + main_m.group(3) + text[main_m.end():]
            else:
                text = text.replace("</main>", block + "\n</main>", 1)
        if lang in FOOTER_TEXT:
            link = f'<a href="{PULLS_URL}">pull request</a>'
            footer = FOOTER.format(text=FOOTER_TEXT[lang].format(link=link))
            text = text.replace("</main>", footer + "\n</main>", 1)
    elif lang in FOOTER_TEXT:
        link = f'<a href="{PULLS_URL}">pull request</a>'
        footer = FOOTER.format(text=FOOTER_TEXT[lang].format(link=link))
        text = text.replace("</body>", footer + "\n</body>", 1)
    path.write_text(text, encoding="utf-8")


def main():
    lang_roots = sorted(d for d in Path(BASE).iterdir() if d.is_dir())
    langs_present = [d.name for d in lang_roots if (d / "index.html").exists()]
    routes = summary_routes()
    manifests = {}
    for mf in Path("audio-manifest").glob("*.json"):
        entries = json.loads(mf.read_text(encoding="utf-8"))
        manifests[mf.stem] = {e["slug"]: e for e in entries}
    count = 0
    for lang_root in lang_roots:
        titles = {}
        for page in lang_root.rglob("*.html"):
            rel = page.relative_to(lang_root).as_posix()
            titles[rel] = page_title(page.read_text(encoding="utf-8"))
        audio_entries = manifests.get(lang_root.name, {})
        for page in lang_root.rglob("*.html"):
            process(page, lang_root.name, lang_root, langs_present, titles, routes, audio_entries)
            count += 1
    print(f"seo_inject: обработано {count} страниц")


if __name__ == "__main__":
    main()
