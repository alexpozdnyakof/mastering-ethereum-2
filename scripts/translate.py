#!/usr/bin/env python3
"""LLM-перевод PO-каталогов книги.

Отправляет непереведённые (или fuzzy) сегменты gettext-каталога в LLM
через OpenAI-совместимый API и записывает перевод обратно в PO-файл.

Использование:
    export OPENAI_API_KEY=sk-...
    python3 scripts/translate.py --po po/ru.po --lang "Russian" \
        --model gpt-4o-mini --base-url https://api.openai.com/v1

Провайдеры (API совместимы с OpenAI, меняется только base-url и модель):
    OpenAI    https://api.openai.com/v1
    xAI/Grok  https://api.x.ai/v1
    OpenRouter https://openrouter.ai/api/v1
    локально  http://localhost:11434/v1 (Ollama) и т.п.

Опции окружения:
    OPENAI_API_KEY   — ключ API (обязательно)
    OPENAI_BASE_URL  — переопределяет --base-url
"""

import argparse
import os
import re
import sys
import time
from pathlib import Path

import polib


def load_dotenv():
    """Подхватывает .env рядом с репо, не перезаписывая существующие env."""
    env_file = Path(__file__).resolve().parent.parent / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))

GLOSSARY = {
    "Russian": {
        "smart contract": "смарт-контракт",
        "reentrancy": "реентерабельность",
        "gas": "газ",
        "blockchain": "блокчейн",
        "wallet": "кошелёк",
        "private key": "закрытый ключ",
        "transaction": "транзакция",
        "overflow": "переполнение",
        "underflow": "антипереполнение",
        "stake": "стейк",
        "validator": "валидатор",
        "decorator": "декоратор",
        "modifier": "модификатор",
    },
    "Japanese": {
        "smart contract": "スマートコントラクト",
        "reentrancy": "再入可能性",
        "gas": "ガス",
        "blockchain": "ブロックチェーン",
        "wallet": "ウォレット",
        "private key": "秘密鍵",
        "transaction": "トランザクション",
        "overflow": "オーバーフロー",
        "underflow": "アンダーフロー",
        "stake": "ステーク",
        "validator": "バリデーター",
        "decorator": "デコレーター",
        "modifier": "修飾子",
    },
    "Korean": {
        "smart contract": "스마트 컨트랙트",
        "reentrancy": "재진입",
        "gas": "가스",
        "blockchain": "블록체인",
        "wallet": "지갑",
        "private key": "개인 키",
        "transaction": "트랜잭션",
        "overflow": "오버플로우",
        "underflow": "언더플로우",
        "stake": "스테이크",
        "validator": "검증인",
        "decorator": "데코레이터",
        "modifier": "수정자",
    },
    "Indonesian": {
        "smart contract": "kontrak pintar",
        "reentrancy": "reentrancy",
        "gas": "gas",
        "blockchain": "blockchain",
        "wallet": "dompet",
        "private key": "kunci privat",
        "transaction": "transaksi",
        "overflow": "overflow",
        "underflow": "underflow",
        "stake": "stake",
        "validator": "validator",
        "decorator": "dekorator",
        "modifier": "modifier",
    },
    "Thai": {
        "smart contract": "สัญญาอัจฉริยะ",
        "reentrancy": "reentrancy",
        "gas": "แก๊ส",
        "blockchain": "บล็อกเชน",
        "wallet": "กระเป๋าเงิน",
        "private key": "กุญแจส่วนตัว",
        "transaction": "ธุรกรรม",
        "overflow": "โอเวอร์โฟลว์",
        "underflow": "อันเดอร์โฟลว์",
        "stake": "สเตค",
        "validator": "วาลิเดเตอร์",
        "decorator": "ดีคอเรเตอร์",
        "modifier": "โมดิฟายเออร์",
    },
    "Chinese": {
        "smart contract": "智能合约",
        "reentrancy": "重入",
        "gas": "燃料",
        "blockchain": "区块链",
        "wallet": "钱包",
        "private key": "私钥",
        "transaction": "交易",
        "overflow": "溢出",
        "underflow": "下溢",
        "stake": "质押",
        "validator": "验证者",
        "decorator": "装饰器",
        "modifier": "修饰器",
    },
}

