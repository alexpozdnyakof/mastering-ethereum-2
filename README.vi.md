<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="buy-me-a-token-button.png" width="174" height="41" alt="Buy Me a Tokens"></a>
<br>

# Làm chủ Ethereum, ấn bản 2 — bản đa ngôn ngữ

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

Bản trực tuyến miễn phí của **Mastering Ethereum, 2nd Edition** bằng 10 ngôn ngữ,
được xây dựng từ mã nguồn của [ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook)
(mdBook + gettext) và xuất bản trên
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)**.

**[Đọc trực tuyến](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/)**

| Ngôn ngữ | Mã | Đợt | Trạng thái |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | đã xuất bản |
| [🇪🇸 Tiếng Tây Ban Nha](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | đã xuất bản |
| [🇧🇷 Tiếng Bồ Đào Nha](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | đã xuất bản |
| [🇻🇳 Tiếng Việt](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | đã xuất bản |
| [🇹🇷 Tiếng Thổ Nhĩ Kỳ](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | đã xuất bản |
| [🇯🇵 Tiếng Nhật](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | đã xuất bản |
| [🇰🇷 Tiếng Hàn](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | đã xuất bản |
| [🇮🇩 Tiếng Indonesia](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | đã xuất bản |
| [🇹🇭 Tiếng Thái](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | đã xuất bản |
| [🇨🇳 Tiếng Trung](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | đã xuất bản |
| [🇷🇺 Tiếng Nga](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | đã xuất bản |

Một ngôn ngữ được xuất bản khi danh mục của nó được dịch ≥10% (CI kiểm soát).

Bản dịch được thực hiện bằng [Bookbabel](https://github.com/alexpozdnyakof/bookbabel). Nếu bạn phát hiện lỗi, vui lòng gửi pull request.

## Tác giả

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## Pipeline

1. Văn bản gốc được trích xuất vào các danh mục gettext (`po/messages.pot`)
   bằng `mdbook-xgettext` từ [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers).
2. Các đoạn chưa dịch được dịch bởi LLM:
   `scripts/translate.py` (API tương thích OpenAI; đã thử với xAI/Grok;
   cũng hoạt động với OpenRouter, Ollama).
3. Bản dựng thay thế các bản dịch ngay lập tức:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`.
4. Các cập nhật từ upstream được đồng bộ hàng ngày
   (`.github/workflows/sync-upstream.yml`); các đoạn thay đổi được đánh dấu
   `fuzzy` và chỉ phần chênh lệch được dịch lại.

## Dựng local

```bash
# cặp phiên bản cố định: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # tiếng Anh (nguồn)
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # tiếng Nga
```

Đồng bộ với upstream:

```bash
git fetch upstream
git merge upstream/develop
```


## Giấy phép

Tác phẩm này được cấp phép theo Creative Commons. Trong 12 tháng đầu sau khi xuất bản, nó có sẵn theo giấy phép [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Attribution-NonCommercial-NoDerivatives). Sau thởi gian đó, nó chuyển sang giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (Attribution-ShareAlike).

Các bản dịch trong kho lưu trữ này được phân phối theo CC BY-SA 4.0,
có ghi công các tác giả gốc được liệt kê ở trên.
