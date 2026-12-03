<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="buy-me-a-token-button.png" width="174" height="41" alt="Buy Me a Tokens"></a>
<br>

# Mastering Ethereum, 2. baskı — çok dilli baskı

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

**Mastering Ethereum, 2nd Edition** kitabının 10 dilde ücretsiz çevrim içi sürümü,
[ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook) kaynaklarından
(mdBook + gettext) derlenmiş ve
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)** üzerinde yayımlanmıştır.

**[Çevrimiçi oku](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/)**

| Dil | Kod | Dalga | Durum |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | yayımlandı |
| [🇪🇸 İspanyolca](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | yayımlandı |
| [🇧🇷 Portekizce](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | yayımlandı |
| [🇻🇳 Vietnamca](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | yayında |
| [🇹🇷 Türkçe](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | yayında |
| [🇯🇵 Japonca](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | yayında |
| [🇰🇷 Korece](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | yayında |
| [🇮🇩 Endonezce](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | yayında |
| [🇹🇭 Tayca](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | yayında |
| [🇨🇳 Çince](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | yayında |
| [🇷🇺 Rusça](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | yayımlandı |

Bir dil, kataloğu ≥%10 çevrildiğinde yayımlanır (CI denetler).

Çeviri [Bookbabel](https://github.com/alexpozdnyakof/bookbabel) ile yapılmıştır. Hata bulursanız lütfen pull request gönderin.

## Yazarlar

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## Pipeline

1. Kaynak metin, [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers)
   içindeki `mdbook-xgettext` ile gettext kataloglarına (`po/messages.pot`) çıkarılır.
2. Çevrilmemiş segmentler bir LLM tarafından çevrilir:
   `scripts/translate.py` (OpenAI uyumlu API; xAI/Grok ile test edilmiştir;
   OpenRouter, Ollama ile de çalışır).
3. Derleme çevirileri anında yerleştirir:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`.
4. Güncellemeler günlük olarak senkronize edilir
   (`.github/workflows/sync-upstream.yml`); değişen segmentler `fuzzy`
   işaretlenir ve yalnızca delta yeniden çevrilir.

## Yerel derleme

```bash
# sabitlenmiş çift: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # İngilizce (kaynak)
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # Rusça
```

Upstream ile senkronizasyon:

```bash
git fetch upstream
git merge upstream/develop
```

## Lisans

Bu eser Creative Commons lisansı altındadır. Yayımdan sonraki ilk 12 ay boyunca [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Attribution-NonCommercial-NoDerivatives) lisansıyla sunulur. Bu sürenin ardından [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (Attribution-ShareAlike) lisansıyla sunulur.

Bu depodaki çeviriler CC BY-SA 4.0 kapsamında, yukarıda listelenen
özgün yazarlar atıflanarak dağıtılır.

Çeviri [Bookbabel](https://github.com/alexpozdnyakof/bookbabel) ile yapılmıştır. Hata bulursanız lütfen pull request gönderin.