SYSTEM_TEMPLATE = """You are a professional technical translator translating \
"Mastering Ethereum, 2nd Edition" (O'Reilly) into {lang}.

Rules:
1. Translate the segment to {lang}. Preserve Markdown formatting exactly \
(links, code spans, bold, italics, lists).
2. NEVER translate code: text inside backticks, identifiers, function names, \
file names, URLs must stay unchanged.
3. Keep placeholders like {{name}}, %s, [text](url) intact.
4. Use the established terminology consistently:
{glossary}
5. Tone: technical, precise, same style as the original. \
Address the reader as in the original text.
6. Output ONLY the translated segment, nothing else."""

BATCH_SIZE = 32  # сегментов за запрос (крупный батч = выше hit-rate кэша)

# Стабильный «гайд стиля», дополняющий системный промпт до ~1k+ токенов.
# Нужен, чтобы запросы попадали под порог автокэширования провайдера:
# повторный input идёт по цене cached input (у grok-4.6: $0.50 vs $2.00).
# Содержимое НЕ менять без необходимости — любое изменение инвалидирует кэш.
CACHE_PAD = """

## Style guide (reference material — follow consistently)

### Formatting
- Preserve all Markdown exactly: link targets, code spans with backticks,
  bold/italic markers, heading levels, list structure, blockquote markers.
- Never translate content inside backticks: identifiers, commands, file names.
- Never translate URL paths; keep query strings unchanged.
- Keep numeric formats as in the source (1,000,000.5 stays as is).

### Numbers, units, notation
- Keep gas amounts, ether amounts and addresses exactly as written.
- Translate unit words when they are prose ("10 days" -> "10 дней"),
  keep symbolic notation unchanged ("10 days" inside code stays).
- Hex values (0x...) are never altered.

### Tone
- Technical, precise, neutral. The book addresses the reader directly.
- Prefer established translations of technical terms; do not invent new ones.
- When a term has no established translation, keep the English term.

### Common patterns in this book
- Chapter cross-references ("As we saw in Chapter 7") must keep the chapter
  number intact and point to the same chapter.
- Warnings and notes starting with "Note"/"Warning" keep their marker style.
- Function signatures and decorators are code: never translate them.
- Smart contract, transaction, block, address, wallet, key, signature,
  gas, opcode, bytecode, compiler, deployment are core domain terms:
  translate them the same way every time.
"""


def needs_translation(entry, args):
    if entry.msgid.strip() == "":
        return False
    if entry.flags and "fuzzy" in entry.flags:
        if not args.include_fuzzy:
            return False
    elif entry.msgstr and not args.overwrite:
        return False
    if args.min_backticks:
        pairs = entry.msgid.count("`") // 2
        if pairs < args.min_backticks:
            return False
    return True


def placeholders(text):
    """Плейсхолдеры, которые обязаны сохраниться в переводе."""
    return re.findall(r"`[^`]+`|{\w+}|%[sd]|https?://[^\s)]+", text)


def validate(msgid, msgstr):
    if sorted(placeholders(msgid)) != sorted(placeholders(msgstr)):
        return False
    return True


def translate_batch(client_args, system, segments, lang_name):
    import urllib.request
    import json

    items = "\n".join(
        f"<seg id={i}>{s}</seg>" for i, s in enumerate(segments)
    )
    user = f"Translate each <seg> to {lang_name}. " \
        f"Output format: one <seg id=N>translation</seg> per line.\n\n{items}"

    body = {
        "model": client_args.model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "temperature": 0.2,
    }
    if client_args.reasoning_effort:
        body["reasoning_effort"] = client_args.reasoning_effort
    req = urllib.request.Request(
        client_args.base_url.rstrip("/") + "/chat/completions",
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
        },
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read())
    content = data["choices"][0]["message"]["content"]

    results = {}
    for m in re.finditer(r"<seg id=(\d+)>(.*?)</seg>", content, re.DOTALL):
        results[int(m.group(1))] = m.group(2).strip()
    return results, data.get("usage", {})


