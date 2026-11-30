#!/usr/bin/env python3
"""Вставка английского оригинала в скобках при первом упоминании терминов.

Для каждого термина из GLOSSARY находит первый сегмент (в порядке файла),
где msgid содержит английский термин, а msgstr — его перевод, и дополняет
перевод оригиналом: «закрытый ключ (private key)». Для японского использует
полную ширину: 秘密鍵（private key）.

Идемпотентно: сегменты, где оригинал уже добавлен, пропускаются.

Использование:
    python3 scripts/add_original_terms.py po/ru.po Russian
    python3 scripts/add_original_terms.py po/ja.po Japanese --dry-run
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import polib
from translate import GLOSSARY

FULL_WIDTH_PARENS = {"Japanese", "Chinese"}


def annotated(translation, term, lang):
    if lang in FULL_WIDTH_PARENS:
        return f"{translation}（{term}）"
    return f"{translation} ({term})"


def already_done(msgstr, translation, term, lang):
    return annotated(translation, term, lang) in msgstr


def main():
    args = sys.argv[1:]
    dry = "--dry-run" in args
    args = [a for a in args if a != "--dry-run"]
    po_path, lang = args[0], args[1]

    glossary = GLOSSARY.get(lang, {})
    if not glossary:
        print(f"Нет глоссария для {lang} — нечего добавлять")
        return

    po = polib.pofile(po_path)
    placed = set()
    changes = []

    for entry in po:
        if not entry.msgstr or entry.fuzzy:
            continue
        for term, translation in glossary.items():
            if term in placed or term == translation:
                continue
            pattern = re.compile(
                rf"(?<![\w-]){re.escape(term)}(?![\w-])", re.IGNORECASE)
            if not pattern.search(entry.msgid):
                continue
            if already_done(entry.msgstr, translation, term, lang):
                placed.add(term)
                continue
            idx = entry.msgstr.find(translation)
            if idx < 0:
                continue
            end = idx + len(translation)
            new = (entry.msgstr[:end]
                   + annotated("", term, lang)
                   + entry.msgstr[end:])
            changes.append((term, entry.msgid[:60]))
            if not dry:
                entry.msgstr = new
            placed.add(term)

    if not dry:
        po.save()
    print(f"{'Будет изменено' if dry else 'Изменено'} {len(changes)} сегментов:")
    for term, src in changes:
        print(f"  {term} <- {src}...")


if __name__ == "__main__":
    main()
