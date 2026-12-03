<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="buy-me-a-token-button.png" width="174" height="41" alt="Buy Me a Tokens"></a>
<br>

# Dominando Ethereum, 2.ª edición — edición multilingüe

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

Edición en línea gratuita de **Mastering Ethereum, 2nd Edition** en 10 idiomas,
construida a partir de las fuentes de [ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook)
(mdBook + gettext) y publicada en
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)**.

**[Leer en línea](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/)**

| Idioma | Código | Oleada | Estado |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | publicado |
| [🇪🇸 Español](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | publicado |
| [🇧🇷 Portugués](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | publicado |
| [🇻🇳 Vietnamita](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | publicado |
| [🇹🇷 Turco](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | publicado |
| [🇯🇵 Japonés](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | publicado |
| [🇰🇷 Coreano](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | publicado |
| [🇮🇩 Indonesio](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | publicado |
| [🇹🇭 Tailandés](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | publicado |
| [🇨🇳 Chino](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | publicado |
| [🇷🇺 Ruso](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | publicado |

Un idioma se publica cuando su catálogo está traducido al ≥10% (controlado en CI).

La traducción se ha realizado con [Bookbabel](https://github.com/alexpozdnyakof/bookbabel). Si encuentras errores, envía un pull request.

## Autores

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## Pipeline

1. El texto fuente se extrae a catálogos gettext (`po/messages.pot`) con
   `mdbook-xgettext` de [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers).
2. Los segmentos sin traducir los traduce un LLM:
   `scripts/translate.py` (API compatible con OpenAI; probado con xAI/Grok;
   también funciona con OpenRouter, Ollama).
3. La compilación sustituye las traducciones al vuelo:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`.
4. Las actualizaciones del upstream se sincronizan a diario
   (`.github/workflows/sync-upstream.yml`); los segmentos modificados se
   marcan como `fuzzy` y solo se retraduce el delta.

## Compilación local

```bash
# pareja fijada: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # inglés (fuente)
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # ruso
```

Sincronización con upstream:

```bash
git fetch upstream
git merge upstream/develop
```


## Licencia

Esta obra se distribuye bajo Creative Commons. Durante los primeros 12 meses después de la publicación está disponible bajo la licencia [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Attribution-NonCommercial-NoDerivatives). Después de ese período pasa a estar disponible bajo la licencia [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (Attribution-ShareAlike).

Las traducciones de este repositorio se distribuyen bajo CC BY-SA 4.0,
atribuyendo a los autores originales enumerados arriba.
