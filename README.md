<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="fuel-my-ai-button.png" width="178" height="41" alt="Fuel my AI"></a>
<br>

# Mastering Ethereum: 2nd Edition — Multilingual Edition

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

Free online edition of **Mastering Ethereum, 2nd Edition** in 10 languages,
built from the sources of [ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook)
(mdBook + gettext) and published on
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)**.

**[Listen online](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/)**

| Language | Code | Wave | Status |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | published |
| [🇪🇸 Spanish](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | published |
| [🇧🇷 Portuguese](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | published |
| [🇻🇳 Vietnamese](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | published |
| [🇹🇷 Turkish](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | published |
| [🇯🇵 Japanese](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | published |
| [🇰🇷 Korean](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | published |
| [🇮🇩 Indonesian](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | published |
| [🇹🇭 Thai](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | published |
| [🇨🇳 Chinese](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | published |
| [🇷🇺 Russian](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | published |

A language is published once its catalog is ≥10% translated (enforced in CI).

The translation is done with [Bookbabel](https://github.com/alexpozdnyakof/bookbabel). If you find errors, please send a pull request.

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
   [bookbabel](https://github.com/alexpozdnyakof/bookbabel) (Rust, any
   OpenAI-compatible API; tested with xAI/Grok; also works with OpenRouter,
   Ollama). Per-language term glossaries live in `glossaries/`
   (`bookbabel translate --glossary glossaries/glossary.<lang>.toml`).
   The legacy `scripts/translate.py` is kept for glossary annotations.
3. Build substitutes translations on the fly:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`.
4. Upstream updates are synced daily
   (`.github/workflows/sync-upstream.yml`); changed segments are marked
   `fuzzy` and only the delta gets re-translated.
5. The English edition also has a narrated audiobook (`bookbabel voice`,
   Grok TTS): code listings are explained aloud by an LLM narrator, chapters
   are published as the `audiobook` release asset and embedded into chapter
   pages by `scripts/audio_inject.py`.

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
./scripts/sync-upstream.sh   # stages the delta; review and commit
```


## License

This work is licensed under Creative Commons. For the first 12 months after publication, it is available under the [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) license (Attribution-NonCommercial-NoDerivatives). After that period, it becomes available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license (Attribution-ShareAlike).

Translations in this repository are distributed under CC BY-SA 4.0,
attributing the original authors listed above.
