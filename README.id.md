<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="buy-me-a-token-button.png" width="174" height="41" alt="Buy Me a Tokens"></a>
<br>

# Menguasai Ethereum, edisi ke-2 — edisi multibahasa

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

Edisi daring gratis **Mastering Ethereum, 2nd Edition** dalam 10 bahasa,
dibangun dari sumber [ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook)
(mdBook + gettext) dan diterbitkan di
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)**.

**[Baca online](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/)**

| Bahasa | Kode | Gelombang | Status |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | diterbitkan |
| [🇪🇸 Spanyol](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | diterbitkan |
| [🇧🇷 Portugis](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | diterbitkan |
| [🇻🇳 Vietnam](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | diterbitkan |
| [🇹🇷 Turki](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | diterbitkan |
| [🇯🇵 Jepang](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | diterbitkan |
| [🇰🇷 Korea](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | diterbitkan |
| [🇮🇩 Indonesia](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | diterbitkan |
| [🇹🇭 Thailand](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | diterbitkan |
| [🇨🇳 Tiongkok](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | diterbitkan |
| [🇷🇺 Rusia](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | diterbitkan |

Sebuah bahasa diterbitkan setelah katalognya diterjemahkan ≥10% (diawasi CI).

Terjemahan dibuat dengan [Bookbabel](https://github.com/alexpozdnyakof/bookbabel). Jika Anda menemukan kesalahan, silakan kirim pull request.

## Penulis

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## Pipeline

1. Teks sumber diekstrak ke katalog gettext (`po/messages.pot`) dengan
   `mdbook-xgettext` dari [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers).
2. Segmen yang belum diterjemahkan diterjemahkan oleh LLM:
   `scripts/translate.py` (API kompatibel OpenAI; teruji dengan xAI/Grok;
   juga bekerja dengan OpenRouter, Ollama).
3. Build menyisipkan terjemahan secara langsung:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`.
4. Pembaruan upstream disinkronkan setiap hari
   (`.github/workflows/sync-upstream.yml`); segmen yang berubah ditandai
   `fuzzy` dan hanya delta yang diterjemahkan ulang.

## Build lokal

```bash
# pasangan versi yang dikunci: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # Inggris (sumber)
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # Rusia
```

Sinkronisasi dengan upstream:

```bash
git fetch upstream
git merge upstream/develop
```


## Lisensi

Karya ini dilisensikan di bawah Creative Commons. Selama 12 bulan pertama setelah penerbitan, karya tersedia di bawah lisensi [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Attribution-NonCommercial-NoDerivatives). Setelah periode itu, karya tersedia di bawah lisensi [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (Attribution-ShareAlike).

Terjemahan dalam repositori ini didistribusikan di bawah CC BY-SA 4.0,
dengan atribusi kepada penulis asli yang tercantum di atas.
