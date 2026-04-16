import re
import glob
import os

# =========================
# KONFIGURASI
# =========================
input_pattern = "hasil*"          # semua file yang namanya dimulai dengan 'hasil'
output_file = "addresses.txt"     # file keluaran berisi alamat
remove_duplicates = True          # True = hanya alamat unik, False = semua alamat (termasuk duplikat)

def extract_addresses_from_file(filepath):
    """Baca file dan ekstrak alamat Bitcoin dari setiap baris."""
    addresses = []
    # Pola regex: mengambil teks di antara dua pipe (|) yang bukan pipe
    # Contoh baris: "BLOCK 192963 | 1Jsq6Fvba5toBZwkAWgyDQC27HZxgL2wYd | 50.00000000 BTC"
    pattern = re.compile(r'\|\s*([13][a-km-zA-HJ-NP-Z1-9]{25,34})\s*\|')
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                match = pattern.search(line)
                if match:
                    addr = match.group(1)
                    addresses.append(addr)
    except Exception as e:
        print(f"⚠️ Gagal membaca {filepath}: {e}")
    return addresses

def main():
    # Cari semua file yang cocok dengan pola
    files = glob.glob(input_pattern)
    if not files:
        print(f"❌ Tidak ada file dengan pola '{input_pattern}' ditemukan.")
        return

    print(f"📂 Menemukan {len(files)} file: {', '.join(files)}")
    all_addresses = []

    for filepath in sorted(files):
        print(f"🔄 Memproses {filepath} ...")
        addresses = extract_addresses_from_file(filepath)
        all_addresses.extend(addresses)
        print(f"   → {len(addresses)} alamat ditemukan.")

    if not all_addresses:
        print("⚠️ Tidak ada alamat yang diekstrak.")
        return

    if remove_duplicates:
        # Menghapus duplikat sambil mempertahankan urutan pertama kali muncul
        unique = []
        seen = set()
        for addr in all_addresses:
            if addr not in seen:
                seen.add(addr)
                unique.append(addr)
        all_addresses = unique
        print(f"🔍 Setelah menghilangkan duplikat: {len(all_addresses)} alamat unik.")
    else:
        print(f"📝 Total alamat (termasuk duplikat): {len(all_addresses)}")

    # Simpan ke file
    with open(output_file, 'w', encoding='utf-8') as out:
        for addr in all_addresses:
            out.write(addr + '\n')

    print(f"✅ Selesai! Alamat disimpan ke '{output_file}'")

if __name__ == "__main__":
    main()