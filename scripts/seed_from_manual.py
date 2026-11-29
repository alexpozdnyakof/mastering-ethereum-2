#!/usr/bin/env python3
"""Засевает ручной перевод в PO поверх машинного.

Скрипт делит оригинальную главу (--src) и ручной перевод (--seed) на
блоки (по пустым строкам), пропускает кодовые блоки и позиционно
парирует остаток. Когда текст EN-блока совпадает с msgid, msgstr
в PO перезаписывается ручным переводом.

Использование:
    python3 scripts/seed_from_manual.py --src src/chapter_8.md \
        --seed po/seeds/chapter_8.ru.md --po po/ru.po
"""

import argparse
import os
import re
import sys

import polib


def split_blocks(text):
    """Делит markdown на блоки по пустым строкам, сливая фрагменты
    внутри code fences в один блок."""
    blocks, current, in_code = [], [], False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            current.append(line)
            continue
        if not in_code and not line.strip():
            if current:
                blocks.append("\n".join(current))
                current = []
            continue
        current.append(line)
    if current:
        blocks.append("\n".join(current))
    return blocks


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def xgettext_text(block):
    """Приводит блок markdown к виду msgid: без маркеров заголовков
    и цитат (xgettext извлекает чистый текст)."""
    lines = []
    for line in block.splitlines():
        line = re.sub(r"^#{1,6}\s+", "", line)
        line = re.sub(r"^>\s?", "", line)
        lines.append(line)
    return norm("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--seed", required=True)
    ap.add_argument("--po", required=True)
    ap.add_argument("--min-chars", type=int, default=40,
                    help="не трогать сегменты короче N символов")
    args = ap.parse_args()

    src_blocks = split_blocks(open(args.src).read())
    seed_blocks = split_blocks(open(args.seed).read())
    if len(src_blocks) != len(seed_blocks):
        print(f"ВНИМАНИЕ: разное число блоков "
              f"({len(src_blocks)} vs {len(seed_blocks)}), "
              f"выравнивание позиционное", file=sys.stderr)

    po = polib.pofile(args.po)
    # ссылки на файлы живут в POT, а не в PO (мы их не копируем при создании)
    pot_path = os.path.join(os.path.dirname(args.po), "messages.pot")
    pot = polib.pofile(pot_path) if os.path.exists(pot_path) else po
    by_msgid = {}
    src_name = args.src.split("/")[-1]
    for e in pot:
        if any(src_name in occ[0] for occ in e.occurrences):
            by_msgid.setdefault(norm(e.msgid), []).append(e.msgid)
    # финальный индекс: msgid -> записи в целевом PO
    entries = {}
    for e in po:
        entries.setdefault(e.msgid, []).append(e)

    seeded, skipped_code = 0, 0
    for en, ru in zip(src_blocks, seed_blocks):
        en_n, ru_n = xgettext_text(en), xgettext_text(ru)
        if en.lstrip().startswith("```"):
            skipped_code += 1
            continue
        if len(en_n) < args.min_chars or en_n == ru_n:
            continue  # короткое или непереведённое
        for msgid in by_msgid.get(en_n, []):
            for entry in entries.get(msgid, []):
                if entry.msgstr != ru_n:
                    entry.msgstr = ru_n
                    if "fuzzy" in entry.flags:
                        entry.flags.remove("fuzzy")
                    seeded += 1

    po.save()
    print(f"Засеяно: {seeded} сегментов "
          f"(пропущено кодовых блоков: {skipped_code})")


if __name__ == "__main__":
    main()
