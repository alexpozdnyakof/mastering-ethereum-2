# Mastering Ethereum: 2nd Edition — Multilingual Edition

Free online edition of **Mastering Ethereum, 2nd Edition** in 10 languages.
Built from the sources of [ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook)
(mdBook + gettext) and published on GitHub Pages:

**[alexpozdnyakof.github.io/mastering-ethereum-2](https://alexpozdnyakof.github.io/mastering-ethereum-2)**

| Language | Code | Wave | Status |
|---|---|---|---|
| 🇷🇺 Russian | `ru` | 1 | published |
| 🇪🇸 Spanish | `es` | 1 | published |
| 🇧🇷 Portuguese | `pt` | 1 | published |
| 🇻🇳 Vietnamese | `vi` | 1 | translating |
| 🇹🇷 Turkish | `tr` | 1 | translating |
| 🇯🇵 Japanese | `ja` | 2 | planned |
| 🇰🇷 Korean | `ko` | 2 | planned |
| 🇮🇩 Indonesian | `id` | 2 | planned |
| 🇹🇭 Thai | `th` | 2 | planned |
| 🇨🇳 Chinese | `zh` | 3 | planned (needs mirrors beyond GFW) |

A language is published once its catalog is ≥10% translated (enforced in CI).

Readme in your language:
[Русский](README.ru.md) ·
[Español](README.es.md) ·
[Português](README.pt.md) ·
[Tiếng Việt](README.vi.md) ·
[Türkçe](README.tr.md) ·
[日本語](README.ja.md) ·
[한국어](README.ko.md) ·
[Bahasa Indonesia](README.id.md) ·
[ไทย](README.th.md) ·
[中文](README.zh.md)

## About the translation

The book is translated by a **custom translation agent** powered by the
**Grok-4.6** model (two-pass pipeline: bulk translation on `low` reasoning
effort, code-heavy segments re-translated on `medium`). Translation catalogs
live in `po/*.po`, so fixing a sentence is a one-line pull request.

Found a mistake? **Please send a pull request** — the fastest way to improve
the book for everyone.

Was the translation useful? Support the author with a crypto donation —
**[Buy Me a Tokens](https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html)**
(XMR, BTC, ETH/USDC on all EVM networks, USDT-TRC20, SOL, TON).

## Authors

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## Pipeline

1. Source text is extracted into gettext catalogs (`po/messages.pot`) with
   `mdbook-xgettext` from [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers).
2. Untranslated segments are translated by an LLM:
   `scripts/translate.py` (OpenAI-compatible API; tested with xAI/Grok;
   also works with OpenRouter, Ollama).
3. Build substitutes translations on the fly:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`.
4. Upstream updates are synced daily
   (`.github/workflows/sync-upstream.yml`); changed segments are marked
   `fuzzy` and only the delta gets re-translated.

## Local build

```bash
# pinned pair: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # English (source)
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # Russian
```

Sync with upstream:

```bash
git fetch upstream
git merge upstream/develop
```

## Donate

**[Buy Me a Tokens](https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html)**

## License

This work is licensed under Creative Commons. For the first 12 months after publication, it is available under the [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) license (Attribution-NonCommercial-NoDerivatives). After that period, it becomes available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license (Attribution-ShareAlike).

Translations in this repository are distributed under CC BY-SA 4.0,
attributing the original authors listed above.
