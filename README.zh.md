<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="buy-me-a-token-button.png" width="174" height="41" alt="Buy Me a Tokens"></a>
<br>

# 《精通以太坊》第2版 — 多语言版

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

**Mastering Ethereum, 2nd Edition** 的 10 语言免费在线版，
基于 [ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook) 的源文件构建
（mdBook + gettext），发布在
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)**。

**[在线阅读](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/)**

| 语言 | 代码 | 批次 | 状态 |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | 已发布 |
| [🇪🇸 西班牙语](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | 已发布 |
| [🇧🇷 葡萄牙语](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | 已发布 |
| [🇻🇳 越南语](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | 已发布 |
| [🇹🇷 土耳其语](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | 已发布 |
| [🇯🇵 日语](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | 已发布 |
| [🇰🇷 韩语](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | 已发布 |
| [🇮🇩 印尼语](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | 已发布 |
| [🇹🇭 泰语](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | 已发布 |
| [🇨🇳 中文](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | 已发布 |
| [🇷🇺 俄语](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | 已发布 |

目录翻译达到 ≥10% 后，该语言即发布（由 CI 强制执行）。

翻译由 [Bookbabel](https://github.com/alexpozdnyakof/bookbabel) 完成。如发现错误，请提交 pull request。

## 作者

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## 流水线

1. 源文本通过 [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers) 的
   `mdbook-xgettext` 提取为 gettext 目录（`po/messages.pot`）。
2. 未翻译的段落由 LLM 翻译：
   `scripts/translate.py`（OpenAI 兼容 API；已在 xAI/Grok 上验证；
   也适用于 OpenRouter、Ollama）。
3. 构建时实时替换翻译：
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`。
4. 上游更新每日同步
   （`.github/workflows/sync-upstream.yml`）；变更的段落标记为 `fuzzy`，
   仅重新翻译差异部分。

## 本地构建

```bash
# 锁定的版本组合：mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # 英语（原文）
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # 俄语
```

与上游同步：

```bash
git fetch upstream
git merge upstream/develop
```


## 许可

本作品采用知识共享许可。在出版后的前 12 个月内，采用
[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)
（署名-非商业性使用-禁止演绎）许可；此后转为
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
（署名-相同方式共享）许可。

本仓库中的翻译采用 CC BY-SA 4.0 许可发布，
并署名上述原作者。
