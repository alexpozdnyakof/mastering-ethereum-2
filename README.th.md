<a href="https://alexpozdnyakof.github.io/mastering-ethereum-2/donate.html"><img src="buy-me-a-token-button.png" width="174" height="41" alt="Buy Me a Tokens"></a>
<br>

# Mastering Ethereum ฉบับที่ 2 — ฉบับหลายภาษา

[English (audio)](README.md) | [Español](README.es.md) | [Português](README.pt.md) | [Tiếng Việt](README.vi.md) | [Türkçe](README.tr.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Bahasa Indonesia](README.id.md) | [ไทย](README.th.md) | [中文](README.zh.md) | [Русский](README.ru.md)

**Mastering Ethereum, 2nd Edition** ฉบับออนไลน์ฟรีใน 10 ภาษา
สร้างจากซอร์สของ [ethereumbook/ethereumbook](https://github.com/ethereumbook/ethereumbook)
(mdBook + gettext) และเผยแพร่บน
**[GitHub Pages](https://alexpozdnyakof.github.io/mastering-ethereum-2)**

**[อ่านออนไลน์](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/)**

| ภาษา | รหัส | คลื่น | สถานะ |
|---|---|---|---|
| [🇬🇧 English (audio)](https://alexpozdnyakof.github.io/mastering-ethereum-2/en/) | `en` | — | เผยแพร่แล้ว |
| [🇪🇸 สเปน](https://alexpozdnyakof.github.io/mastering-ethereum-2/es/) | `es` | 1 | เผยแพร่แล้ว |
| [🇧🇷 โปรตุเกส](https://alexpozdnyakof.github.io/mastering-ethereum-2/pt/) | `pt` | 1 | เผยแพร่แล้ว |
| [🇻🇳 เวียดนาม](https://alexpozdnyakof.github.io/mastering-ethereum-2/vi/) | `vi` | 1 | เผยแพร่แล้ว |
| [🇹🇷 ตุรกี](https://alexpozdnyakof.github.io/mastering-ethereum-2/tr/) | `tr` | 1 | เผยแพร่แล้ว |
| [🇯🇵 ญี่ปุ่น](https://alexpozdnyakof.github.io/mastering-ethereum-2/ja/) | `ja` | 2 | เผยแพร่แล้ว |
| [🇰🇷 เกาหลี](https://alexpozdnyakof.github.io/mastering-ethereum-2/ko/) | `ko` | 2 | เผยแพร่แล้ว |
| [🇮🇩 อินโดนีเซีย](https://alexpozdnyakof.github.io/mastering-ethereum-2/id/) | `id` | 2 | เผยแพร่แล้ว |
| [🇹🇭 ไทย](https://alexpozdnyakof.github.io/mastering-ethereum-2/th/) | `th` | 2 | เผยแพร่แล้ว |
| [🇨🇳 จีน](https://alexpozdnyakof.github.io/mastering-ethereum-2/zh/) | `zh` | 3 | เผยแพร่แล้ว |
| [🇷🇺 รัสเซีย](https://alexpozdnyakof.github.io/mastering-ethereum-2/ru/) | `ru` | 1 | เผยแพร่แล้ว |

ภาษาจะถูกเผยแพร่เมื่อแคตตาล็อกแปลครบ ≥10% (CI บังคับ)

คำแปลนี้จัดทำด้วย [Bookbabel](https://github.com/alexpozdnyakof/bookbabel) หากพบข้อผิดพลาด โปรดส่ง pull request

## ผู้เขียน

- [Andreas M. Antonopoulos](https://github.com/aantonop)
- [Gavin Wood](https://github.com/gavofyork)
- [Carlo Parisi](https://github.com/ManInBlackie)
- [Alessandro Mazza](https://github.com/alessandromazza98)
- [Niccolò Pozzolini](https://github.com/choco-cupcake)

## Pipeline

1. ข้อความต้นฉบับถูกดึงออกเป็นแคตตาล็อก gettext (`po/messages.pot`)
   ด้วย `mdbook-xgettext` จาก [mdbook-i18n-helpers](https://github.com/google/mdbook-i18n-helpers)
2. ส่วนที่ยังไม่ได้แปลถูกแปลโดย LLM:
   `scripts/translate.py` (API เข้ากันได้กับ OpenAI; ทดสอบกับ xAI/Grok;
   ใช้กับ OpenRouter, Ollama ได้ด้วย)
3. การ build แทรกคำแปลทันที:
   `MDBOOK_BOOK__LANGUAGE=<lang> mdbook build -d book/<lang>`
4. อัปเดตจาก upstream ถูกซิงก์ทุกวัน
   (`.github/workflows/sync-upstream.yml`); ส่วนที่เปลี่ยนแปลงถูกติดป้าย
   `fuzzy` และแปลใหม่เฉพาะส่วนต่าง

## Build ในเครื่อง

```bash
# คู่เวอร์ชันที่ล็อก: mdbook 0.4.40 + i18n-helpers 0.3.5 (--locked)
cargo install --version 0.4.40 mdbook
cargo install --version 0.3.5 --locked mdbook-i18n-helpers

mdbook build -d book/en                       # อังกฤษ (ต้นฉบับ)
MDBOOK_BOOK__LANGUAGE=ru \
  mdbook build -d book/ru                     # รัสเซีย
```

ซิงก์กับ upstream:

```bash
git fetch upstream
git merge upstream/develop
```


## สัญญาอนุญาต

ผลงานนี้อยู่ภายใต้ Creative Commons ใน 12 เดือนแรกหลังเผยแพร่ จะใช้ภายใต้สัญญา [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (Attribution-NonCommercial-NoDerivatives) หลังจากนั้นจะเปลี่ยนเป็นสัญญา [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (Attribution-ShareAlike)

การแปลใน repo นี้เผยแพร่ภายใต้ CC BY-SA 4.0
โดยให้เครดิตผู้เขียนต้นฉบับที่ระบุไว้ข้างต้น