def main():
    load_dotenv()
    ap = argparse.ArgumentParser()
    ap.add_argument("--po", required=True, help="PO-файл для перевода")
    ap.add_argument("--lang", required=True, help='Язык, напр. "Russian"')
    ap.add_argument("--model", default=os.environ.get("MODEL", "gpt-4o-mini"))
    ap.add_argument("--base-url",
                    default=os.environ.get("OPENAI_BASE_URL",
                                           "https://api.openai.com/v1"))
    ap.add_argument("--include-fuzzy", action="store_true",
                    help="переводить и fuzzy-сегменты")
    ap.add_argument("--overwrite", action="store_true",
                    help="переводить заново уже переведённые сегменты "
                         "(второй проход)")
    ap.add_argument("--min-backticks", type=int, default=0,
                    help="только сегменты с >=N пар бэктиков (код внутри)")
    ap.add_argument("--reasoning-effort", choices=["low", "medium", "high"],
                    default=None, help="усилие рассуждений (xAI/Grok)")
    ap.add_argument("--batch-size", type=int, default=BATCH_SIZE)
    ap.add_argument("--cache-pad", action="store_true",
                    help="дополнить системный промпт стабильным гайдом "
                         "для eligibility автокэша провайдера")
    ap.add_argument("--estimate", action="store_true",
                    help="оценить стоимость без вызовов API")
    ap.add_argument("--input-price", type=float, default=2.0,
                    help="$ за 1M входных токенов")
    ap.add_argument("--output-price", type=float, default=6.0,
                    help="$ за 1M выходных токенов")
    ap.add_argument("--limit", type=int, default=0,
                    help="максимум сегментов за прогон (0 = без лимита)")
    args = ap.parse_args()

    if not os.environ.get("OPENAI_API_KEY"):
        sys.exit("OPENAI_API_KEY не задан")

    po = polib.pofile(args.po)
    todo = [e for e in po if needs_translation(e, args)]

    if args.estimate:
        inp = sum(len(e.msgid) for e in todo) / 4 \
            + 500 * max(1, (len(todo) + args.batch_size - 1) // args.batch_size)
        out = sum(len(e.msgid) for e in todo) / 3.2
        cost = inp / 1e6 * args.input_price + out / 1e6 * args.output_price
        cost_cached = inp / 1e6 * 0.5 + out / 1e6 * args.output_price
        print(f"Сегментов: {len(todo)}")
        print(f"Input:  ~{inp:,.0f} токенов")
        print(f"Output: ~{out:,.0f} токенов")
        print(f"Цена без кэша:    ~${cost:.2f}")
        print(f"Цена с кэшем in:  ~${cost_cached:.2f} (cached input $0.50/1M)")
        return

    if args.limit:
        todo = todo[: args.limit]
    if not todo:
        print("Нечего переводить — каталог полон.")
        return

    glossary = GLOSSARY.get(args.lang, {})
    gloss_lines = "\n".join(f'   "{k}" = "{v}"' for k, v in glossary.items())
    system = SYSTEM_TEMPLATE.format(lang=args.lang, glossary=gloss_lines)
    if args.cache_pad:
        system += CACHE_PAD

    print(f"Перевожу {len(todo)} сегментов в {args.po} "
          f"(модель: {args.model})")
    total_tokens = 0
    done = 0

    for i in range(0, len(todo), args.batch_size):
        batch = todo[i : i + args.batch_size]
        for attempt in range(3):
            try:
                results, usage = translate_batch(
                    args, system, [e.msgid for e in batch], args.lang)
                break
            except Exception as ex:
                print(f"  retry {attempt + 1}/3: {ex}", file=sys.stderr)
                time.sleep(10 * (attempt + 1))
        else:
            print("  батч пропущен после 3 попыток", file=sys.stderr)
            continue

        total_tokens += usage.get("total_tokens", 0)
        for j, entry in enumerate(batch):
            if j in results and validate(entry.msgid, results[j]):
                entry.msgstr = results[j]
                if "fuzzy" in entry.flags:
                    entry.flags.remove("fuzzy")
                done += 1
            else:
                print(f"  пропуск (плейсхолдеры не сошлись): "
                      f"{entry.msgid[:60]}...", file=sys.stderr)
        po.save()
        print(f"  {min(i + args.batch_size, len(todo))}/{len(todo)} "
              f"сегментов (~{total_tokens} токенов)")

    print(f"Готово: переведено {done}/{len(todo)} сегментов, "
          f"итого ~{total_tokens} токенов.")


if __name__ == "__main__":
    main()
