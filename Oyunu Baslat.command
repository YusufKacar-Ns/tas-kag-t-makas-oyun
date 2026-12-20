#!/bin/bash
# Tutulma - macOS'ta cift tiklayinca oyunu acar.
cd "$(dirname "$0")" || exit 1
if ! command -v python3 >/dev/null 2>&1; then
    echo "Bu bilgisayarda Python 3 bulunamadi. python.org'dan Python 3 kurup bu dosyaya tekrar cift tikla."
    read -r -p "Kapatmak icin Enter'a bas..."
    exit 1
fi
python3 oyun.py
