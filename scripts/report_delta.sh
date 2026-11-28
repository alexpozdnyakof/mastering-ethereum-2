#!/usr/bin/env bash
# Отчёт о состоянии переводов: непереведено / fuzzy на каждый PO-файл.
# Использование: scripts/report_delta.sh
set -euo pipefail
cd "$(dirname "$0")/.."

for po in po/*.po; do
    [ -e "$po" ] || { echo "po/*.po пусто — сначала mdbook-xgettext"; exit 0; }
    echo "== $po"
    msgfmt --statistics "$po" 2>&1 || true
done
