<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="buy-me-a-token-button.png" width="174" height="41" alt="Buy Me a Tokens"></a>
<br>

# Dominando Ethereum, 2ª edição — edição multilíngue

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

Edição on-line gratuita de **Mastering Ethereum, 2nd Edition** em 10 idiomas,
construída a partir das fontes de [ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook)
(mdBook + gettext) e publicada em
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)**.

**[Ler online](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/)**

| Idioma | Código | Onda | Status |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | publicado |
| [🇪🇸 Espanhol](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | publicado |
| [🇧🇷 Português](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | publicado |
| [🇻🇳 Vietnamita](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | publicado |
| [🇹🇷 Turco](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | publicado |
| [🇯🇵 Japonês](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | publicado |
| [🇰🇷 Coreano](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | publicado |
| [🇮🇩 Indonésio](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | publicado |
| [🇹🇭 Tailandês](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | publicado |
| [🇨🇳 Chinês](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | publicado |
| [🇷🇺 Russo](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | publicado |

Um idioma é publicado quando seu catálogo está traduzido em ≥10% (verificado no CI).

A tradução foi feita com o [Bookbabel](https://github.com/alexpozdnyakof/bookbabel). Se encontrar erros, envie um pull request.

## Autores

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## Pipeline

1. O texto-fonte é extraído para catálogos gettext (`po/messages.pot`) com
   `mdbook-xgettext` de [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers).
2. Os segmentos não traduzidos são traduzidos por um LLM:
   `scripts/translate.py` (API compatível com OpenAI; testado com xAI/Grok;
   também funciona com OpenRouter, Ollama).
3. A compilação substitui as traduções em tempo real:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`.
4. As atualizações do upstream são sincronizadas diariamente
   (`.github/workflows/sync-upstream.yml`); os segmentos alterados são
   marcados como `fuzzy` e apenas o delta é retraduzido.

## Compilação local

```bash
# par fixado: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # inglês (fonte)
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # russo
```

Sincronização com o upstream:

```bash
git fetch upstream
git merge upstream/develop
```


## Licença

Esta obra é licenciada sob Creative Commons. Nos primeiros 12 meses após a publicação, está disponível sob a licença [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Attribution-NonCommercial-NoDerivatives). Após esse período, passa a estar disponível sob a licença [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (Attribution-ShareAlike).

As traduções neste repositório são distribuídas sob CC BY-SA 4.0,
atribuindo aos autores originais listados acima.
