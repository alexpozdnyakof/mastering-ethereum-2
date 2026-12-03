#!/usr/bin/env python3
"""Пост-обработка HTML после mdbook build: SEO-теги + футер про pull request.

Для каждой book/<lang>/**/*.html:
- <meta name="description"> из первого абзаца (шаблон на языке страницы)
- Open Graph (og:title/description/url/type/site_name) + twitter:card
- <link rel="canonical"> с абсолютным URL
- локализованный футер «нашли ошибку — создайте pull request» перед </body>
  (только для переведённых языков; английская версия — без футера)

Использование:
    python3 scripts/seo_inject.py book \
        https://alexpozdnyakof.github.io/mastering-ethereum-2
"""

import html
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


def process(path, lang):
    text = path.read_text(encoding="utf-8")
    url = f"{HOST}/{lang}/{path.name}"
    book = LANGS.get(lang, DEFAULT)

    title_m = re.search(r"<title>(.*?)</title>", text)
    title = html.unescape(title_m.group(1)).strip() if title_m else book

    desc_text = first_paragraph(text)[:300].replace('"', "'")
    desc = f"{book} — {title.split(' - ')[0]}. {desc_text}".strip()[:400]

    metas = (
        '<meta name="google-site-verification" '
        'content="2b5gGfVd9xo33rcFbaEgGnUjmkFU8dQ4H68LVMuQmGs">\n'
        f'<meta name="description" content="{desc}">\n'
        f'<link rel="canonical" href="{url}">\n'
        f'<meta property="og:type" content="website">\n'
        f'<meta property="og:site_name" content="{book}">\n'
        f'<meta property="og:title" content="{title}">\n'
        f'<meta property="og:description" content="{desc}">\n'
        f'<meta property="og:url" content="{url}">\n'
        f'<meta name="twitter:card" content="summary">\n'
    )
    text = text.replace("</head>", metas + "</head>", 1)

    if lang in FOOTER_TEXT:
        link = f'<a href="{PULLS_URL}">pull request</a>'
        footer = FOOTER.format(text=FOOTER_TEXT[lang].format(link=link))
        if "</main>" in text:
            text = text.replace("</main>", footer + "\n</main>", 1)
        else:
            text = text.replace("</body>", footer + "\n</body>", 1)
    path.write_text(text, encoding="utf-8")


def main():
    count = 0
    for lang_dir in sorted(Path(BASE).iterdir()):
        if not lang_dir.is_dir():
            continue
        for page in lang_dir.rglob("*.html"):
            process(page, lang_dir.name)
            count += 1
    print(f"seo_inject: обработано {count} страниц")


if __name__ == "__main__":
    main()
