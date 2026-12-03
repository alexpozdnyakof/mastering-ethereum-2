<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="buy-me-a-token-button.png" width="174" height="41" alt="Buy Me a Tokens"></a>
<br>

# Осваиваем Ethereum, 2-е издание — мультиязычное издание

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

Бесплатная онлайн-версия книги **Mastering Ethereum, 2nd Edition** на 10 языках,
собранная из исходников [ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook)
(mdBook + gettext) и опубликованная на
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)**.

**[Читать онлайн](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/)**

| Язык | Код | Волна | Статус |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | опубликован |
| [🇪🇸 Испанский](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | опубликован |
| [🇧🇷 Португальский](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | опубликован |
| [🇻🇳 Вьетнамский](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | опубликован |
| [🇹🇷 Турецкий](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | опубликован |
| [🇯🇵 Японский](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | опубликован |
| [🇰🇷 Корейский](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | опубликован |
| [🇮🇩 Индонезийский](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | опубликован |
| [🇹🇭 Тайский](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | опубликован |
| [🇨🇳 Китайский](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | опубликован |
| [🇷🇺 Русский](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | опубликован |

Язык публикуется, когда его каталог переведён на ≥10% (контролируется в CI).

Перевод выполнен с помощью [Bookbabel](https://github.com/alexpozdnyakof/bookbabel). Если вы нашли ошибки — присылайте pull request.

## Авторы

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## Пайплайн

1. Исходный текст извлекается в gettext-каталоги (`po/messages.pot`) через
   `mdbook-xgettext` из [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers).
2. Непереведённые сегменты переводит LLM:
   `scripts/translate.py` (OpenAI-совместимый API; проверено с xAI/Grok;
   также работает с OpenRouter, Ollama).
3. Сборка подставляет переводы на лету:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`.
4. Обновления апстрима синхронизируются ежедневно
   (`.github/workflows/sync-upstream.yml`); изменившиеся сегменты помечаются
   `fuzzy`, и заново переводится только дельта.

## Локальная сборка

```bash
# закреплённая пара: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # английский (исходник)
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # русский
```

Синхронизация с апстримом:

```bash
git fetch upstream
git merge upstream/develop
```


## Лицензия

Эта работа распространяется по лицензии Creative Commons. В первые 12 месяцев после публикации она доступна по лицензии [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Attribution-NonCommercial-NoDerivatives). После этого периода она становится доступной по лицензии [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (Attribution-ShareAlike).

Переводы в этом репозитории распространяются по лицензии CC BY-SA 4.0
с указанием авторов оригинала, перечисленных выше.
