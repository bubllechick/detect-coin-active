#!/bin/bash

VENV_DIR="venv"

# Buat venv jika belum ada
if [ ! -d "$VENV_DIR" ]; then
    echo "📦 Virtual environment '$VENV_DIR' tidak ditemukan. Membuat..."
    python3 -m venv "$VENV_DIR"
    echo "✅ Venv berhasil dibuat."
else
    echo "✅ Virtual environment '$VENV_DIR' sudah ada."
fi

# Memulai shell baru dengan venv yang sudah aktif
# Menggunakan --rcfile untuk menjalankan source activate sebelum shell dimulai
echo "🚀 Memasuki shell dengan venv aktif. Ketik 'exit' untuk keluar."
exec bash --rcfile <(echo "source $VENV_DIR/bin/activate; echo '🔓 Venv aktif: $(basename $VIRTUAL_ENV 2>/dev/null)'; export PS1='(venv) \w\$ '")