#!/usr/bin/env python3
"""Пост-обработка HTML после mdbook build: SEO-теги + донат-баннер.

Для каждой book/<lang>/**/*.html:
- <meta name="description"> из первого абзаца (шаблон на языке страницы)
- Open Graph (og:title/description/url/type/site_name) + twitter:card
- <link rel="canonical"> с абсолютным URL
- локализованный донат-баннер перед </body> (ссылка на /donate.html)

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
    "en": ("Mastering Ethereum, 2nd Edition", "Support the project"),
    "ru": ("Осваиваем Ethereum, 2-е изд.", "Поддержать перевод"),
    "es": ("Dominando Ethereum, 2.ª ed.", "Apoyar la traducción"),
    "pt": ("Dominando Ethereum, 2ª ed.", "Apoiar a tradução"),
    "vi": ("Làm chủ Ethereum, ấn bản 2", "Ủng hộ bản dịch"),
    "tr": ("Mastering Ethereum, 2. baskı", "Çeviriyi destekle"),
    "ja": ("『マスタリング イーサリアム』第2版", "翻訳を支援する"),
    "ko": ("『마스터링 이더리움』 2판", "번역 지원하기"),
    "id": ("Menguasai Ethereum, edisi ke-2", "Dukung terjemahan"),
    "th": ("Mastering Ethereum ฉบับที่ 2", "สนับสนุนการแปล"),
    "zh": ("《精通以太坊》第2版", "支持翻译"),
}
DEFAULT = ("Mastering Ethereum, 2nd Edition", "Support the translation")

BANNER_TEXT = {
    "en": "Free community edition with narrated audiobook · Found an error in the original? Report it upstream · Enjoying it? Support the project with crypto:",
    "ru": "Перевод выполнен с помощью Grok-4.6 · Нашли ошибку — присылайте pull request · Перевод полезен? Поддержите автора криптой на токены:",
    "es": "Traducción realizada con Grok-4.6 · ¿Encontraste un error? Envía un pull request · ¿Te fue útil? Apoya al autor con cripto:",
    "pt": "Tradução feita com Grok-4.6 · Encontrou um erro? Envie um pull request · Foi útil? Apoie o autor com cripto:",
    "vi": "Bản dịch thực hiện bằng Grok-4.6 · Phát hiện lỗi? Gửi pull request · Hữu ích? Ủng hộ tác giả bằng tiền mã hóa:",
    "tr": "Grok-4.6 ile çevrilmiştir · Hata buldunuz mu? Pull request gönderin · Faydalı olduysa yazarı kripto ile destekleyin:",
    "ja": "Grok-4.6による翻訳 · 誤りを見つけたらpull requestを · 役に立ったら暗号資産で著者を支援:",
    "ko": "Grok-4.6으로 번역되었습니다 · 오류를 찾으셨나요? pull request를 본내 주세요 · 도움이 되었다면 암호화폐로 후원:",
    "id": "Diterjemahkan dengan Grok-4.6 · Menemukan kesalahan? Kirim pull request · Bermanfaat? Dukung penulis dengan kripto:",
    "th": "แปลโดย Grok-4.6 · พบข้อผิดพลาด? ส่ง pull request · มีประโยชน์? สนับสนุนผู้แปลด้วยคริปโต:",
    "zh": "由 Grok-4.6 翻译 · 发现错误请提交 pull request · 觉得有用？用加密货币支持译者:",
}
BANNER_DEFAULT = ("Translated with Grok-4.6 · Found an error? Send a pull request "
                  "· Was it useful? Support the author with crypto:")

BANNER = """<div style="max-width:800px;margin:3rem auto 2rem;padding:0 1.5rem">
<div style="border:1px solid #30363d;border-radius:12px;padding:1rem 1.4rem;
font-size:.85rem;color:#8b949e;text-align:center">
{text} <a href="{host}/donate.html" style="color:#f778ba;font-weight:600">Donate Page</a>
</div></div>"""


def first_paragraph(text):
    m = re.search(r"<main[^>]*>.*?<p[^>]*>(.*?)</p>", text, re.DOTALL)
    if not m:
        return ""
    p = re.sub(r"<[^>]+>", "", m.group(1))
    return re.sub(r"\s+", " ", html.unescape(p)).strip()


def process(path, lang):
    text = path.read_text(encoding="utf-8")
    url = f"{HOST}/{lang}/{path.name}"
    book, cta = LANGS.get(lang, DEFAULT)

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

    banner_text = BANNER_TEXT.get(lang, BANNER_DEFAULT)
    banner = BANNER.format(text=banner_text, host=HOST)
    text = text.replace("</body>", banner + "\n</body>", 1)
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
