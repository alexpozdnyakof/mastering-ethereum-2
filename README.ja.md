<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="buy-me-a-token-button.png" width="174" height="41" alt="Buy Me a Tokens"></a>
<br>

# マスタリング イーサリアム、第2版 — 多言語版

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

**Mastering Ethereum, 2nd Edition** の10言語版オンライン無料公開。
[ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook) のソースから
(mdBook + gettext) ビルドされ、
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)** で公開されています。

**[オンラインで読む](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/)**

| 言語 | コード | ウェーブ | 状態 |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | 公開済み |
| [🇪🇸 スペイン語](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | 公開済み |
| [🇧🇷 ポルトガル語](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | 公開済み |
| [🇻🇳 ベトナム語](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | 公開中 |
| [🇹🇷 トルコ語](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | 公開中 |
| [🇯🇵 日本語](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | 公開中 |
| [🇰🇷 韓国語](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | 公開中 |
| [🇮🇩 インドネシア語](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | 公開中 |
| [🇹🇭 タイ語](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | 公開中 |
| [🇨🇳 中国語](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | 公開中 |
| [🇷🇺 ロシア語](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | 公開済み |

カタログが10%以上翻訳されるとその言語が公開されます (CIで強制)。

翻訳は [Bookbabel](https://github.com/alexpozdnyakof/bookbabel) によって行われています。誤りを見つけた場合は、pull request をお送りください。

## 著者

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## パイプライン

1. ソーステキストは [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers) の
   `mdbook-xgettext` で gettext カタログ (`po/messages.pot`) に抽出されます。
2. 未翻訳のセグメントはLLMによって翻訳されます:
   `scripts/translate.py` (OpenAI互換API; xAI/Grokで検証済み;
   OpenRouter、Ollamaでも動作)。
3. ビルド時に翻訳がその場で差し込まれます:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`。
4. アップストリームの更新は毎日同期されます
   (`.github/workflows/sync-upstream.yml`); 変更されたセグメントは `fuzzy`
   とマークされ、差分のみが再翻訳されます。

## ローカルビルド

```bash
# 固定バージョンの組み合わせ: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # 英語 (ソース)
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # ロシア語
```

アップストリームとの同期:

```bash
git fetch upstream
git merge upstream/develop
```


## ライセンス

この作品は Creative Commons ライセンスの下で提供されています。出版後最初の12か月間は [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Attribution-NonCommercial-NoDerivatives) ライセンス、その期間後は [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (Attribution-ShareAlike) ライセンスで提供されます。

このリポジトリの翻訳は CC BY-SA 4.0 の下で、上記の原著者への帰属を付して配布されます。
