# Mastering Ethereum: 2nd Edition — Multilingual Edition

Онлайн-версия книги **Mastering Ethereum, 2nd Edition** на нескольких языках.
Собирается из исходников [ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook)
(mdBook + gettext) и публикуется на GitHub Pages:

**[alexpozdnyakof.github.io/mastering-ethereum-2](https://alexpozdnyakof.github.io/mastering-ethereum-2)**

| Язык | Код | Волна | Статус |
|---|---|---|---|
| 🇷🇺 Русский | `ru` | 1 | в работе, публикуется |
| 🇪🇸 Испанский | `es` | 1 | PO создан |
| 🇧🇷 Португальский | `pt` | 1 | PO создан |
| 🇻🇳 Вьетнамский | `vi` | 1 | PO создан |
| 🇹🇷 Турецкий | `tr` | 1 | PO создан |
| 🇯🇵 Японский | `ja` | 2 | PO создан |
| 🇰🇷 Корейский | `ko` | 2 | PO создан |
| 🇮🇩 Индонезийский | `id` | 2 | PO создан |
| 🇹🇭 Тайский | `th` | 2 | PO создан |
| 🇨🇳 Китайский | `zh` | 3 | PO создан (нужны зеркала за GFW) |

Язык публикуется на сайте при заполненности PO ≥10% (проверка в CI).

Английский текст остаётся в репозитории: из него генерируется
каталог переводов (`po/messages.pot`) и с ним синхронизируется апстрим.

## Authors / Авторы

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavovyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## Как устроен перевод

1. Текст книги из `src/` извлекается в gettext-каталоги `po/*.po`
   (утилита `mdbook-xgettext` из [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers)).
2. Непереведённые сегменты переводятся LLM: `scripts/translate.py`
   (OpenAI-совместимый API, ключ — в переменной окружения `OPENAI_API_KEY`;
   зависимость: `python3 -m venv .venv && .venv/bin/pip install polib`).
3. Сборка подставляет переводы на лету:
   `MDBOOK_PREPROCESSOR__GETTEXT__PO_FILE=po/ru.po mdbook build -d book/ru`.
4. Обновления оригинала подтягиваются автоматически
   (`.github/workflows/sync-upstream.yml`), изменившиеся сегменты
   помечаются `fuzzy` и переводятся повторно только они.

## Локальная сборка

```bash
# версии должны совпадать: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # английская версия
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # русская версия
```

Синхронизация с апстримом:

```bash
git fetch upstream
git merge upstream/develop
```

## Поддержать / Donate

[Страница донатов](https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html)

## License

This work is licensed under Creative Commons. For the first 12 months after publication, it is available under the [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) license (Attribution-NonCommercial-NoDerivatives). After that period, it becomes available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license (Attribution-ShareAlike).

Translations in this repository are distributed under CC BY-SA 4.0,
attributing the original authors listed above.
