<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="buy-me-a-token-button.png" width="174" height="41" alt="Buy Me a Tokens"></a>
<br>

# 마스터링 이더리움, 2판 — 다국어판

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

**Mastering Ethereum, 2nd Edition**의 10개 언어 묣요 온라인판.
[ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook) 소스에서
(mdBook + gettext) 빌드되어
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)**에 게시되었습니다.

**[온라인으로 읽기](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/)**

| 언어 | 코드 | 웨이브 | 상태 |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | 게시됨 |
| [🇪🇸 스페인어](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | 게시됨 |
| [🇧🇷 포르투갈어](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | 게시됨 |
| [🇻🇳 베트남어](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | 게시됨 |
| [🇹🇷 튀르키예어](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | 게시됨 |
| [🇯🇵 일본어](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | 게시됨 |
| [🇰🇷 한국어](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | 게시됨 |
| [🇮🇩 인도네시아어](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | 게시됨 |
| [🇹🇭 태국어](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | 게시됨 |
| [🇨🇳 중국어](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | 게시됨 |
| [🇷🇺 러시아어](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | 게시됨 |

카탈로그가 10% 이상 번역되면 해당 언어가 게시됩니다 (CI가 강제).

번역은 [Bookbabel](https://github.com/alexpozdnyakof/bookbabel)로 만들어졌습니다. 오류를 발견하시면 pull request를 본내 주세요.

## 저자

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## 파이프라인

1. 소스 텍스트는 [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers)의
   `mdbook-xgettext`로 gettext 카탈로그(`po/messages.pot`)에 추출됩니다.
2. 미번역 세그먼트는 LLM이 번역합니다:
   `scripts/translate.py` (OpenAI 호환 API; xAI/Grok로 검증;
   OpenRouter, Ollama에서도 동작).
3. 빌드 시 번역이 즉시 삽입됩니다:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`.
4. 업스트림 업데이트는 매일 동기화됩니다
   (`.github/workflows/sync-upstream.yml`); 변경된 세그먼트는 `fuzzy`로
   표시되고 델타만 다시 번역됩니다.

## 로컬 빌드

```bash
# 고정된 조합: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # 영어 (소스)
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # 러시아어
```

업스트림과 동기화:

```bash
git fetch upstream
git merge upstream/develop
```


## 라이선스

이 작품은 Creative Commons 라이선스 하에 제공됩니다. 출판 후 처음 12개월 동안 [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Attribution-NonCommercial-NoDerivatives) 라이선스로 제공되며, 그 기간이 지나면 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (Attribution-ShareAlike) 라이선스로 제공됩니다.

이 리포지토리의 번역은 CC BY-SA 4.0에 따라 위에 나염된 원저자를 명시하여 배포됩니다.
