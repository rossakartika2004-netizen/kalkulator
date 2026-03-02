import math
import re
from datetime import datetime

# Global Variable untuk History
history_list = []

def simpan_history(log):
    """Menyimpan log perhitungan dan menjaga maksimal 10 entri."""
    global history_list
    history_list.append(f"[{datetime.now().strftime('%H:%M:%S')}] {log}")
    if len(history_list) > 10:
        history_list.pop(0)

# --- MODUL EKSPRESI (SOAL 1) ---
def kalkulator_aritmatika():
    print("\n=== KALKULATOR ARITMATIKA ===")
    expr = input("Masukkan ekspresi (cth: 5 + 3 * 2): ")
    try:
        if not re.match(r'^[\d\s\+\-\*\/\%\^\(\)\.]+$', expr):
            raise ValueError("Karakter tidak valid!")
        
        hasil = eval(expr.replace('^', '**'))
        log = f"Aritmatika: {expr} = {hasil}"
        print(f"Hasil: {hasil}")
        simpan_history(log)
    except Exception as e:
        print(f"Error: {e}")

# --- MODUL SUHU (SOAL 2) ---
def klasifikasi_suhu(c):
    if c <= 0: return "Beku"
    elif 1 <= c <= 15: return "Dingin"
    elif 16 <= c <= 25: return "Normal"
    elif 26 <= c <= 35: return "Panas"
    else: return "Sangat Panas"

def kalkulator_suhu():
    print("\n=== KALKULATOR SUHU ===")
    try:
        c = float(input("Masukkan suhu (Celsius): "))
        f = (c * 9/5) + 32
        status = klasifikasi_suhu(c)
        print(f"Hasil: {f:.1f}°F | Klasifikasi: {status}")
        simpan_history(f"Suhu: {c}°C -> {f:.1f}°F ({status})")
    except:
        print("Input tidak valid!")

# --- MODUL KONVERSI BILANGAN (SOAL 3) ---
def kalkulator_bilangan():
    print("\n=== KONVERSI BILANGAN ===")
    try:
        dec = int(input("Masukkan angka desimal: "))
        biner = bin(dec).replace("0b", "")
        print(f"Biner: {biner}")
        simpan_history(f"Konversi: {dec}(10) -> {biner}(2)")
    except:
        print("Input harus angka bulat!")

# --- FITUR INTEGRASI (SOAL 4 - UPDATED) ---
def export_ke_file():
    if not history_list:
        print("History kosong atau sudah diekspor. Belum ada data baru.")
        return
    
    try:
        # MENGGUNAKAN MODE 'a' (APPEND) agar menyambung ke line baru tanpa menghapus data lama
        with open("hasil_kalkulator.txt", "a") as f:
            f.write(f"\n--- Update Riwayat: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---\n")
            for h in history_list:
                f.write(h + "\n") # Menjamin setiap data masuk ke baris baru
        
        print("Berhasil! Data telah ditambahkan (update) ke 'hasil_kalkulator.txt'.")
        
        # Bersihkan riwayat di aplikasi agar saat ekspor lagi tidak double
        history_list.clear() 
        
    except Exception as e:
        print(f"Gagal export: {e}")

def main_menu():
    while True:
        print("\n" + "="*34)
        print("|| SISTEM KALKULATOR MULTI-FUNGSI ||")
        print("="*34)
        print("1. Kalkulator Aritmatika")
        print("2. Kalkulator Suhu")
        print("3. Kalkulator Konversi Bilangan")
        print("4. Lihat Riwayat Sementara")
        print("5. Export Hasil ke File (Update .txt)")
        print("0. Keluar")
        print("="*34)
        
        pilih = input("Pilih Menu: ")
        
        if pilih == '1': kalkulator_aritmatika()
        elif pilih == '2': kalkulator_suhu()
        elif pilih == '3': kalkulator_bilangan()
        elif pilih == '4':
            print("\n--- RIWAYAT SAAT INI ---")
            if not history_list: print("(Kosong/Sudah diekspor)")
            for item in history_list: print(item)
        elif pilih == '5': export_ke_file()
        elif pilih == '0':
            print("Sampai jumpa!")
            print("Sayonara! Mata ashita!")
            break
        else:
            print("Ireng")